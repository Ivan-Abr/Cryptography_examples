import rsa

message = input("Enter your message: ")
pubkey, privkey = rsa.newkeys(1024)
encrypt = rsa.encrypt(message.encode('ascii'), pubkey)
print(f'Encrypted message: {encrypt}')
decrypt = rsa.decrypt(encrypt, privkey)
print(f'Decrypted message: {decrypt.decode("ascii")}')
