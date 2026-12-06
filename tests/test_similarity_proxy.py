from proxy import generate_proxy

passed = 0
total = 0

def check(description, condition):
    global passed, total

    total += 1

    if condition:
        print("PASS:", description)
        passed += 1
    else:
        print("FAIL:", description)

# similar location replacement
result = generate_proxy("LOCATION", "Vancouver", {})
check(
    "Similar location replacement",
    result in ["Toronto", "Montreal", "Calgary"]
)

# similar occupation replacement
result = generate_proxy("OCCUPATION", "Accountant", {})
check(
    "Similar occupation replacement",
    result in ["Financial Analyst", "Bookkeeper", "Auditor"]
)

# similar field of study replacement
result = generate_proxy("FIELD_OF_STUDY", "Biology", {})
check(
    "Similar field of study replacement",
    result in ["Chemistry", "Environmental Science"]
)

# similar university replacement
result = generate_proxy(
    "EDUCATION", "University of British Columbia", {}
)
check(
    "Similar university replacement",
    result in [
        "University of Toronto",
        "McGill University",
        "University of Alberta"
    ]
)

# similar degree replacement
result = generate_proxy("DEGREE", "Bachelor of Science", {})
check(
    "Similar degree replacement",
    result in [
        "Bachelor of Applied Science",
        "Bachelor of Mathematics"
    ]
)

# similar age replacement
result = generate_proxy("AGE", "25 years old", {})
check(
    "Age replacement within two years",
    result in [
        "23 years old", "24 years old",
        "26 years old", "27 years old"
    ]
)

# fallback for unsupported location
result = generate_proxy("LOCATION", "Abbotsford", {})
check(
    "Fallback for unsupported location",
    result in [
        "Kelowna", "Victoria", "Nanaimo",
        "Kamloops", "Burnaby", "Richmond"
    ]
)

# case-insensitive matching
result = generate_proxy("LOCATION", "VANCOUVER", {})
check(
    "Case-insensitive similarity matching",
    result in ["Toronto", "Montreal", "Calgary"]
)

# consistent proxy assignment
proxy_map = {}

first = generate_proxy("OCCUPATION", "Teacher", proxy_map)
second = generate_proxy("OCCUPATION", "Teacher", proxy_map)

check(
    "Consistent similar proxy assignment",
    first == second
)

# collision prevention
result = generate_proxy(
    "LOCATION",
    "Vancouver",
    {},
    reserved_values={"Toronto"}
)
check(
    "Similar proxy collision prevention",
    result in ["Montreal", "Calgary"]
)

# age boundary condition
result = generate_proxy("AGE", "1 year old", {})
check(
    "Non-negative age replacement",
    result in ["0 year old", "2 year old", "3 year old"]
)

# invalid age input
result = generate_proxy("AGE", "unknown age", {})
check(
    "Invalid age input handling",
    result == "[AGE]"
)


print(f"\nTests passed: {passed}/{total}")

assert passed == total, "Tests failed"
