from detector import detect_personal_information

def anonymize_message(message):
    detected = detect_personal_information(message)
    anonymized = message

    detected = sorted(
        detected,
        key=lambda item: len(item["value"]),
        reverse=True
    )

    for item in detected:
        value = item["value"]
        placeholder = f"[{item['type']}]"

        if value:
            anonymized = anonymized.replace(value, placeholder)

    return anonymized