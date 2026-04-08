import hashlib

target = "0110b96270248f746ecca06f1ce09746"

for i in range(1000000):
    pin = f"{i:06d}"
    if hashlib.md5(pin.encode()).hexdigest() == target:
        print("PIN ditemukan:", pin)
        break