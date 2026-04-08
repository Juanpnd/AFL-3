import hashlib

target = "0110b96270248f746ecca06f1ce09746"

with open("pinlist.txt") as f:
    for line in f:
        pin = line.strip()
        if hashlib.md5(pin.encode()).hexdigest() == target:
            print("PIN ditemukan:", pin)
            break