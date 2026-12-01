import socket, struct, sys, time
from common import *

def main():
    host = sys.argv[1] if len(sys.argv) > 1 else HOST
    payloads = make_payloads()
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)    # UDP
    s.settimeout(UDP_TIMEOUT)
    rows, total_bytes = [], 0
    start = time.perf_counter()
    for seq, p in enumerate(payloads):
        msg = struct.pack("!I", seq) + p                    # app header: seq(4B)
        t = time.perf_counter()
        s.sendto(msg, (host, UDP_PORT))                     # tanpa handshake
        try:
            data, _ = s.recvfrom(65535)
            rtt = (time.perf_counter() - t) * 1000
            rows.append((seq, rtt, data == msg))
        except socket.timeout:
            rows.append((seq, None, False))                 # hilang
        total_bytes += len(msg)
    total = time.perf_counter() - start
    s.close()
    save_and_report("udp", rows, total, total_bytes,
                    {"Waktu connect (ms)": "0 (connectionless)"})

if __name__ == "__main__":
    main()
