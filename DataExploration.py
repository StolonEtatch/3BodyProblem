import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent

file_path = folder / "3BodyProject1.dat"

#import dataset
df = pd.read_csv(file_path, sep="\t")

#rename simulation identifier
df.rename(columns={"Unnamed: 0": "Simulation_ID"}, inplace=True)

#outcome labels
outcome_names = {0: "Fly-by", 1: "Exchange 2-3", 2: "Exchange 1-3", 3: "Ionization"}

df["Outcome_Name"] = df["OUTCOME"].map(outcome_names)

#Inspect dataset
print(df.head())
print(df.shape)
print(df.info)
print(df.describe())

#Data quality
print("Missing Values: ")
print(df.isnull().sum())

print("Duplicate simulation IDs: ")
print(df["Simulation_ID"].duplicated().sum())

print("Invalid masses: ", ((df[["m1", "m2", "m3"]] <= 0).any(axis=1)).sum())
print("Invalid mass ordering: ", (df["m2"] > df["m1"]).sum())
print("Invalid eccentricities: ", ((df["e"] < 0 | (df["e"] >= 1)).sum()))
print("Invalid semi major axes: ", (df["a_pc"] <= 0).sum())
print("Invalid impact parameters: ", ((df["b_pc"] < 0) | (df["b_pc"] > df["b_max_pc"])).sum())
print("Invalid outcome Labels: ", (~df["OUTCOME"].isin([0, 1, 2, 3])).sum())

counts = df["Outcome_Name"].value_counts()
print(counts)
print(counts/len(df)*100)

#plot outcome distribution
counts.plot(kind="bar")
plt.title("Distribution of simulation outcomes")
plt.xlabel("Outcome")
plt.ylabel("Number of simulations")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

#plot initial condition histogram
features = ["m1", "m2", "m3", "a_pc", "e", "b_pc", "b_max_pc", "phi", "theta", "psi", "f", "v_km_s", "Ecc_Anomaly", "t_coal_yr"]
log_features = ["a_pc", "b_pc", "b_max_pc", "t_coal_yr"]

for feature in features:
    plt.figure(figsize=(7,4))
    values = df[feature]
    
    if feature in log_features:
        values = np.log10(values)
        plt.xlabel(f"log10({feature})")
    else:
        plt.xlabel(feature)

    plt.hist(values, bins=60, edgecolor="black")
    plt.ylabel("Number of simulations")
    plt.title(f"Distribution of {feature}")
    plt.tight_layout()
    plt.show()

# Gravitational constant in compatible units:
# pc (km/s)^2 / solar mass
G = 4.30091e-3

# Total masses
df["M_binary"] = df["m1"] + df["m2"]
df["M_total"] = df["M_binary"] + df["m3"]

# Mass ratios
df["q_binary"] = df["m2"] / df["m1"]
df["q_incoming"] = df["m3"] / df["M_binary"]
df["q31"] = df["m3"] / df["m1"]
df["q32"] = df["m3"] / df["m2"]

# Normalised impact parameters
df["b_over_a"] = df["b_pc"] / df["a_pc"]
df["b_over_bmax"] = df["b_pc"] / df["b_max_pc"]

# Characteristic orbital velocity
df["v_orb"] = np.sqrt(
    G * df["M_binary"] / df["a_pc"]
)

df["v_ratio"] = df["v_km_s"] / df["v_orb"]

# Reduced mass
df["mu"] = (
    df["M_binary"] * df["m3"] / df["M_total"]
)

# Energy scales
df["E_binding"] = (
    G * df["m1"] * df["m2"] / (2 * df["a_pc"])
)

df["E_kinetic"] = (
    0.5 * df["mu"] * df["v_km_s"]**2
)

df["energy_ratio"] = (
    df["E_kinetic"] / df["E_binding"]
)

# Binary separation parameters
df["r_peri"] = df["a_pc"] * (1 - df["e"])
df["r_apo"] = df["a_pc"] * (1 + df["e"])

df["r_initial"] = (
    df["a_pc"] * (1 - df["e"]**2)
    / (1 + df["e"] * np.cos(df["f"]))
)

# Logarithmic transformations
df["log_a"] = np.log10(df["a_pc"])
df["log_b"] = np.log10(df["b_pc"])
df["log_t_coal"] = np.log10(df["t_coal_yr"])
df["log_energy_ratio"] = np.log10(df["energy_ratio"])
df["log_b_over_a"] = np.log10(df["b_over_a"])

def plot_outcome_probability(feature, n_bins=20):

    # Divide the data into equally populated bins
    bins = pd.qcut(
        df[feature],
        q=n_bins,
        duplicates="drop"
    )

    # Calculate outcome probabilities in each bin
    probabilities = pd.crosstab(
        bins,
        df["Outcome_Name"],
        normalize="index"
    )

    # Calculate the mean parameter value in each bin
    x = df.groupby(bins, observed=True)[feature].mean()

    probabilities.index = x.to_numpy()

    # Plot
    probabilities.plot(
        figsize=(9, 5),
        marker="o"
    )

    plt.xlabel(feature)
    plt.ylabel("Outcome probability")
    plt.title(f"Outcome probability vs {feature}")
    plt.ylim(0, 1)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()

for feature in features:
    plot_outcome_probability(feature)

# Analyse physically motivated features
derived_features = [
    "q_binary",
    "q_incoming",
    "q31",
    "q32",
    "log_b_over_a",
    "b_over_bmax",
    "v_ratio",
    "log_energy_ratio",
    "log_t_coal"
]

for feature in derived_features:
    plot_outcome_probability(feature)


