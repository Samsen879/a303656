#!/usr/bin/env python3
"""Verify every explicit double-axis G1/F certificate for 2483 frozen P1 gaps.
No full source factorization. Exact trial prime proof and literal square output.
Full prefix coverage additionally requires the separately documented P1 scans.
"""
from pathlib import Path
from math import isqrt
import gzip,hashlib,json,time
from verify_double_axis_certificates import verify as verifyF,small_primes
from verify_G1_certificates import verify as verifyG
P=Path(__file__).resolve().parent
T=time.monotonic()
file=P/'combined_21b_P1_holes.txt'
assert hashlib.sha256(file.read_bytes()).hexdigest()=='333481398bf63d8623b05cf61a149dec5fe67e3ae4d9833866e3e4082fd6a837'
ns=list(map(int,file.read_text().split()))
assert len(ns)==2483 and ns==sorted(set(ns)) and min(ns)>=3 and max(ns)<=21000000000
F=json.loads(gzip.decompress((P/'combined_21b_F_certificates.json.gz').read_bytes()))
G=json.loads(gzip.decompress((P/'combined_21b_G1_certificates.json.gz').read_bytes()))
assert [c['n'] for c in F]==[c['n'] for c in G]==ns
fmax=max(c[k][2] for c in F for k in ('h_form','quotient_form'))
gmax=max(p for c in G for p in c['e_primes']+[c['q']])
ps=small_primes(isqrt(max(fmax,gmax)))
for c in F:verifyF(c,ps)
for c in G:verifyG(c,ps)
assert max(c['h'] for c in F)==7858 and max(c['h'] for c in G)==894
assert [c['n'] for c in F if c['h']==7858]==[3379129346]
assert [c['n'] for c in G if c['h']==894]==[3379129346]
print('PASS 2483 positive certificate pairs; all actual positive, both axes changed, strict proper both sides')
print('G1 cap894, F cap7858; sharpness separately independently checked at3379129346')
print('Seconds',time.monotonic()-T)
