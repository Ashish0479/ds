import pandas as pd
file= pd.read_csv("/Users/ashish/Desktop/data science/pandas_practice.csv")
dict={"name": "ashish", "age":21,"profession":"engineer"}
df=pd.DataFrame(dict)
print(file.head())