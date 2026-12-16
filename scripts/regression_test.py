
import csv
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "evidence"

CORPUS = EVIDENCE / "test_corpus.csv"
RESULTS = EVIDENCE / "regression_results.csv"
RAW_OUTPUT = EVIDENCE / "logtest_output.txt"

passed = 0
failed = 0
results = []

with CORPUS.open() as file:
    cases = list(csv.DictReader(file))

with RAW_OUTPUT.open("w") as raw:

    for case in cases:

        process = subprocess.run(
            ["/var/ossec/bin/wazuh-logtest"],
            input=case["log"] + "\n",
            text=True,
            capture_output=True,
            timeout=30
        )

        output = process.stdout + process.stderr

        raw.write(f"\n--- Test {case['test_id']} ---\n")
        raw.write(output + "\n")

        phase3 = output.split(
            "Phase 3: Completed filtering (rules)"
        )[-1]

        match = re.search(
            r"\bid:\s*'(\d+)'",
            phase3
        )

        if process.returncode != 0:
            actual = "ERROR"
        elif "**Phase 1:" not in output:
            actual = "ERROR"
        elif "ERROR:" in output:
            actual = "ERROR"
        elif match and "Alert to be generated" in phase3:
            actual = match.group(1)
        elif "Alert to be generated" in phase3:
            actual = "ERROR"
        else:
            actual = "no alert"

        expected = case["expected"]
        status = "PASS" if actual == expected else "FAIL"

        if status == "PASS":
            passed += 1
        else:
            failed += 1

        print(
            f"Test {case['test_id']:>2}: "
            f"expected={expected:<8} "
            f"actual={actual:<8} {status}"
        )

        results.append({
            "test_id": case["test_id"],
            "expected": expected,
            "actual": actual,
            "status": status
        })

with RESULTS.open("w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "test_id", "expected",
            "actual", "status"
        ]
    )
    writer.writeheader()
    writer.writerows(results)

total = passed + failed

print("\n--- FINAL RESULTS ---")
print(f"Total: {total}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Success rate: {100 * passed / total:.2f}%")

raise SystemExit(1 if failed else 0)
