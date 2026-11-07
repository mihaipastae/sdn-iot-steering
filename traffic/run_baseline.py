import time

def start_baseline(net, rate_per_host=0.8, duration=20):
    print("\n[1/5] Cleaning up any leftover sender/receiver processes...")
    for h in net.hosts:
        h.cmd("killall -9 python3 2>/dev/null")

    h_dca = net.get("h_dca")

    print("[2/5] Forcing baseline shortest-path onto s3 (Core-Primary)...")
    # Temporarily bring down s4's data-plane ports so ONOS fwd routes both s1 and s2 via s3
    net.configLinkStatus("s1", "s4", "down")
    net.configLinkStatus("s2", "s4", "down")
    time.sleep(2)

    print("[3/5] Waking up Data Center and Gateway routes in ONOS via s3...")
    h_dca.cmd("ping -c 1 10.0.1.1 > /dev/null")
    h_dca.cmd("ping -c 1 10.0.2.1 > /dev/null")
    for i in range(1, 21):
        net.get(f"h1_{i}").cmd("ping -c 1 10.0.100.10 > /dev/null &")
        net.get(f"h2_{i}").cmd("ping -c 1 10.0.100.10 > /dev/null &")
    time.sleep(2)

    print(f"[4/5] Starting DC Receiver on h_dca (port 5001) for {duration + 3}s...")
    h_dca.cmd(f"python3 -u traffic/dc_receiver.py 5001 logs/baseline_dca.csv {duration + 3} > logs/dca_live.log 2>&1 &")
    time.sleep(1)

    total_mbps = 40 * rate_per_host
    print(f"[5/5] Launching 40 IoT senders ({rate_per_host} Mbps each = {total_mbps:.1f} Mbps total -> single 20 Mbps s3-s5 link)...")
    for i in range(1, 21):
        h1 = net.get(f"h1_{i}")
        h2 = net.get(f"h2_{i}")
        h1.cmd(f"python3 traffic/iot_sender.py h1_{i} 10.0.100.10 5001 {rate_per_host} {duration} &")
        h2.cmd(f"python3 traffic/iot_sender.py h2_{i} 10.0.100.10 5001 {rate_per_host} {duration} &")

    print("\n--- Live Baseline Telemetry on h_dca (Single 20 Mbps s3 Bottleneck) ---")
    for _ in range(duration + 2):
        time.sleep(1)
        last_line = h_dca.cmd("tail -n 1 logs/dca_live.log").strip()
        if last_line:
            print(last_line)

    # Restore s4 links so s4 (Core-Backup) is ready for Phase P2 Traffic Steering
    net.configLinkStatus("s1", "s4", "up")
    net.configLinkStatus("s2", "s4", "up")
    print("\n[Done] Baseline congestion log saved to: logs/baseline_dca.csv")
