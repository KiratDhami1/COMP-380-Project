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

    elif info_type == "SALARY":
        # salary proxy 
        original_salary = float(
            original_value.replace("$", "").replace(",", "").strip()
        )

        lower = int(original_salary * 0.90)
        upper = int(original_salary * 1.10)

        proxy = f"${random.randint(lower, upper):,}"

    elif info_type == "POSTAL_CODE":
        # postal code proxy
        proxy = "Z9Z 9Z9"

    else:
        proxy = f"[{info_type}]"

    # store the assigned proxy
    proxy_map[key] = proxy

    return proxy