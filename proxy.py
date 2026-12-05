import random
import re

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
    }

    # similar replacements
    similar_proxies = {
        "LOCATION": {
            "vancouver": ["Toronto", "Montreal", "Calgary"],
            "toronto": ["Vancouver", "Montreal", "Calgary"],
            "surrey": ["Burnaby", "Richmond", "Coquitlam"],
            "burnaby": ["Surrey", "Richmond", "Coquitlam"],
            "calgary": ["Edmonton", "Ottawa", "Winnipeg"],
        },
        "OCCUPATION": {
            "accountant": ["Financial Analyst", "Bookkeeper", "Auditor"],
            "teacher": ["Instructor", "Tutor", "Educator"],
            "designer": ["Graphic Designer", "UX Designer", "Illustrator"],
            "researcher": ["Data Analyst", "Research Assistant"],
            "consultant": ["Business Analyst", "Advisor"],
            "technician": ["IT Support Specialist", "Technical Analyst"],
        },
        "FIELD_OF_STUDY": {
            "biology": ["Chemistry", "Environmental Science"],
            "business": ["Economics", "Finance", "Accounting"],
            "psychology": ["Sociology", "Social Work"],
            "mathematics": ["Statistics", "Physics"],
            "history": ["Political Science", "Geography"],
            "chemistry": ["Biology", "Environmental Science"],
        },
        "EDUCATION": {
            "university of british columbia": [
                "University of Toronto",
                "McGill University",
                "University of Alberta"
            ],
            "simon fraser university": [
                "University of Victoria",
                "University of Calgary",
                "University of Manitoba"
            ],
        },
        "DEGREE": {
            "bachelor of arts": [
                "Bachelor of Social Science",
                "Bachelor of Humanities"
            ],
            "bachelor of science": [
                "Bachelor of Applied Science",
                "Bachelor of Mathematics"
            ],
            "master of arts": [
                "Master of Social Science",
                "Master of Humanities"
            ],
            "master of science": [
                "Master of Applied Science",
                "Master of Mathematics"
            ],
        },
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
        options = similar_proxies.get(
            info_type, {}
        ).get(
            original_value.casefold(),
            proxies[info_type]
        )

        proxy = None

        for candidate in options:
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

    elif info_type == "AGE":
        match = re.search(r'\d+', original_value)

        if match:
            age = int(match.group())

            options = [
                age + difference
                for difference in [-2, -1, 1, 2]
                if age + difference >= 0
            ]

            proxy = None

            for new_age in options:
                candidate = (
                    original_value[:match.start()]
                    + str(new_age)
                    + original_value[match.end():]
                )

                if candidate.casefold() not in unavailable:
                    proxy = candidate
                    break

            if proxy is None:
                proxy = "[AGE]"
        else:
            proxy = "[AGE]"

    elif info_type in ("SALARY", "FINANCIAL_INFO"):
        try:
            amount = float(
                original_value.replace("$", "")
                .replace(",", "").strip()
            )

            proxy = f"[{info_type}]"

            for _ in range(100):
                adjusted = amount * random.uniform(0.90, 1.10)

                if "." in original_value:
                    candidate = f"${adjusted:,.2f}"
                else:
                    candidate = f"${adjusted:,.0f}"

                candidate_amount = float(
                    candidate.replace("$", "").replace(",", "")
                )

                if (
                    candidate_amount != amount
                    and amount * 0.90 <= candidate_amount <= amount * 1.10
                    and candidate.casefold() not in unavailable
                ):
                    proxy = candidate
                    break

        except ValueError:
            proxy = f"[{info_type}]"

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
