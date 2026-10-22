#!/bin/bash
echo "Waiting for ONOS API to respond..."
until curl -s --user onos:rocks http://localhost:8181/onos/v1/applications > /dev/null; do
    sleep 2
done

echo "Waiting 5 seconds for ONOS internal subsystems to finish loading..."
sleep 5

echo "Activating OpenFlow, Link Discovery, ProxyARP, and Reactive Forwarding..."
curl -s --user onos:rocks -X POST http://localhost:8181/onos/v1/applications/org.onosproject.openflow/active > /dev/null
curl -s --user onos:rocks -X POST http://localhost:8181/onos/v1/applications/org.onosproject.lldpprovider/active > /dev/null
curl -s --user onos:rocks -X POST http://localhost:8181/onos/v1/applications/org.onosproject.hostprovider/active > /dev/null
curl -s --user onos:rocks -X POST http://localhost:8181/onos/v1/applications/org.onosproject.proxyarp/active > /dev/null
curl -s --user onos:rocks -X POST http://localhost:8181/onos/v1/applications/org.onosproject.fwd/active > /dev/null

echo "Applying switch and host labels..."
curl -s --user onos:rocks -X POST -H "Content-Type: application/json" \
  http://localhost:8181/onos/v1/network/configuration -d '{
  "devices": {
    "of:0000000000000001": { "basic": { "name": "s1 (h1_1..h1_20)" } },
    "of:0000000000000002": { "basic": { "name": "s2 (h2_1..h2_20)" } },
    "of:0000000000000003": { "basic": { "name": "s3 (Core-Primary)" } },
    "of:0000000000000004": { "basic": { "name": "s4 (Core-Backup)" } },
    "of:0000000000000005": { "basic": { "name": "s5 (h_dca)" } },
    "of:0000000000000006": { "basic": { "name": "s6 (h_dcb)" } }
  }
}'
echo -e "\nONOS setup and labels applied successfully!"
