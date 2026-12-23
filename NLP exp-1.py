
import re

# Regular expression for email validation
pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

# List of email addresses
emails = [
    "student@gmail.com",
    "user123@yahoo.com",
    "invalid-email@",
    "admin@company"
]

# Validate each email
for email in emails:
    if re.match(pattern, email):
        print(email, "is Valid")
    else:
        print(email, "is Invalid")
