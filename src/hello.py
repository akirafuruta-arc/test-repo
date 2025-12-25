#!/usr/bin/env python3
"""サンプルPythonスクリプト"""

def greet(name: str) -> str:
    """挨拶メッセージを返す"""
    return f"Hello, {name}!"

def main():
    print(greet("World"))

if __name__ == "__main__":
    main()
