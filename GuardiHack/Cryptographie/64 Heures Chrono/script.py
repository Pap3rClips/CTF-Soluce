import hashlib, base64

with open("message.txt", "rb") as f:
    data = f.read()

assert hashlib.sha256(data).hexdigest() == "bf96c0d584b2f8315713e493cd4e5a6f58c1bb2feb682d8386035e85d377375e", "Le message encoder à été alterer"

while True:
    try:
        data = base64.b64decode(data)
    except Exception:
        break

print(data.decode())