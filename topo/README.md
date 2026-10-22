# Topology Module (`topo/`)

Contains the Mininet network topology script that builds the virtual switches, hosts, and WAN links for the data plane.

## Files
- `wan_topology.py` — Defines `Project8WANTopo`, a 6-switch OpenFlow 1.3 WAN (`s1`–`s6`):
  - **Site 1 Gateway (`s1`):** Connects 20 IoT hosts (`h1_1` to `h1_20`, IPs `10.0.1.1/8` – `10.0.1.20/8`, `1 ms` link delay)
  - **Site 2 Gateway (`s2`):** Connects 20 IoT hosts (`h2_1` to `h2_20`, IPs `10.0.2.1/8` – `10.0.2.20/8`, `1 ms` link delay)
  - **WAN Core Switches (`s3`, `s4`):** Connected to gateways and Data Center edges via `10 ms` delay, `20 Mbps` bandwidth `TCLink` trunks
  - **Data Center A Edge (`s5`):** Connects to `h_dca` (`10.0.100.10/8`, `2 ms` delay, `100 Mbps`)
  - **Data Center B Edge (`s6`):** Connects to `h_dcb` (`10.0.200.10/8`, `2 ms` delay, `100 Mbps`)

## How to Launch the Topology
```bash
sudo mn -c
sudo mn --custom topo/wan_topology.py --topo wan_topo --switch ovsk,protocols=OpenFlow13 --controller remote,ip=127.0.0.1,port=6653 --mac
