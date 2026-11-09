import re
from presidio_analyzer import AnalyzerEngine

analyzer = AnalyzerEngine()


def detect_personal_information(message):
    detected = []

    # detect personal information
    results = analyzer.analyze(
        text=message,
        language="en",
        entities=[
            "PERSON",
            "EMAIL_ADDRESS",
            "PHONE_NUMBER",
            "LOCATION"
        ]
    )

    mapping = {
        "PERSON": "NAME",
        "EMAIL_ADDRESS": "EMAIL",
        "PHONE_NUMBER": "PHONE",
        "LOCATION": "LOCATION"
    }

    for result in results:
        detected.append({
            "value": message[result.start:result.end],
            "type": mapping[result.entity_type]
        })

    # salary detection
    salaries = re.findall(
        r'\$\s?\d{1,3}(?:,\d{3})*(?:\.\d{2})?',
        message
    )

    for salary in salaries:
        detected.append({
            "value": salary,
            "type": "SALARY"
        })

    # postal code detection
    postal_codes = re.findall(
        r'\b[A-Za-z]\d[A-Za-z][ -]?\d[A-Za-z]\d\b',
        message
    )

    for postal_code in postal_codes:
        detected.append({
            "value": postal_code,
            "type": "POSTAL_CODE"
        })

    return detected