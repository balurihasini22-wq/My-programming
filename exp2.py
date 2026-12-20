
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("dataset.csv")

print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Remove duplicate rows
df = df.drop_duplicates()

# Filter IT department
print("\nIT Department:")
print(df[df["Department"] == "IT"])

# Sort by salary
print("\nSorted Data:")
print(df.sort_values("Salary"))

# Group by department
print("\nDepartment Salary:")
print(df.groupby("Department")["Salary"].mean())

# NumPy calculation
numbers = np.array([10, 20, 30, 40])

print("\nNumPy Sum:", np.sum(numbers))

# Python loop calculation
total = 0
for n in numbers:
    total += n

print("Python Loop Sum:", total)

print("\nFinal Cleaned Dataset:")
print(df)
