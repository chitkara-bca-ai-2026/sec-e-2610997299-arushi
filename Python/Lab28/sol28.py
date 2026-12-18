import pandas as pd
print("=" * 48)
print("        EMPLOYEE RECORD MANAGEMENT SYSTEM       ")
print("=" * 48)
data = {
    'Emp_ID': [101, 102, 103, 104, 105],
    'Name': ['Aman', 'Riya', 'Karan', 'Neha', 'Vikram'],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR'],
    'Salary': [55000, 45000, 62000, 52000, 46000]
}
df = pd.DataFrame(data)

print("\n--- 1. Employee Table ---")
print(df.to_string(index=False))
print("\n--- 2. Basic DataFrame Information ---")
print(f"Shape (Rows, Columns): {df.shape}")
print(f"Column Names         : {list(df.columns)}")
print("\nFirst 3 Rows:")
print(df.head(3).to_string(index=False))
print("\n--- 3. Salary Summary & Bonus Column ---")
print(f"Average Salary: {df['Salary'].mean():.2f}")
print(f"Highest Salary: {df['Salary'].max()}")
print(f"Lowest Salary : {df['Salary'].min()}")
df['Bonus'] = df['Salary'] * 0.10
print("\nUpdated Table with 10% Bonus:")
print(df.to_string(index=False))
dept = input("\nEnter Department to search (IT / HR / Finance): ")
print(f"\n--- Employees in '{dept}' Department ---")
filtered_df = df[df['Department'].str.lower() == dept.lower()]
if not filtered_df.empty:
    print(filtered_df.to_string(index=False))
else:
    print("No employees found in this department.")

print("=" * 48)