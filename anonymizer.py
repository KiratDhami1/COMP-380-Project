import re

from detector import detect_personal_information
from proxy import generate_proxy

def correct_article(prefix, replacement):
    # only correct articles directly before a replacement
    match = re.search(r"\b(a|an)(\s+)$", prefix, re.IGNORECASE)

    if not match or not replacement:
        return prefix

    if not replacement[0].isalpha():
        return prefix

    word = replacement.split()[0].casefold()

    # handle common pronunciation exceptions
    if word.startswith(("university", "united", "european", "user")):
        article = "a"
    elif word.startswith(("hour", "honest", "honor", "heir")):
        article = "an"
    elif word[0] in "aeiou":
        article = "an"
    else:
        article = "a"

    if match.group(1)[0].isupper():
        article = article.capitalize()

    return (
        prefix[:match.start()]
        + article
        + match.group(2)
    )

def correct_age_grammar(replacement):
    # use singular "year" only when age is one
    return re.sub(
        r"\b(\d+)(\s+)years?(\s+old)\b",
        lambda match: (
            match.group(1)
            + match.group(2)
            + ("year" if int(match.group(1)) == 1 else "years")
            + match.group(3)
        ),
        replacement,
        flags=re.IGNORECASE
    )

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

        prefix = anonymized[:start]
        suffix = anonymized[end:]

        if mode == "proxy":
            placeholder = generate_proxy(
                item["type"],
                message[start:end],
                proxy_map,
                reserved_values
            )

            # correct grammar around generated proxies
            if item["type"] in (
                "OCCUPATION",
                "EDUCATION",
                "DEGREE",
                "FIELD_OF_STUDY"
            ):
                prefix = correct_article(prefix, placeholder)

            if item["type"] == "AGE":
                placeholder = correct_age_grammar(placeholder)

                # handle cases where the detector captures
                # only the numerical portion of an age
                if placeholder.isdigit():
                    age_word = (
                        "year" if int(placeholder) == 1 else "years"
                    )

                    suffix = re.sub(
                        r"^(\s+)years?(\s+old)\b",
                        lambda match: (
                            match.group(1)
                            + age_word
                            + match.group(2)
                        ),
                        suffix,
                        flags=re.IGNORECASE
                    )

        else:
            placeholder = f"[{item['type']}]"

        anonymized = prefix + placeholder + suffix

    return anonymized