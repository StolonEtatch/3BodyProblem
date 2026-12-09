import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent

file_path = folder / "3BodyProject.dat"

#import dataset
df = pd.read_csv(file_path, sep=r"\s+", header=0)

#rename simulation identifier
df.rename(columns={"Unnamed: 0": "Simulation_ID"}, inplace=True)

#outcome labels
outcome_names = {0: "Fly-by", 1: "Exchange 2-3", 2: "Exchange 1-3", 3: "Ionization"}

df["Outcome_Name"] = df["OUTCOME"].map(outcome_names)


maximums = df.max(axis=0)
print(f"maximums are: {maximums}")

norm= np.zeros((200000,18))
#print(df.iloc[:,2])
for i in range(18):
    norm[:, i] = df.iloc[:,i]/maximums[i]

#print(norm[:,0])
np.savetxt("3body_norm.dat", norm)
