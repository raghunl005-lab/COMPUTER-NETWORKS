text=input("ENTER A MESSAGE:")
key=int(input("Enter the key:"))
encrypted=""
for ch in text:
    encrypted=encrypted+chr(ord(ch)+key)
print("Encrypted value:",encrypted)
decrypted=""
for ch in encrypted:
    decrypted=decrypted+chr(ord(ch)-key)
print("Decrypted value:",decrypted)


