# Write the VLAN commands instead of typing them
vlans = {10: "STUDENTS", 20: "TEACHERS",
         30: "ADMIN"}
for number, name in vlans.items():
    print(f"vlan {number}")
    print(f" name {name}")
