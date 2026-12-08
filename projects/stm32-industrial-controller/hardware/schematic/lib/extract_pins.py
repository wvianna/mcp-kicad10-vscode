#!/usr/bin/env python3
"""Extract pin info (name, at, electrical_type) from a KiCad symbol library."""
import re, sys

def get_symbol_body(txt, symname):
    m = re.search(r'\(symbol "%s"' % re.escape(symname), txt)
    if not m:
        return None
    i = txt.index('(', m.start())
    depth = 0; j = i
    instr = False; esc = False
    while True:
        c = txt[j]
        if instr:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == '"': instr = False
        else:
            if c == '"': instr = True
            elif c == '(': depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0: break
        j += 1
    return txt[i:j+1]

def parse_pins(body):
    pins = []
    for m in re.finditer(r'\(pin (\S+)', body):
        name = m.group(1).strip('"')
        seg = body[m.end():m.end()+700]
        at = re.search(r'\(at ([-\d.]+) ([-\d.]+)', seg)
        et = re.search(r'\(electrical_type "(\w+)"\)', seg)
        pins.append((name,
                     float(at.group(1)) if at else None,
                     float(at.group(2)) if at else None,
                     et.group(1) if et else None))
    return pins

def main():
    path, symname = sys.argv[1], sys.argv[2]
    txt = open(path).read()
    body = get_symbol_body(txt, symname)
    if body is None:
        print("NOT FOUND:", symname); sys.exit(1)
    # find unit sub-symbols at any indent
    units = []
    for um in re.finditer(r'\(symbol "([^"]+)"', body):
        u = um.group(1)
        if u == symname: continue
        # get the sub-body by re-running extraction on offset
        txt2 = body
        m = um
        # extract balanced block
        i = body.index('(', um.start())
        depth=0; j=i; instr=False; esc=False
        while True:
            c=body[j]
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
        sub = body[i:j+1]
        pins = parse_pins(sub)
        if pins or 'graphics' not in sub[:200]:
            units.append((u, pins))
    for u, pins in units:
        print(f"--- {u} ({len(pins)} pins)")
        for p in pins:
            print(p)

if __name__ == '__main__':
    main()