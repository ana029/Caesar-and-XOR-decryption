# Solves the Caesar and XOR tasks
import base64
import string

def caesar_decrypt(text, shift):
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)

def caesar_bruteforce(text):
    results = []
    for s in range(26):
        results.append((s, caesar_decrypt(text, s)))
    return results

def xor_repeating(data_bytes, key_bytes):
    return bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(data_bytes)])

def main():
    # Step 1: decrypt "mznxpz"
    ct2 = "mznxpz"
    print(" Brute force Caesar for ct2")
    for shift, candidate in caesar_bruteforce(ct2):
        print(f"shift={shift:2}: {candidate}")
    print()
    # From inspection we get 'rescue' at shift=5
    caesar_decrypted = caesar_decrypt(ct2, 5)
    print("Decrypted ct2:", caesar_decrypted)

    # Step 2: anagram 'rescue' -> 'secure' (passphrase)
    passphrase = "secure"
    print("Recovered passphrase (anagram):", passphrase)
    print()

    # Step 3: XOR decryption
    b64 = "Jw0KBlIMAEUXHRdFKyoxVRENEgkPEBwCFkQ="
    ciphertext = base64.b64decode(b64)
    plaintext_bytes = xor_repeating(ciphertext, passphrase.encode('utf-8'))
    try:
        plaintext = plaintext_bytes.decode('utf-8')
    except UnicodeDecodeError:
        plaintext = plaintext_bytes
    print("XOR-decrypted plaintext:")
    print(plaintext)

if __name__ == "__main__":
    main()
