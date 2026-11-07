# Phase P1: IoT Telemetry Traffic Generation & Baseline Congestion (`traffic/`)

This folder contains the UDP telemetry generator, Data Center receiver, and automated baseline test runner used to evaluate network congestion across the 6-switch SDN WAN topology.

## Files in This Folder

### 1. `iot_sender.py` (IoT Telemetry Client)
Simulates an IoT sensor generating steady UDP telemetry packets toward a Data Center server.
* **Packet Format:** Fixed `1000-byte` (`8,000-bit`) UDP payload consisting of a JSON header (`{"host": "...", "seq": N, "ts": T}\n`) padded with `"X"` bytes.
* **Pacing:** Uses precise inter-packet sleep intervals calculated from the target `Mbps` rate (`pkts_per_sec = (rate_mbps * 1,000,000) / 8000`).
* **Usage:**
  ```bash
  python3 traffic/iot_sender.py <HOST_NAME> <DST_IP> <DST_PORT> <RATE_MBPS> <DURATION_SEC>
####TEST 40 hosts :  py __import__('sys').path.append('traffic') or __import__('importlib').reload(__import__('run_baseline')).start_baseline(net, 0.8, 15)

