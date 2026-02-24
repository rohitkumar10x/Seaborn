import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Ek chhota professional dataset create karte hain
data = {
    'Name': ['Amit', 'Neha', 'Rahul', 'Priya', 'Vikram', 'Sonia', 'Karan', 'Anjali'],
    'Salary': [50000, 54000, 62000, 58000, 90000, 85000, 45000, 72000],
    'Experience': [2, 3, 5, 4, 10, 8, 1, 6],
    'Department': ['IT', 'IT', 'HR', 'HR', 'Sales', 'Sales', 'IT', 'HR']
}
df = pd.DataFrame(data)

# KDE Plot(Kernel Density Estimate) banate hain
plt.figure(figsize=(8, 5))
sns.kdeplot(data=df, x='Salary', hue='Department', fill=True, common_norm=False, alpha=0.5)
# fill=True se area fill ho jayega, common_norm=False se har department ka apna normalization hoga
plt.title('Salary Distribution by Department')
plt.xlabel('Salary')
plt.ylabel('Density')
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()