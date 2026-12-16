import json
ids = {str(i) for i in range(100200, 100207)}
with open('/var/ossec/logs/alerts/alerts.json') as file:
    for line in file:
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        rule_id = str(event.get('rule', {}).get('id'))
        host = event.get('predecoder', {}).get('hostname', '')
        if rule_id in ids and host == 'WIDS-ene_ploscaru':
            print(json.dumps(event))
