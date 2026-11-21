from anonymizer import anonymize_message

message = (
    "May works in Vancouver. "
    "Her birthday is in May."
)

print("Original message:")
print(message)

print("\nAnonymized message:")
print(anonymize_message(message))