# import numpy as np
import pandas as pd
# import nepali_datetime as nd


# Read both CSV files

employees = pd.read_csv("employees.csv")
departments = pd.read_csv("departments.csv")

# Perform XLOOKUP-like operation
employees["department_name"] = employees["department_id"].map(
    departments.set_index("department_id")["department_name"]
)

print(employees)


