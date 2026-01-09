#!/usr/bin/env python3
import sys
import os
import re

def load_code(filepath, base_dir=None):
    if base_dir is None:
        base_dir = os.path.dirname(os.path.abspath(filepath))
    
    with open(filepath, 'r') as f:
        code = f.read()
    
    import_pattern = r'import\("([^"]+)"\)'
    
    def replace_import(match):
        import_path = match.group(1)
        full_path = os.path.join(base_dir, import_path)
        return load_code(full_path, os.path.dirname(full_path))
    
    code = re.sub(import_pattern, replace_import, code)
    
    return code

def run(code):
    code = [c for c in code if c in '><+-.,[]']
    
    tape = [0] * 30000
    ptr = 0
    ip = 0
    
    bracket_map = {}
    stack = []
    for i, c in enumerate(code):
        if c == '[':
            stack.append(i)
        elif c == ']':
            if stack:
                j = stack.pop()
                bracket_map[j] = i
                bracket_map[i] = j
    
    while ip < len(code):
        cmd = code[ip]
        
        if cmd == '>':
            ptr += 1
            if ptr >= len(tape):
                tape.extend([0] * 1000)
        elif cmd == '<':
            ptr = max(0, ptr - 1)
        elif cmd == '+':
            tape[ptr] = (tape[ptr] + 1) % 256
        elif cmd == '-':
            tape[ptr] = (tape[ptr] - 1) % 256
        elif cmd == '.':
            print(chr(tape[ptr]), end='', flush=True)
        elif cmd == ',':
            ch = sys.stdin.read(1)
            tape[ptr] = ord(ch) if ch else 0
        elif cmd == '[':
            if tape[ptr] == 0:
                ip = bracket_map.get(ip, ip)
        elif cmd == ']':
            if tape[ptr] != 0:
                ip = bracket_map.get(ip, ip)
        
        ip += 1
    
    print()

def main():
    if len(sys.argv) < 2:
        print("Usage: python b.py <file.b>")
        sys.exit(1)
    
    filepath = sys.argv[1]
    
    if not os.path.exists(filepath):
        print(f"Error: File '{filepath}' not found.")
        sys.exit(1)
    
    code = load_code(filepath)
    run(code)

if __name__ == "__main__":
    main()
