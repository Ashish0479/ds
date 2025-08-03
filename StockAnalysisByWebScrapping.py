import pandas as pd
from bs4 import BeautifulSoup
import requests
url="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/netflix_data_webpage.html"
data=requests.get(url).text
soup=BeautifulSoup(data,'html.parser')

netflix_data1 = pd.DataFrame(columns=["Date", "Open", "High", "Low", "Close", "Volume"])