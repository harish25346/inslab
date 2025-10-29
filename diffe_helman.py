import random

# Step 1: Publicly shared values
p = 23   # Prime number
g = 5    # Primitive root modulo p

print("---- Diffie-Hellman Key Exchange ----\n")
print(f"Publicly shared values:\np = {p}, g = {g}\n")

# Step 2: Alice chooses her private key (a)
a = random.randint(1, p-1)
A = pow(g, a, p)   # A = g^a mod p
print(f"Alice's private key: {a}")
print(f"Alice's public key: {A}\n")

# Step 3: Bob chooses his private key (b)
b = random.randint(1, p-1)
B = pow(g, b, p)   # B = g^b mod p
print(f"Bob's private key: {b}")
print(f"Bob's public key: {B}\n")

# Step 4: Exchange public keys (A and B)
# (In real life, these would be sent over a network)

# Step 5: Compute shared secret on both sides
shared_secret_Alice = pow(B, a, p)  # (B^a mod p)
shared_secret_Bob   = pow(A, b, p)  # (A^b mod p)

print(f"Alice's computed shared secret: {shared_secret_Alice}")
print(f"Bob's computed shared secret:   {shared_secret_Bob}\n")

# Step 6: Verify that both keys match
if shared_secret_Alice == shared_secret_Bob:
    print("✅ Secure shared key established successfully!")
    print(f"Shared Secret Key: {shared_secret_Alice}")
else:
    print("❌ Key mismatch! Something went wrong.")
