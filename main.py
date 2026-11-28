
#!/usr/bin/env python3
# ============================================================
# PLLISet 1.0 — GENESIS
# Original modular cyber environment
# SINGLE-FILE EDITION | Python 3.9+
# ============================================================

import os
import sys
import json
import time
import math
import random
import socket
import hashlib
import base64
import uuid
import platform
import datetime
import subprocess
import shutil
import secrets
import string
import re
from pathlib import Path

# ============================================================
# CONFIGURATION
# ============================================================

APP = "PLLISet"
VERSION = "1.0 GENESIS"
HOME = Path.home() / ".plliset"
VAULT = HOME / "vault"
MODULES = HOME / "modules"
CONFIG = HOME / "config.json"
HISTORY = HOME / "history.txt"

for folder in (HOME, VAULT, MODULES):
    folder.mkdir(parents=True, exist_ok=True)

DEFAULT_CONFIG = {
    "theme": "cyan",
    "animation": True,
    "show_clock": True,
    "username": "AURI",
    "boot_count": 0
}

# ============================================================
# COLOR ENGINE
# ============================================================

RESET = "\033[0m"

THEMES = {
    "cyan": {
        "main": "\033[96m",
        "secondary": "\033[36m",
        "accent": "\033[94m"
    },
    "green": {
        "main": "\033[92m",
        "secondary": "\033[32m",
        "accent": "\033[96m"
    },
    "purple": {
        "main": "\033[95m",
        "secondary": "\033[35m",
        "accent": "\033[96m"
    },
    "red": {
        "main": "\033[91m",
        "secondary": "\033[31m",
        "accent": "\033[93m"
    },
    "yellow": {
        "main": "\033[93m",
        "secondary": "\033[33m",
        "accent": "\033[97m"
    },
    "white": {
        "main": "\033[97m",
        "secondary": "\033[37m",
        "accent": "\033[96m"
    }
}

CONFIG_DATA = DEFAULT_CONFIG.copy()

def load_config():
    global CONFIG_DATA
    try:
        stored = json.loads(CONFIG.read_text())
        CONFIG_DATA.update(stored)
    except Exception:
        save_config()

def save_config():
    CONFIG.write_text(
        json.dumps(CONFIG_DATA, indent=4)
    )

load_config()

def paint(text, kind="main"):
    theme = THEMES.get(CONFIG_DATA["theme"], THEMES["cyan"])
    return theme.get(kind, theme["main"]) + str(text) + RESET

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def line(char="─", length=58):
    print(paint(char * length, "secondary"))

def slow(text, delay=0.012):
    if not CONFIG_DATA.get("animation", True):
        print(text)
        return
    for character in text:
        print(character, end="", flush=True)
        time.sleep(delay)
    print()

# ============================================================
# BOOT SYSTEM
# ============================================================

def banner():
    clear()
    print(paint(r"""
    ██████╗ ██╗     ██╗     ██╗███████╗███████╗████████╗
    ██╔══██╗██║     ██║     ██║██╔════╝██╔════╝╚══██╔══╝
    ██████╔╝██║     ██║     ██║███████╗█████╗     ██║
    ██╔═══╝ ██║     ██║     ██║╚════██║██╔══╝     ██║
    ██║     ███████╗███████╗██║███████║███████╗   ██║
    ╚═╝     ╚══════╝╚══════╝╚═╝╚══════╝╚══════╝   ╚═╝
    """))
    print(paint("             G E N E S I S  //  1.0", "accent"))
    line()

def boot():
    banner()
    slow("[CORE] Initializing PLLISet...")
    stages = [
        "Loading command engine",
        "Preparing local storage",
        "Checking configuration",
        "Loading cyber laboratory",
        "Initializing shell"
    ]

    for stage in stages:
        print(paint("[ OK ] ", "main") + stage)
        time.sleep(0.12 if CONFIG_DATA.get("animation") else 0)

    CONFIG_DATA["boot_count"] += 1
    save_config()

    print()
    slow("SYSTEM READY.")
    time.sleep(0.3)

# ============================================================
# GENERAL UTILITIES
# ============================================================

def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def uuid_command():
    print(uuid.uuid4())

def random_command(args):
    try:
        low = int(args[0]) if args else 1000
        high = int(args[1]) if len(args) > 1 else 999999
        if low > high:
            raise ValueError()
        print(random.randint(low, high))
    except ValueError:
        print("Usage: random [minimum] [maximum]")

