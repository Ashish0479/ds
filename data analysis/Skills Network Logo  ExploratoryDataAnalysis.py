import pandas as pd
import numpy as np 
import requests
import seaborn as sns
import matplotlib.pyplot as plt


url='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/Data%20files/automobileEDA.csv'
data=requests.get(url)
with open ('updatedAuto.csv','wb') as file:
    file.write(data.content)

df=pd.read_csv('updatedAuto.csv')
print(df.head())


# Analyzing Individual Feature Patterns Using Visualization
# import matplotlib.pyplot as plt
# import seaborn as sns
# %matplotlib inline 
# How to choose the right visualization method?
# When visualizing individual variables, it is important to first understand what type of variable you are dealing with. This will help us find the right visualization method for that variable.



df['peak-rpm'].dtypes

#For example, we can calculate the correlation between variables of type "int64" or "float64" using the method "corr":
# Select only numeric columns for correlation
numeric_df = df.select_dtypes(include=['float64', 'int64'])

print("\ncorrelation between numeric data types: ")
print(numeric_df.corr())

#Find the correlation between the following columns: bore, stroke, compression-ratio, and horsepower.
df[['bore', 'stroke', 'compression-ratio', 'horsepower']].corr()



# Continuous Numerical Variables:
# Continuous numerical variables are variables that may contain any value within some range. They can be of type "int64" or "float64". A great way to visualize these variables is by using scatterplots with fitted lines.

# In order to start understanding the (linear) relationship between an individual variable and the price, we can use "regplot" which plots the scatterplot plus the fitted regression line for the data. This will be useful later on for visualizing the fit of the simple linear regression model as well.

# Let's see several examples of different linear relationships:

# Positive Linear Relationship 
# Let's find the scatterplot of "engine-size" and "price".
# Engine size as potential predictor variable of price
sns.regplot(x="engine-size", y="price", data=df)
plt.ylim(0,)
#plt.show()

# As the engine-size goes up, the price goes up: this indicates a positive direct correlation between these two variables. Engine size seems like a pretty good predictor of price since the regression line is almost a perfect diagonal line.

# We can examine the correlation between 'engine-size' and 'price' and see that it's approximately 0.87.

df[['engine-size','price']].corr()


#Highway mpg is a potential predictor variable of price. Let's find the scatterplot of "highway-mpg" and "price".

sns.regplot(x="highway-mpg", y="price", data=df)
#plt.show()


# Categorical Variables
# These are variables that describe a 'characteristic' of a data unit, and are selected from a small group of categories. The categorical variables can have the type "object" or "int64". A good way to visualize categorical variables is by using boxplots.
sns.boxplot(x="body-style", y="price", data=df)
#plt.show()
#We see that the distributions of price between the different body-style categories have a significant overlap, so body-style would not be a good predictor of price. Let's examine engine "engine-location" and "price":

sns.boxplot(x="engine-location", y="price", data=df)
plt.show()
