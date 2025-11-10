#Here we are creating each round for each key we are gone do

#first permutation
PC1 = [57,49,41,33,25,17,9,
       1,58,50,42,34,26,18,
       10,2,59,51,43,35,27,
       19,11,3,60,52,44,36,
       63,55,47,39,31,23,15,
       7,62,54,46,38,30,22,
       14,6,61,53,45,37,29,
       21,13,5,28,20,12,4]

#final permmutation
PC2 = [14,17,11,24,1,5,
       3,28,15,6,21,10,
       23,19,12,4,26,8,
       16,7,27,20,13,2,
       41,52,31,37,47,55,
       30,40,51,45,33,48,
       44,49,39,56,34,53,
       46,42,50,36,29,32]

#shifts 1 for rounds 1,2,9,12 also last and others are 2
SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2,
          1, 2, 2, 2, 2, 2, 2, 1]

def permute(block, table):
    return ''.join(block[i - 1] for i in table)


def shift_left(key, shift):
    return key[shift:] + key[:shift]


#generate key for each round
def generate_round_keys(key_64bit):
    key = permute(key_64bit, PC1)
    left, right = key[:28], key[28:]
    round_keys = []
    for shift in SHIFTS:
        left = shift_left(left, shift)
        right = shift_left(right, shift)
        round_keys.append(permute(left + right, PC2))
    return round_keys
