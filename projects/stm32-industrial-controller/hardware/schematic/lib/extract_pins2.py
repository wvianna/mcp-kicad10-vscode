#!/usr/bin/env python3
"""Extract full pin info from a KiCad symbol: name, number, at(x,y,angle), type."""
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

def find_symbol(txt, symname):
    for m in re.finditer(r'\(symbol "%s"' % re.escape(symname), txt):
        return m.start(), extract_balanced(txt, m.start())
    return None, None

def parse_pin_records(body):
    """Return list of dicts for each direct (pin ...) record."""
    recs=[]
    for m in re.finditer(r'\(pin (\S+)', body):
        pinbody = extract_balanced(body, m.start())
        num = re.search(r'\(number "([^"]*)"\)', pinbody)
        at  = re.search(r'\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', pinbody)
        et  = re.search(r'\(electrical_type "([^"]*)"\)', pinbody)
        recs.append(dict(name=m.group(1).strip('"'),
                         number=num.group(1) if num else None,
                         x=float(at.group(1)) if at else None,
                         y=float(at.group(2)) if at else None,
                         angle=float(at.group(3)) if at and at.group(3) else 0.0,
                         type=et.group(1) if et else None))
    return recs

def main():
    path, symname = sys.argv[1], sys.argv[2]
    txt = open(path).read()
    _, body = find_symbol(txt, symname)
    if body is None:
        print("NOT FOUND:", symname); sys.exit(1)
    print("PROPS:")
    for pm in re.finditer(r'\(property "([^"]+)" "([^"]*)"', body):
        print(" ", pm.group(1), "=", pm.group(2))
    # sub units
    subs = re.findall(r'\(symbol "([^"]+)"', body)
    print("SUBS:", sorted(set(subs)))
    for u in sorted(set(subs)):
        if u == symname: continue
        _, sub = find_symbol(body, u)
        recs = parse_pin_records(sub)
        print(f"=== UNIT {u} ({len(recs)} pins)")
        for r in sorted(recs, key=lambda r:(r['type'] or '', r['x'] or 0, r['y'] or 0)):
            print(f"  pin {r['name']!r} num={r['number']} at=({r['x']},{r['y']},{r['angle']}) type={r['type']}")

if __name__ == '__main__':
    main()