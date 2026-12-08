#!/usr/bin/env python3
"""Extract (pin name at xy angle electrical_type) records: s-expression aware."""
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
    return i, txt[i:j+1]

def find_symbol(txt, symname):
    for m in re.finditer(r'\(symbol "%s"' % re.escape(symname), txt):
        i, body = extract_balanced(txt, m.start())
        return i, body
    return None, None

def direct_pins(body):
    """Yield (start_idx, pinbody) for direct (pin ...) children of body."""
    # iterate tokens; find "(pin " at depth 1 relative to body
    i=0; depth=0; instr=False
    n=len(body)
    while i < n:
        c=body[i]
        if instr:
            if c=='\\': i+=2; continue
            if c=='"': instr=False
            i+=1; continue
        if c=='"': instr=True; i+=1; continue
        if c=='(':
            depth+=1
            if depth==1 and body.startswith('(pin ', i):
                j,_ = extract_balanced(body, i)
                yield i, body[i:j+1]
                # skip past
                i=j+1; depth=0; continue
            i+=1; continue
        if c==')':
            depth-=1
        i+=1

def parse_pin(pb):
    # pin record: (pin <shape> <etype>\n ... (name "X" ...) (number "N" ...)
    m = re.match(r'\(pin (\S+) (\S+)', pb)
    if not m: return None
    ptype, pname = m.group(1), m.group(2)
    nm = re.search(r'\(name "([^"]*)"', pb)
    if nm: pname = nm.group(1)
    at = re.search(r'\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)', pb)
    num = re.search(r'\(number "([^"]*)"\)', pb)
    et = re.search(r'\(electrical_type "([^"]*)"\)', pb)
    return dict(type=ptype, name=pname,
                x=float(at.group(1)) if at else None,
                y=float(at.group(2)) if at else None,
                angle=float(at.group(3)) if at and at.group(3) else 0.0,
                number=num.group(1) if num else None,
                etype=et.group(1) if et else None)

def main():
    path, symname = sys.argv[1], sys.argv[2]
    txt = open(path).read()
    _, body = find_symbol(txt, symname)
    if body is None:
        print("NOT FOUND:", symname); sys.exit(1)
    print("FOOTPRINT:", (re.search(r'\(property "Footprint" "([^"]*)"', body) or [None,'?'])[1])
    # units: find sub-symbols
    subs = set()
    for m in re.finditer(r'\(symbol "([^"]+)"', body):
        u = m.group(1)
        if u != symname: subs.add(u)
    if not subs:
        # body itself has pins
        recs=[parse_pin(pb) for _,pb in direct_pins(body)]
        recs=[r for r in recs if r]
        print(f"=== ROOT ({len(recs)} pins)")
        for r in sorted(recs, key=lambda r:(r['x'], r['y'])):
            print(f"  {r['type']:14s} {r['name']:12s} num={r['number']:>3s} at=({r['x']},{r['y']},{r['angle']}) et={r['etype']}")
    else:
        for u in sorted(subs):
            _, sub = find_symbol(body, u)
            recs=[parse_pin(pb) for _,pb in direct_pins(sub)]
            recs=[r for r in recs if r]
            print(f"=== UNIT {u} ({len(recs)} pins)")
            for r in sorted(recs, key=lambda r:(r['x'], r['y'])):
                print(f"  {r['type']:14s} {r['name']:12s} num={r['number']:>3s} at=({r['x']},{r['y']},{r['angle']}) et={r['etype']}")

if __name__ == '__main__':
    main()