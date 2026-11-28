#!/usr/bin/env python3
# ============================================================
# PLLISet ULTRA 3.0 — PRISM EDITION
# 31 THEMES | RGB SHIFT | EXPANDED COMMAND ENGINE
# Python 3.9+ | Standard library only
# ============================================================

import os, sys, json, time, math, ast, shlex, random
import socket, hashlib, base64, uuid, platform, datetime
import subprocess, shutil, secrets, string, re, operator
import colorsys
import urllib.parse
from pathlib import Path

APP = "PLLISet"
VERSION = "ULTRA 3.0 PRISM"

ROOT = Path.home() / ".plliset"
VAULT = ROOT / "vault"
MODULES = ROOT / "modules"
CONFIG = ROOT / "config.json"
HISTORY = ROOT / "history.txt"

for folder in (ROOT, VAULT, MODULES):
    folder.mkdir(parents=True, exist_ok=True)

DEFAULTS = {
    "theme": "cyan",
    "animation": True,
    "username": "AURI",
    "boot_count": 0,
    "aliases": {},
    "show_clock": True
}

CFG = DEFAULTS.copy()

def save_config():
    CONFIG.write_text(json.dumps(CFG, indent=4), encoding="utf-8")

def load_config():
    global CFG
    try:
        stored = json.loads(CONFIG.read_text(encoding="utf-8"))
        if isinstance(stored, dict):
            CFG.update(stored)
    except Exception:
        save_config()

load_config()

# ============================================================
# COLOR ENGINE — 31 THEMES
# ============================================================

RESET = "\033[0m"

THEMES = {
    # Original six
    "cyan":       ("\033[96m", "\033[36m", "\033[94m"),
    "green":      ("\033[92m", "\033[32m", "\033[96m"),
    "purple":     ("\033[95m", "\033[35m", "\033[96m"),
    "red":        ("\033[91m", "\033[31m", "\033[93m"),
    "yellow":     ("\033[93m", "\033[33m", "\033[97m"),
    "white":      ("\033[97m", "\033[37m", "\033[96m"),

    # 25 new themes
    "violet":     ("\033[38;5;135m", "\033[38;5;99m", "\033[38;5;183m"),
    "lavender":   ("\033[38;5;183m", "\033[38;5;147m", "\033[38;5;189m"),
    "magenta":    ("\033[38;5;201m", "\033[38;5;165m", "\033[38;5;213m"),
    "rose":       ("\033[38;5;211m", "\033[38;5;168m", "\033[38;5;225m"),
    "pink":       ("\033[38;5;213m", "\033[38;5;205m", "\033[38;5;225m"),
    "hotpink":    ("\033[38;5;198m", "\033[38;5;161m", "\033[38;5;225m"),
    "peach":      ("\033[38;5;216m", "\033[38;5;209m", "\033[38;5;223m"),
    "orange":     ("\033[38;5;208m", "\033[38;5;166m", "\033[38;5;220m"),
    "gold":       ("\033[38;5;220m", "\033[38;5;178m", "\033[38;5;229m"),
    "lime":       ("\033[38;5;154m", "\033[38;5;112m", "\033[38;5;190m"),
    "mint":       ("\033[38;5;121m", "\033[38;5;79m", "\033[38;5;159m"),
    "emerald":    ("\033[38;5;40m", "\033[38;5;34m", "\033[38;5;120m"),
    "teal":       ("\033[38;5;51m", "\033[38;5;37m", "\033[38;5;123m"),
    "ocean":      ("\033[38;5;39m", "\033[38;5;25m", "\033[38;5;117m"),
    "sky":        ("\033[38;5;117m", "\033[38;5;75m", "\033[38;5;159m"),
    "midnight":   ("\033[38;5;69m", "\033[38;5;60m", "\033[38;5;111m"),
    "indigo":     ("\033[38;5;99m", "\033[38;5;55m", "\033[38;5;141m"),
    "royal":      ("\033[38;5;93m", "\033[38;5;57m", "\033[38;5;135m"),
    "amethyst":   ("\033[38;5;141m", "\033[38;5;99m", "\033[38;5;183m"),
    "grape":      ("\033[38;5;129m", "\033[38;5;91m", "\033[38;5;171m"),
    "cyberpunk":  ("\033[38;5;201m", "\033[38;5;51m", "\033[38;5;226m"),
    "sunset":     ("\033[38;5;208m", "\033[38;5;198m", "\033[38;5;220m"),
    "aurora":     ("\033[38;5;51m", "\033[38;5;141m", "\033[38;5;121m"),
    "pastel":     ("\033[38;5;183m", "\033[38;5;159m", "\033[38;5;225m"),
}