def password_generator(args):
    try:
        length = int(args[0]) if args else 20
        if not 4 <= length <= 128:
            raise ValueError()
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
        print("Generated:", "".join(
            secrets.choice(alphabet) for _ in range(length)
        ))
    except ValueError:
        print("Length must be between 4 and 128.")

def clock():
    print(now())

def countdown(args):
    try:
        seconds = int(args[0])
        if not 0 <= seconds <= 3600:
            raise ValueError()
        for remaining in range(seconds, 0, -1):
            print(f"\rRemaining: {remaining:04d}s", end="", flush=True)
            time.sleep(1)
        print("\nFinished.")
    except (ValueError, IndexError):
        print("Usage: countdown SECONDS (maximum 3600)")

# ============================================================
# SYSTEM INFORMATION
# ============================================================

def system_info():
    line()
    print(paint("SYSTEM INFORMATION", "accent"))
    print("Platform       :", platform.platform())
    print("System         :", platform.system())
    print("Release        :", platform.release())
    print("Architecture   :", platform.machine())
    print("Processor      :", platform.processor() or "Unknown")
    print("Python         :", platform.python_version())
    print("Hostname       :", socket.gethostname())
    print("Home           :", str(Path.home()))
    print("Current folder :", os.getcwd())
    print("Boot count     :", CONFIG_DATA["boot_count"])
    line()

def storage_info():
    print(paint("STORAGE INFORMATION", "accent"))
    try:
        usage = shutil.disk_usage(str(Path.home()))
        total = usage.total / (1024 ** 3)
        used = usage.used / (1024 ** 3)
        free = usage.free / (1024 ** 3)
        print(f"Total: {total:.2f} GB")
        print(f"Used : {used:.2f} GB")
        print(f"Free : {free:.2f} GB")
    except Exception as error:
        print("Unavailable:", error)

def environment_info():
    print(paint("ENVIRONMENT", "accent"))
    for key in ("PREFIX", "HOME", "LANG", "SHELL", "TERM"):
        print(f"{key:12}: {os.environ.get(key, 'Not set')}")

# ============================================================
# NETWORK DIAGNOSTICS
# ============================================================

def network_info():
    print(paint("NETWORK INFORMATION", "accent"))
    try:
        hostname = socket.gethostname()
        print("Hostname:", hostname)
        for item in sorted({
            result[4][0]
            for result in socket.getaddrinfo(hostname, None)
        }):
            print("Address :", item)
    except Exception as error:
        print("Unavailable:", error)

def dns_lookup(args):
    if not args:
        print("Usage: dns DOMAIN")
        return
    host = args[0]
    try:
        print("Resolving:", host)
        for result in socket.getaddrinfo(host, None):
            print(result[4][0])
    except socket.gaierror:
        print("DNS lookup failed.")

def ping(args):
    if not args:
        print("Usage: ping HOST")
        return

    host = args[0]
    if not re.fullmatch(r"[a-zA-Z0-9.-]+", host):
        print("Invalid hostname.")
        return

    command = ["ping", "-c", "3", "-W", "2", host]
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10
        )
        print(result.stdout or result.stderr or "No output.")
    except Exception as error:
        print("Ping unavailable:", error)

# ============================================================
# CYBER LAB
# ============================================================

def hash_lab(args):
    if not args:
        print("Usage: hash TEXT")
        return

    value = " ".join(args).encode()

    print(paint("HASH LABORATORY", "accent"))
    for algorithm in ("md5", "sha1", "sha256", "sha512"):
        digest = hashlib.new(algorithm, value).hexdigest()
        print(f"{algorithm.upper():8}: {digest}")

def file_hash(args):
    if not args:
        print("Usage: filehash PATH")
        return

    path = Path(args[0]).expanduser()
    if not path.is_file():
        print("File not found.")
        return

    digest = hashlib.sha256()
    try:
        with path.open("rb") as file:
            for chunk in iter(lambda: file.read(65536), b""):
                digest.update(chunk)
        print("SHA256:", digest.hexdigest())
    except OSError as error:
        print("Read error:", error)

def encode(args):
    if not args:
        print("Usage: encode TEXT")
        return
    print(base64.b64encode(
        " ".join(args).encode()
    ).decode())

