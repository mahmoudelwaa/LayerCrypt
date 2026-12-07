"""
VIGENERE CIPHER (same formulas as the TA's vigenere_cipher.py)
Encryption: c = (p + k) mod 26     Decryption: p = (c - k) mod 26
Each function also returns the calculation steps for the Streamlit app.
"""


# ============================================================
#  VIGENERE   (c = (p + k) mod 26      p = (c - k) mod 26)
# ============================================================
def vigenere_encrypt(text, keyword):
    shifts = [ord(c) - ord('A') for c in keyword.upper() if c.isalpha()]
    if not shifts:
        raise ValueError("Vigenere key must contain letters.")
    result = []
    steps = []
    key_index = 0                                # position in the key

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            p = ord(ch) - base                   # letter -> number 0-25
            k = shifts[key_index % len(shifts)]  # current key shift
            c = (p + k) % 26                     # the encryption formula
            result.append(chr(c + base))         # number -> letter
            steps.append({"plain": ch, "key letter": chr(k + 65), "k": k, "p": p,
                          "p + k": p + k, "(p + k) mod 26": c, "cipher": chr(c + base)})
            key_index += 1                       # advance key on letters only
        else:
            result.append(ch)                    # keep spaces/punctuation
    return ''.join(result), steps


def vigenere_decrypt(text, keyword):
    shifts = [ord(c) - ord('A') for c in keyword.upper() if c.isalpha()]
    if not shifts:
        raise ValueError("Vigenere key must contain letters.")
    result = []
    steps = []
    key_index = 0

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            c = ord(ch) - base                   # letter -> number 0-25
            k = shifts[key_index % len(shifts)]
            p = (c - k) % 26                     # the decryption formula
            result.append(chr(p + base))
            steps.append({"cipher": ch, "key letter": chr(k + 65), "k": k, "c": c,
                          "c - k": c - k, "(c - k) mod 26": p, "plain": chr(p + base)})
            key_index += 1
        else:
            result.append(ch)
    return ''.join(result), steps


if __name__ == '__main__':
    e, _ = vigenere_encrypt('We are discovered SAVE YOURSELF', 'Key')
    print(e, '|', vigenere_decrypt(e, 'Key')[0])
