import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Priya", "John"],
    "Age": [21, 22, None, 24],
    "Salary": [25000, 30000, 28000, None]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].median())

print("\nCleaned Dataset:")
print(df)
