# Automation Scripts (`scripts/`)

Contains helper shell and Python scripts for initializing the ONOS controller, configuring topology labels, and automating experiments.

## Files
- `setup_onos.sh` — Automates ONOS controller initialization via the REST API (`localhost:8181`):
  1. Waits for the ONOS REST API to come online after container startup.
  2. Activates required core applications (`openflow`, `lldpprovider`, `hostprovider`, `proxyarp`, and `fwd`).
  3. Pushes friendly device labels (`s1 (h1_1..h1_20)`, `s2 (h2_1..h2_20)`, `s3 (Core-Primary)`, `s4 (Core-Backup)`, `s5 (h_dca)`, `s6 (h_dcb)`) to the ONOS Web GUI (`http://localhost:8181/onos/ui`)[cite: 3, 4].

## Usage
Whenever you start or restart the ONOS Docker container, run:
```bash
docker start onos && ./scripts/setup_onos.sh
