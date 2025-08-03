import pandas as pd
import numpy as np
import requests

url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/Data%20files/auto.csv"

response = requests.get(url)

# Check if request is successful
if response.status_code == 200:
    with open("auto.csv", "wb") as file:
        file.write(response.content)
    print("File downloaded successfully as auto.csv")
else:
    print(f"Error: {response.status_code}")



df = pd.read_csv('auto.csv')
print(df)

print("The first 5 rows of the dataframe") 
print(df.head(5))

print("The last 5 rows of the dataframe") 
print(df.tail(5))

# create headers list
headers = ["symboling","normalized-losses","make","fuel-type","aspiration", "num-of-doors","body-style",
         "drive-wheels","engine-location","wheel-base", "length","width","height","curb-weight","engine-type",
         "num-of-cylinders", "engine-size","fuel-system","bore","stroke","compression-ratio","horsepower",
         "peak-rpm","city-mpg","highway-mpg","price"]
print("headers\n", headers)
df.columns = headers
df.columns


print("after adding new headers ,dataframe is: \n")
print(df.head(10))


#Now, we need to replace the "?" symbol with NaN so the dropna() can remove the missing values:

df1=df.replace('?',np.nan)

df=df.dropna(subset=["price"], axis=0)
print(df.head(20))


#Data Formate	Read	Save
#csv	pd.read_csv()	df.to_csv()
#json	pd.read_json()	df.to_json()
#excel	pd.read_excel()	df.to_excel()
#hdf	pd.read_hdf()	df.to_hdf()
#sql	pd.read_sql()	df.to_sql()
#...	...	...


df.to_csv('refined_auto.csv')

print(df.describe())

print(df.info())