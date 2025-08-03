import pandas as pd
import numpy as np
import requests

url=" https://archive.ics.uci.edu/ml/machine-learning-databases/autos/imports-85.data"
try:
    data=requests.get(url)
    print("data downloaded successfully")
    with open('auto2.csv','wb') as file:
        file.write(data.content)
        print("data  written successfully")
except ValueError:
    print("error",data.status_code)

df=pd.read_csv('auto2.csv')
#print(df.head())

headers = ["symboling","normalized-losses","make","fuel-type","aspiration", "num-of-doors","body-style",
         "drive-wheels","engine-location","wheel-base", "length","width","height","curb-weight","engine-type",
         "num-of-cylinders", "engine-size","fuel-system","bore","stroke","compression-ratio","horsepower",
         "peak-rpm","city-mpg","highway-mpg","price"]
df = pd.read_csv('auto2.csv', names = headers)
print(df.head(),"\n")

# As you can see, several question marks appeared in the data frame; those missing values may hinder further analysis.

# So, how do we identify all those missing values and deal with them?
# How to work with missing data?

# Steps for working with missing data:

# Identify missing data
# Deal with missing data
# Correct data format

df.replace('?',np.nan,inplace=True)
print("after replacing ? to Nan: \n")
print(df.head())


# missing_data = df.isnull()
# print(missing_data.head(5))

# for column in missing_data.columns.values.tolist():
#     print(column)
#     print (missing_data[column].value_counts())
#     print("")    




#handling missing values 

avg_norm_loss = df["normalized-losses"].astype("float").mean(axis=0)
print("Average of normalized-losses:", avg_norm_loss)
df["normalized-losses"].replace(np.nan, avg_norm_loss, inplace=True)
print(df.head())

avg_bore=df['bore'].astype('float').mean(axis=0)
#print("Average of bore:", avg_bore)
df["bore"].replace(np.nan, avg_bore, inplace=True)


#Calculate the mean vaule for "stroke" column
avg_stroke = df["stroke"].astype("float").mean(axis = 0)
#print("Average of stroke:", avg_stroke)
# replace NaN by mean value in "stroke" column
df["stroke"].replace(np.nan, avg_stroke, inplace = True)


# Correct data format
# We are almost there!

# The last step in data cleaning is checking and making sure that all data is in the correct format (int, float, text or other).

# In Pandas, you use:

# .dtype() to check the data type

# .astype() to change the data type

# Let's list the data types for each column
# df.dtypes
# As you can see above, some columns are not of the correct data type. Numerical variables should have type 'float' or 'int', and variables with strings such as categories should have type 'object'. For example, the numerical values 'bore' and 'stroke' describe the engines, so you should expect them to be of the type 'float' or 'int'; however, they are shown as type 'object'. You have to convert data types into a proper format for each column using the "astype()" method.

# Convert data types to proper format

# df[["bore", "stroke"]] = df[["bore", "stroke"]].astype("float")
# df[["normalized-losses"]] = df[["normalized-losses"]].astype("int")
# df[["price"]] = df[["price"]].astype("float")
# df[["peak-rpm"]] = df[["peak-rpm"]].astype("float")

#print(df.dtypes)


# Data Standardization
# You usually collect data from different agencies in different formats. (Data standardization is also a term for a particular type of data normalization where you subtract the mean and divide by the standard deviation.)

# What is standardization?

# Standardization is the process of transforming data into a common format, allowing the researcher to make the meaningful comparison.

# Example

# Transform mpg to L/100km:

# In your data set, the fuel consumption columns "city-mpg" and "highway-mpg" are represented by mpg (miles per gallon) unit. Assume you are developing an application in a country that accepts the fuel consumption with L/100km standard.

# You will need to apply data transformation to transform mpg into L/100km.

# Use this formula for unit conversion:

# L/100km = 235 / mpg

# You can do many mathematical operations directly using Pandas.


# Convert mpg to L/100km by mathematical operation (235 divided by mpg)
df['city-L/100km'] = 235/df["city-mpg"]

# check your transformed data 
print(df.head())


# Data Normalization
# Why normalization?

# Normalization is the process of transforming values of several variables into a similar range. Typical normalizations include

# scaling the variable so the variable average is 0
# scaling the variable so the variance is 1
# scaling the variable so the variable values range from 0 to 1
# Example

# To demonstrate normalization, say you want to scale the columns "length", "width" and "height".

# Target: normalize those variables so their value ranges from 0 to 1

# Approach: replace the original value by (original value)/(maximum value)


# replace (original value) by (original value)/(maximum value)
df['length'] = df['length']/df['length'].max()
df['width'] = df['width']/df['width'].max()

# Binning
# Why binning?

# Binning is a process of transforming continuous numerical variables into discrete categorical 'bins' for grouped analysis.

# Example:

# In your data set, "horsepower" is a real valued variable ranging from 48 to 288 and it has 59 unique values. What if you only care about the price difference between cars with high horsepower, medium horsepower, and little horsepower (3 types)? You can rearrange them into three ‘bins' to simplify analysis.

# Use the Pandas method 'cut' to segment the 'horsepower' column into 3 bins.

# Example of Binning Data In Pandas

# df["horsepower"]=df["horsepower"].astype(int, copy=True)

import matplotlib.pyplot as plt

df["horsepower"] = df["horsepower"].astype(int, copy=True)

plt.hist(df["horsepower"], bins=3, edgecolor="black")
plt.xlabel("Horsepower")
plt.ylabel("Count")
plt.title("Horsepower Bins")
plt.show()
