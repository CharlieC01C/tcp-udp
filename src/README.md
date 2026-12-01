# Echo Server TCP vs UDP (Project Based Learning 2 - Jaringan Komputer)

Layanan: Echo Server (request-response). Workload identik: 1000 pesan x 512 byte (+4 byte seq),
payload deterministik (seed=42). Topologi default: localhost 127.0.0.1.
Port: TCP 9000, UDP 9001. Python 3.8+.

## Menjalankan (localhost)
Terminal 1: `python3 server_tcp.py`
Terminal 2: `python3 server_udp.py`
Terminal 3: `python3 client_tcp.py`
            `python3 client_udp.py`
Hasil: `results_tcp.csv`, `results_udp.csv`. Grafik + tabel: `pip install matplotlib` lalu `python3 plot_results.py`.

## Topologi LAN/Wi-Fi (2 perangkat)
Server: `python3 server_tcp.py 0.0.0.0` dan `python3 server_udp.py 0.0.0.0`
Client: `python3 client_tcp.py <IP_SERVER>` dan `python3 client_udp.py <IP_SERVER>`

## Wireshark
- Localhost: capture pada interface Loopback (Windows: "Adapter for loopback traffic capture"; Linux/Mac: `lo`/`lo0`).
- Filter TCP: `tcp.port == 9000`  | Filter UDP: `udp.port == 9001`
- Handshake TCP saja: `tcp.flags.syn == 1 || tcp.flags.fin == 1`
- RTT TCP: Statistics > Flow Graph, atau `tcp.analysis.ack_rtt`
- Simpan: `capture_tcp.pcapng` dan `capture_udp.pcapng` (capture terpisah, mulai capture sebelum client dijalankan).

## Ubah parameter
Edit `common.py` (NUM_MSG, PAYLOAD_SIZE, UDP_TIMEOUT).
