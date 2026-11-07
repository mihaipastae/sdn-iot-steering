# Telemetry Logs & Experimental Datasets (`logs/`)

This directory stores the 1-second interval CSV telemetry datasets recorded by `traffic/dc_receiver.py` on Data Center A (`h_dca`).

## CSV Column Format
Every `.csv` file in this directory contains the following columns:
* `second`: Elapsed second of the experiment (`1, 2, 3...`).
* `rx_pkts`: Number of `1000-byte` UDP packets successfully received during that 1-second window.
* `lost_pkts`: Number of dropped UDP packets detected via per-host sequence number gaps.
* `loss_pct`: Packet loss percentage (`lost_pkts / (rx_pkts + lost_pkts) * 100`).
* `throughput_mbps`: Measured application-layer UDP goodput in `Mbps`.
* `avg_oneway_ms`: Mean one-way latency (`ms`) from IoT sensor timestamp to Data Center arrival.

## Recorded Datasets
* **`test_single.csv`**: Sanity-check recording of a single IoT sensor (`h1_1`) sending `2.0 Mbps` to `h_dca` (`~1.97 Mbps` received, `0.0%` loss, `~23.2 ms` one-way delay).
* **`baseline_dca.csv`**: Phase P1 Baseline congestion dataset with all 40 IoT sensors (`32.0 Mbps` total demand) routed over `s3 (Core-Primary)`. Demonstrates link saturation at `19.20 Mbps`, `~39.6%` packet loss, and `~430 ms` queuing delay.
