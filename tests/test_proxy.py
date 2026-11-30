from anonymizer import anonymize_message

proxy_map = {}

test_cases = [
    (
        "My name is Bob.",
        "My name is James."
    ),
    (
        "My friend is Sarah.",
        "My friend is Emily."
    ),
    (
        "Bob and Sarah went to Vancouver.",
        "James and Emily went to Kelowna."
    ),
    (
        "My name is Bob.",
        "My name is James."
    ),
    (
        "My email is bob@hotmail.com.",
        "My email is user1@example.com."
    ),
    (
        "My email is bob@hotmail.com.",
        "My email is user1@example.com."
    ),
    (
        "Sarah's email is sarah@gmail.com.",
        "Emily's email is user2@example.com."
    )
]

passed = 0

for message, expected in test_cases:
    actual = anonymize_message(
        message,
        mode="proxy",
        proxy_map=proxy_map
    )

    if actual == expected:
        print("PASS:", message)
        passed += 1
    else:
        print("FAIL:", message)
        print("Expected:", expected)
        print("Actual:", actual)

print(f"\nTests passed: {passed}/{len(test_cases)}")

assert passed == len(test_cases), "Tests failed"