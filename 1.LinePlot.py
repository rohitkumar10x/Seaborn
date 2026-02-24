import seaborn as sns
import matplotlib.pyplot as plt

# LOAD DATA
df = sns.load_dataset("tips")
print(df.head())
# PLOT
sns.lineplot(data=df,y='total_bill',x='tip')
plt.grid(True,linestyle='-',alpha=0.6)
plt.show()