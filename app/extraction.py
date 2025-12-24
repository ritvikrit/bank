import os
import pdfplumber
import re

# Set paths
base_dir = os.path.dirname(os.path.dirname(__file__))
bank_statements_dir = r'C:\pdfs'
first_pages_dir = os.path.join(base_dir, 'first_pages')

# Ensure directories exist
os.makedirs(first_pages_dir, exist_ok=True)

# Function to extract first page text
def extract_first_page_text(pdf_path):
    try:
        with pdfplumber.open(pdf_path) as pdf:
            if len(pdf.pages) > 0:
                first_page = pdf.pages[0]
                text = first_page.extract_text()
                return text
    except Exception as e:
        print(f"Error extracting text from {pdf_path}: {e}")
    return ""

# Function to parse details from text
def parse_bank_details(text):
    details = {}

    # Patterns (adjust based on actual PDF format)
    patterns = {
        'account_holder_name': re.compile(r'Account Holder[:\s]*([^\n\r]+)', re.IGNORECASE),
        'account_number': re.compile(r'Account Number[:\s]*([^\n\r]+)', re.IGNORECASE),
        'ifsc_code': re.compile(r'IFSC[:\s]*([^\n\r]+)', re.IGNORECASE),
        'from_date': re.compile(r'From[:\s]*([^\n\r]+)', re.IGNORECASE),
        'to_date': re.compile(r'To[:\s]*([^\n\r]+)', re.IGNORECASE),
    }

    for key, pattern in patterns.items():
        match = pattern.search(text)
        details[key] = match.group(1).strip() if match else "Not found"

    return details

# Main function
def main():
    # Get list of PDFs
    pdf_files = [f for f in os.listdir(bank_statements_dir) if f.lower().endswith('.pdf')]

    if not pdf_files:
        print("No PDF files found in Bank Statements folder.")
        return

    for pdf_file in pdf_files:
        pdf_path = os.path.join(bank_statements_dir, pdf_file)
        text_filename = os.path.splitext(pdf_file)[0] + '_page1.txt'
        text_path = os.path.join(first_pages_dir, text_filename)

        # Extract first page text
        text = extract_first_page_text(pdf_path)
        if text:
            # Save text to file
            with open(text_path, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"Extracted first page text for {pdf_file}")

            # Parse details
            details = parse_bank_details(text)

            # Print details
            print(f"\nDetails for {pdf_file}:")
            for key, value in details.items():
                print(f"{key.replace('_', ' ').title()}: {value}")
            print("-" * 50)
        else:
            print(f"Failed to extract text from {pdf_file}")

if __name__ == "__main__":
    main()