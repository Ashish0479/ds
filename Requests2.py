import requests
from PIL import Image  # Import the Image class from Pillow

# Define the URL
url = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/IDSNlogo.png'

# Fetch the content from the URL
r = requests.get(url)
header = r.headers
print(header)
print(r.headers['Content-Type'])

# Save the image as a file
path = 'image.png'
with open(path, 'wb') as f:  # Use 'wb' to write in binary mode
    f.write(r.content)
    print("Data written successfully")

# Open the file in binary mode to read the first 5 bytes
with open(path, 'rb') as f:
    content = f.read(5)
    print("Content: ", content)

# Open the image using Pillow
img = Image.open(path)
img.show()  # Display the image
