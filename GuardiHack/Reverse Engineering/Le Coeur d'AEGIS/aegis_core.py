#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================
#  AEGIS CORE SYSTEM - INTERACTIVE TERMINAL
#  Copland OS Enterprise r.4051
#  TACHIBANA GENERAL LABORATORIES - 1988
#  "Close the world. Open the nEXt."
# ============================================

import sys, hashlib, base64, time

_=(lambda _0,_1:_0^_1)
__=(lambda _0:[_0[_x:_x+2]for _x in range(0,len(_0),2)])
___=(lambda _0:''.join([chr(int(_1,16))for _1 in _0]))
____=(lambda _0,_1:''.join([chr(_(ord(_2),_1))for _2 in _0]))

_LAYER = [0x50,0x72,0x33,0x73,0x33,0x6e,0x74,0x5f,0x44,0x34,0x79,
          0x5f,0x50,0x72,0x33,0x73,0x33,0x6e,0x74,0x5f,0x54,0x31,
          0x6d,0x33]

_WIRED_KEY = 0x00
_GATE = "".join([chr(c ^ _WIRED_KEY) for c in _LAYER])
_ENVELOPE = "GH{" + _GATE + "}"

_AUTH_DB = {
    "admin": "5f4dcc3b5aa765d61d8327deb882cf99",
    "iwakura": "a]V;e!k9$2mNx",
    "root": "63a9f0ea7bb98050796b649e85481845",
}

_NODE_MAP = {
    "status": "_cmd_status",
    "help": "_cmd_help",
    "scan": "_cmd_scan",
    "access": "_cmd_access",
    "memory": "_cmd_memory",
    "layer7": "_cmd_layer7",
    "exit": "_cmd_exit",
    "logout": "_cmd_exit",
    "knights": "_cmd_knights",
}

_SECTOR_DATA = {
    "70-A": "ONLINE  - Environmental Control",
    "70-B": "ONLINE  - Power Distribution",
    "70-C": "OFFLINE - Communications Array",
    "70-D": "ANOMALY - Unknown Signal Source",
    "70-E": "ONLINE  - Data Storage Vault",
    "70-F": "LOCKED  - [CLASSIFIED]",
}

_ACCESS_DENIED = False
_CURRENT_USER = None

class _MemoryFragment:
    """Fragments de memoire corrompus du systeme AEGIS."""
    _fragments = [
        base64.b64encode(b"Let's all love Lain.").decode(),
        base64.b64encode(b"The Wired is not the same as the real world.").decode(),
        base64.b64encode(b"Protocol 7 was never meant to be opened.").decode(),
        base64.b64encode(b"If you can hear this, you are already connected.").decode(),
        base64.b64encode(b"NAVI system compromise detected in Sector 70-D.").decode(),
    ]

    @staticmethod
    def recall(index):
        if 0 <= index < len(_MemoryFragment._fragments):
            return base64.b64decode(_MemoryFragment._fragments[index]).decode()
        return "[CORRUPTED MEMORY BLOCK]"

