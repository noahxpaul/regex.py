# Use regex to clean and extract data from messy text records.


records = [
    "Name: Alice Johnson | Email: alice.j@gmail.com | Phone: (555) 123-4567 | Joined: 01/15/2023",
    "Name: Bob Smith | Email: bob_smith@yahoo.com | Phone: 555.987.6543 | Joined: 03-22-2023",
    "Name: Charlie Brown | Email: charlie@outlook.com | Phone: 555 111 2222 | Joined: 2023/07/01",
    "Name: Diana Prince | Email: diana.prince@company.co.uk | Phone: (555)444-3333 | Joined: 11/30/2023",
]


# Write Python functions using re to: extract_names(records), extract_emails(records), normalize_phones(records), and extract_dates(records). 

import re

def extract_names(records):
    """Extract and return a list of names from the records."""
    names = []
    for record in records:
        match = re.search(r"Name:\s*([^|]+)", record)
        if match:
            names.append(match.group(1).strip())
    return names

def extract_emails(records):
    """Extract and return a list of email addresses from the records."""
    emails = []
    for record in records:
        match = re.search(r"Email:\s*([^|]+)", record)
        if match:
            emails.append(match.group(1).strip())
    return emails

def normalize_phones(records):
    """Extract phone numbers, normalize them to a standard format, and return a list of normalized phone numbers."""
    phones = []
    for record in records:
        match = re.search(r"Phone:\s*([^|]+)", record)
        if match:
            phone = match.group(1).strip()
            # Normalize to format: 555-123-4567
            normalized = re.sub(r"[^\d]", "", phone)  # Remove non-digit characters
            if len(normalized) == 10:  # Ensure it's a valid 10-digit number
                formatted = f"{normalized[:3]}-{normalized[3:6]}-{normalized[6:]}"
                phones.append(formatted)
    return phones

def extract_dates(records):
    """Extract and return a list of join dates from the records."""
    dates = []
    for record in records:
        match = re.search(r"Joined:\s*([^|]+)", record)
        if match:
            dates.append(match.group(1).strip())
    return dates

# Tests:

# Extracted names and emails should be clean and properly formatted, while phone numbers should be normalized to a consistent format. 

print("\n== Extracted Data ==")
print("Names:", extract_names(records))
print("Emails:", extract_emails(records))
print("Phones:", normalize_phones(records))
print("Dates:", extract_dates(records))
print("\nContact Information:")
print(f"{'Name':<20} {'Email':<30} {'Phone':<15} {'Joined':<12}")
for i in range(len(records)):
    print(f"{extract_names(records)[i]:<20} {extract_emails(records)[i]:<30} {normalize_phones(records)[i]:<15} {extract_dates(records)[i]:<12}")   
