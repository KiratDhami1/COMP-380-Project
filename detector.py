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
            "type": mapping[result.entity_type],
            "start": result.start,
            "end": result.end
        })

    # salary detection
    salaries = re.finditer(
        r'\$\s?\d{1,3}(?:,\d{3})*(?:\.\d{2})?',
        message
    )

    for match in salaries:
        detected.append({
            "value": match.group(),
            "type": "SALARY",
            "start": match.start(),
            "end": match.end()
        })

    # postal code detection
    postal_codes = re.finditer(
        r'\b[A-Za-z]\d[A-Za-z][ -]?\d[A-Za-z]\d\b',
        message
    )

    for match in postal_codes:
        detected.append({
            "value": match.group(),
            "type": "POSTAL_CODE",
            "start": match.start(),
            "end": match.end()
        })

    return detected