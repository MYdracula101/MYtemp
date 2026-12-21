import ipaddress

ip = input()
addr = ipaddress.ip_address(ip)
print("Private" if addr.is_private else "Public")