def rgb_color(hue):
    r, g, b = colorsys.hsv_to_rgb(hue % 1, 0.85, 1)
    return f"\033[38;2;{int(r*255)};{int(g*255)};{int(b*255)}m"

def paint(value, kind=0):
    text = str(value)
    theme = CFG.get("theme", "cyan")

    if theme == "rgb":
        output = ""
        offset = time.monotonic() * 0.15
        for i, char in enumerate(text):
            if char != "\n":
                output += rgb_color(offset + i * 0.018) + char
            else:
                output += char
        return output + RESET

    colors = THEMES.get(theme, THEMES["cyan"])
    return colors[kind % 3] + text + RESET

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def line(char="─", length=60):
    print(paint(char * length, 1))

def slow(text, delay=0.008):
    if not CFG.get("animation", True):
        print(paint(text))
        return
    for char in str(text):
        print(paint(char), end="", flush=True)
        time.sleep(delay)
    print()

# ============================================================
# STARTUP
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
    print(paint("             U L T R A   3.0", 2))
    print(paint("             P R I S M   E D I T I O N", 0))
    print(paint("             AURI SOFTWARE COLLECTION", 1))
    line()

def boot():
    banner()
    stages = [
        "Initializing PRISM core",
        "Loading expanded command engine",
        "Activating color spectrum",
        "Opening local Vault",
        "Checking module registry",
        "Preparing CyberLab",
        "Starting PLLISet shell"
    ]
    for stage in stages:
        print(paint("[ OK ] ", 0) + stage)
        if CFG.get("animation", True):
            time.sleep(0.08)

    CFG["boot_count"] += 1
    save_config()
    print()
    slow("PLLISet ULTRA 3.0 READY.")
    print()

# ============================================================
# GENERAL UTILITIES
# ============================================================

SESSION_START = datetime.datetime.now()
SESSION_TICK = time.monotonic()

def timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def uuid_tool():
    print(uuid.uuid4())

def random_tool(args):
    try:
        low = int(args[0]) if args else 0
        high = int(args[1]) if len(args) > 1 else 999999
        if low > high:
            raise ValueError
        print(random.randint(low, high))
    except ValueError:
        print("Usage: random [minimum] [maximum]")

def password_tool(args):
    try:
        length = int(args[0]) if args else 24
        if not 4 <= length <= 128:
            raise ValueError
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
        print("Generated:", "".join(
            secrets.choice(alphabet) for _ in range(length)
        ))
    except ValueError:
        print("Length must be 4–128.")

def clock_tool():
    print(timestamp())

def uptime_tool():
    elapsed = int(time.monotonic() - SESSION_TICK)
    print("Started:", SESSION_START.strftime("%H:%M:%S"))
    print(f"Duration: {elapsed // 60}m {elapsed % 60}s")

def date_tool():
    now = datetime.datetime.now()
    print(now.strftime("%A, %d %B %Y"))
    print(now.strftime("%H:%M:%S"))

def calendar_tool():
    now = datetime.datetime.now()
    print(now.strftime("%B %Y"))
    print("Mo Tu We Th Fr Sa Su")
    import calendar
    print(calendar.month(now.year, now.month))

def coin_tool():
    print("🪙", random.choice(["HEADS", "TAILS"]))

def dice_tool(args):
    try:
        sides = int(args[0]) if args else 6
        if not 2 <= sides <= 1000:
            raise ValueError
        print("🎲 Result:", random.randint(1, sides))
    except ValueError:
        print("Usage: dice [number of sides, 2–1000]")

