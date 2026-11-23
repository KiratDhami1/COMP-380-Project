from anonymizer import anonymize_message

message = (
    "My name is Bob. "
    "I live in Abbotsford. "
    "My email is bob@hotmail.com. "
    "My phone number is 604-123-4567. "
    "My salary is $85,000. "
    "My postal code is A1B 2C3."
)

print("Original message:")
print(message)

print("\nAnonymized message:")
print(anonymize_message(message))