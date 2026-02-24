import seaborn as sns
import matplotlib.pyplot as plt
# LOAD DATA
df = sns.load_dataset("tips")
print(df)
# Scatter Plot
plt.figure(figsize=(6,4))
sns.scatterplot(data=df,x='total_bill',y='tip',hue='day') #Scatter plot of total bill vs tip, colored by day of the week
plt.show()  