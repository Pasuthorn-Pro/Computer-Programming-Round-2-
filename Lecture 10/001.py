import pandas as pd

data = {
    "Name" : ["Alice", "Bob", "Charlie", "David"],
    "Age" : [24,30,22,25],
    "City" : ["NYC", "LA", "CHI"]
}

df = pd.DataFrame(data)
print("DataFrame:\n", df)

average_age = df["Age"].mean()
print("\nAverage Age:", average_age)

filtered_df = df[df["Age"] > 28]
print("\nFiltered DateFrame (Age > 28):\n", filtered_df)

df["Salary"] = [50000, 60000, 70000]
print("\nDataFrame with Salary column:\n", df)