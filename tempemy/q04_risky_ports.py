ports = [21, 22, 23, 80, 3389]
risky = [21, 23, 3389]
for p in ports:
    if p in risky:
        print(f"Port {p} is risky")