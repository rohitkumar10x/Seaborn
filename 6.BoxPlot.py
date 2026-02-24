import seaborn as sns
import matplotlib.pyplot as plt 
# LOAD DATA
df = sns.load_dataset("tips")
print(df)
# Box Plot
plt.figure(figsize=(6,4))  
sns.boxplot(data=df,x='day',y='total_bill') #Box plot of total bill by day of the week
plt.show()