from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto import Random

random_generator = Random.new().read
key = RSA.generate(1024, random_generator)
publickey = key.publickey()

cipher = PKCS1_OAEP.new(publickey)
message = input('Enter message to encrypt: ')

encrypted = cipher.encrypt(message.encode('ascii'))
print('encrypted message:', encrypted)

with open('encryption.txt', 'wb') as f:
    f.write(encrypted)

cipher_decrypt = PKCS1_OAEP.new(key)
with open('encryption.txt', 'rb') as f:
    encrypted_from_file = f.read()

decrypted = cipher_decrypt.decrypt(encrypted_from_file).decode('ascii')
print('decrypted message:', decrypted)

f = open ('encryption.txt', 'w')
f.write(str(message))
f.write(str(decrypted))
f.close()