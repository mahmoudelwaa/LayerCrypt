# 🔐 LayerCrypt

A Streamlit app that stacks classical and block ciphers (Vigenere, Affine, Hill, Playfair) into multiple encryption layers, with step-by-step calculation tables for each layer.

> ⚠️ **Educational use only.** These classical ciphers are outdated and broken. Do not use this tool to protect real or sensitive data.

## Features

- Four ciphers: **Vigenere**, **Affine**, **Hill**, **Playfair**
- Use one cipher, or stack up to **4 layers**
- Decryption automatically runs the layers in reverse order
- Intermediate output after every layer
- Detailed calculation steps table for each layer, useful for learning how each cipher works

## Demo

<!-- Add a screenshot here: ![LayerCrypt screenshot](screenshot.png) -->

## Installation

```bash
git clone https://github.com/mahmoudelwaa/LayerCrypt.git
cd LayerCrypt
pip install streamlit pandas numpy
```

## Usage

```bash
streamlit run app.py
```

1. Choose **Encrypt** or **Decrypt** from the sidebar.
2. Choose the number of layers and set the cipher and key for each layer.
3. Enter your text and run.
4. To decrypt, use the **same layers and keys** that were used for encryption.

## Keys

| Cipher   | Key format                           | Example                      |
|----------|--------------------------------------|------------------------------|
| Vigenere | Keyword (letters)                    | `KEY`                        |
| Affine   | Two numbers, `a` coprime with 26 and `b` | `a = 5`, `b = 8`          |
| Hill     | Square matrix, rows separated by `;` | `6 24 1; 13 16 10; 20 17 15` |
| Playfair | Keyword (letters)                    | `MONARCHY`                   |

## Layer rules

Some ciphers change the text format, so stacking has a few restrictions:

- **Hill** and **Playfair** keep letters only (no spaces, `J` becomes `I`) and add padding letters.
- Use only **one** of Hill / Playfair in a stack.
- **Playfair** must be **Layer 1**.

## Project structure

```
LayerCrypt/
├── app.py               # Streamlit interface
├── layers.py            # Links the ciphers together (encrypt forward, decrypt in reverse)
├── vigenere_cipher.py   # Vigenere cipher
├── affine_cipher.py     # Affine cipher (c = a*p + b mod 26)
├── hill_cipher.py       # Hill cipher (matrix mod 26)
└── playfair_cipher.py   # Playfair cipher (5x5 table)
```

## Built with

Python, Streamlit, Pandas, NumPy