def choose_tool(args):
    if not args:
        print("Usage: choose OPTION1 | OPTION2 | OPTION3")
        return
    options = " ".join(args).split("|")
    options = [item.strip() for item in options if item.strip()]
    if not options:
        print("No options.")
        return
    print("Chosen:", random.choice(options))

# ============================================================
# SAFE CALCULATOR
# ============================================================

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}

def calculate_node(node):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Invalid value")

    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        left = calculate_node(node.left)
        right = calculate_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent too large")
        result = OPS[type(node.op)](left, right)
        if isinstance(result, (int, float)) and abs(result) > 10**100:
            raise ValueError("Result too large")
        return result

    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
        return OPS[type(node.op)](calculate_node(node.operand))

    raise ValueError("Unsupported expression")

def calculator(args):
    if not args:
        print("Usage: calc 12 * (4 + 3)")
        return
    try:
        tree = ast.parse(" ".join(args), mode="eval")
        print("RESULT:", calculate_node(tree.body))
    except Exception as error:
        print("Calculation error:", error)

# ============================================================
# SYSTEM LAB
# ============================================================

def sysinfo():
    line()
    print(paint("SYSTEM INFORMATION", 2))
    print("Platform       :", platform.platform())
    print("System         :", platform.system())
    print("Release        :", platform.release())
    print("Architecture   :", platform.machine())
    print("Processor      :", platform.processor() or "Unknown")
    print("Python         :", platform.python_version())
    print("Hostname       :", socket.gethostname())
    print("Home           :", Path.home())
    print("Working folder :", Path.cwd())
    print("Boot count     :", CFG["boot_count"])
    line()

def storage():
    print(paint("STORAGE", 2))
    try:
        info = shutil.disk_usage(str(Path.home()))
        for name, value in (
            ("Total", info.total),
            ("Used", info.used),
            ("Free", info.free)
        ):
            print(f"{name:8}: {value / 1024**3:.2f} GB")
    except Exception as error:
        print("Unavailable:", error)

def environment():
    for key in ("PREFIX", "HOME", "LANG", "SHELL", "TERM"):
        print(f"{key:12}: {os.environ.get(key, 'Not set')}")

def process_info():
    print("Python process ID:", os.getpid())
    print("Python executable:", sys.executable)
    print("Current directory:", os.getcwd())

def whoami():
    print("Username:", CFG["username"])
    print("Operating system:", platform.system())
    print("Home:", Path.home())

def file_list(args):
    folder = Path(args[0]).expanduser() if args else Path.cwd()
    if not folder.is_dir():
        print("Directory not found.")
        return
    for item in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
        marker = "[DIR] " if item.is_dir() else "[FILE]"
        print(marker, item.name)

def where():
    print("Current directory:", Path.cwd())

def python_info():
    print("Python version:", sys.version)
    print("Implementation:", platform.python_implementation())

# ============================================================
# NETWORK LAB
# ============================================================

def valid_host(host):
    return bool(re.fullmatch(r"[a-zA-Z0-9.-]+", host))

def network_info():
    print(paint("NETWORK INFORMATION", 2))
    try:
        host = socket.gethostname()
        print("Hostname:", host)
        addresses = {
            result[4][0]
            for result in socket.getaddrinfo(host, None)
        }
        for address in sorted(addresses):
            print("Address :", address)
    except Exception as error:
        print("Network error:", error)

def dns_tool(args):
    if not args or not valid_host(args[0]):
        print("Usage: dns DOMAIN")
        return
    try:
        results = socket.getaddrinfo(args[0], None)
        for result in sorted({r[4][0] for r in results}):
            print(result)
    except socket.gaierror:
        print("DNS lookup failed.")

