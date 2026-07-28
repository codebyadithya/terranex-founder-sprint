from pypdf import PdfReader

# Open the PDF
reader = PdfReader("sample_invoice.pdf")

# Create an empty string to store text from all pages
full_text = ""

# Go through every page in the PDF
for page in reader.pages:

    # Extract text from the current page
    text = page.extract_text()

    # Add the page text to full_text
    if text:
        full_text += text + "\n"

# Print the extracted text
print(full_text)

# Save the extracted text to a file
with open("extracted_text.txt", "w", encoding="utf-8") as file:
    file.write(full_text)

print("Text saved successfully!")