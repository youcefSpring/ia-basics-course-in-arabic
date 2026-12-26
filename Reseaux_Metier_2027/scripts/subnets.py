# Split 192.168.10.0/24 for four departments (VLSM)
import ipaddress
needs = [("Students", 100), ("Teachers", 50),
         ("Admin", 25), ("Link", 2)]
free = ipaddress.ip_network("192.168.10.0/24")
start = int(free.network_address)
for name, hosts in needs:
    prefix = 32
    while 2 ** (32 - prefix) - 2 < hosts:
        prefix -= 1
    net = ipaddress.ip_network((start, prefix))
    print(f"{name:9}{net}")
    start += net.num_addresses
