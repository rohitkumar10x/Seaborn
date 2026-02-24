import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Ek chhota professional dataset create karte hain
data = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Priya', 'Vikram', 'Sonia', 'Karan', 'Anjali'],
    'Month':['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug'],
    'Salary': [50000, 54000, 62000, 58000, 90000, 85000, 45000, 72000],
    'Experience': [2, 3, 5, 4, 10, 8, 1, 6],
    'Department': ['IT', 'IT', 'HR', 'HR', 'Sales', 'Sales', 'IT', 'HR']
}
df = pd.DataFrame(data)

# Line Plot
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x='Month', y='Salary', marker='o') # Line plot of salary over months, colored by department
plt.title('Salary Trend Over Months by Department')
plt.xlabel('Month')
plt.ylabel('Salary')
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()  




