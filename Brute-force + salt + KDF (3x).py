import hashlib

def md5(x):
    return hashlib.md5(x.encode()).hexdigest()

target = "b20f8b0405b88e2b0b50eb3356d34ba7"

for i in range(1000000):
    pin = f"{i:06d}"
    for salt in "0123456789":
        h0 = salt + pin
        h1 = md5(h0)
        h2 = md5(h1)
        h3 = md5(h2)

        if h3 == target:
            print("Salt:", salt)
            print("PIN:", pin)
            exit()