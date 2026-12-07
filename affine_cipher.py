"""
AFFINE CIPHER (same formulas as the TA's affine_cipher.py)
Encryption: c = (a*p + b) mod 26     Decryption: p = a_inv * (c - b) mod 26
"""

from math import gcd


# ============================================================
#  AFFINE   (c = (a*p + b) mod 26      p = a_inv * (c - b) mod 26)
# ============================================================
def affine_encrypt(text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a must be coprime with 26 "
                         "(1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25)")
    result = []
    steps = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            p = ord(ch) - base                  # letter -> number 0-25
            c = (a * p + b) % 26                # the encryption formula
            result.append(chr(c + base))
            steps.append({"plain": ch, "p": p, "a*p + b": a * p + b,
                          "mod 26 = c": c, "cipher": chr(c + base)})
        else:
            result.append(ch)
    return ''.join(result), steps


def affine_decrypt(text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a must be coprime with 26 "
                         "(1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25)")
    a_inv = pow(a, -1, 26)                      # modular inverse of a
    result = []
    steps = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            c = ord(ch) - base
            p = (a_inv * (c - b)) % 26          # the decryption formula
            result.append(chr(p + base))
            steps.append({"cipher": ch, "c": c, "a_inv": a_inv,
                          "a_inv*(c - b)": a_inv * (c - b),
                          "mod 26 = p": p, "plain": chr(p + base)})
        else:
            result.append(ch)
    return ''.join(result), steps


if __name__ == '__main__':
    e, _ = affine_encrypt('Hello', 5, 8)
    print(e, '|', affine_decrypt(e, 5, 8)[0])
