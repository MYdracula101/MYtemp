blacklist = ['192.168.1.10', '10.0.0.5']
ip = input()
print("Blocked" if ip in blacklist else "Allowed")