
import pandas as pd

# 1. Create Employee Dataset
data = {
    "Employee_ID": [101, 102, 103, 104, 105, 106, 107],
    "Name": ["Amal", "Nimal", "Kamal", "Sara", "John", "David", "Ravi"],
    "Age": [25, 30, 28, 35, 27, 32, 29],
    "Department": ["IT", "HR", "Finance", "IT", "Marketing", "HR", "Finance"],
    "Salary": [50000, 45000, 60000, 55000, 48000, 52000, 58000],
    "Experience": [2, 5, 4, 8, 3, 6, 5],
    "Performance_Score": [85, 78, 90, 88, 75, 82, 92],
    "Address": ["Colombo", "Kandy", "Galle", "Jaffna", "Matara", "Negombo", "Kurunegala"]
}

df = pd.DataFrame(data)

print ("\n=========================== Employee Dataset Manager ============================")

# 2. Display Complete Dataset
print("\nComplete Dataset:\n")
print(df)
print ("---------------------------------------------------------------------------------")

# 3. Display Selected Columns
print("\nSelected Columns:\n")
print(df[["Name", "Department", "Salary"]])
print ("---------------------------------------------------------------------------------")

# 4. First 5 Employees
print("\nFirst 5 Employees:\n")
print(df.head(5))
print ("---------------------------------------------------------------------------------")

# 5. Last 5 Employees
print("\nLast 5 Employees:\n")
print(df.tail(5))
print ("---------------------------------------------------------------------------------")

# 6. Add Bonus Column (10%)
df["Bonus"] = df["Salary"] * 0.10

# 7. Rename Salary Column
df.rename(
    columns={"Salary": "Base_Salary"},
    inplace=True
)

# 8. Remove Unnecessary Column
df.drop("Address", axis=1, inplace=True)

# 9. Select Employee Using loc
print("\nEmployee Using loc:\n")
print(df.loc[2])
print ("---------------------------------------------------------------------------------")

# 10. Select Employee Using iloc
print("\nEmployee Using iloc:\n")
print(df.iloc[2])
print ("---------------------------------------------------------------------------------")

# 11. Bonus: Create Calculate Total Salary
df["Total_Salary"] = df["Base_Salary"] + df["Bonus"]

# Display Final Dataset
print("\nFinal Employee Dataset:\n")
print(df)
print ("=================================================================================")
