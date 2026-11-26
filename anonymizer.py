from detector import detect_personal_information
from proxy import generate_proxy

def anonymize_message(
    message,
    mode="proxy",
    proxy_map=None,
    ignore_existing_proxies=False
):
    if proxy_map is None:
        proxy_map = {}

    detected = detect_personal_information(message)

    # ignore existing proxies only when explicitly requested
    if ignore_existing_proxies:
        existing_proxies = {
            value.casefold()
            for value in proxy_map.values()
        }

        detected = [
            item for item in detected
            if item["value"].casefold() not in existing_proxies
        ]
    
    # reserve original sensitive values
    reserved_values = {
        message[item["start"]:item["end"]].casefold()
        for item in detected
    }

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

        if mode == "proxy":
            placeholder = generate_proxy(
                item["type"],
                message[start:end],
                proxy_map,
                reserved_values
            )
        else:
            placeholder = f"[{item['type']}]"

        anonymized = (
            anonymized[:start]
            + placeholder
            + anonymized[end:]
        )

    return anonymized
