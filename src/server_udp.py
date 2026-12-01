import socket, sys
from common import HOST, UDP_PORT

def main():
    host = sys.argv[1] if len(sys.argv) > 1 else HOST
    srv = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # UDP
    srv.bind((host, UDP_PORT))
    print(f"[UDP] Echo server listen di {host}:{UDP_PORT}")
    while True:
        data, addr = srv.recvfrom(65535)
        srv.sendto(data, addr)                              # echo

if __name__ == "__main__":
    main()