def decode(args):
    if not args:
        print("Usage: decode BASE64")
        return
    try:
        print(base64.b64decode(
            " ".join(args), validate=True
        ).decode())
    except Exception:
        print("Invalid Base64 data.")

def caesar(args):
    if len(args) < 2:
        print("Usage: caesar SHIFT TEXT")
        return

    try:
        shift = int(args[0]) % 26
    except ValueError:
        print("Shift must be numeric.")
        return

    result = []
    for char in " ".join(args[1:]):
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result.append(
                chr((ord(char) - base + shift) % 26 + base)
            )
        else:
            result.append(char)

    print("".join(result))

# ============================================================
# VAULT
# ============================================================

def safe_name(name):
    return "".join(
        char for char in name
        if char.isalnum() or char in "._-"
    )

def vault_list():
    files = sorted(VAULT.iterdir())
    if not files:
        print("Vault is empty.")
        return

    for item in files:
        if item.is_file():
            print("  [FILE]", item.name)

def vault_save(args):
    if len(args) < 2:
        print("Usage: vault-save NAME TEXT")
        return

    name = safe_name(args[0])
    if not name:
        print("Invalid name.")
        return

    path = VAULT / name
    path.write_text(" ".join(args[1:]), encoding="utf-8")
    print(paint("Saved:", "main"), path.name)

def vault_read(args):
    if not args:
        print("Usage: vault-read NAME")
        return

    path = VAULT / safe_name(args[0])
    if not path.is_file():
        print("File not found.")
        return

    try:
        print(path.read_text(encoding="utf-8"))
    except OSError as error:
        print("Read error:", error)

def vault_delete(args):
    if not args:
        print("Usage: vault-delete NAME")
        return

    path = VAULT / safe_name(args[0])
    if not path.is_file():
        print("File not found.")
        return

    confirm = input("Delete " + path.name + "? (yes/no): ")
    if confirm.lower() == "yes":
        path.unlink()
        print("Deleted.")
    else:
        print("Cancelled.")

# ============================================================
# FORGE — MODULE DESCRIPTIONS
# ============================================================

def forge():
    name = input("Module name: ").strip()
    if not name.isidentifier():
        print("Invalid module name.")
        return

    description = input("Description: ").strip()
    module = {
        "name": name,
        "description": description,
        "created": now(),
        "format": "PLLISet module descriptor"
    }

    path = MODULES / (name + ".json")
    if path.exists():
        print("Module already exists.")
        return

    path.write_text(json.dumps(module, indent=4))
    print("Created:", path.name)

def module_list():
    files = sorted(MODULES.glob("*.json"))
    if not files:
        print("No modules created.")
        return

    for path in files:
        try:
            data = json.loads(path.read_text())
            print(f"{data['name']} — {data['description']}")
        except Exception:
            print(path.name, "(unreadable)")

# ============================================================
# MONITOR
# ============================================================

def monitor():
    print(paint("PLLISet MONITOR", "accent"))
    print("Press CTRL+C to stop.")
    try:
        while True:
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            print(
                f"\r[{timestamp}] "
                f"CPU: use system monitor | "
                f"RAM: use system monitor",
                end="",
                flush=True
            )
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nMonitor stopped.")

# ============================================================
# HISTORY
# ============================================================

def history_add(command):
    with HISTORY.open("a", encoding="utf-8") as file:
        file.write(command.replace("\n", " ") + "\n")

def history_show():
    if not HISTORY.exists():
        print("No history.")
        return

    lines = HISTORY.read_text(encoding="utf-8").splitlines()
    for index, item in enumerate(lines[-30:], 1):
        print(f"{index:02d}. {item}")

# ============================================================
# THEME SYSTEM
# ============================================================

def set_theme(args):
    if not args:
        print("Themes:", ", ".join(THEMES))
        return

    theme = args[0].lower()
    if theme not in THEMES:
        print("Unknown theme.")
        return

    CONFIG_DATA["theme"] = theme
    save_config()
    print("Theme changed to:", theme)

# ============================================================
# SECRET SYSTEM
# ============================================================

def secret():
    messages = [
        "The shell remembers.",
        "GENESIS is only the beginning.",
        "There is more beneath the surface.",
        "PLLISet // hidden channel unlocked.",
        "Auri was here."
    ]
    print(paint(random.choice(messages), "accent"))