def ping_tool(args):
    if not args or not valid_host(args[0]):
        print("Usage: ping HOST")
        return
    try:
        result = subprocess.run(
            ["ping", "-c", "3", "-W", "2", args[0]],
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

def hash_tool(args):
    if not args:
        print("Usage: hash TEXT")
        return
    data = " ".join(args).encode()
    for algorithm in ("md5", "sha1", "sha256", "sha512"):
        print(f"{algorithm.upper():8}: {hashlib.new(algorithm, data).hexdigest()}")

def filehash_tool(args):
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

def encode_tool(args):
    if not args:
        print("Usage: encode TEXT")
        return
    print(base64.b64encode(" ".join(args).encode()).decode())

def decode_tool(args):
    if not args:
        print("Usage: decode BASE64")
        return
    try:
        print(base64.b64decode(" ".join(args), validate=True).decode())
    except Exception:
        print("Invalid Base64 input.")

def caesar_tool(args):
    if len(args) < 2:
        print("Usage: caesar SHIFT TEXT")
        return
    try:
        shift = int(args[0]) % 26
    except ValueError:
        print("Shift must be numeric.")
        return

    output = []
    for char in " ".join(args[1:]):
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            output.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            output.append(char)
    print("".join(output))

def rot13(args):
    if not args:
        print("Usage: rot13 TEXT")
        return
    import codecs
    print(codecs.encode(" ".join(args), "rot_13"))

def hex_tool(args):
    if not args:
        print("Usage: hex TEXT")
        return
    print(" ".join(f"{byte:02X}" for byte in " ".join(args).encode()))

def binary_tool(args):
    if not args:
        print("Usage: binary TEXT")
        return
    print(" ".join(format(byte, "08b") for byte in " ".join(args).encode()))

def textstats(args):
    if not args:
        print("Usage: textstats TEXT")
        return
    text = " ".join(args)
    print("Characters:", len(text))
    print("No spaces :", len(text.replace(" ", "")))
    print("Words     :", len(text.split()))
    print("Lines     :", len(text.splitlines()))
    print("Uppercase :", sum(c.isupper() for c in text))
    print("Lowercase :", sum(c.islower() for c in text))
    print("Digits    :", sum(c.isdigit() for c in text))

def reverse_tool(args):
    if not args:
        print("Usage: reverse TEXT")
        return
    print(" ".join(args)[::-1])

def json_tool(args):
    if not args:
        print('Usage: json {"name":"Auri","version":3}')
        return
    try:
        data = json.loads(" ".join(args))
        print(json.dumps(data, indent=4, ensure_ascii=False))
    except Exception as error:
        print("JSON error:", error)

def urlencode_tool(args):
    if not args:
        print("Usage: urlencode TEXT")
        return
    print(urllib.parse.quote(" ".join(args)))

def urldecode_tool(args):
    if not args:
        print("Usage: urldecode TEXT")
        return
    print(urllib.parse.unquote(" ".join(args)))

def checksum_tool(args):
    if not args:
        print("Usage: checksum TEXT")
        return
    data = " ".join(args).encode()
    print("CRC32:", format(__import__("zlib").crc32(data), "08X"))

# ============================================================
# VAULT
# ============================================================

def safe_name(name):
    return "".join(c for c in name if c.isalnum() or c in "._-")

def vault_list():
    files = sorted(VAULT.iterdir())
    if not files:
        print("Vault is empty.")
    for item in files:
        if item.is_file():
            print(f"[FILE] {item.name} ({item.stat().st_size} bytes)")

def vault_save(args):
    if len(args) < 2:
        print("Usage: vault-save NAME TEXT")
        return
    name = safe_name(args[0])
    if not name:
        print("Invalid filename.")
        return
    (VAULT / name).write_text(" ".join(args[1:]), encoding="utf-8")
    print("Saved:", name)

def vault_read(args):
    if not args:
        print("Usage: vault-read NAME")
        return
    path = VAULT / safe_name(args[0])
    if path.is_file():
        print(path.read_text(encoding="utf-8"))
    else:
        print("File not found.")

def vault_delete(args):
    if not args:
        print("Usage: vault-delete NAME")
        return
    path = VAULT / safe_name(args[0])
    if not path.is_file():
        print("File not found.")
        return
    if input("Confirm deletion? (yes/no): ").lower() == "yes":
        path.unlink()
        print("Deleted.")
    else:
        print("Cancelled.")

# ============================================================
# FORGE — SAFE COMMAND MODULES
# ============================================================

MODULE_COMMANDS = {
    "about", "version", "sysinfo", "storage", "env",
    "netinfo", "uuid", "time", "random", "hash",
    "encode", "decode", "modules", "vault-list",
    "date", "whoami", "python-info", "dashboard"
}

def module_path(name):
    return MODULES / (safe_name(name) + ".json")

def forge_create(args):
    name = args[0] if args else input("Module name: ").strip()
    if not name.isidentifier():
        print("Use a valid module name.")
        return
    path = module_path(name)
    if path.exists():
        print("Module already exists.")
        return

    description = input("Description: ").strip()
    steps = []
    print("Type DONE when finished.")
    while True:
        command = input("FORGE > ").strip()
        if command.upper() == "DONE":
            break
        if not command:
            continue
        try:
            parts = shlex.split(command)
        except ValueError:
            print("Invalid syntax.")
            continue
        if not parts or parts[0].lower() not in MODULE_COMMANDS:
            print("Command not allowed in Forge modules.")
            continue
        steps.append(command)

    data = {
        "name": name,
        "description": description,
        "created": timestamp(),
        "steps": steps,
        "format": "PLLISet ULTRA 3"
    }
    path.write_text(json.dumps(data, indent=4), encoding="utf-8")
    print(paint("MODULE CREATED: " + name, 0))

def module_list():
    files = sorted(MODULES.glob("*.json"))
    if not files:
        print("No modules found.")
        return
    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            print(f"{data['name']:<18} {data.get('description', '')}")
        except Exception:
            print(path.name, "[INVALID]")

def module_run(args):
    if not args:
        print("Usage: module-run NAME")
        return
    path = module_path(args[0])
    if not path.is_file():
        print("Module not found.")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        steps = data.get("steps", [])
        if not isinstance(steps, list):
            raise ValueError("Invalid module steps")
        print(paint("RUNNING MODULE: " + data["name"], 2))
        for step in steps:
            print(paint("> " + step, 1))
            if not execute(step, from_module=True):
                break
        print(paint("MODULE FINISHED.", 0))
    except Exception as error:
        print("Module error:", error)

def module_delete(args):
    if not args:
        print("Usage: module-delete NAME")
        return
    path = module_path(args[0])
    if not path.is_file():
        print("Module not found.")
        return
    if input("Delete module? (yes/no): ").lower() == "yes":
        path.unlink()
        print("Module deleted.")

# ============================================================
# ALIASES
# ============================================================

def alias_list():
    aliases = CFG.get("aliases", {})
    if not aliases:
        print("No aliases configured.")
        return
    for name, value in aliases.items():
        print(f"{name} = {value}")

def alias_add(args):
    if len(args) < 2:
        print("Usage: alias NAME COMMAND")
        return
    name = args[0]
    command = " ".join(args[1:])
    if not name.isidentifier():
        print("Invalid alias name.")
        return
    if name in COMMANDS or name in ("exit", "quit"):
        print("Cannot override a built-in command.")
        return
    CFG.setdefault("aliases", {})[name] = command
    save_config()
    print("Alias created:", name)

def alias_delete(args):
    if not args:
        print("Usage: unalias NAME")
        return
    aliases = CFG.get("aliases", {})
    if args[0] in aliases:
        del aliases[args[0]]
        save_config()
        print("Alias removed.")
    else:
        print("Alias not found.")

# ============================================================
# THEME SYSTEM
# ============================================================

def theme_tool(args):
    if not args:
        print("Available themes:")
        for name in sorted(list(THEMES) + ["rgb"]):
            marker = " < ACTIVE" if name == CFG["theme"] else ""
            print(paint("  " + name + marker, 0))
        print("\nUse: theme NAME")
        return

    name = args[0].lower()
    if name not in THEMES and name != "rgb":
        print("Unknown theme. Try: themes")
        return

    CFG["theme"] = name
    save_config()
    print(paint("Theme changed to " + name, 0))

def theme_preview():
    print("\nTHEME PREVIEW")
    for name in sorted(list(THEMES) + ["rgb"]):
        old = CFG["theme"]
        CFG["theme"] = name
        print(paint("  PLLISet // " + name.upper() + " // PRISM", 0))
        CFG["theme"] = old

def username_tool(args):
    if not args:
        print("Usage: username NAME")
        return
    name = args[0]
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,24}", name):
        print("Use 1–24 letters, numbers, _ or -.")
        return
    CFG["username"] = name
    save_config()
    print("Username changed.")

