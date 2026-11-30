from unittest.mock import patch
from anonymizer import anonymize_message

test_cases = [
    (
        "Overlapping names",
        "John Michael Smith",
        [
            {"value": "John Michael", "type": "NAME", "start": 0, "end": 12},
            {"value": "Michael Smith", "type": "NAME", "start": 5, "end": 18}
        ],
        "[NAME]"
    ),
    (
        "Conflicting information types",
        "John Smith",
        [
            {"value": "John Smith", "type": "NAME", "start": 0, "end": 10},
            {"value": "Smith", "type": "LOCATION", "start": 5, "end": 10}
        ],
        "[PERSONAL_INFO]"
    ),
    (
        "Duplicate detections",
        "John",
        [
            {"value": "John", "type": "NAME", "start": 0, "end": 4},
            {"value": "John", "type": "NAME", "start": 0, "end": 4}
        ],
        "[NAME]"
    ),
    (
        "Separate detections",
        "John lives in Canada",
        [
            {"value": "John", "type": "NAME", "start": 0, "end": 4},
            {"value": "Canada", "type": "LOCATION", "start": 14, "end": 20}
        ],
        "[NAME] lives in [LOCATION]"
    ),
    (
        "No detections",
        "Hello world",
        [],
        "Hello world"
    )
]

passed = 0

for name, message, detections, expected in test_cases:
    with patch(
        "anonymizer.detect_personal_information",
        return_value=detections
    ):
        actual = anonymize_message(
            message,
            mode="placeholder"
        )

        if actual == expected:
            print("PASS:", name)
            passed += 1
        else:
            print("FAIL:", name)
            print("Expected:", expected)
            print("Actual:", actual)

print(f"\nTests passed: {passed}/{len(test_cases)}")

assert passed == len(test_cases), "Tests failed"