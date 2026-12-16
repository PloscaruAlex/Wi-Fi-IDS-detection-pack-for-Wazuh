# Radio Systems Security - Capstone Option 1
## Wi-Fi IDS Detection Pack for Wazuh
Sensor hostname: WIDS-ene_ploscaru
Program name: WIDS-CAPSTONE
## Environment
Wazuh 4.14.7 (verify actual version), VirtualBox, Python 3.
Simulated wireless sensor logs; no real radio traffic.
## Run order
1. Back up the manager configuration and check rule IDs.
2. Install config/wids_capstone_decoder.xml in /var/ossec/etc/decoders/.
3. Install config/wids_capstone_rules.xml in /var/ossec/etc/rules/.
4. Validate: sudo /var/ossec/bin/wazuh-analysisd -t
5. Restart: sudo systemctl restart wazuh-manager
6. python3 scripts/generate_corpus.py
7. sudo python3 scripts/regression_test.py
8. Run the positive and negative correlation tests.
9. Create /var/log/wids-capstone.log and configure localfile monitoring.
10. Validate logcollector configuration and restart the manager.
11. sudo python3 scripts/send_live.py
12. Generate live correlation sequences and save Threat Hunting searches.
