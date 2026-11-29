import re
from presidio_analyzer import AnalyzerEngine
from gliner import GLiNER

analyzer = AnalyzerEngine()
gliner_model = GLiNER.from_pretrained("urchade/gliner_small-v2.1")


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

    # GLiNER detection
    labels = [
        "occupation",
        "field of study",
        "educational institution",
        "degree",
        "age",
        "health condition",
        "financial amount"
    ]

    gliner_results = gliner_model.predict_entities(
        message,
        labels
    )

    gliner_mapping = {
        "occupation": "OCCUPATION",
        "field of study": "FIELD_OF_STUDY",
        "educational institution": "EDUCATION",
        "degree": "DEGREE",
        "age": "AGE",
        "health condition": "MEDICAL_INFO",
        "financial amount": "FINANCIAL_INFO"
    }

    for result in gliner_results:
        detected.append({
            "value": result["text"],
            "type": gliner_mapping[result["label"]],
            "start": result["start"],
            "end": result["end"]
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