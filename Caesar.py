def encrypt(s, n, a):
    result = ''
    for c in s:
        result += (a[a.index(c) + n % len(a)])
    return result

def decrypt(s, n, a):
    result = ''
    for c in s:
        result+= (a[a.index(c) - n % len(a)])
    return result

alphabet = "abcdefghijklmnopqrstuvwxyz"
n = 3
s = "aloha"
print("Original text: " + s)
encrypted_text = encrypt(s, n, alphabet)
print("Encrypted text: " + encrypted_text)
decrypted_text = decrypt(encrypted_text, n, alphabet)
print("Decrypted text: "+ decrypted_text)