import pandas as pd
import numpy as np
import requests
from io import StringIO

# URL of the webpage
URL = "https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"

# Make the HTTP request
response = requests.get(URL)

# Wrap the HTML content in a StringIO object
html_content = StringIO(response.text)

# Read all tables from the HTML
tables = pd.read_html(html_content)

# Retain table number 3 as the required dataframe
df = tables[2]  # Index starts at 0, so the third table is tables[2]

# Replace the column headers with column numbers
df.columns = range(df.shape[1])

# Retain columns with index 0 and 2 (name of country and value of GDP quoted by IMF)
df = df.iloc[:, [0, 2]]

# Retain the rows with index 1 to 10 (top 10 economies)
df = df.iloc[1:11]

# Assign column names as "Country" and "GDP (Million USD)"
df.columns = ["Country", "GDP (Million USD)"]

# Display the processed dataframe
print(df)






# Change the data type of the 'GDP (Million USD)' column to integer. Use astype() method.
df['GDP (Million USD)'] = df['GDP (Million USD)'].astype(int)

# Convert the GDP value in Million USD to Billion USD
df[['GDP (Million USD)']] = df[['GDP (Million USD)']]/1000

# Use numpy.round() method to round the value to 2 decimal places.
df[['GDP (Million USD)']] = np.round(df[['GDP (Million USD)']], 2)

# Rename the column header from 'GDP (Million USD)' to 'GDP (Billion USD)'
df.rename(columns = {'GDP (Million USD)' : 'GDP (Billion USD)'},inplace=True)


print("")
print("")
print(df)

df.to_csv('./Largest_economies.csv')