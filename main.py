
from utils import is_prime
from diffie_hellman import generate_public_key, generate_shared_secret, generate_aes_key

# Alice digita número inteiro (i)

while True:
    try:
        i = int(input("Alice - Insira um número inteiro (i): "))
        break
    except ValueError:
        print("Valor inválido. Insira um número inteiro.")

# Alice insere número primo (p)

while True:
    try:
        p = int(input("Alice - Insira um número primo (p): "))
        if is_prime(p):
            break
        else:
            print("O número não é primo. Tente novamente.")
    except ValueError:
        print("Valor inválido. Insira um número inteiro.")

print("\nAlice partilha os valores públicos com Bob:")
print("i =", i)
print("p =", p)

# Alice digita chave secreta

while True:
    try:
        alice_private = int(input("\nAlice - Digite sua chave secreta: "))
        break
    except ValueError:
        print("Digite um número inteiro.")

# Bob digita chave secreta

while True:
    try:
        bob_private = int(input("Bob - Digite sua chave secreta: "))
        break
    except ValueError:
        print("Digite um número inteiro.")

print("\nChaves privadas registradas:")
print("Alice privada:", alice_private)
print("Bob privada:", bob_private)

# -----------------------------
# Calcular chaves públicas
# -----------------------------

alice_public = generate_public_key(i, alice_private, p)
bob_public = generate_public_key(i, bob_private, p)

print("\nChaves públicas calculadas:")
print("Alice envia para Bob:", alice_public)
print("Bob envia para Alice:", bob_public)

# -----------------------------
# Calcular segredo compartilhado
# -----------------------------

alice_shared = generate_shared_secret(bob_public, alice_private, p)
bob_shared = generate_shared_secret(alice_public, bob_private, p)

print("\nSegredo compartilhado:")
print("Alice calcula:", alice_shared)
print("Bob calcula:", bob_shared)

# -----------------------------
# Gerar chave AES 128 bits
# -----------------------------

aes_key = generate_aes_key(alice_shared)

print("\nChave AES compartilhada (128 bits):")
print(aes_key)