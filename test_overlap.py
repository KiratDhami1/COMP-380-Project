from unittest.mock import patch
from anonymizer import anonymize_message

test_cases = [
    (
        "Overlapping names",
        "John Michael Smith",
        [
            {"type": "NAME", "start": 0, "end": 12},
            {"type": "NAME", "start": 5, "end": 18}
        ],
        "[NAME]"
    ),
    (
        "Conflicting information types",
        "John Smith",
        [
            {"type": "NAME", "start": 0, "end": 10},
            {"type": "LOCATION", "start": 5, "end": 10}
        ],
        "[PERSONAL_INFO]"
    ),
    (
        "Duplicate detections",
        "John",
        [
            {"type": "NAME", "start": 0, "end": 4},
            {"type": "NAME", "start": 0, "end": 4}
        ],
        "[NAME]"
    ),
    (
        "Separate detections",
        "John lives in Canada",
        [
            {"type": "NAME", "start": 0, "end": 4},
            {"type": "LOCATION", "start": 14, "end": 20}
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
        actual = anonymize_message(message)

        if actual == expected:
            print("PASS:", name)
            passed += 1
        else:
            print("FAIL:", name)
            print("Expected:", expected)
            print("Actual:", actual)

print(f"\nTests passed: {passed}/{len(test_cases)}")