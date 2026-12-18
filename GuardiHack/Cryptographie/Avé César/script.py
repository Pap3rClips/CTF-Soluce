cipher = "TU{o13a_w0h3_pe4px3e}"

rot = 13
clear = ""
for c in cipher:
    if 'a' <= c <= 'z':
        clear += chr(((ord(c) - ord('a')) - rot) % 26 + ord('a'))
    elif 'A' <= c <= 'Z':
        clear += chr(((ord(c) - ord('A')) - rot) % 26 + ord('A'))
    else:
        clear += c

print(clear)