import sys, os, hashlib, base64, getpass
def derive_key(pwd, salt, length):
    key = b""
    counter = 0
    while len(key) < length:
        key += hashlib.pbkdf2_hmac("sha256", pwd.encode(), salt + counter.to_bytes(4, "big"), 100000)
        counter += 1
    return key[:length]
action, fname = sys.argv[1], sys.argv[2]
pwd = input("Password: ")
if action == "lock":
    data = open(fname, "rb").read()
    salt = os.urandom(16)
    key = derive_key(pwd, salt, len(data))
    enc = bytes(a ^ b for a, b in zip(data, key))
    open(fname + ".enc", "wb").write(base64.b64encode(salt + enc))
    print("Locked -> " + fname + ".enc")
elif action == "unlock":
    raw = base64.b64decode(open(fname, "rb").read())
    salt, enc = raw[:16], raw[16:]
    key = derive_key(pwd, salt, len(enc))
    dec = bytes(a ^ b for a, b in zip(enc, key))
    out = fname.replace(".enc", "") + ".unlocked"
    open(out, "wb").write(dec)
    print("Unlocked -> " + out)
