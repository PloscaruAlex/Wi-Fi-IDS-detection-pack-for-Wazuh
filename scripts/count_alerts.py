import json
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ALERTS = ROOT / 'evidence' / 'capstone_alerts.jsonl'
rules = {
    '100200': 'Deauthentication flood',
    '100201': 'Unknown BSSID',
    '100202': 'SSID security mismatch',
    '100203': 'Channel change',
    '100204': 'Sensor offline',
    '100205': 'Sustained deauthentication flood',
    '100206': 'Possible Evil Twin'
}
counts = Counter()
with ALERTS.open() as file:
    for line in file:
        event = json.loads(line)
        counts[str(event['rule']['id'])] += 1
print('========== CAPSTONE ALERT SUMMARY ==========')
for rule_id, description in rules.items():
    print(f'{rule_id} | {description:<35} | {counts[rule_id]} alerts')
single = sum(counts[str(i)] for i in range(100200, 100205))
correlations = counts['100205'] + counts['100206']
print(f'Single-event alerts: {single}')
print(f'Correlation alerts: {correlations}')
print(f'Total alerts: {sum(counts.values())}')
