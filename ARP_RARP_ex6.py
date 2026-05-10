arp_table = {
    '192.168.1.1': '00:14:22:01:23:45',
    '192.168.1.2': '00:14:22:01:23:46',
    '192.168.1.3': '00:14:22:01:23:47'
}
rarp_table = {v: k for k, v in arp_table.items()}

def arp(ip): print(f"MAC Address for {ip} is {arp_table[ip]}" if ip in arp_table else "IP Address not found")
def rarp(mac): print(f"IP Address for {mac} is {rarp_table[mac]}" if mac in rarp_table else "MAC Address not found")

if __name__ == '__main__':
    print("1. ARP Simulation\n2. RARP Simulation")
    choice = int(input("Enter your choice: "))
    (arp if choice == 1 else rarp)(input("Enter " + ("IP" if choice == 1 else "MAC") + " Address: ")) if choice in [1, 2] else print("Invalid Choice")
