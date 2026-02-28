#!/usr/bin/env python3
import os

def print_venv():
    virtual_env = os.environ.get('VIRTUAL_ENV')
    if virtual_env:
        print(f'Virtual env: {virtual_env}')
    else:
        print("Virtual env not activated")


if __name__ == '__main__':
    print_venv()