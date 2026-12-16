
import csv
import time
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent

corpus = ROOT / "evidence" / "test_corpus.csv"
logfile = Path("/var/log/wids-capstone.log")

with corpus.open() as file:
    cases = list(csv.DictReader(file))

with logfile.open("a") as log:

    for case in cases:
        timestamp = datetime.now().strftime(
            "%b %d %H:%M:%S"
        )

        # Replace the original syslog timestamp
        line = timestamp + case["log"][15:]

        log.write(line + "\n")
        log.flush()

        print(f"Sent test {case['test_id']}")
        time.sleep(0.25)

print("Live test completed.")
