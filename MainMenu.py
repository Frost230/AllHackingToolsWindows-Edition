
# -*- coding: utf-8 -*-
import os
import time
import sys
import platform
import subprocess

# Detect OS and adjust commands
IS_WINDOWS = platform.system() == "Windows"
CLEAR_CMD = "cls" if IS_WINDOWS else "clear"

def clear_screen():
    os.system(CLEAR_CMD)

def run_script(script_path):
    """Execute Python scripts with proper error handling"""
    if not os.path.exists(script_path):
        print(f"Error: File not found - {script_path}")
        return False
    try:
        exec(open(script_path).read())
        return True
    except Exception as e:
        print(f"Error executing {script_path}: {e}")
        return False

# Banner
clear_screen()
print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║               ╔═══════════════════════════════════════╗              ║
║               ║  All Hacking Tools - Windows Edition  ║              ║
║               ║         Version 2.7.4 (Windows)       ║              ║
║               ╚═══════════════════════════════════════╝              ║
║                                                                      ║
║  A Comprehensive Penetration Testing Suite for Security Experts     ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
""")

print("\n" + "="*70)
print("MAIN MENU".center(70))
print("="*70 + "\n")

menu_options = [
    "1.  IP Hacking & Network Tools",
    "2.  Router Hacking Tools",
    "3.  Email & Mail Tools",
    "4.  Web Attack Tools",
    "5.  Camera Hacking Tools",
    "6.  Android Tools",
    "7.  SQL Injection Tools",
    "8.  Social Media Hacking",
    "9.  SPAM & DDOS Tools",
    "10. Analytic Tools",
    "11. Dark Web Search",
    "12. Phishing Tools",
    "13. Password Cracking",
    "14. Wordlist Generator",
    "15. XSS Attack Tools",
    "16. Discord Tools",
    "17. Telegram Tools",
    "18. Other Tools",
    "19. Termux Simulator",
    "20. Settings",
    "21. License Info",
    "22. Exit",
]

for option in menu_options:
    print(f"   {option}")

print("\n" + "="*70 + "\n")
op = str(input("Select an option (1-22): ")).strip()

# Get the script directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Map options to files
options_map = {
    "1": ("Files/IpMenu.py", "IP Hacking"),
    "2": ("Files/RouterMenu.py", "Router Hacking"),
    "3": ("Files/MailMenu.py", "Mail Tools"),
    "4": ("Files/WebMenu.py", "Web Attack"),
    "5": ("Files/CamHackMenu.py", "Camera Hacking"),
    "6": ("Files/AndroidMenu.py", "Android Tools"),
    "7": ("Files/SQLinjectionMenu.py", "SQL Injection"),
    "8": ("Files/SocialMenu.py", "Social Media"),
    "9": ("Files/SpamMenu.py", "SPAM Tools"),
    "10": ("Files/AnalistickMenu.py", "Analytics"),
    "11": ("Files/DarkSearchMenu.py", "Dark Search"),
    "12": ("Files/PhishingMenu.py", "Phishing"),
    "13": ("Files/PassworldMenu.py", "Password Cracking"),
    "14": ("Files/WordlistGeneratorMenu.py", "Wordlist Generator"),
    "15": ("Files/XSSAttackMenu.py", "XSS Attack"),
    "16": ("Files/discordMenu.py", "Discord Tools"),
    "17": ("Files/telegramMenu.py", "Telegram Tools"),
    "18": ("Files/Other.py", "Other Tools"),
    "19": ("Files/TermuxS.py", "Termux Simulator"),
}

if op in options_map:
    script_path, tool_name = options_map[op]
    full_path = os.path.join(SCRIPT_DIR, script_path)
    
    clear_screen()
    print(f"\n{'='*70}")
    print(f"Loading {tool_name}...".center(70))
    print(f"{'='*70}\n")
    time.sleep(0.5)
    
    try:
        if full_path.endswith('.py'):
            subprocess.run([sys.executable, full_path], check=False)
        else:
            os.system(full_path)
    except Exception as e:
        print(f"Error: Could not launch {tool_name}")
        print(f"Details: {e}")
        time.sleep(2)
    
    # Restart menu
    clear_screen()
    exec(open(__file__).read())

elif op == "20":
    print("\nSettings Menu...")
    settings_path = os.path.join(SCRIPT_DIR, ".settings/settingsMenu.py")
    if os.path.exists(settings_path):
        subprocess.run([sys.executable, settings_path], check=False)
    else:
        print("Settings menu not found.")
    time.sleep(1)
    clear_screen()
    exec(open(__file__).read())

elif op == "21":
    clear_screen()
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║                     LICENSE INFORMATION                        ║
    ╠════════════════════════════════════════════════════════════════╣
    ║                                                                ║
    ║  AllHackingTools - Open Source Penetration Testing Suite      ║
    ║  Copyright © 2021-2026                                         ║
    ║                                                                ║
    ║  License: GNU General Public License v3.0                     ║
    ║  Author: Misha Korzhik                                         ║
    ║  Windows Adaptation: 2026                                      ║
    ║                                                                ║
    ║  DISCLAIMER:                                                   ║
    ║  This tool is provided for educational and authorized          ║
    ║  security testing purposes only. Unauthorized access to        ║
    ║  computer systems is illegal. User assumes full responsibility ║
    ║  for any misuse of this software.                              ║
    ║                                                                ║
    ║  Repository: github.com/Frost230/AllHackingToolsWindows-Edition║
    ║                                                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """)
    time.sleep(3)
    clear_screen()
    exec(open(__file__).read())

elif op == "22":
    clear_screen()
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║                                                                ║
    ║            Thank you for using AllHackingTools!                ║
    ║                    Exiting System...                           ║
    ║                                                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """)
    time.sleep(2)
    sys.exit(0)

else:
    clear_screen()
    print("\n[ERROR] Invalid input. Please select a valid option (1-22)")
    time.sleep(1.5)
    exec(open(__file__).read())
