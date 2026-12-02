"""Compare the frozen #2120 finite domain to the N6 finite domain."""
import json
import os
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import sys

archive = Path(sys.argv[1]).resolve()
here = Path(__file__).resolve().parent
old = here.parent/'wave-247/sources/2120'
old_map = json.loads((here.parent/'wave-247/source-map.json').read_text())
for row in old_map['sources']:
    if row['pr'] == 2120:
        from hashlib import sha1
        raw = (here.parent/'wave-247'/row['local']).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == row['git_blob']

ns = {}
os.chdir(old)
exec((old/'verify.py').read_text().split('\nLmin =',1)[0], ns)
assert len(ns['good']) == 14

def archived(rel):
    raw = (archive/rel).read_bytes()
    manifest = dict((p,h) for h,p in (
        line.split() for line in (here/'sources/2140/SHA256SUMS.original.txt').read_text().splitlines()
    ))
    assert sha256(raw).hexdigest() == manifest[rel]
    return json.loads(raw)

def menu(name):
    return [(int(row['hex'],16),row['e']) for row in archived(name)['menu']]

minus_menu = [(p,e) for p,e in menu('chart_audit/menu.json')
              if p not in (2,956353,5301533)]
plus_menu = menu('chart_audit/plus_menu.json')
plus_old = ns['stock']
assert len(plus_old) == 27 and len(plus_menu) == 29
for p,e in plus_menu:
    axis, = [(b,j) for b,j in plus_old if gcd(p,b)>1]
    assert axis[1] == e and axis[0]%p == 0
for b,e in plus_old:
    assert b == prod(p for p,j in plus_menu if b%p == 0)
assert prod(e+1 for _,e in plus_menu) == 805306368

def digit_vector(z):
    result = []
    for p,e in minus_menu:
        k = 0
        while z%p == 0:
            z //= p
            k += 1
        assert k <= e
        result.append(k)
    return tuple(result) if z == 1 else None

fac = (459,646,1224,3876,3672,4104,2907,7752,11628,8721,23256,69768)
def phi3(j):
    a = 3**j-1
    for k in range(1,j):
        if j%k == 0:
            a //= phi3(k)
    return a
from functools import cache
phi3 = cache(phi3)

def strip(z, primes):
    for p in primes:
        while z%p == 0:
            z //= p
    return z
states = set()
for rec in archived('sources/2058/ten-receipts.json'):
    value = int(rec['coefficient_hex'],16)*prod(phi3(j) for j in fac
                     if j!=7752 or not rec['cut_phi7752'])
    digits = digit_vector(strip(value,(2,956353,5301533)))
    assert digits is not None
    for i in [None]+[i for i,(k,(_,e)) in enumerate(zip(digits,minus_menu)) if k<e]:
        for j in [None]+[i for i,k in enumerate(digits) if k]:
            out = list(digits)
            if i is not None: out[i] += 1
            if j is not None: out[j] -= 1
            states.add(tuple(out))
assert 8*len(states) == 112504
for a,_,_ in ns['good'].values():
    for orientation in (a,ns['A']//a):
        z = strip(orientation,(2,3,956353,5301533))
        assert digit_vector(z) not in states
print("#2120 27-block plus stock embeds in plus29; all 28 oriented minus bodies are outside N6")
print("N6 14063 active words, 112504 allocated minus bodies, 805306368 plus bodies")
