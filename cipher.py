import random
import string

Symbols = " " + string.punctuation + string.digits + string.ascii_letters

value = list(Symbols)
key = value.copy()

random.shuffle(key)

original = input("Enter the text to Cipher:")
cipher = ""

#ENCRYPTION
for letter in original:
    index = value.index(letter)
    cipher += key[index]

print(f"original message: {original}")
print(f"cipher message: {cipher}")

#DECRYPTION

decrypted_message = input("Enter the  message to Decipher:")
decipher = ""

for letter in decrypted_message:
    index = key.index(letter)
    decipher += value[index]

print(f"Decrypted_message :{decipher}")