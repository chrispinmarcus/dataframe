# DataFrame = A tabular data structure with rows AND Columns> (2 Dimensional)
#             Similar to an excel spreadsheet

import pandas as pd

data = {
    "Name": ["spongebob", "Patrick", "Squidwar"],
    "age": [30, 35, 50]
}

df = pd.DataFrame(data,index=["employee 1", "employee 2", "employee 3"])
#print(df.loc["employee 1"])
#print(df.iloc[0])
df["JOB"] = ["Cook", "N/A","Cashier"]

new_row = pd.DataFrame([{"Name": "Sandy", "Age":28, "JOB": "Engineer"},
                       {"Name": "Jean", "Age":29, "JOB": "Engineer"}],
                       
                       index=["Employee 4","employee 5"])
df = pd.concat([df, new_row])
print(df)
