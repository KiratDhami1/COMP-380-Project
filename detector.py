import re
from presidio_analyzer import AnalyzerEngine
from gliner import GLiNER

analyzer = AnalyzerEngine()
gliner_model = GLiNER.from_pretrained("urchade/gliner_small-v2.1")

def get_financial_type(message, start, end):
    # examine surrounding text
    before = message[:start].lower()
    after = message[end:].lower()

    # limit context to the current clause
    boundary = r'(?<!\d)\.|\.(?!\d)|[!?;\n]|\b(?:and|but|while|whereas)\b'

    before = re.split(boundary, before)[-1][-100:]
    after = re.split(boundary, after)[0][:60]

    context = before + " " + after

    # general or statistical financial information
    general_patterns = [
        r'\baverage\b',
        r'\bmedian\b',
        r'\bminimum wage\b',
        r'\btypical\b'
    ]

    if any(re.search(pattern, context)
           for pattern in general_patterns):
        return None

    salary_patterns = [
        r'\b(?:salary|income|earnings?|wages?|paycheck|compensation)\b',
        r'\b(?:earn|earns|earning)\b',
        r'\b(?:i|you|he|she|we|they)\s+makes?\b',
        r'\b(?:get|gets|getting)\s+paid\b',
        r'\b(?:take|takes)\s+home\b'
    ]

    financial_patterns = [
        r'\bsavings?\b',
        r'\bbank\s+(?:account|balance)\b',
        r'\bdebt\b',
        r'\bmortgage\b',
        r'\bloan\b',
        r'\bnet\s+worth\b',
        r'\binvest(?:ed|ment|ments)?\b',
        r'\bretirement\s+fund\b',
        r'\bcredit\s+card\s+balance\b',
        r'\brent\b'
    ]

    if any(re.search(pattern, context)
           for pattern in salary_patterns):
        return "SALARY"

    if any(re.search(pattern, context)
           for pattern in financial_patterns):
        return "FINANCIAL_INFO"

    return None

def is_personal_occupation(message, start):
    before = message[:start].lower()

    boundary = r'[.!?;\n]|\b(?:but|while|whereas)\b'
    context = re.split(boundary, before)[-1][-100:]

    personal_patterns = [
        r'\bi\s+(?:work|am)\s+(?:as\s+)?(?:an?\s+)?$',
        r'\bmy\s+occupation\s+is\s*$',
        r'\b(?:he|she|they)\s+(?:works?|is|are)\s+(?:as\s+)?(?:an?\s+)?$',
        r'\bworks?\s+as\s+(?:an?\s+)?$'
    ]

    if any(re.search(pattern, context)
           for pattern in personal_patterns):
        return True
    
    general_patterns = [
        r'\baverage\b',
        r'\bmedian\b',
        r'\bhow\s+.*\bbecome\b',
        r'\bwhat\s+does\b',
        r'\bwhat\s+is\s+the\s+difference\b',
        r'\bwhat\s+is\s+the\s+salary\b',
        r'\bin\s+high\s+demand\b',
        r'^\s*(?:are|do|can)\b'
    ]

    if any(re.search(pattern, context)
           for pattern in general_patterns):
        return False

    return True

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
        info_type = gliner_mapping[result["label"]]

        # context-aware occupation detection
        if info_type == "OCCUPATION":
            if not is_personal_occupation(
                message,
                result["start"]
            ):
                continue

        # context-aware financial detection
        if info_type == "FINANCIAL_INFO":
            info_type = get_financial_type(
                message,
                result["start"],
                result["end"]
            )

            if info_type is None:
                continue

        detected.append({
            "value": result["text"],
            "type": info_type,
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