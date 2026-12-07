"""
Multi-Layer Encryption Tool  (Streamlit)
Run:   pip install streamlit      (once, with internet)
       streamlit run app.py
Each cipher lives in its own file: vigenere_cipher.py, affine_cipher.py,
hill_cipher.py, playfair_cipher.py. This file only builds the interface.
"""
import pandas as pd
import streamlit as st
from layers import apply_layers
from playfair_cipher import playfair_remove_fillers

st.set_page_config(page_title="LayerCrypt", page_icon="🔐", layout="wide")
st.title("🔐 LayerCrypt")
st.caption("Vigenere, Affine, Hill and Playfair. Use one cipher, or stack several layers.")

CIPHERS = ["Vigenere", "Affine", "Hill", "Playfair"]
VALID_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]

# ---------------- sidebar: mode + layers ----------------
mode = st.sidebar.radio("Mode", ["Encrypt", "Decrypt"])
n_layers = st.sidebar.number_input("Number of layers", 1, 4, 1)
st.sidebar.info(
    "Encrypt runs layer 1, then layer 2, ...\n\n"
    "Decrypt runs the layers in reverse order, so use the SAME layers and keys.\n\n"
    "Hill and Playfair keep letters only (no spaces, J becomes I, padding letters are added).")

layers = []
for i in range(int(n_layers)):
    with st.sidebar.expander("Layer %d" % (i + 1), expanded=True):
        name = st.selectbox("Cipher", CIPHERS, index=min(i, 3), key="c%d" % i)
        if name == "Vigenere":
            params = {"key": st.text_input("Keyword", "KEY", key="v%d" % i)}
        elif name == "Affine":
            a = st.selectbox("a (coprime with 26)", VALID_A, index=2, key="a%d" % i)
            b = st.number_input("b", 0, 25, 8, key="b%d" % i)
            params = {"a": int(a), "b": int(b)}
        elif name == "Hill":
            params = {"matrix": st.text_area("Key matrix (rows separated by ;)",
                                             "6 24 1; 13 16 10; 20 17 15", key="h%d" % i)}
        else:
            params = {"key": st.text_input("Keyword", "MONARCHY", key="p%d" % i)}
        layers.append((name, params))


def show_log(log):
    for item in log:
        st.markdown("**Layer %d: %s**  ->  `%s`" % (item["layer"], item["cipher"], item["output"]))
        if item["matrix"]:
            st.text("Playfair 5x5 table:\n" + "\n".join("  ".join(r.upper()) for r in item["matrix"]))
        if item["steps"]:
            with st.expander("Calculation steps (layer %d, %s)" % (item["layer"], item["cipher"])):
                st.dataframe(pd.DataFrame(item["steps"]), width="stretch")


def run(text):
    try:
        return apply_layers(text, layers, encrypt=(mode == "Encrypt"))
    except Exception as e:
        st.error("Error: %s" % e)
        return None, None


text = st.text_area("Input text", "We are discovered SAVE YOURSELF", height=120)
if st.button(mode, type="primary"):
    out, log = run(text)
    if out is not None:
        st.success("Result")
        st.code(out)
        show_log(log)
        if mode == "Decrypt" and any(l[0] == "Playfair" for l in layers):
            st.caption("Playfair adds X between double letters and a pad letter at the end. "
                       "Cleaned guess: " + playfair_remove_fillers(out))
