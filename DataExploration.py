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

