import requests
from PIL import Image
from io import BytesIO

# URL of the image (make sure it's a direct link to the image file)
url = 'https://images.pexels.com/photos/1659438/pexels-photo-1659438.jpeg'

# Fetch the image content
response = requests.get(url)
if response.status_code == 200:  # Check if the request was successful
    img_data = BytesIO(response.content)  # Convert content to a file-like object
    img = Image.open(img_data)  # Open the image
    img.show()  # Display the image
else:
    print(f"Failed to retrieve image. Status code: {response.status_code}")
