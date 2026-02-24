import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Dataset
data = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Priya', 'Vikram', 'Sonia', 'Karan', 'Anjali'],
    'Salary': [50000, 54000, 62000, 58000, 90000, 85000, 45000, 72000],
    'Experience': [2, 3, 5, 4, 10, 8, 1, 6],
    'Department': ['IT', 'IT', 'HR', 'HR', 'Sales', 'Sales', 'IT', 'HR']
}
df = pd.DataFrame(data)

# 2. Pivot Table banana (Rows=Department, Columns=Experience, Values=Salary)
# Yeh data ko 2D grid mein convert kar dega
pivot_df = df.pivot_table(index='Department', columns='Experience', values='Salary')

# 3. Heatmap Plot
sns.heatmap(pivot_df, annot=True, cmap="YlGnBu", fmt='g')

plt.title("Department aur Experience ke basis par Salary")
plt.show()