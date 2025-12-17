import random
import string

chars = "" + string.printable
chars = list(chars)
key = chars.copy()
random.shuffle(key)

#Encrypt
plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]

print(f"original text: {plain_text}")
print(f"cipher text: {cipher_text}")

#Decrypt
cipher_text = input("Enter a message to decrypt: ")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text += chars[index]

print(f"cipher text : {cipher_text}")
print(f"original text: {plain_text}")