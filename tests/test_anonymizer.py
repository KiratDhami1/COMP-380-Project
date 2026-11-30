from anonymizer import anonymize_message

test_cases = [
    # context-aware salary detection
    (
        "This laptop costs $800.",
        "This laptop costs $800."
    ),
    (
        "My annual salary is $85,000.",
        "My annual salary is [SALARY]."
    ),
    (
        "My income is $90000.",
        "My income is [SALARY]."
    ),
    (
        "I earn $60,000 annually.",
        "I earn [SALARY] annually."
    ),
    (
        "I bought lunch for $15.",
        "I bought lunch for $15."
    ),
    (
        "My salary is $85,000. My laptop costs $800.",
        "My salary is [SALARY]. My laptop costs $800."
    ),
    (
        "I make $75,000 a year.",
        "I make [SALARY] a year."
    ),
    (
        "My hourly wage is $25.50.",
        "My hourly wage is [SALARY]."
    ),
    # personal information detection
    (
        "My name is Bob.",
        "My name is [NAME]."
    ),
    (
        "I live in Abbotsford.",
        "I live in [LOCATION]."
    ),
    (
        "My email is bob@hotmail.com.",
        "My email is [EMAIL]."
    ),
    (
        "My phone number is 604-123-4567.",
        "My phone number is [PHONE]."
    ),
    (
        "My postal code is A1B 2C3.",
        "My postal code is [POSTAL_CODE]."
    ),
    # non-sensitive message
    (
        "Can you help me write an essay?",
        "Can you help me write an essay?"
    )
]

passed = 0

for message, expected in test_cases:
    actual = anonymize_message(message, mode="placeholder")

    if actual == expected:
        print("PASS:", message)
        passed += 1
    else:
        print("FAIL:", message)
        print("Expected:", expected)
        print("Actual:", actual)

print(f"\nTests passed: {passed}/{len(test_cases)}")

assert passed == len(test_cases), "Tests failed"