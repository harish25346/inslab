import random

# Public parameters
p = 467
q = 233
g = 2

# Step 1: Key generation
x = random.randint(1, q - 1)   # private key
y = pow(g, x, p)               # public key

print("=== DSA Digital Signature Demo ===")
print(f"Public parameters:\np = {p}, q = {q}, g = {g}")
print(f"Private key (x): {x}")
print(f"Public key (y): {y}\n")

# Step 2: Signing
message = "hello world"
H = sum(ord(c) for c in message) % q   # simple hash
k = random.randint(1, q - 1)
r = pow(g, k, p) % q

# modular inverse of k mod q
k_inv = pow(k, -1, q)

# ✅ fixed line
s = (k_inv * ((H + x * r) % q)) % q

print(f"Message: {message}")
print(f"Signature: (r={r}, s={s})\n")

# Step 3: Verification
w = pow(s, -1, q)
u1 = (H * w) % q
u2 = (r * w) % q
v = ((pow(g, u1, p) * pow(y, u2, p)) % p) % q

if v == r:
    print("✅ Signature is VALID!")
else:
    print("❌ Signature is INVALID!")
