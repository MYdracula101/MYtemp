message = input()
key = int(input())
encrypted = "".join(chr(ord(c) ^ key) for c in message)
print(encrypted)