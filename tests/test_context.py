from anonymizer import anonymize_message

test_cases = [
    # financial context
    (
        "I get paid $2,000 every two weeks.",
        "I get paid [SALARY] every two weeks."
    ),
    (
        "I have $30,000 in savings.",
        "I have [FINANCIAL_INFO] in savings."
    ),
    (
        "I take home $4,000 per month.",
        "I take home [SALARY] per month."
    ),
    (
        "My bank account has $5,000.",
        "My bank account has [FINANCIAL_INFO]."
    ),
    (
        "The average salary for nurses is $90,000.",
        "The average salary for nurses is $90,000."
    ),
    (
        "My salary is $85,000 and my laptop costs $800.",
        "My salary is [SALARY] and my laptop costs $800."
    ),
    (
        "I have $10,000 in debt.",
        "I have [FINANCIAL_INFO] in debt."
    ),
    (
        "I make $75,000 a year and pay $1,500 in rent.",
        "I make [SALARY] a year and pay [FINANCIAL_INFO] in rent."
    ),
    (
        "The average house costs $900,000.",
        "The average house costs $900,000."
    ),
    (
        "My mortgage balance is $350,000.",
        "My mortgage balance is [FINANCIAL_INFO]."
    ),
    (
        "I currently have $20,000 invested.",
        "I currently have [FINANCIAL_INFO] invested."
    ),
    (
        "What is the minimum wage in BC?",
        "What is the minimum wage in BC?"
    ),

    # occupation context
    (
        "I work as a nurse.",
        "I work as a [OCCUPATION]."
    ),
    (
        "I am a software engineer.",
        "I am a [OCCUPATION]."
    ),
    (
        "My occupation is accountant.",
        "My occupation is [OCCUPATION]."
    ),
    (
        "My brother works as a teacher.",
        "My brother works as a [OCCUPATION]."
    ),
    (
        "What is the average salary for nurses?",
        "What is the average salary for nurses?"
    ),
    (
        "How do I become a software engineer?",
        "How do I become a software engineer?"
    ),
    (
        "What does an accountant do?",
        "What does an accountant do?"
    ),
    (
        "Are teachers in high demand?",
        "Are teachers in high demand?"
    ),
    (
        "I work as a technician and earn $60,000.",
        "I work as a [OCCUPATION] and earn [SALARY]."
    ),
    (
        "What is the difference between a nurse and a doctor?",
        "What is the difference between a nurse and a doctor?"
    ),
    (
        "Can you help me? I am a nurse.",
        "Can you help me? I am a [OCCUPATION]."
    ),
    (
        "As a teacher, can I apply for this job?",
        "[OCCUPATION], can I apply for this job?"
    ),
    (
        "I work as a nurse and my brother works as a doctor.",
        "I work as a [OCCUPATION] and my brother works as a [OCCUPATION]."
    ),
    (
        "What does a nurse do? I work as a teacher.",
        "What does a nurse do? I work as a [OCCUPATION]."
    ),
    (
        "What does a nurse do, and I work as a teacher?",
        "What does a nurse do, and I work as a [OCCUPATION]?"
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

assert passed == len(test_cases), "Context tests failed"