def settings():
    print(json.dumps(CFG, indent=4))

def animation_tool():
    CFG["animation"] = not CFG.get("animation", True)
    save_config()
    print("Animation:", CFG["animation"])

# ============================================================
# MATRIX / VISUALS
# ============================================================

def matrix():
    chars = "0123456789ABCDEF"
    for _ in range(14):
        print(paint("".join(random.choice(chars) for _ in range(58))))
        if CFG.get("animation", True):
            time.sleep(0.045)

def spectrum():
    print("PRISM COLOR SPECTRUM")
    for i in range(60):
        print(rgb_color(i / 60) + "████", end="")
    print(RESET)

def spinner():
    symbols = ["◐", "◓", "◑", "◒"]
    print("PLLISet loading ", end="", flush=True)
    for i in range(24):
        print("\r" + paint("PLLISet loading " + symbols[i % 4]), end="", flush=True)
        time.sleep(0.09)
    print("\r" + paint("PLLISet ready!          "))

def progress():
    print("PRISM progress:")
    for i in range(31):
        bar = "█" * i + "░" * (30 - i)
        print("\r" + paint(f"[{bar}] {i * 100 // 30}%"), end="", flush=True)
        time.sleep(0.04)
    print()

# ============================================================
# TIMERS
# ============================================================

