"""Here: python3 -I -B -S code/radialpowercost.py | cmp - code/receipts/radialpowercost.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallead import inputs,hi
d=Path('code/receipts')
V=(0,135858294475706330,298800248421814150,232865206837245859)
def base(s,z):
    jump=[r.split()for r in(d/'radialjump.txt').read_text().splitlines()]
    power=[r.split()for r in(d/'radialpower.txt').read_text().splitlines()]
    v,=[r for r in jump if r[:2]==[str(s),str(z)] and r[3]=='2']
    A,t=map(int,v[4:6])
    g={28:6,32:7,40:8}[z]
    A=ceil(A-sum(inputs(s)[2][1:g+1])*10**18)
    h,=[row for row in power if row[:1]==['ceil'] and row[-4]==str(z)]
    return A,t,int(h[-3]),int(h[-1])
def total(b,D,p=F('.0004')):
    a,t,h,j=b
    z=hi(p+F(D,10**18))+F(j,10**15)
    return ceil(hi(F(a,10**18)+(F(t,10**15)+hi(F(h,10**18)+z*z))**2)*10**15)
def verify():
    doc=Path('RADIALPOWER.md').read_text().split('## 5. 核验')[1]
    parts=[w for w in doc.splitlines()if w.startswith('|')and w[1].isdigit()]
    pt=[r.split()for r in(d/'radialpower.txt').read_text().splitlines()]
    real=[r.split()for r in(d/'radialpowerreal.txt').read_text().splitlines()if r.startswith('2 ')]
    l1=[r[1:]for r in pt if r[:1]==['E']]
    l2=[r[-4:]for r in pt if r[:1]==['ceil']]
    l3=[[r[1]]+r[2::2]for r in real]
    assert (len(l1),len(l2),len(l3))==(8,3,8)
    assert all(0<=int(b)-int(a)<=1 for row in real for a,b in zip(row[2::2],row[3::2]))
    for t,r in zip(parts,l1+l2+l3):
        assert t.replace('−','-').split('|')[1:-1]==r,(t,r)
    print('support, cutoffs, pair coefficients PASS')
if __name__=='__main__':
    verify()
    print('s log2Q k A x1e18 t x1e15 H x1e18 J x1e15 D x1e18, norm example x1e15')
    for s in [1,2,3]:
        for z in [28,32,40]:
            b=base(s,z)
            for k in [12,16,20]:
                D=ceil(F(V[s],2**k))
                print(s,z,k,*b,D,total(b,D))
    print('PASS')
