import re

username = input()
if re.fullmatch(r'[A-Za-z0-9]{5,12}', username):
    print("Valid Username")
else:
    print("Invalid Username")