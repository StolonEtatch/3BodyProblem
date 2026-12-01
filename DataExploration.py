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



