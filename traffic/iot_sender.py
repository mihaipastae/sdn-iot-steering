import socket
import sys
import time
import json

def main():
    if len(sys.argv) < 6:
        print("Usage: python3 iot_sender.py <HOST_NAME> <DST_IP> <DST_PORT> <RATE_MBPS> <DURATION_SEC>")
        sys.exit(1)

    host_name = sys.argv[1]
    dst_ip = sys.argv[2]
    dst_port = int(sys.argv[3])
    rate_mbps = float(sys.argv[4])
    duration = int(sys.argv[5])

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    pkt_size_bytes = 1000
    pkts_per_sec = (rate_mbps * 1_000_000.0) / (pkt_size_bytes * 8.0)
    interval = 1.0 / pkts_per_sec

    start_time = time.time()
    seq = 0

    while time.time() - start_time < duration:
        loop_start = time.time()
        seq += 1

        # JSON header followed by newline '\n' so receiver can split cleanly
        header = (json.dumps({
            "host": host_name,
            "seq": seq,
            "ts": loop_start
        }) + "\n").encode("utf-8")

        padding = b"X" * max(0, pkt_size_bytes - len(header))
        sock.sendto(header + padding, (dst_ip, dst_port))

        elapsed = time.time() - loop_start
        if interval > elapsed:
            time.sleep(interval - elapsed)

    sock.close()

if __name__ == "__main__":
    main()