def _slow_print(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def _boot_sequence():
    print()
    _slow_print("=" * 60, 0.005)
    _slow_print("  AEGIS CORE SYSTEM v3.17", 0.03)
    _slow_print("  Copland OS Enterprise r.4051", 0.03)
    _slow_print("  TACHIBANA GENERAL LABORATORIES", 0.03)
    _slow_print("=" * 60, 0.005)
    print()
    _slow_print("  Present day...", 0.06)
    time.sleep(0.5)
    _slow_print("  Present time...", 0.06)
    time.sleep(0.5)
    _slow_print("  Ha ha ha ha ha...", 0.08)
    print()
    _slow_print("[BOOT] Initializing NAVI subsystem...", 0.02)
    _slow_print("[BOOT] Layer 01-06: OK", 0.02)
    _slow_print("[BOOT] Layer 07: RESTRICTED - Authentication required", 0.02)
    _slow_print("[BOOT] Sector 70 terminal ready.", 0.02)
    print()

def _authenticate():
    global _CURRENT_USER, _ACCESS_DENIED
    print("AEGIS requires authentication.")
    print()
    user = input("  Login: ").strip()
    passwd = input("  Password: ").strip()

    if user in _AUTH_DB:
        if user == "iwakura":
            # Le mot de passe d'Iwakura est en clair dans _AUTH_DB (indice)
            if passwd == _AUTH_DB["iwakura"]:
                _CURRENT_USER = user
                _ACCESS_DENIED = False
                print()
                _slow_print(f"[AUTH] Welcome back, {user}. You were missed.", 0.02)
                _slow_print("[AUTH] Clearance: LEVEL 7 - FULL ACCESS", 0.02)
                return True
        else:
            h = hashlib.md5(passwd.encode()).hexdigest()
            if h == _AUTH_DB[user]:
                _CURRENT_USER = user
                _ACCESS_DENIED = False
                print()
                _slow_print(f"[AUTH] User {user} authenticated.", 0.02)
                _slow_print("[AUTH] Clearance: LEVEL 3 - LIMITED ACCESS", 0.02)
                return True

    print()
    _slow_print("[AUTH] ACCESS DENIED.", 0.02)
    _ACCESS_DENIED = True
    _CURRENT_USER = user
    return False

def _cmd_help():
    print()
    print("  Available commands:")
    print("  -------------------")
    print("  status  - Display system status")
    print("  scan    - Scan Sector 70 subsectors")
    print("  access  - Request Layer 7 access")
    print("  memory  - Browse memory fragments")
    print("  layer7  - Connect to Layer 7 gateway")
    print("  knights - Query Knights division records")
    print("  exit    - Disconnect from terminal")
    print()

def _cmd_status():
    print()
    print("  AEGIS SYSTEM STATUS")
    print("  -------------------")
    print(f"  User: {_CURRENT_USER}")
    print(f"  Terminal: SECT70-14")
    print(f"  Uptime: 13,847 days (since 1988-09-01)")
    print(f"  NAVI subsystem: ACTIVE")
    print(f"  Layer 7: {'CONNECTED' if _CURRENT_USER == 'iwakura' else 'LOCKED'}")
    print(f"  Anomaly in 70-D: PERSISTENT")
    print()

def _cmd_scan():
    print()
    print("  SECTOR 70 SUBSECTOR SCAN")
    print("  ------------------------")
    for sector, status in _SECTOR_DATA.items():
        _slow_print(f"  [{sector}] {status}", 0.01)
    print()

def _cmd_access():
    if _CURRENT_USER != "iwakura":
        print()
        _slow_print("[SEC] Layer 7 access requires LEVEL 7 clearance.", 0.02)
        _slow_print("[SEC] Current user does not have sufficient privileges.", 0.02)
        _slow_print("[SEC] Hint: Only the original technician has full access.", 0.02)
        print()
    else:
        print()
        _slow_print("[SEC] Layer 7 access: GRANTED", 0.02)
        _slow_print("[SEC] Use 'layer7' command to connect.", 0.02)
        print()

def _cmd_memory():
    print()
    print("  MEMORY FRAGMENT BROWSER")
    print("  -----------------------")
    print("  Available fragments: 0-4")
    choice = input("  Select fragment index: ").strip()
    try:
        idx = int(choice)
        result = _MemoryFragment.recall(idx)
        print()
        _slow_print(f"  [MEMORY] {result}", 0.02)
    except (ValueError, IndexError):
        print("  [ERROR] Invalid fragment index.")
    print()

def _cmd_layer7():
    if _CURRENT_USER != "iwakura":
        print()
        _slow_print("[WIRED] Connection refused. Insufficient clearance.", 0.02)
        print()
        return

    print()
    _slow_print("[WIRED] Connecting to Layer 7 gateway...", 0.03)
    time.sleep(0.5)
    _slow_print("[WIRED] Handshake... OK", 0.02)
    _slow_print("[WIRED] Encryption: Protocol 7 (XOR/NULL)", 0.02)
    _slow_print("[WIRED] Channel open.", 0.02)
    print()
    _slow_print("  ================================", 0.01)
    _slow_print("  LAYER 7 - CLASSIFIED TERMINAL", 0.02)
    _slow_print("  ================================", 0.01)
    _slow_print(f"  {_ENVELOPE}", 0.04)
    _slow_print("  ================================", 0.01)
    print()
    _slow_print("[WIRED] No matter where you go, everyone is connected.", 0.03)
    print()

def _cmd_knights():
    print()
    _slow_print("[KNIGHTS] Querying Knights of Eastern Calculus division...", 0.02)
    time.sleep(0.3)
    print()
    print("  KNIGHTS DIVISION RECORDS")
    print("  ------------------------")
    print("  Status: DISBANDED (1989)")
    print("  Members: [REDACTED]")
    print("  Last operation: Protocol 7 breach investigation")
    print("  Final note: \"We found God. God was in the Wired.\"")
    print()

def _cmd_exit():
    print()
    _slow_print("[SYS] Disconnecting from AEGIS...", 0.02)
    _slow_print("[SYS] Close the world. Open the nEXt.", 0.03)
    print()
    sys.exit(0)

def main():
    _boot_sequence()

    level = 0
    while level < 3:
        authenticated = _authenticate()
        if authenticated:
            break
        level += 1
        if level < 3:
            print(f"  [{3 - level} attempt(s) remaining]")
            print()

    if not _CURRENT_USER or (level >= 3 and _ACCESS_DENIED):
        _slow_print("[SEC] Maximum authentication attempts exceeded.", 0.02)
        _slow_print("[SEC] Terminal locked. Contact system administrator.", 0.02)
        _slow_print("[SEC] ...but there is no one left to contact.", 0.03)
        sys.exit(1)

    print()
    _slow_print(f"AEGIS:/sector70/{_CURRENT_USER}$ Type 'help' for commands.", 0.02)
    print()

    while True:
        try:
            cmd = input(f"AEGIS:/sector70/{_CURRENT_USER}$ ").strip().lower()
            if cmd in _NODE_MAP:
                func = globals().get(_NODE_MAP[cmd])
                if func:
                    func()
                else:
                    print("  [ERROR] Command module not found.")
            elif cmd == "":
                continue
            else:
                print(f"  [ERROR] Unknown command: {cmd}")
                print("  Type 'help' for available commands.")
                print()
        except (KeyboardInterrupt, EOFError):
            print()
            _cmd_exit()

if __name__ == "__main__":
    main()
