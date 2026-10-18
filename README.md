# Project 8: SDN Steering of IoT Traffic to the Cloud
  
**OS & Environment:** Ubuntu 24.04 LTS, Python 3.12, Mininet, Open vSwitch (OpenFlow 1.3), ONOS 2.7 (Docker)

---

## 1. Project Overview
This project emulates a Software-Defined Wide Area Network (SD-WAN) that connects two IoT gateway sites (20 IoT sensors per site, 40 IoT hosts total) to two Cloud Data Centers (`h_dca` and `h_dcb`) across a 6-switch OpenFlow 1.3 core network. 

The goal is to evaluate how an SDN Controller (**ONOS**) steers IoT telemetry traffic across primary and backup WAN links under normal conditions, link failures (`t = 60 s`), and high network congestion (`> 70%` trunk utilization).

---

## 2. Tools & Software Installed (What Everything Does)

| Tool / Software | Role in This Project | Why I  Installed It |
| :--- | :--- | :--- |
| **Mininet** (`mn`) | Network Emulator (Data Plane) | Creates virtual hosts (IoT sensors & Data Centers), virtual cables, and switches inside Ubuntu on a single laptop. |
| **Open vSwitch** (`ovsk`) | Virtual OpenFlow 1.3 Switch | Acts as the 6 programmable network switches (`s1`–`s6`) that forward packets based on rules from the controller. |
| **Linux Traffic Control** (`tc` / `TCLink`) | Link Delay & Bandwidth Shaper | Enforces realistic WAN trunk delays (`10 ms`) and bandwidth limits (`20 Mbps` on core trunks, `100 Mbps` on DC edges). |
| **Docker** (`docker`) | Container Runtime | Runs the ONOS SDN Controller inside an isolated container without host Java/Karaf dependency conflicts. |
| **ONOS (`onosproject/onos:2.7-latest`)** | SDN Controller (Control Plane) | The central "brain" of the network. Listens on port `6653` for OpenFlow switches and port `8181` for REST API commands and the Web GUI. |
| **cURL** (`curl`) | REST API Command Tool | Sends HTTP requests from the terminal to ONOS (port `8181`) to activate apps, inspect switches, and push flow rules. |
| **iperf3 & Python 3.12** | Traffic & Telemetry Tools | Generates background bandwidth load (`iperf3`) and custom UDP IoT sensor telemetry packets (`pytho
| **Git** (`git`) | Version Control | Tracks code, documentation, and experimental logs and syncs them to GitHub. |

---

## 3. Core ONOS Applications Activated
We enabled three built-in ONOS applications via the REST API:
1. **`org.onosproject.openflow`**: Allows ONOS to communicate with our 6 Open vSwitch instances using the OpenFlow 1.3 protocol on port `6653`.
2. **`org.onosproject.fwd` (Reactive Forwarding)**: Installs forwarding rules on demand whenever a switch sends an unknown packet (`Packet-In`) to the controller.
3. **`org.onosproject.proxyarp` (Proxy ARP)**: Answers ARP (MAC address lookup) requests directly from the controller so broadcast packets do not loop infinitely across our redundant W
---


