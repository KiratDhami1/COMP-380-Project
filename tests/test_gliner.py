from detector import detect_personal_information

test_cases = [
    (
        "I am 24 years old and work as a software engineer.",
        {
            ("AGE", "24 years old"),
            ("OCCUPATION", "software engineer")
        }
    ),
    (
        "I study computer science at the University of British Columbia.",
        {
            ("FIELD_OF_STUDY", "computer science"),
            ("EDUCATION", "University of British Columbia")
        }
    ),
    (
        "I have a Bachelor of Science degree.",
        {("DEGREE", "Bachelor of Science")}
    ),
    (
        "I have diabetes and asthma.",
        {
            ("MEDICAL_INFO", "diabetes"),
            ("MEDICAL_INFO", "asthma")
        }
    ),
    (
        "My savings are $30,000.",
        {("FINANCIAL_INFO", "$30,000")}
    ),
    (
        "My annual salary is $85,000.",
        {("SALARY", "$85,000")}
    ),
    (
        "Can you recommend a laptop under $800?",
        set()
    ),
    (
        "I bought lunch for $15.",
        set()
    )
]

passed = 0

for message, expected in test_cases:
    results = detect_personal_information(message)

    actual = {
        (item["type"], item["value"])
        for item in results
    }

    if actual == expected:
        print("PASS:", message)
        passed += 1
    else:
        print("FAIL:", message)
        print("Expected:", expected)
        print("Actual:", actual)

print(f"\nTests passed: {passed}/{len(test_cases)}")

assert passed == len(test_cases), "Detection tests failed"