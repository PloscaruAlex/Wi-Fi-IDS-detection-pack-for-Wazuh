
import csv
from pathlib import Path
from datetime import datetime

HOSTNAME = "WIDS-ene_ploscaru"
PROGRAM = "WIDS-CAPSTONE"

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "evidence" / "test_corpus.csv"

cases = []


def add(event, count, expected, channel=6):
    n = len(cases) + 1
    timestamp = datetime.now().strftime("%b %d %H:%M:%S")

    src = "AA:BB:CC:11:22:33"
    bssid = f"DE:AD:BE:EF:00:{n:02X}"

    if event == "sensor_offline":
        src = "00:00:00:00:00:00"
        bssid = "00:00:00:00:00:00"
        channel = 0

    log = (
        f"{timestamp} {HOSTNAME} {PROGRAM}: "
        f"event={event} src={src} "
        f"bssid={bssid} channel={channel} "
        f"count={count} window=10s"
    )

    cases.append({
        "test_id": n,
        "expected": expected,
        "log": log
    })


# Tests 1-5: Deauthentication floods
for count in [50, 51, 100, 128, 200]:
    add("deauth_flood", count, "100200")


# Tests 6-10: Unknown BSSID
for i in range(5):
    add("unknown_bssid", 1, "100201")


# Tests 11-15: SSID security mismatch
for i in range(5):
    add("ssid_security_mismatch", 1, "100202")


# Tests 16-20: Unexpected channel changes
for channel in [1, 3, 9, 11, 13]:
    add("channel_change", 1, "100203", channel)


# Tests 21-25: Sensor offline
for i in range(5):
    add("sensor_offline", 1, "100204")


# Tests 26-30: Benign deauthentication activity
for count in [0, 1, 3, 10, 49]:
    add("deauth_flood", count, "no alert")


# Tests 31-35: Normal client roaming
for i in range(5):
    add("client_disassoc", 1, "no alert")


# Tests 36-40: Normal sensor heartbeat
for i in range(5):
    add("heartbeat", 1, "no alert")


# Save test corpus
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["test_id", "expected", "log"]
    )
    writer.writeheader()
    writer.writerows(cases)


# Save a plain-text copy of the logs
LOG_OUTPUT = ROOT / "evidence" / "test_corpus.log"

with LOG_OUTPUT.open("w") as file:
    for case in cases:
        file.write(case["log"] + "\n")


suspicious = sum(case["expected"] != "no alert" for case in cases)
benign = sum(case["expected"] == "no alert" for case in cases)

print("\n========== TEST CORPUS SUMMARY ==========")
print(f"Total generated events: {len(cases)}")
print(f"Suspicious events:     {suspicious}")
print(f"Benign events:         {benign}")
print("=========================================")
print(f"CSV file: {OUTPUT}")
print(f"Log file: {LOG_OUTPUT}")
