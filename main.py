from pathlib import Path
import pandas as pd

file = Path(__file__).with_name("student_details.csv")
data = {
    'Name': ['Aman', 'Riya', 'Karan', 'Neha', 'Divyam', 'Rahul', 'Simran'],
    'Class': [10, 10, 10, 10, 10, 10, 10],
    'Marks': [85, 90, 78, 88, 95, 80, 89],
    'Age': [15, 16, 15, 15, 16, 15, 16],
    'Section': ['A', 'B', 'A', 'C', 'B', 'A', 'C']
}

pd.DataFrame(data).to_csv(file, index=False)
df = pd.read_csv(file)

print("First 5 records:\n", df.head())
print("Last 5 records:\n", df.tail())
print("Entire File:\n", df)

row = {'Name': 'Tanya', 'Class': 10, 'Marks': 92, 'Age': 15, 'Section': 'A'}
df.loc[len(df)] = row
df.to_csv(file, index=False)

print("After Adding New Row:\n", df)