def countdown(args):
    try:
        seconds = int(args[0]) if args else 10
        if not 1 <= seconds <= 3600:
            raise ValueError
    except ValueError:
        print("Usage: countdown SECONDS (1–3600)")
        return

    try:
        while seconds:
            print(f"\rTime remaining: {seconds:03d}s", end="", flush=True)
            time.sleep(1)
            seconds -= 1
        print("\r" + paint("TIME'S UP!          ", 2))
    except KeyboardInterrupt:
        print("\nCountdown cancelled.")

def stopwatch():
    print("Stopwatch started. Press CTRL+C to stop.")
    start = time.monotonic()
    try:
        while True:
            elapsed = int(time.monotonic() - start)
            print(f"\r{elapsed // 60:02d}:{elapsed % 60:02d}", end="", flush=True)
            time.sleep(0.2)
    except KeyboardInterrupt:
        print("\nElapsed:", round(time.monotonic() - start, 2), "seconds")

# ============================================================
# MONITOR / SECRETS
# ============================================================

def monitor():
    print("PLLISet live clock monitor. CTRL+C to stop.")
    try:
        while True:
            print(
                "\r" + timestamp()
                + " | " + platform.system()
                + " | " + socket.gethostname(),
                end="", flush=True
            )
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nMonitor stopped.")

def secret():
    messages = [
        "GENESIS was the beginning.",
        "ULTRA is not the final form.",
        "The shell remembers.",
        "Auri was here.",
        "SYSTEM // ALL MODULES STANDING BY.",
        "You found the quiet channel.",
        "PRISM CORE // COLOR IS INFINITE.",
        "31 THEMES. ONE SHELL.",
        "The spectrum never sleeps."
    ]
    print(paint(random.choice(messages), 2))

def easteregg():
    print(paint("""
       [ PLLISet SECRET CHANNEL ]
       Signal acquired.
       Identity: AURI
       Access: LOCAL
       Status: UNLOCKED
       PRISM: ACTIVE
    """, 2))

# ============================================================
# DASHBOARD
# ============================================================

def dashboard():
    line()
    print(paint("PLLISet ULTRA DASHBOARD", 2))
    line()
    print("Version       :", VERSION)
    print("Username      :", CFG["username"])
    print("Theme         :", CFG["theme"])
    print("Boot count    :", CFG["boot_count"])
    print("Modules       :", len(list(MODULES.glob("*.json"))))
    print("Vault files   :", len([x for x in VAULT.iterdir() if x.is_file()]))
    print("Local time    :", timestamp())
    print("Platform      :", platform.system())
    print("Python        :", platform.python_version())
    print("Commands      :", len(COMMANDS))
    print("Themes        :", len(THEMES) + 1)
    line()

