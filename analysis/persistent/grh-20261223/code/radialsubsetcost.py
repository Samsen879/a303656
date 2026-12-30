"""Here: python3 -I -B -S code/radialsubsetcost.py | cmp - code/receipts/radialsubsetcost.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialgrid import hi
d=Path('code/receipts')
jumps=[s.split()for s in (d/'radialjump.txt').read_text().splitlines()
       if s[:2] in ('1 ','2 ','3 ') and s.split()[3]=='2']
tail=(d/'radialsubset.txt').read_text()
x=(d/'radialsubsetreal.txt').read_text()
assert len(jumps)==9 and tail.endswith('PASS\n') and x.endswith('PASS\n')
bounds={int(s.split()[0]):list(map(int,s.split()[1:]))for s in tail.split('28, 32, 40\n')[1].splitlines()if s[0].isdigit()}
assert len(bounds)==12
doc=Path('RADIALSUBSET.md').read_text()
def single(k):
    y,=[s for s in doc.split('## 5. 在桥段内使用')[0].splitlines()if s.startswith(k)]
    return y.split('|')[2:-1]
v=[int(r.split()[1])for r in tail.splitlines()[1:25]]
assert list(map(F,single('|上界|')))==[F((u+999)//1000,10**6)for u in v[:10]+[max(v[10:])]]
for j in range(10,21,2):
    assert single('|%d|'%j)==list(map(str,bounds[j]))
for j in range(1,9):
    y,=[s.split()for s in x.splitlines()if s.startswith('2 %d '%j)]
    assert [s.replace('−','-')for s in single('|%d|'%j)]==y[2::2]
    assert all(0<=int(b)-int(a)<=1 for a,b in zip(y[2::2],y[3::2]))
print('tables agree')
U=(0,135858294475706330,298800248421814150,232865206837245859)
P=[3,5,7,11,13,17,19,23,29,31]
print('K k max|E| rad(E) strict s log2 Q error x1e18 norm ceil for .02 x1e15')
seen=0
for K,k in [(9,8),(10,8),(12,12),(16,16),(20,20)]:
    r=next(j for j in range(1,11) if prod(P[:j])>=2**k*F('1.23')**j)-1
    lim=ceil(2**k*F('1.23')**r)
    for row in jumps:
        s,z,j,h,a,t,d=map(int,row[:7])
        w=bounds[K][{28:1,32:2,40:3}[z]]
        b=ceil(F(U[s],2**k))+w
        e=hi(F(b,10**18)+F('.0004'))
        v=hi(F(a,10**18)+(e+F(t+d,10**15))**2)
        if s==2 and (z==28 or K==16):
            val,=[t for t in doc.splitlines()if t.startswith('|%d|%d|%d|$2^{%d}$|'%(K,k,lim,z))]
            assert val.split('|')[5:-1]==[str(j),str(b),'.'+str(ceil(v*10**15)).zfill(15)]
            seen+=1
        print(K,k,r,lim,s,z,b,ceil(v*10**15))
assert seen==7
print('PASS')
