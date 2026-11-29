import random

def generate_proxy(info_type, original_value, proxy_map,
                   reserved_values=None):
    key = (info_type, original_value.casefold())

    # reuse an existing proxy
    if key in proxy_map:
        return proxy_map[key]

    if reserved_values is None:
        reserved_values = set()

    # available proxy values
    proxies = {
        "NAME": [
            "James", "Emily", "Daniel",
            "Sophia", "Michael", "Olivia"
        ],
        "LOCATION": [
            "Kelowna", "Victoria", "Nanaimo",
            "Kamloops", "Burnaby", "Richmond"
        ],
        "EMAIL": [
            f"user{i}@example.com"
            for i in range(1, 101)
        ],
        "PHONE": [
            f"604-555-{i:04d}"
            for i in range(100, 200)
        ],
        "OCCUPATION": [
            "Accountant", "Teacher", "Designer",
            "Researcher", "Consultant", "Technician"
        ],
        "FIELD_OF_STUDY": [
            "Biology", "Business", "Psychology",
            "Mathematics", "History", "Chemistry"
        ],
        "EDUCATION": [
            "University of Victoria",
            "Simon Fraser University",
            "University of Calgary",
            "University of Manitoba"
        ],
        "DEGREE": [
            "Bachelor of Arts",
            "Bachelor of Science",
            "Master of Arts",
            "Master of Science"
        ],
        "AGE": [
            "23 years old", "40 years old", "28 years old",
            "30 years old", "60 years old", "50 years old"
        ],
        "FINANCIAL_INFO": [
            "$45,000", "$55,000", "$65,000",
            "$75,000", "$85,000", "$95,000"
        ]
    }

    # collect values that cannot be used as proxies
    unavailable = {
        value.casefold()
        for value in reserved_values
    }

    unavailable.update(
        value.casefold()
        for value in proxy_map.values()
    )

    unavailable.update(
        existing_key[1]
        for existing_key in proxy_map
    )

    unavailable.add(original_value.casefold())

    # find an unused proxy
    if info_type in proxies:
        proxy = None

        for candidate in proxies[info_type]:
            if candidate.casefold() not in unavailable:
                proxy = candidate
                break

        # fallback if available proxies are exhausted
        if proxy is None:
            count = 1

            while True:
                candidate = f"[{info_type}_{count}]"

                if candidate.casefold() not in unavailable:
                    proxy = candidate
                    break

                count += 1

    elif info_type == "POSTAL_CODE":
        # postal code proxy
        proxy = "Z9Z 9Z9"

    elif info_type == "MEDICAL_INFO":
        proxy = "[MEDICAL_INFO]"

    else:
        proxy = f"[{info_type}]"

    # store the assigned proxy
    proxy_map[key] = proxy

    return proxy