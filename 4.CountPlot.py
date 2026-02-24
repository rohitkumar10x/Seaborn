import seaborn as sns
import matplotlib.pyplot as plt
# LOAD DATA
df = sns.load_dataset("tips")
print(df)
# Count Plot
plt.figure(figsize=(6,4))
sns.countplot(data=df,x='day',color='blue') #Count of records for each day of the week
plt.show()