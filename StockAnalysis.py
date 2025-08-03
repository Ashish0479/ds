import yfinance as yf
import pandas as pd
import requests
import json
import matplotlib.pyplot as plt


# Fetch stock data for Apple
apple = yf.Ticker("AAPL")

# Download the JSON file programmatically
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/data/apple.json"
response = requests.get(url)

# Save the file locally
with open('apple.json', 'w') as file:
    file.write(response.text)

# Load the JSON data
with open('apple.json') as json_file:
    apple_info = json.load(json_file)

# Print the JSON data
#print(apple_info)

# Print the 'country' field
if 'country' in apple_info:
    print("Country:", apple_info['country'])
else:
    print("Country information not found!")




df = pd.DataFrame(list(apple_info.items()), columns=['Key', 'Value'])

# Print the DataFrame as a table
print(df)


apple_stocks_data=apple.history(period='1mo')
print(apple_stocks_data.head())

apple_stocks_data.reset_index(inplace=True)
print(apple_stocks_data.head())



plt.figure(figsize=(10, 5))
plt.plot(apple_stocks_data['Date'], apple_stocks_data['Open'], label='Open Price', color='red')
plt.title('Apple Stock Open Prices Over the Last Month')
plt.xlabel('Date')
plt.ylabel('Open Price (USD)')
plt.legend()
plt.grid()
plt.show()