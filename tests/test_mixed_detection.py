from detector import detect_personal_information

message = """
Bob works as a Software Developer.
He makes $85,000 per year.
His email is bob@hotmail.com.
His phone number is 604-123-4567.
He lives in Abbotsford, BC A1B 2C3.
"""

expected = {
    ("NAME", "Bob"),
    ("OCCUPATION", "Software Developer"),
    ("SALARY", "$85,000"),
    ("EMAIL", "bob@hotmail.com"),
    ("PHONE", "604-123-4567"),
    ("LOCATION", "Abbotsford"),
    ("POSTAL_CODE", "A1B 2C3")
}

results = detect_personal_information(message)

actual = {
    (item["type"], item["value"])
    for item in results
}

assert actual == expected, (
    f"Missing: {expected - actual}\n"
    f"Unexpected: {actual - expected}"
)

print("PASS: Mixed personal information detection")
print("\nTests passed: 1/1")