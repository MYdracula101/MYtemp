email = input().lower()
keywords = ['verify', 'login', 'update']
if any(k in email for k in keywords):
    print("Suspicious Email")
else:
    print("Safe Email")