import hashlib

text = input().encode()
hash_input = input()
hash_val = hashlib.sha256(text).hexdigest()
print("Valid" if hash_val == hash_input else "Tampered")