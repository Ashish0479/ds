import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('/Users/ashish/Desktop/data science/machine learning/b.csv')
print(df.head())

plt.scatter(df.Date,df.High)
plt.xlabel('Date')
plt.ylabel('HIgh')
plt.show()
