#!/usr/bin/env python3
"""Quick pin dumper: python3 quickpins.py <lib.kicad_sym> <SYMBOL>"""
import re, sys

def extract_balanced(txt, start):
    i = txt.index('(', start)
    depth=0; j=i; instr=False; esc=False
    while True:
        c=txt[j]
        if instr:
            if esc: esc=False
            elif c=='\\': esc=True
            elif c=='"': instr=False
        else:
            if c=='"': instr=True
            elif c=='(': depth+=1
            elif c==')':
                depth-=1
                if depth==0: break
        j+=1
    return txt[i:j+1]

def dump(txt, depth=0, maxdepth=4):
    for m in re.finditer(r'\(symbol "([^"]+)"', txt):
        u = m.group(1)
        sub = extract_balanced(txt, m.start())
        pins = []
        for pm in re.finditer(r'\(pin \S+ \S+', sub):
            pb = extract_balanced(sub, pm.start())
            at = re.search(r'\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', pb)
            nm = re.search(r'\(name "([^"]*)"', pb)
            num = re.search(r'\(number "([^"]*)"', pb)
            pins.append((num.group(1) if num else '?',
                         nm.group(1) if nm else '?',
                         ' '.join(at.groups()) if at else ''))
        fp = re.search(r'\(property "Footprint" "([^"]*)"', sub)
        if pins or fp:
            print(f"UNIT {u}: fp={fp.group(1) if fp else '?'} pins={len(pins)}")
            for p in sorted(pins, key=lambda x: int(x[0]) if x[0].isdigit() else 0):
                print(f"  {p[0]:>3s} {p[1]:<14s} at=({p[2]})")

def main():
    txt = open(sys.argv[1]).read()
    start = txt.index('(symbol "%s"' % re.escape(sys.argv[2]))
    body = extract_balanced(txt, start)
    fp = re.search(r'\(property "Footprint" "([^"]*)"', body)
    print(f"SYMBOL {sys.argv[2]} fp={fp.group(1) if fp else '?'}")
    # sub-units
    found = False
    for m in re.finditer(r'\(symbol "([^"]+)"', body):
        found = True
    if not found:
        # direct pins
        pins = []
        for pm in re.finditer(r'\(pin \S+ \S+', body):
            pb = extract_balanced(body, pm.start())
            at = re.search(r'\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', pb)
            nm = re.search(r'\(name "([^"]*)"', pb)
            num = re.search(r'\(number "([^"]*)"', pb)
            pins.append((num.group(1) if num else '?',
                         nm.group(1) if nm else '?',
                         ' '.join(at.groups()) if at else ''))
        print(f"ROOT pins={len(pins)}")
        for p in sorted(pins, key=lambda x: int(x[0]) if x[0].isdigit() else 0):
            print(f"  {p[0]:>3s} {p[1]:<14s} at=({p[2]})")
    else:
        for m in re.finditer(r'\(symbol "([^"]+_0_0|[^\"]+_\d+_\d+)"', body):
            u = m.group(1)
            sub = extract_balanced(body, m.start())
            pins = []
            for pm in re.finditer(r'\(pin \S+ \S+', sub):
                pb = extract_balanced(sub, pm.start())
                at = re.search(r'\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', pb)
                nm = re.search(r'\(name "([^"]*)"', pb)
                num = re.search(r'\(number "([^"]*)"', pb)
                et = re.search(r'\(electrical_type "([^"]*)"', pb) or re.match(r'\(pin \S+ (\S+)', pb)
                pins.append((num.group(1) if num else '?',
                             nm.group(1) if nm else '?',
                             ' '.join(at.groups()) if at else ''))
            if pins:
                print(f"UNIT {u} pins={len(pins)}")
                for p in sorted(pins, key=lambda x: int(x[0]) if x[0].isdigit() else 0):
                    print(f"  {p[0]:>3s} {p[1]:<14s} at=({p[2]})")

if __name__ == '__main__':
    main()