import random, csv, statistics, time

HOST = "127.0.0.1"
TCP_PORT = 9000
UDP_PORT = 9001
NUM_MSG = 1000        # jumlah pesan (workload sama untuk TCP & UDP)
PAYLOAD_SIZE = 512    # byte per pesan
SEED = 42
UDP_TIMEOUT = 1.0     # detik, tunggu echo sebelum dianggap hilang


def make_payloads(n=NUM_MSG, size=PAYLOAD_SIZE, seed=SEED):
    """Payload deterministik: TCP dan UDP mengirim data persis sama."""
    rng = random.Random(seed)
    return [rng.randbytes(size) for _ in range(n)]


def save_and_report(name, rows, total_time, total_bytes, extra=None):
    """rows: list (seq, rtt_ms atau None, ok)"""
    with open(f"results_{name}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["seq", "rtt_ms", "ok"])
        w.writerows(rows)
    rtts = [r[1] for r in rows if r[1] is not None and r[2]]
    ok = sum(1 for r in rows if r[2])
    print(f"\n=== HASIL {name.upper()} ===")
    if extra:
        for k, v in extra.items():
            print(f"{k:<22}: {v}")
    print(f"Pesan dikirim         : {len(rows)}")
    print(f"Echo benar (integrity): {ok} ({ok/len(rows)*100:.2f}%)")
    print(f"Pesan hilang/rusak    : {len(rows)-ok}")
    if rtts:
        print(f"RTT min/avg/max (ms)  : {min(rtts):.3f} / {statistics.mean(rtts):.3f} / {max(rtts):.3f}")
        print(f"RTT median/stdev (ms) : {statistics.median(rtts):.3f} / {statistics.pstdev(rtts):.3f}")
    print(f"Total waktu (s)       : {total_time:.4f}")
    print(f"Throughput (KB/s)     : {total_bytes/1024/total_time:.2f}")
