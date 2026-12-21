correct = "admin123"
attempts = 0
while attempts < 3:
    pwd = input()
    if pwd == correct:
        print("Access Granted")
        break
    else:
        attempts += 1
else:
    print("Account Locked")