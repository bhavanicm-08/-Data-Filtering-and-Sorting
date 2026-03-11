import pandas as pd
data = {
    "Name": ["Akshmith", "Roopesh", "Pranvi", "Karan", "Suraksha", "Sharvya", "Jagruthi"],
    "Python": [90, 82, 89, 76, 91, 60, 69],
    "Machine Learning": [85, 78, 92, 74, 88, 70, 74],
    "Java": [80, 76, 95, 70, 84, 60, 80],
    "DBMS": [88, 90, 91, 75, 86, 60, 90]
}

df = pd.DataFrame(data)
print("Student Dataset:\n")
print(df)

filtered_data = df[df["Python"] > 80]
print("\nFiltered Data (Python > 85):\n")
print(filtered_data)

sorted_data = filtered_data.sort_values(by="Python", ascending=False)
print("\nSorted Data:\n")
print(sorted_data)