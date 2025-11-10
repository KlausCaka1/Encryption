import random
import time
from math import gcd


# Valid 'a' values: must be coprime with 26
valid_a = [x for x in range(1, 26) if gcd(x, 26) == 1]
a = random.choice(valid_a)
b = random.randint(0, 25)
k = (a, b)


#find the a^-1 for our decipher key so we can find back the corresponding letter
def mod_inverse(a, m):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    raise ValueError(f"No modular inverse for a = {a}, m = {m}")

#in here we encrypt our code by using a nd b randomly generated
def affine_encrypt(text, a, b):
    result = ""
    #for each letter we transform it by using a and b
    for char in text:
        if char.isalpha() and char.isupper():
            # in here the character is transformed to his corresponding number so then we can make math with that
            # the reason we use 65 is that all letter that are lower case start from 65 to 97
            x = ord(char) - 65
            result += chr((a * x + b) % 26 + 65)
        elif char.isalpha() and char.islower():
            # in here the character is transformed to his corresponding number so then we can make math with that
            # the reason we use 65 is that all letter that are lower case start from 65 to 97
            x = ord(char) - 97
            result += chr((a * x + b) % 26 + 97)
        else:
            result += char
    creat_file("affine_crypt_text.csv", result)
    return result

def affine_decrypt(cipher, a, b):
    a_inv = mod_inverse(a, 26)
    result = ""
    for char in cipher:
        if char.isalpha() and char.isupper():
            # in here the character is transformed to his corresponding number so then we can make math with that
            # the reason we use 65 is that all letter that are lower case start from 65 to 97
            y = ord(char) - 65
            result += chr((a_inv * (y - b)) % 26 + 65)
        elif char.isalpha() and char.islower():
            # in here the character is transformed to his corresponding number so then we can make math with that
            # the reason we use 65 is that all letter that are lower case start from 65 to 97
            y = ord(char) - 97
            result += chr((a_inv * (y - b)) % 26 + 97)
        else:
            result += char
    creat_file("affine_decrypt_text.csv", result)

    return result

#in here we useing the brute force without knowing our key the number of rounds in here can be 26! if we have the worst case
def brute_force_affine(ciphertext, original_plaintext):
    # we also need to always look for gcd is 1 if not then we know that what we are doing is not valid
    valid_a = [x for x in range(1, 26) if gcd(x, 26) == 1]
    for a_try in valid_a:
        for b_try in range(26):
            try:
                decrypted = affine_decrypt(ciphertext, a_try, b_try)
                if decrypted == original_plaintext:
                    creat_file("affine_brute_force_decrypt_text.csv", decrypted)
                    return (a_try, b_try), decrypted
            except:
                continue
    return None, "", -1

def read_message():
    with open("dum-text.txt", 'r', encoding='utf-8') as file:
        text = file.read()
        return text

def creat_file(filename, text):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(text)


if __name__ == "__main__":
    print("KLAUS CAKA")
    start_time = time.time()
    plaintext = read_message()
    print("PLAINTEXT:", plaintext)
    ciphertext = affine_encrypt(plaintext, a, b)
    decrypted = affine_decrypt(ciphertext, a, b)
    brute_force_text = brute_force_affine(ciphertext, plaintext)
    print(time.time() - start_time)