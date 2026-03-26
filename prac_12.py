import pandas as pd
try:
    df_emp = pd.read_excel('employee.xlsx')

    automotive_emps = df_emp[df_emp['Department'] == 'Automotive']
    print("Employees in Automotive Domain:\n", automotive_emps)

    emp_id = int(input("\nEnter Employee ID to search: "))
    details = df_emp[df_emp['Employee ID'] == emp_id]

    if not details.empty:
        print("Employee Details:\n", details)
    else:
        print("Employee ID not found.")

    developers = df_emp[df_emp['Designation'] == 'Developer']
    print("\nList of Developers:\n", developers)

except FileNotFoundError:
    print("Error: The file 'employee.xlsx' was not found.")