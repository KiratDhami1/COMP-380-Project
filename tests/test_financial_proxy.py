from proxy import generate_proxy

def check_amount(info_type, original):
    proxy = generate_proxy(info_type, original, {})

    original_amount = float(
        original.replace("$", "").replace(",", "")
    )
    proxy_amount = float(
        proxy.replace("$", "").replace(",", "")
    )

    assert proxy_amount != original_amount
    assert original_amount * 0.90 <= proxy_amount <= original_amount * 1.10

    if "." in original:
        assert len(proxy.split(".")[1]) == 2

    print(f"PASS: {original} -> {proxy}")

# test different financial amounts
check_amount("SALARY", "$85,000")
check_amount("SALARY", "$25.50")
check_amount("FINANCIAL_INFO", "$30,000")
check_amount("FINANCIAL_INFO", "$500")

# test consistent financial proxy assignment
proxy_map = {}

first = generate_proxy("SALARY", "$85,000", proxy_map)
second = generate_proxy("SALARY", "$85,000", proxy_map)

assert first == second
print("PASS: Consistent financial proxy assignment")

# test invalid financial input
assert generate_proxy("FINANCIAL_INFO", "unknown", {}) == "[FINANCIAL_INFO]"
print("PASS: Invalid financial input handling")

print("\nTests passed: 6/6")