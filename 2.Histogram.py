import seaborn as sns
import matplotlib.pyplot as plt

# LOAD DATA
df = sns.load_dataset("tips")
print(df)

# Histogram Plot
plt.figure(figsize=(6,4))
sns.histplot(data=df,x='total_bill',bins=10)
plt.show()