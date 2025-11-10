from Cryptodome.Cipher import DES
from Cryptodome.Random import get_random_bytes
import base64

def readfile():
    with open("dum-text.txt", 'r', encoding='utf-8') as file:
        text = file.read().lower()

    return text.encode('utf-8')

# Prepare input
plaintext =  readfile() # Must be bytes
key = b'8bytekey'  # DES key must be 8 bytes
iv = get_random_bytes(8)  # IV must be 8 bytes for DES this will be used on the Openssl to see how one and the other dose the encryption

# Encrypt with CFB
cipher_encrypt = DES.new(key, DES.MODE_CFB, iv=iv)
ciphertext = cipher_encrypt.encrypt(plaintext)
with open('python-des.txt', 'w', encoding='utf-8') as f:
    f.write(ciphertext.decode('latin-1'))

# Decrypt with CFB
cipher_decrypt = DES.new(key, DES.MODE_CFB, iv=iv)
decrypted_text = cipher_decrypt.decrypt(ciphertext)

# Output
print("Key (hex):", key.hex())
print("IV (hex):", iv.hex())
print("Ciphertext (base64):", base64.b64encode(ciphertext).decode())
print("Decrypted text:", decrypted_text.decode())