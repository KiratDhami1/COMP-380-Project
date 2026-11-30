import subprocess
import sys
from pathlib import Path

test_files = sorted(Path("tests").glob("test_*.py"))

passed = 0
failed = []

for test_file in test_files:
    print(f"\n{'=' * 60}", flush=True)
    print(f"Running {test_file.name}", flush=True)
    print("=" * 60, flush=True)

    module = f"tests.{test_file.stem}"

    result = subprocess.run(
        [sys.executable, "-m", module]
    )

    if result.returncode == 0:
        passed += 1
    else:
        failed.append(test_file.name)

print("\n" + "=" * 60)
print("TEST SUITE SUMMARY")
print("=" * 60)
print(f"Test files completed successfully: {passed}/{len(test_files)}")

if failed:
    print("Failed test files:")
    for name in failed:
        print("-", name)
    sys.exit(1)