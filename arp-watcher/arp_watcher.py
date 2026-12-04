import json
from datetime import datetime, timezone
from pathlib import Path

from scapy.all import ARP, sniff

INTERFACE = "en0"
OUTPUT = Path.home() / "arp-watcher" / "arp_log.json"


def handle_packet(packet):
    if ARP not in packet:
        return

    arp = packet[ARP]

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "type": "request" if arp.op == 1 else "reply",
        "sender_ip": arp.psrc,
        "sender_mac": arp.hwsrc,
        "target_ip": arp.pdst,
        "target_mac": arp.hwdst,
    }

    with OUTPUT.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")

    print(
        f"[{record['type'].upper()}] "
        f"{record['sender_ip']} ({record['sender_mac']}) "
        f"-> {record['target_ip']}"
    )


print(f"ARP Watcher aktif: {INTERFACE}")
print(f"JSON dosyası: {OUTPUT}")

try:
    sniff(
        iface=INTERFACE,
        filter="arp",
        prn=handle_packet,
        store=False,
    )
except KeyboardInterrupt:
    print("\nİzleme durduruldu.")
