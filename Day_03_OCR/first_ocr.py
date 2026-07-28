import pytesseract
from PIL import Image

# Open the image
image = Image.open("sample.png")

# Extract text
text = pytesseract.image_to_string(image)

# Print the extracted text
print(text)