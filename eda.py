import pandas as pd

df = pd.read_csv("titanic.csv")

print("Dataset Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nSurvival Count:")
print(df["Survived"].value_counts())
