"""Here: python3 -I -B -S code/raw39.py"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from append import root,collect,total,bounds,assemble
assemble(35)
a,b=collect(root,35)
C=total(a,lambda k:k[2]>k[1])
I=total(a,lambda k:k[1]==1)
T=total(a,lambda k:k[2]==1)
assert tuple(u+v for u,v in zip(C,I))==T
assert C[0]+I[0]==561105042810359
print('cross share in 1e-10',int(10**10*C[1]/T[2]),ceil(10**10*C[2]/T[1]))
slices=[total(a,lambda k:k[0]==s and k[2]==1) for s in range(6)]
old=list(map(int,next(s for s in (root/'chrono128.txt').read_text().splitlines() if s.startswith('37 ')).split()))
current=[38,total(b,lambda k:k[1]==1)[0],*bounds(T),*bounds(I)[1:],*bounds(C)[1:]]
for r in slices:current.extend(bounds(r)[1:])
assert old[0]==37 and len(current)==len(old)==21
for i in (3,5,7,11,13,15):assert current[i+1]<old[i]
for i in (17,19):assert current[i]>old[i+1]
assert current[9]==current[10]==old[9]==old[10]==0
print('chronological row in chrono128 format')
print(*current)
print('strict j=31..38 total and 101..997 decrease, 1009..9973 and >=10007 increase; j=38 inner and cross down PASS')
whole=bounds(total(a))
full_up=min(whole[-1],9264327851967869+bounds(T)[2])
print('full upper via j<=37 plus increment, direct sufficient allowance',full_up,44*10**15-full_up)
