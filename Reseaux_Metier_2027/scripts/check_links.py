# Read a "show" result saved in a text file and list the ports that are down
text = """Gi1/0/1 up up
Gi1/0/2 down down
Gi1/0/3 up up
Gi1/0/4 down down"""
for line in text.splitlines():
    port, status, protocol = line.split()
    if status == "down":
        print("CHECK", port)
