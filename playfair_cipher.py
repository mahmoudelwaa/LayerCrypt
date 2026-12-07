"""
PLAYFAIR CIPHER (functions from the TA's playfair-encrypt.py, decryption added)
"""


# ============================================================
#  PLAYFAIR   (functions from the TA's playfair-encrypt.py)
# ============================================================
def toLowerCase(text):
    return text.lower()


def removeSpaces(text):
    return text.replace(" ", "")


def FillerLetter(text):
    """Put 'x' between two equal letters of a pair (TA's idea).
    Small fix: if the equal letters are 'x' themselves we use 'z',
    otherwise the TA's version would loop forever on 'xx'."""
    text = list(text)
    i = 0
    while i < len(text) - 1:
        if text[i] == text[i + 1]:
            text.insert(i + 1, 'z' if text[i] == 'x' else 'x')
        i += 2
    return ''.join(text)


def generateDigraphs(text):
    pairs = [text[i:i + 2] for i in range(0, len(text), 2)]
    if pairs and len(pairs[-1]) == 1:
        pairs[-1] += 'z' if pairs[-1] != 'z' else 'x'    # pad an odd last letter
    return pairs


def generateKeyTable(key):
    key = removeSpaces(toLowerCase(key)).replace('j', 'i')
    key = ''.join(ch for ch in key if ch.isalpha() and ch.isascii())
    alphabet = "abcdefghiklmnopqrstuvwxyz"        # no 'j' (I and J share a cell)
    key += alphabet
    key = "".join(dict.fromkeys(key))             # fromkeys() removes duplicates
    matrix = [key[i:i + 5] for i in range(0, 25, 5)]
    return matrix


def search(mat, element):
    for i in range(5):
        for j in range(5):
            if mat[i][j] == element:
                return i, j


def encrypt_RowRule(matr, e1r, e1c, e2r, e2c):
    char1 = matr[e1r][0] if e1c == 4 else matr[e1r][e1c + 1]
    char2 = matr[e2r][0] if e2c == 4 else matr[e2r][e2c + 1]
    return char1, char2


def encrypt_ColumnRule(matr, e1r, e1c, e2r, e2c):
    char1 = matr[0][e1c] if e1r == 4 else matr[e1r + 1][e1c]
    char2 = matr[0][e2c] if e2r == 4 else matr[e2r + 1][e2c]
    return char1, char2


def encrypt_RectangleRule(matr, e1r, e1c, e2r, e2c):
    return matr[e1r][e2c], matr[e2r][e1c]


# Decryption rules: same idea, but move LEFT / UP.
def decrypt_RowRule(matr, e1r, e1c, e2r, e2c):
    return matr[e1r][e1c - 1], matr[e2r][e2c - 1]       # index -1 wraps to the last column


def decrypt_ColumnRule(matr, e1r, e1c, e2r, e2c):
    return matr[e1r - 1][e1c], matr[e2r - 1][e2c]


def _playfair_pairs(Matrix, pairList, encrypt):
    out = []
    steps = []
    for pair in pairList:
        r1, c1 = search(Matrix, pair[0])
        r2, c2 = search(Matrix, pair[1])
        if r1 == r2:
            rule = "same row"
            a, b = (encrypt_RowRule if encrypt else decrypt_RowRule)(Matrix, r1, c1, r2, c2)
        elif c1 == c2:
            rule = "same column"
            a, b = (encrypt_ColumnRule if encrypt else decrypt_ColumnRule)(Matrix, r1, c1, r2, c2)
        else:
            rule = "rectangle"
            a, b = encrypt_RectangleRule(Matrix, r1, c1, r2, c2)
        out.append(a + b)
        steps.append({"pair": pair.upper(), "positions": "(%d,%d) (%d,%d)" % (r1, c1, r2, c2),
                      "rule": rule, "result": (a + b).upper()})
    return out, steps


def playfair_prepare(text):
    t = removeSpaces(toLowerCase(text)).replace('j', 'i')
    return ''.join(ch for ch in t if ch.isalpha() and ch.isascii())


def playfair_encrypt(text, key):
    Matrix = generateKeyTable(key)
    text_Plain = playfair_prepare(text)
    if not text_Plain:
        return "", [], Matrix
    text_Plain = FillerLetter(text_Plain)
    PlainTextList = generateDigraphs(text_Plain)
    CipherList, steps = _playfair_pairs(Matrix, PlainTextList, True)
    return ''.join(CipherList).upper(), steps, Matrix


def playfair_decrypt(text, key):
    Matrix = generateKeyTable(key)
    text_Cipher = playfair_prepare(text)
    if len(text_Cipher) % 2 != 0:
        raise ValueError("Playfair ciphertext length must be even.")
    pairs = [text_Cipher[i:i + 2] for i in range(0, len(text_Cipher), 2)]
    PlainList, steps = _playfair_pairs(Matrix, pairs, False)
    return ''.join(PlainList).upper(), steps, Matrix


def playfair_remove_fillers(text):
    """Best-effort clean: drop an 'X' between two equal letters and a final 'Z'/'X' pad."""
    t = text.upper()
    out = ''
    for i, ch in enumerate(t):
        if ch in 'XZ' and 0 < i < len(t) - 1 and t[i - 1] == t[i + 1]:
            continue
        out += ch
    if out and out[-1] in 'XZ':
        out = out[:-1]
    return out


if __name__ == '__main__':
    e, _, _ = playfair_encrypt('instruments', 'Monarchy')
    print(e, '|', playfair_decrypt(e, 'Monarchy')[0])
