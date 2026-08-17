import pandas as pd
import os 
#raw data 
raw_data = {
    "Age": [25, 30, 35, 28, 40, 45, 29, 32, 38, 50, 27, 31],

    "Gender": [
        "Male", "Female", "Male", "Female",
        "Male", "Female", "Male", "Female",
        "Male", "Female", "Male", "Female"
    ],

    "Department": [
        "IT", "HR", "IT", "Sales",
        "IT", "HR", "Sales", "IT",
        "HR", "IT", "Sales", "IT"
    ],

    "Experience": [
        2, 5, 8, 3, 15, 20,
        4, 7, 12, 25, 3, 6
    ],

    "Education": [
        "Bachelors", "Masters", "Masters", "Bachelors",
        "PhD", "Masters", "Bachelors", "Masters",
        "PhD", "Bachelors", "Bachelors", "Masters"
    ],

    "Salary": [
        35000, 50000, 70000, 45000,
        120000, 150000, 42000, 65000,
        95000, 500000, 40000, 60000
    ],

    "LeftCompany": [
        "No", "No", "No", "Yes",
        "No", "No", "Yes", "No",
        "No", "Yes", "Yes", "No"
    ]
}

data = pd.DataFrame(raw_data)

os.makedirs("Data",exist_ok=True)

data.to_csv("Data/company_salary.csv",index=False)

