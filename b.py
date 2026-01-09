#!/usr/bin/env python3
import sys
import os
import re

def load_code(filepath, visited=None):
    if visited is None:
        visited = set()
    
    abs_path = os.path.abspath(filepath)
    if abs_path in visited:
        return ""
    
    visited.add(abs_path)
    
    with open(abs_path, 'r') as f:
        code = f.read()
    
    base_dir = os.path.dirname(abs_path)
    # Assume bastions is in the same directory as this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    bastions_dir = os.path.join(script_dir, 'bastions')
    
    import_pattern = r'import\(([^)]+)\)'
    
    def resolve_path(module_name):
        # 1. Local File: module.b or module
        local_candidates = [
            os.path.join(base_dir, module_name + '.b'),
            os.path.join(base_dir, module_name)
        ]
        for cand in local_candidates:
            if os.path.exists(cand):
                return cand
        
        # 2. Bastions: bastions/module.b or bastions/module
        bastion_candidates = [
            os.path.join(bastions_dir, module_name + '.b'),
            os.path.join(bastions_dir, module_name)
        ]
        for cand in bastion_candidates:
            if os.path.exists(cand):
                return cand
        
        return None

    def replace_import(match):
        module_name = match.group(1).strip()
        full_path = resolve_path(module_name)
        
        if full_path:
            return load_code(full_path, visited)
        else:
            print(f"Warning: Module '{module_name}' not found.", file=sys.stderr)
            return ""
    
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