# ============================================================
# COMMAND INDEX
# ============================================================

COMMANDS = {
    "help": "Show command index",
    "dashboard": "System dashboard",
    "about": "About PLLISet",
    "version": "Version information",
    "clear": "Clear terminal",
    "sysinfo": "System information",
    "storage": "Storage information",
    "env": "Environment variables",
    "process": "Python process information",
    "whoami": "Current PLLISet identity",
    "python-info": "Python details",
    "files": "List directory contents",
    "where": "Current directory",
    "netinfo": "Network information",
    "dns": "DNS lookup",
    "ping": "Basic reachability test",
    "hash": "Hash text",
    "filehash": "Hash a local file",
    "checksum": "CRC32 checksum",
    "encode": "Base64 encode",
    "decode": "Base64 decode",
    "caesar": "Caesar cipher",
    "rot13": "ROT13 transformation",
    "hex": "Text to hexadecimal",
    "binary": "Text to binary",
    "json": "Format JSON",
    "urlencode": "Encode URL text",
    "urldecode": "Decode URL text",
    "reverse": "Reverse text",
    "textstats": "Text statistics",
    "calc": "Safe calculator",
    "uuid": "Generate UUID",
    "random": "Random number",
    "password": "Generate random password",
    "coin": "Flip a coin",
    "dice": "Roll a dice",
    "choose": "Choose between options",
    "time": "Current time",
    "date": "Current date",
    "calendar": "Show current month",
    "uptime": "Session duration",
    "countdown": "Countdown timer",
    "stopwatch": "Stopwatch",
    "vault-list": "List Vault",
    "vault-save": "Save Vault text",
    "vault-read": "Read Vault file",
    "vault-delete": "Delete Vault file",
    "forge": "Create a command module",
    "modules": "List modules",
    "module-run": "Run a module",
    "module-delete": "Delete a module",
    "alias": "Create alias",
    "aliases": "List aliases",
    "unalias": "Delete alias",
    "theme": "Change theme",
    "themes": "Preview all themes",
    "spectrum": "RGB spectrum",
    "username": "Change username",
    "settings": "Show settings",
    "animation": "Toggle animation",
    "monitor": "Live clock monitor",
    "matrix": "Matrix stream",
    "spinner": "Loading animation",
    "progress": "Progress animation",
    "secret": "Secret message",
    "easteregg": "Secret channel",
    "history": "Show command history",
    "exit": "Close PLLISet"
}

def help_menu():
    line()
    print(paint("PLLISet ULTRA 3.0 COMMAND INDEX", 2))
    line()
    for name, description in COMMANDS.items():
        print(paint(f"{name:<17}", 0), description)
    line()
    print("Total commands:", len(COMMANDS))
    print("Total themes:", len(THEMES) + 1)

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
    items = HISTORY.read_text(encoding="utf-8").splitlines()[-40:]
    if not items:
        print("No history.")
        return
    for index, item in enumerate(items, 1):
        print(f"{index:02d}. {item}")

# ============================================================
# COMMAND ENGINE
# ============================================================

