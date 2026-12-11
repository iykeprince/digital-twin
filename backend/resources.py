from pypdf import PdfReader
import json

# Read PDF
try:
    reader = PdfReader("./data/linkedin.pdf")
    linkedin = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            linkedin += text
except FileNotFoundError:
    print("Error: PDF file not found")
    linkedin = "LinkedIn profile not available."

# Read other data files
with open("./data/summary.txt", "r") as f:
    summary = f.read()

with open("./data/style.txt", "r") as f:
    style = f.read()

with open("./data/facts.json", "r") as f:
    facts = json.load(f)