def matrix():
    chars = "01ABCDEF"
    width = 48
    for _ in range(10):
        print("".join(random.choice(chars) for _ in range(width)))
        time.sleep(0.06 if CONFIG_DATA["animation"] else 0)

# ============================================================
# HELP
# ============================================================

COMMANDS = {
    "help": "Display command index",
    "about": "About PLLISet",
    "version": "Show version",
    "clear": "Clear screen",
    "sysinfo": "System information",
    "storage": "Storage information",
    "env": "Environment variables",
    "netinfo": "Network information",
    "dns": "DNS lookup",
    "ping": "Basic network diagnostic",
    "hash": "Hash text",
    "filehash": "Hash a local file",
    "encode": "Base64 encode",
    "decode": "Base64 decode",
    "caesar": "Caesar cipher experiment",
    "uuid": "Generate UUID",
    "random": "Random number",
    "password": "Generate random password",
    "time": "Show date and time",
    "countdown": "Countdown timer",
    "vault-list": "List Vault",
    "vault-save": "Save Vault text",
    "vault-read": "Read Vault file",
    "vault-delete": "Delete Vault file",
    "forge": "Create module descriptor",
    "modules": "List modules",
    "monitor": "Simple live clock monitor",
    "history": "Show command history",
    "theme": "Change terminal theme",
    "animation": "Toggle animations",
    "secret": "Hidden message",
    "matrix": "Display matrix stream",
    "exit": "Close PLLISet"
}

def help_menu():
    line()
    print(paint("PLLISet COMMAND INDEX", "accent"))
    line()

    for command, description in COMMANDS.items():
        print(
            paint(f"{command:<16}", "main"),
            description
        )

    line()
    print("Total commands:", len(COMMANDS))

# ============================================================
# COMMAND ENGINE
# ============================================================

def execute(raw):
    parts = raw.strip().split()
    if not parts:
        return True

    command = parts[0].lower()
    args = parts[1:]

    if command == "help":
        help_menu()

    elif command == "about":
        print("PLLISet — Original modular cyber environment.")
        print("Independent project. Genesis edition.")

    elif command == "version":
        print(APP, VERSION)

    elif command == "clear":
        banner()

    elif command == "sysinfo":
        system_info()

    elif command == "storage":
        storage_info()

    elif command == "env":
        environment_info()

    elif command == "netinfo":
        network_info()

    elif command == "dns":
        dns_lookup(args)

    elif command == "ping":
        ping(args)

    elif command == "hash":
        hash_lab(args)

    elif command == "filehash":
        file_hash(args)

    elif command == "encode":
        encode(args)

    elif command == "decode":
        decode(args)

    elif command == "caesar":
        caesar(args)

    elif command == "uuid":
        uuid_command()

    elif command == "random":
        random_command(args)

    elif command == "password":
        password_generator(args)

    elif command == "time":
        clock()

    elif command == "countdown":
        countdown(args)

    elif command == "vault-list":
        vault_list()

    elif command == "vault-save":
        vault_save(args)

    elif command == "vault-read":
        vault_read(args)

    elif command == "vault-delete":
        vault_delete(args)

    elif command == "forge":
        forge()

    elif command == "modules":
        module_list()

    elif command == "monitor":
        monitor()

    elif command == "history":
        history_show()

    elif command == "theme":
        set_theme(args)

    elif command == "animation":
        CONFIG_DATA["animation"] = not CONFIG_DATA["animation"]
        save_config()
        print("Animation:", CONFIG_DATA["animation"])

    elif command == "secret":
        secret()

    elif command == "matrix":
        matrix()

    elif command in ("exit", "quit"):
        return False

    else:
        print(paint("Unknown command. Type help.", "secondary"))

    return True

# ============================================================
# MAIN LOOP
# ============================================================

def shell():
    boot()

    username = CONFIG_DATA.get("username", "AURI")

    while True:
        try:
            prompt = paint(
                f"{APP}://{username}",
                "main"
            ) + paint(" $ ", "accent")

            raw = input(prompt).strip()

            if not raw:
                continue

            history_add(raw)

            if not execute(raw):
                break

        except KeyboardInterrupt:
            print("\nUse exit to close PLLISet.")

        except EOFError:
            break

        except Exception as error:
            print(paint("[ERROR] " + str(error), "secondary"))

    print(paint("\nPLLISet session ended.", "accent"))

# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    try:
        shell()
    except Exception as error:
        print("Fatal error:", error)
        sys.exit(1)
