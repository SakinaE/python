import pandas as pd

data = {
    "Student": ["Asha", "Ravi", "Priya", "John", "Meena"],
    "Maths": [85, 70, 95, 60, 80],
    "Science": [90, 75, 92, 65, 88]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Maths Marks:", df["Maths"].mean())

print("\nHighest Science Marks:", df["Science"].max())
