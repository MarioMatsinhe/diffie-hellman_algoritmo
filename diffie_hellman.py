
# diffie_hellman.py

import hashlib

# ------------------------
# calcular chave pública
# ------------------------

def generate_public_key(i, private_key, p):
    return pow(i, private_key, p)

# ----------------------------------
# calcular segredo compartilhado
# ----------------------------------

def generate_shared_secret(received_public, private_key, p):
    return pow(received_public, private_key, p)

# -----------------------------
# gerar chave AES 128 bits
# -----------------------------
def generate_aes_key(shared_secret):
    return hashlib.sha256(str(shared_secret).encode()).digest()[:16]