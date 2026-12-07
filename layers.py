"""
LAYERS: links the three cipher files together.
Encrypt runs layer 1, then layer 2, ...  Decrypt runs the LAST layer first.
"""
from vigenere_cipher import vigenere_encrypt, vigenere_decrypt
from affine_cipher import affine_encrypt, affine_decrypt
from hill_cipher import hill_encrypt, hill_decrypt, parse_matrix, clean_letters
from playfair_cipher import playfair_encrypt, playfair_decrypt, playfair_remove_fillers


# ---------------- run several ciphers one after the other ----------------
def check_layers(layers):
    """Hill and Playfair add padding letters (Z / X), which would break the next
    layer when decrypting. So: only ONE of them per stack, and Playfair must be layer 1."""
    names = [n for n, _ in layers]
    if names.count("Hill") + names.count("Playfair") > 1:
        raise ValueError("Use only one of Hill / Playfair in a stack "
                         "(they add padding letters that break the other layers).")
    if "Playfair" in names and names[0] != "Playfair":
        raise ValueError("Playfair must be Layer 1 (it adds filler letters).")


def apply_layers(text, layers, encrypt=True):
    """
    layers = [("Vigenere", {"key": "KEY"}), ("Hill", {"matrix": "6 24 1; 13 16 10; 20 17 15"}), ...]
    Encrypt: layer 1, then layer 2, ...   Decrypt: the LAST layer first.
    Returns (final_text, log) where log has the text + steps after each layer.
    """
    check_layers(layers)
    log = []
    order = layers if encrypt else list(reversed(layers))
    for number, (name, p) in enumerate(order, start=1):
        if name == "Vigenere":
            f = vigenere_encrypt if encrypt else vigenere_decrypt
            text, steps = f(text, p["key"])
            extra = None
        elif name == "Affine":
            f = affine_encrypt if encrypt else affine_decrypt
            text, steps = f(text, p["a"], p["b"])
            extra = None
        elif name == "Hill":
            f = hill_encrypt if encrypt else hill_decrypt
            text, steps = f(text, parse_matrix(p["matrix"]))
            extra = None
        elif name == "Playfair":
            f = playfair_encrypt if encrypt else playfair_decrypt
            text, steps, extra = f(text, p["key"])
        else:
            raise ValueError("Unknown cipher: " + name)
        log.append({"layer": number, "cipher": name, "output": text,
                    "steps": steps, "matrix": extra})
    return text, log
