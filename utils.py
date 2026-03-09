
# utils.py

import math
import secrets

# -----------------------
# verificar se é primo
# -----------------------

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

# ------------------------------------
# gerar chave privada PRNG 128 bits
# ------------------------------------

def generate_private_key():
    return secrets.randbits(128)