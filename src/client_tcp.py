import socket, struct, sys, time
from common import *
from server_tcp import recv_exact

def main():
    host = sys.argv[1] if len(sys.argv) > 1 else HOST
    payloads = make_payloads()
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # TCP
    s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    t0 = time.perf_counter()
    s.connect((host, TCP_PORT))                             # 3-way handshake
    conn_ms = (time.perf_counter() - t0) * 1000
    rows, total_bytes = [], 0
    start = time.perf_counter()
    for seq, p in enumerate(payloads):
        msg = struct.pack("!I", seq) + p                    # app header: seq(4B)
        t = time.perf_counter()
        s.sendall(struct.pack("!I", len(msg)) + msg)
        hdr = recv_exact(s, 4)
        data = recv_exact(s, struct.unpack("!I", hdr)[0]) if hdr else None
        rtt = (time.perf_counter() - t) * 1000
        ok = data == msg
        rows.append((seq, rtt, ok))
        total_bytes += len(msg)
    total = time.perf_counter() - start
    s.close()                                               # FIN
    save_and_report("tcp", rows, total, total_bytes,
                    {"Waktu connect (ms)": f"{conn_ms:.3f}"})

if __name__ == "__main__":
    main()
