import pandas as pd

# Sample dataset
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

print("Data Preview:")
print(df)

print("\nAverage Marks:", df["Marks"].mean())
