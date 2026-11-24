from detector import detect_personal_information

def anonymize_message(message):
    detected = detect_personal_information(message)

    # sort detections by starting position
    detected = sorted(
        detected,
        key=lambda item: item["start"]
    )

    # merge overlapping detections
    merged = []

    for item in detected:
        if merged and item["start"] < merged[-1]["end"]:
            previous = merged[-1]

            previous["end"] = max(
                previous["end"],
                item["end"]
            )

            # handle conflicting information types
            if previous["type"] != item["type"]:
                previous["type"] = "PERSONAL_INFO"
        else:
            merged.append(item.copy())

    # replace sensitive information from right to left
    anonymized = message

    for item in reversed(merged):
        start = item["start"]
        end = item["end"]

        placeholder = f"[{item['type']}]"

        anonymized = (
            anonymized[:start]
            + placeholder
            + anonymized[end:]
        )

    return anonymized