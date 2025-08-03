import requests
from bs4 import BeautifulSoup
from PIL import Image
from io import BytesIO

# Fetch the webpage content
data = requests.get("https://web.archive.org/web/20230224123642/https://www.ibm.com/us-en/").text
soup = BeautifulSoup(data, 'html.parser')

# Loop through all <img> tags
for link in soup.find_all('img'):
    # Check for 'data-src' or 'src' attributes
    img_url = link.get('src')
    
    # If no valid image URL is found, skip this iteration
    if not img_url:
        continue

    # Handle relative URLs
    if img_url.startswith('/'):
        img_url = "https://web.archive.org" + img_url

    print("Image URL:", img_url)
    
    try:
        # Fetch the image
        response = requests.get(img_url)
        response.raise_for_status()  # Raise an error for bad responses
        
        # Open the image using BytesIO
        img = Image.open(BytesIO(response.content))
        img.show()  # Display the image
    except Exception as e:
        print("Error loading image:", e)
