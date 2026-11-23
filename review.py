
from anonymizer import anonymize_message

def review_message():
    message = input("Enter your message: ")

    anonymized = anonymize_message(message)

    print("\nOriginal message:")
    print(message)

    print("\nAnonymized message:")
    print(anonymized)

    approval = input("\nApprove this message? (yes/no): ")

    if approval.strip().lower() == "yes":
        print("\nMessage approved!")
        return anonymized
    else:
        print("\nMessage cancelled.")
        return None

if __name__ == "__main__":
    review_message()