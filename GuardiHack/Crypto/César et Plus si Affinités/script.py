from pathlib import Path

cipher = Path(__file__).with_name("tablette_ciree.txt").read_text(encoding="utf-8")
shift = 1
plain = ""

for char in cipher:
    if "A" <= char <= "Z" or "a" <= char <= "z":
        base = ord("A") if char.isupper() else ord("a")
        plain += chr((ord(char) - base - shift) % 26 + base)
        shift += 1
    else:
        plain += char

print(plain)