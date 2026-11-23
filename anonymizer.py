from detector import detect_personal_information

def anonymize_message(message):
    detected = detect_personal_information(message)

    # sort detections by their starting position
    detected = sorted(
        detected,
        key=lambda item: item["start"],
        reverse=True
    )

    anonymized = message
    last_start = len(message)

    for item in detected:
        start = item["start"]
        end = item["end"]

        # skip overlapping detections
        if end > last_start:
            continue

        placeholder = f"[{item['type']}]"

        anonymized = (
            anonymized[:start]
            + placeholder
            + anonymized[end:]
        )

        last_start = start

    return anonymized