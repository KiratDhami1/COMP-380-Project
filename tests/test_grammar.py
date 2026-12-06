from anonymizer import (
    anonymize_message,
    correct_article,
    correct_age_grammar
)

passed = 0
total = 0

def check(description, condition):
    global passed, total

    total += 1

    if condition:
        print("PASS:", description)
        passed += 1
    else:
        print("FAIL:", description)

# article correction
check(
    "Change an to a before consonant",
    correct_article("I work as an ", "Financial Analyst")
    == "I work as a "
)

check(
    "Change a to an before vowel",
    correct_article("I work as a ", "Instructor")
    == "I work as an "
)

check(
    "Preserve correct article",
    correct_article("I work as a ", "Teacher")
    == "I work as a "
)

check(
    "University pronunciation exception",
    correct_article("I attend an ", "University")
    == "I attend a "
)

check(
    "Silent h pronunciation exception",
    correct_article("It takes a ", "hour")
    == "It takes an "
)

check(
    "Preserve article capitalization",
    correct_article("An ", "Teacher")
    == "A "
)

check(
    "Preserve article before placeholder",
    correct_article("I work as an ", "[OCCUPATION]")
    == "I work as an "
)

check(
    "No article present",
    correct_article("I work in ", "Toronto")
    == "I work in "
)

# age grammar
check(
    "Singular age correction",
    correct_age_grammar("1 years old")
    == "1 year old"
)

check(
    "Plural age correction",
    correct_age_grammar("2 year old")
    == "2 years old"
)

check(
    "Zero age correction",
    correct_age_grammar("0 year old")
    == "0 years old"
)

check(
    "Preserve correct age grammar",
    correct_age_grammar("23 years old")
    == "23 years old"
)

# full anonymization tests
check(
    "Occupation anonymization with grammar correction",
    anonymize_message(
        "I work as an accountant.",
        mode="proxy",
        proxy_map={}
    ) == "I work as a Financial Analyst."
)

check(
    "Multiple replacements with grammar correction",
    anonymize_message(
        "I am 30 years old, live in Surrey, and work as an accountant.",
        mode="proxy",
        proxy_map={}
    ) == "I am 28 years old, live in Burnaby, and work as a Financial Analyst."
)

check(
    "Non-sensitive message remains unchanged",
    anonymize_message(
        "I bought an apple.",
        mode="proxy",
        proxy_map={}
    ) == "I bought an apple."
)

print(f"\nTests passed: {passed}/{total}")

assert passed == total, "Tests failed"