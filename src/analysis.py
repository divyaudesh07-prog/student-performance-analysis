import pandas as pd

df = pd.read_csv("data/student_data.csv")

print("Student Performance Data")
print(df)

df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

print("\nAverage Marks:")
print(df[["Name", "Average"]])

print("\nHighest Average Score:")
print(df.loc[df["Average"].idxmax()])
print("\nAnalysis completed successfully!")