def execute(raw, from_module=False, depth=0):
    if not raw.strip():
        return True

    if depth > 5:
        print("Alias recursion limit reached.")
        return True

    try:
        parts = shlex.split(raw)
    except ValueError as error:
        print("Syntax error:", error)
        return True

    if not parts:
        return True

    command = parts[0].lower()
    args = parts[1:]

    aliases = CFG.get("aliases", {})
    if command in aliases:
        if from_module:
            print("Aliases are disabled inside Forge modules.")
            return True
        expanded = aliases[command]
        if args:
            expanded += " " + shlex.join(args)
        return execute(expanded, from_module=False, depth=depth + 1)

    if from_module and command not in MODULE_COMMANDS:
        print("Command blocked inside module.")
        return True

    if command == "help":
        help_menu()
    elif command == "dashboard":
        dashboard()
    elif command == "about":
        print("PLLISet ULTRA — Original modular software environment.")
    elif command == "version":
        print(APP, VERSION)
    elif command == "clear":
        banner()
    elif command == "sysinfo":
        sysinfo()
    elif command == "storage":
        storage()
    elif command == "env":
        environment()
    elif command == "process":
        process_info()
    elif command == "whoami":
        whoami()
    elif command == "python-info":
        python_info()
    elif command == "files":
        file_list(args)
    elif command == "where":
        where()
    elif command == "netinfo":
        network_info()
    elif command == "dns":
        dns_tool(args)
    elif command == "ping":
        ping_tool(args)
    elif command == "hash":
        hash_tool(args)
    elif command == "filehash":
        filehash_tool(args)
    elif command == "checksum":
        checksum_tool(args)
    elif command == "encode":
        encode_tool(args)
    elif command == "decode":
        decode_tool(args)
    elif command == "caesar":
        caesar_tool(args)
    elif command == "rot13":
        rot13(args)
    elif command == "hex":
        hex_tool(args)
    elif command == "binary":
        binary_tool(args)
    elif command == "json":
        json_tool(args)
    elif command == "urlencode":
        urlencode_tool(args)
    elif command == "urldecode":
        urldecode_tool(args)
    elif command == "reverse":
        reverse_tool(args)
    elif command == "textstats":
        textstats(args)
    elif command == "calc":
        calculator(args)
    elif command == "uuid":
        uuid_tool()
    elif command == "random":
        random_tool(args)
    elif command == "password":
        password_tool(args)
    elif command == "coin":
        coin_tool()
    elif command == "dice":
        dice_tool(args)
    elif command == "choose":
        choose_tool(args)
    elif command == "time":
        clock_tool()
    elif command == "date":
        date_tool()
    elif command == "calendar":
        calendar_tool()
    elif command == "uptime":
        uptime_tool()
    elif command == "countdown":
        countdown(args)
    elif command == "stopwatch":
        stopwatch()
    elif command == "vault-list":
        vault_list()
    elif command == "vault-save":
        vault_save(args)
    elif command == "vault-read":
        vault_read(args)
    elif command == "vault-delete":
        vault_delete(args)
    elif command == "forge":
        forge_create(args)
    elif command == "modules":
        module_list()
    elif command == "module-run":
        module_run(args)
    elif command == "module-delete":
        module_delete(args)
    elif command == "alias":
        alias_add(args)
    elif command == "aliases":
        alias_list()
    elif command == "unalias":
        alias_delete(args)
    elif command == "theme":
        theme_tool(args)
    elif command == "themes":
        theme_preview()
    elif command == "spectrum":
        spectrum()
    elif command == "username":
        username_tool(args)
    elif command == "settings":
        settings()
    elif command == "animation":
        animation_tool()
    elif command == "monitor":
        monitor()
    elif command == "matrix":
        matrix()
    elif command == "spinner":
        spinner()
    elif command == "progress":
        progress()
    elif command == "history":
        history_show()
    elif command == "secret":
        secret()
    elif command == "easteregg":
        easteregg()
    elif command in ("exit", "quit"):
        return False
    else:
        print(paint("Unknown command. Type help.", 1))

    return True

# ============================================================
# MAIN SHELL
# ============================================================

def shell():
    boot()
    running = True

    while running:
        try:
            prompt = (
                paint("PLLISet", 0)
                + paint("://", 1)
                + paint(CFG["username"], 2)
                + paint(" $ ", 0)
            )

            raw = input(prompt).strip()
            if not raw:
                continue

            history_add(raw)
            running = execute(raw)

        except KeyboardInterrupt:
            print("\nUse exit to close PLLISet.")
        except EOFError:
            break
        except Exception as error:
            print(paint("[ERROR] " + str(error), 1))

    print(paint("\nPLLISet ULTRA session ended.", 2))

# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    try:
        shell()
    except Exception as error:
        print("FATAL:", error)
        sys.exit(1)