def vigenere_encrypt(plaintext, key):
    plaintext = plaintext.upper()
    key = key.upper()

    ciphertext = ""
    key_index = 0

    for char in plaintext:
        P = ord(char) - 65
        K = ord(key[key_index % len(key)]) - 65
        C = (P + K) % 26
        ciphertext += chr(C + 65)
        key_index += 1

    return ciphertext

plaintext = "KRIPTO"
key = "KEY"
print("Ciphertext:", vigenere_encrypt(plaintext, key))
