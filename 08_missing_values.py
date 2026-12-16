import pandas as pd
import numpy as np

data = {
    "Name": ["Asha", "Ravi", "Priya", "John"],
    "Marks": [85, np.nan, 90, np.nan]
}

df = pd.DataFrame(data)

print("Missing Values:")
print(df.isnull().sum())

df["Marks"] = df["Marks"].fillna(0)

print("\nAfter Handling Missing Values:")
print(df)
