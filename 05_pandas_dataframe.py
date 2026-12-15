import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Priya", "John"],
    "Age": [21, 22, 20, 23],
    "Score": [85, 90, 78, 92]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Score:", df["Score"].mean())
