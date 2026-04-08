import hashlib

target = "8d4c531eb4b0f54df72aa6839abbeaec"

for i in range(1000000):
    pin = f"{i:06d}"
    for salt in "0123456789":
        if hashlib.md5((salt + pin).encode()).hexdigest() == target:
            print("Salt:", salt)
            print("PIN:", pin)
            exit()