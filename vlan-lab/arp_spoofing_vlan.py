from scapy.all import Ether, Dot1Q, ARP, wrpcap

packet = (
    Ether(
        src="02:00:00:00:00:10",
        dst="ff:ff:ff:ff:ff:ff"
    )
    / Dot1Q(vlan=10)
    / Dot1Q(vlan=20)
    / ARP(
        op=2,
        hwsrc="02:00:00:00:00:10",
        psrc="192.168.20.1",
        hwdst="ff:ff:ff:ff:ff:ff",
        pdst="192.168.20.50"
    )
)

wrpcap("double_tagged_vlan_example.pcap", [packet])

print("Örnek PCAP oluşturuldu.")
print("Dış VLAN: 10")
print("İç VLAN: 20")
print("Ağa paket gönderilmedi.")
