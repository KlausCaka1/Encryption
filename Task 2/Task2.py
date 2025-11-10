import string
import random
from collections import Counter
from nltk.corpus import words
import time

# Load English dictionary
english_words = set(words.words())

# Trigram list (simplified) this is very important latter on cause will be used on the score we are gone give our text
common_trigrams = ["the", "and", "ing", "ent", "ion", "her", "for", "tha", "nth", "int", "ere", "tio", "ter", "est"]


def generate_random_key():
    letters = list(string.ascii_lowercase)
    shuffled = letters.copy()
    random.shuffle(shuffled)
    return dict(zip(letters, shuffled))


def encrypt(text, key):
    return ''.join(key.get(c, c) for c in text.lower())

#this is where we count each decrypt word and see how do they do with our order of frequency
def frequency_analysis(ciphertext):
    english_freq_order = "etaoinshrdlcumwfgypbvkjxqz"
    filtered_text = ''.join(filter(str.isalpha, ciphertext))
    cipher_freq = Counter(filtered_text)
    sorted_cipher_letters = [item[0] for item in cipher_freq.most_common()]
    guessed_key = {}
    # we create our key by the frequency we see so each letter that is most common is gone be used as our first letter on our key
    # in case our cipher letters are smaller than the order we're just going add them as the rest
    for i, letter in enumerate(sorted_cipher_letters):
        if i < len(english_freq_order):
            guessed_key[letter] = english_freq_order[i]
        else:
            guessed_key[letter] = letter
    return guessed_key


def decrypt(ciphertext, key):
    return ''.join(key.get(c, c) for c in ciphertext.lower())


# the score is basically using the array above by seeing how many times we find those words and for each time we
# increase the score the higher the score the better the key is
def score_decryption(text):
    score = 0
    for trigram in common_trigrams:
        score += text.count(trigram)
    words_in_text = text.split()
    score += sum(1 for word in words_in_text if word in english_words)
    return score


# Try swapping pairs in the key to improve decryption
# the swapping is done randomly but we change the ky only when we see a better performance
def refine_key(ciphertext, guessed_key, rounds=100):
    # Ensure key contains all 26 letters
    for c in string.ascii_lowercase:
        guessed_key.setdefault(c, c)

    current_key = guessed_key.copy()
    best_score = score_decryption(decrypt(ciphertext, current_key))

    #this is where we do the swap of values randomly, but we do this 100 times
    for _ in range(rounds):
        key_value1, key_value2 = random.sample(string.ascii_lowercase, 2)
        new_key = current_key.copy()
        value1, value2 = new_key[key_value1], new_key[key_value2]
        new_key[key_value1], new_key[key_value2] = value2, value1

        decrypted = decrypt(ciphertext, new_key)
        new_score = score_decryption(decrypted)

        if new_score > best_score:
            best_score = new_score
            current_key = new_key
    return current_key


def readfile(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read().lower()

    return text


# the function mainfor python
if __name__ == "__main__":
    file_path = 'dum-text.txt'
    # Example text
    sample_text = readfile(file_path)
    print("KLAUS CAKA")
    start_time = time.time()

    # Step 1: Encrypt
    original_key = generate_random_key()
    ciphertext = encrypt(sample_text, original_key)


    with open('monophyletic_cipher_text.csv', 'w', encoding='utf-8') as f:
        f.write(ciphertext)

    # this is our part when we try to find the text exatly how we had so we can read all of it and rule the world
    # Osscar is KING
    while True:
        guessed_key = frequency_analysis(ciphertext)

        # Step 3: Refine Key
        improved_key = refine_key(ciphertext, guessed_key, rounds=1000)

        # Step 4: Decrypt
        final_decryption = decrypt(ciphertext, improved_key)

        if final_decryption == sample_text:
            print(time.time() - start_time)
            break

    with open('monophyletic_decipher_text.csv', 'w', encoding='utf-8') as f:
        f.write(final_decryption)
