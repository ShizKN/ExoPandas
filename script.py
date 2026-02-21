import pandas as pd

data = {
    'Name': ['John', 'Mary', 'Bob', 'Sarah', 'Tom', 'Lisa'], 
    'Department': ['IT', 'Marketing', 'Sales', 'IT', 'Finance', 'Marketing'], 
    'Age': [30, 40, 25, 35, 45, 28], 
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female'], 
    'Salary': [50000, 60000, 45000, 55000, 70000, 55000], 
    'Experience': [3, 7, 2, 5, 10, 4]
}
employee_df = pd.DataFrame(data)

first_three = employee_df.iloc[0:3]
print("--- 3 first lines ---")
print(first_three)

marketing_dept = employee_df.loc[employee_df['Department'] == 'Marketing']
print("\n--- Marketing ---")
print(marketing_dept)

age_gender_four = employee_df.iloc[0:4, 2:4]
print("\n--- Age & Gender of the 4 first ---")
print(age_gender_four)

male_stats = employee_df.loc[employee_df['Gender'] == 'Male', ['Salary', 'Experience']]
print("\n--- Salary & Experice of men ---")
print(male_stats)