def gcd(a,b):
    while b:
        a,b=b,a%b
    return a
def is__prime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
def modinv(a,m):
    for x in range(1,m):
        if (a*x)%m==1:
            return x
        
def generate_key(p,q):
    if not (is__prime(p) and is__prime(q)):
        raise ValueError("enter prime number")
    n=p*q
    phi=(p-1)*(q-1)
    e=17
    while gcd(e,phi)!=1:
        e+=2
    d=modinv(e,phi)
    return ((e,n),(d,n))
def encryption(msg,public_key):
    e,n=public_key
    cipher=[pow(ord(ch),e,n) for ch in msg]
    return cipher
def decryption(cipher,private_key):
    d,n=private_key
    msg=''.join([chr(pow(c,d,n)) for c in cipher])
    return msg

p=61
q=53
public_key,private_key=generate_key(p,q)

message = "HELLO"
print("Original Message:", message)

cipher = encryption(message, public_key)
print("Encrypted:", cipher)

decrypted = decryption(cipher, private_key)
print("Decrypted:", decrypted)