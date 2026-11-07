
import socket
import sys
import time
import json
import csv
import os

def main():
    if len(sys.argv) < 3:
        print("Usage: python3 dc_receiver.py <PORT> <LOG_FILE_CSV> [DURATION_SEC]")
        sys.exit(1)

    port = int(sys.argv[1])
    log_file = sys.argv[2]
    duration = int(sys.argv[3]) if len(sys.argv[3:]) >= 1 else 30

    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("0.0.0.0", port))
    sock.settimeout(1.0)

    print(f"[DC Receiver] Listening on UDP port {port} for {duration}s -> {log_file}")

    start_time = time.time()
    window_start = start_time
    window_bytes = 0
    window_pkts = 0
    window_lost = 0
    window_latencies = []
    last_seq = {}

    with open(log_file, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["second", "rx_pkts", "lost_pkts", "loss_pct", "throughput_mbps", "avg_oneway_ms"])

        while time.time() - start_time < duration:
            try:
                data, _ = sock.recvfrom(2048)
                rx_time = time.time()
                window_bytes += len(data)
                window_pkts += 1

                # Split at '\n' to read only the JSON header and ignore padding
                json_line = data.split(b"\n", 1)[0].decode("utf-8")
                payload = json.loads(json_line)
                host_id = payload["host"]
                seq = payload["seq"]
                tx_time = payload["ts"]

                latency_ms = (rx_time - tx_time) * 1000.0
                window_latencies.append(latency_ms)

                if host_id in last_seq:
                    gap = seq - last_seq[host_id] - 1
                    if gap > 0:
                        window_lost += gap
                last_seq[host_id] = seq

            except socket.timeout:
                pass

            now = time.time()
            if now - window_start >= 1.0:
                sec = int(now - start_time)
                total_expected = window_pkts + window_lost
                loss_pct = (window_lost / total_expected * 100.0) if total_expected > 0 else 0.0
                mbps = (window_bytes * 8.0) / 1_000_000.0
                avg_lat = sum(window_latencies) / len(window_latencies) if window_latencies else 0.0

                writer.writerow([sec, window_pkts, window_lost, f"{loss_pct:.2f}", f"{mbps:.3f}", f"{avg_lat:.2f}"])
                f.flush()
                print(f"[{sec:02d}s] Rate: {mbps:5.2f} Mbps | Rx: {window_pkts:4d} pkts | Lost: {window_lost:4d} ({loss_pct:5.1f}%) | Delay: {avg_lat:6.2f} ms")

                window_start = now
                window_bytes = 0
                window_pkts = 0
                window_lost = 0
                window_latencies = []

    sock.close()
    print(f"[DC Receiver] Finished. Saved log to {log_file}")

if __name__ == "__main__":
    main()
