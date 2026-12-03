import pandas as pd
import numpy as np

data = {
    'Employee': ['Amit', 'Neha', 'Raj', 'Priya', 'Karan', 'Meena'],
    'Department': ['IT', 'IT', 'HR', 'HR', 'Sales', 'Sales'],
    'Salary': [70000, 85000, 60000, 75000, 55000, 65000],
    'Performance': [82, 91, 76, 88, 72, 85]
}

df = pd.DataFrame(data)

print(df.groupby('Department')['Salary'].mean())

salary = df['Salary'].to_numpy()

total = np.sum(salary)
avg = np.mean(salary)
count = np.sum(salary > avg)

print("Total Salary:", total)
print("Average Salary:", avg)
print("Employees above average:", count)

df['Bonus'] = df['Salary'] * 0.10

print(df[df['Bonus'] > 6500])

index = df['Performance'].idxmax()

print(df.loc[index, ['Employee', 'Department', 'Salary']])

