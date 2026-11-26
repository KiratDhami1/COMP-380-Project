from proxy import generate_proxy

# test 1: Proxy must not match the original name
proxy_map = {}
result = generate_proxy("NAME", "James", proxy_map)

assert result != "James"
print("PASS: Original value avoidance")

# test 2: Avoid other original names in the message
proxy_map = {}
result = generate_proxy(
    "NAME", "Bob", proxy_map, {"Bob", "James"}
)

assert result not in {"Bob", "James"}
print("PASS: Reserved value avoidance")

# test 3: Different names receive different proxies
proxy_map = {}
first = generate_proxy("NAME", "Bob", proxy_map)
second = generate_proxy("NAME", "Sarah", proxy_map)

assert first != second
print("PASS: Unique proxy assignment")

# test 4: Repeated names retain their proxy
repeated = generate_proxy("NAME", "Bob", proxy_map)

assert first == repeated
print("PASS: Consistent proxy assignment")

# test 5: Handle exhausted proxy lists
proxy_map = {}

results = [
    generate_proxy("NAME", f"Person{i}", proxy_map)
    for i in range(8)
]

assert len(set(results)) == 8
print("PASS: Proxy list exhaustion")

# test 6: Collision prevention through the anonymizer
from anonymizer import anonymize_message

proxy_map = {}

message = "Bob and James are friends."

result = anonymize_message(
    message,
    mode="proxy",
    proxy_map=proxy_map
)

print("\nOriginal:", message)
print("Proxy:", result)

assert result == "Daniel and Emily are friends."
print("PASS: Anonymizer collision prevention")

print("\nTests passed: 6/6")