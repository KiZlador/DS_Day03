#!/usr/bin/env python3

import os
import subprocess
import sys

def check_env():
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and (sys.prefix != sys.base_prefix)):
        raise Exception("Script started not in venv")
    print("Script started in venv")


def install_lib():
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements_before.txt"], check=True)

def print_n_save():
    result = subprocess.run([sys.executable, "-m", "pip", "freeze"], capture_output=True, text=True)
    print(result.stdout)
    with open("requirements.txt", "w") as f:
        f.write(result.stdout)

def archive_venv():
    env_path = os.path.dirname(os.path.dirname(sys.executable))
    subprocess.run(["tar", "-czf", "englishg_env.tar.gz", env_path], check=True)  


if __name__ == '__main__':
    try:
        print("Checking venv\n")
        check_env()
        print("Installing libs\n")
        install_lib()
        print("Printing and saving libs\n")
        print_n_save()
        print("Archiving venv\n")
        archive_venv()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)