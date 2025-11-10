#common function used in DES encryption

#function for permutation by giving the table
def permute(block, table):
    return ''.join(block[i - 1] for i in table)

#xor port where pairs are 0 and odds return 1
def xor(a, b):
    return ''.join('0' if x == y else '1' for x, y in zip(a, b))

#making sure that the text is mod 8  = 0
def pad(text):
    pad_len = 8 - (len(text) % 8)
    return text + chr(pad_len) * pad_len

#undoing the pad
def unpad(text):
    pad_len = ord(text[-1])
    return text[:-pad_len]

#Utilities for converting between text and bits
def string_to_bits(text):
    return ''.join(f"{ord(c):08b}" for c in text)

def bits_to_string(bits):
    return ''.join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8))