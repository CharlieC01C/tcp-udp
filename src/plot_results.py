import csv, statistics
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def load(name):
    out = []
    with open(f"results_{name}.csv") as f:
        for r in csv.DictReader(f):
            out.append((int(r["seq"]), float(r["rtt_ms"]) if r["rtt_ms"] else None, r["ok"] == "True"))
    return out

d = {n: load(n) for n in ("tcp", "udp")}
rtt = {n: [r[1] for r in d[n] if r[1] is not None] for n in d}

plt.figure(figsize=(9, 4))
for n in d:
    plt.plot([r[0] for r in d[n] if r[1] is not None], rtt[n], label=n.upper(), alpha=.8)
plt.xlabel("Nomor pesan"); plt.ylabel("RTT (ms)"); plt.title("RTT per pesan: TCP vs UDP")
plt.legend(); plt.grid(alpha=.3); plt.tight_layout(); plt.savefig("grafik_rtt.png", dpi=150)

plt.figure(figsize=(6, 4))
avg = [statistics.mean(rtt[n]) for n in d]
bars = plt.bar([n.upper() for n in d], avg, color=["#2b6cb0", "#dd6b20"])
plt.bar_label(bars, fmt="%.3f"); plt.ylabel("RTT rata-rata (ms)")
plt.title("RTT rata-rata"); plt.tight_layout(); plt.savefig("grafik_rtt_avg.png", dpi=150)

print("| Metrik | TCP | UDP |\n|---|---|---|")
print(f"| RTT rata-rata (ms) | {statistics.mean(rtt['tcp']):.3f} | {statistics.mean(rtt['udp']):.3f} |")
print(f"| RTT maks (ms) | {max(rtt['tcp']):.3f} | {max(rtt['udp']):.3f} |")
for n in d:
    pass
print(f"| Integritas (%) | {sum(r[2] for r in d['tcp'])/len(d['tcp'])*100:.2f} | {sum(r[2] for r in d['udp'])/len(d['udp'])*100:.2f} |")
print("Grafik: grafik_rtt.png, grafik_rtt_avg.png")
