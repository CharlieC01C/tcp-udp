import socket, struct, sys
from common import HOST, TCP_PORT

def recv_exact(conn, n):
    buf = b""
    while len(buf) < n:
        chunk = conn.recv(n - len(buf))
        if not chunk:
            return None
        buf += chunk
    return buf

def main():
    host = sys.argv[1] if len(sys.argv) > 1 else HOST
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # TCP
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((host, TCP_PORT))
    srv.listen(5)
    print(f"[TCP] Echo server listen di {host}:{TCP_PORT}")
    while True:
        conn, addr = srv.accept()
        conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        print(f"[TCP] Koneksi dari {addr}")
        with conn:
            while True:
                hdr = recv_exact(conn, 4)          # framing: 4 byte panjang
                if hdr is None:
                    break
                (length,) = struct.unpack("!I", hdr)
                data = recv_exact(conn, length)
                if data is None:
                    break
                conn.sendall(hdr + data)            # echo
        print(f"[TCP] Koneksi {addr} ditutup")

if __name__ == "__main__":
    main()
