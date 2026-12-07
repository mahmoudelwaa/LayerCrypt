"""
HILL CIPHER (based on the TA's hill_cipher.py, decryption added)
Encryption: C = K x P mod 26     Decryption: P = K_inverse x C mod 26
"""

import numpy as np
from math import gcd


# ============================================================
#  HILL   (C = K x P mod 26      P = K_inv x C mod 26)
# ============================================================
# Substitution dictionary for mapping letters to numbers (same as the TA's file)
substitution = {chr(65 + i): i for i in range(26)}
inverse_substitution = {value: key for key, value in substitution.items()}


def parse_matrix(text):
    """'6 24 1; 13 16 10; 20 17 15'  ->  numpy square matrix"""
    rows = [r for r in text.replace('\n', ';').split(';') if r.strip()]
    key_matrix = np.array([[int(x) for x in r.replace(',', ' ').split()] for r in rows])
    if key_matrix.ndim != 2 or key_matrix.shape[0] != key_matrix.shape[1]:
        raise ValueError("The Hill key must be a square matrix (2x2, 3x3, ...).")
    return key_matrix


def _det(m):
    """Exact integer determinant (Laplace expansion, fine for small matrices)."""
    n = len(m)
    if n == 1:
        return int(m[0][0])
    total = 0
    for j in range(n):
        minor = [[int(m[i][k]) for k in range(n) if k != j] for i in range(1, n)]
        total += (-1) ** j * int(m[0][j]) * _det(minor)
    return total


def matrix_inverse_mod26(key_matrix):
    """Inverse of the key matrix mod 26: K_inv = det_inv * adjugate(K) mod 26"""
    n = len(key_matrix)
    det = _det(key_matrix) % 26
    if gcd(det, 26) != 1:
        raise ValueError("This key matrix is not invertible mod 26 "
                         "(det = %d, it must be coprime with 26)." % det)
    det_inv = pow(det, -1, 26)
    if n == 1:
        return np.array([[det_inv]])
    inv = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(n):
            minor = [[int(key_matrix[r][c]) for c in range(n) if c != j]
                     for r in range(n) if r != i]
            cofactor = (-1) ** (i + j) * _det(minor)
            inv[j][i] = (det_inv * cofactor) % 26      # transpose = adjugate
    return inv


def clean_letters(text):
    """Hill/Playfair work on letters only: uppercase, no spaces/punctuation."""
    return ''.join(ch for ch in text.upper() if ch.isalpha() and ch.isascii())


def hill_encrypt(plain_text, key_matrix):
    matrix_inverse_mod26(key_matrix)            # raises if the key is bad
    plain_text = clean_letters(plain_text)      # uppercase + remove spaces

    # Pad the plain text if its length is not a multiple of the key matrix size
    if len(plain_text) % len(key_matrix) != 0:
        padding_length = len(key_matrix) - (len(plain_text) % len(key_matrix))
        plain_text += 'Z' * padding_length

    cipher_text = ''
    steps = []
    for i in range(0, len(plain_text), len(key_matrix)):
        block = plain_text[i:i + len(key_matrix)]
        block_vector = np.array([substitution[ch] for ch in block])
        product = np.dot(key_matrix, block_vector)
        encrypted_vector = product % 26
        encrypted_block = ''.join([inverse_substitution[int(num)] for num in encrypted_vector])
        cipher_text += encrypted_block
        steps.append({"block": block, "vector": str(block_vector.tolist()),
                      "K x vector": str(product.tolist()),
                      "mod 26": str(encrypted_vector.tolist()), "cipher": encrypted_block})
    return cipher_text, steps


def hill_decrypt(cipher_text, key_matrix):
    inv = matrix_inverse_mod26(key_matrix)
    cipher_text = clean_letters(cipher_text)
    n = len(key_matrix)
    if len(cipher_text) % n != 0:
        raise ValueError("Hill ciphertext length must be a multiple of %d." % n)
    plain_text = ''
    steps = []
    for i in range(0, len(cipher_text), n):
        block = cipher_text[i:i + n]
        block_vector = np.array([substitution[ch] for ch in block])
        product = np.dot(inv, block_vector)
        decrypted_vector = product % 26
        decrypted_block = ''.join([inverse_substitution[int(num)] for num in decrypted_vector])
        plain_text += decrypted_block
        steps.append({"block": block, "vector": str(block_vector.tolist()),
                      "K_inv x vector": str(product.tolist()),
                      "mod 26": str(decrypted_vector.tolist()), "plain": decrypted_block})
    return plain_text, steps


if __name__ == '__main__':
    K = parse_matrix('6 24 1; 13 16 10; 20 17 15')
    e, _ = hill_encrypt('HELLO WORLD', K)
    print(e, '|', hill_decrypt(e, K)[0])
