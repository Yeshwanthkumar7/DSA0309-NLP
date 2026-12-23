
import re

# Regular expressions
mobile_pattern = r'^[6-9][0-9]{9}$'
customer_pattern = r'^CUST[0-9]{4}$'

# Mobile number validation
mobile_numbers = [
    "9876543210",
    "5123456789"
]

print("Mobile Number Validation:")

for number in mobile_numbers:
    if re.match(mobile_pattern, number):
        print(number, "is Valid")
    else:
        print(number, "is Invalid")

# Customer ID validation
customer_ids = [
    "CUST1025",
    "CUST123"
]

print("\nCustomer ID Validation:")

for customer_id in customer_ids:
    if re.match(customer_pattern, customer_id):
        print(customer_id, "is Valid")
    else:
        print(customer_id, "is Invalid")
