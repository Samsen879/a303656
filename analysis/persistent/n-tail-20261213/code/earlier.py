#!/usr/bin/env python3
"""Here: python3 -I -B code/earlier.py test .work/earlier ; python3 -I -B code/earlier.py read code/receipts/earlier2b.txt code/receipts/dual2b.txt"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from math import prod,ceil
from pathlib import Path
from subprocess import check_output
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from anchor_dual import fk,Cell,entries,I,kappa,band,weights,base,safety,limit,rnd,weight,parse
from energy import fac

def unpack(out):
    lines=out.splitlines()
    y,z,*param=map(int,lines[0].split()[1:])
    assert param==[44,48,36,62]
    data=[]
    for l in lines[1:]:
        row=list(map(int,l.split()[1:]))
        k,p,a,t,u,v,x,j,*fees=row
        assert k==len(data) and p<=a<=2*p and u+x==v<=t and len(fees)==8
        assert all(i>=0 for i in row)
        for h in range(2):assert fees[h]<=fees[2+h]<=fees[4+h] and fees[h]<=fees[6+h]
        assert all(fees[i]<=fees[i+1] for i in range(0,8,2))
        data.append(row[1:])
    assert len(data)==6
    return y,z,data

def coeffs(z):
    cols={}
    for h in (0,1):
        c=F(1)
        for q in fk.primes_upto(z//2)[1:]:
            k=q if q<65536 else q|1023
            if h or (k,h) not in cols:cols[k,h]=c
            c=rnd(c*(1+I(q)/(q-1)),48,h)
    def get(q,m,h):
        v=cols[q if q<65536 else q|1023,h]
        for l,e in sorted(fac(m).items()):
            v=rnd(v*I(l)*F(e+1+F(1,l-1),l**e)/(1+I(l)/(l-1)),48,h)
        return v
    return get

def window(exe,Y,Z):
    y,z,data=unpack(check_output([exe,str(Y),str(Z)],text=True))
    assert (y,z)==(Y,Z)
    cells=[(p,Cell(*fk.periods(p))) for p in fk.inert_primes(7,Z) if p>Y]
    sums=[[0]*15 for _ in range(6)]
    for _,x in cells:sums[band(x.ell)][0]+=1
    old=defaultdict(dict)
    get=coeffs(Z)
    for p,x,i,n,m,K,size in entries(cells):
        q=x.ell;j=(p-1)//(2*n)
        s=sums[band(q)];s[1]+=1;s[6]=max(s[6],j)
        v=(9,25)[i]
        A=[[],[],[],[]]
        previous=dict(old[i,n])
        for t in range(1,j,2):
            c=1+2*n*t
            if c<=Y:continue
            s[2]+=1
            A[3].append(F(1))
            d=max(fac(t),default=1)
            r=prod((I(l) for l in fac(t) if l<q and n%l),start=F(1))
            ab=pow(v,n,c)==1
            cd=pow(v,n*t//d,c)==1
            if c in previous:
                assert ab and previous[c]<=r
                del previous[c]
            assert not ab or cd
            if ab:A[1].append(r);s[3]+=1
            if cd:A[2].append(r);s[4]+=1
            if cd and not ab:s[5]+=1
        assert not previous
        for h in (0,1):
            w=weight(x,i,m,K,size,h)
            assert w>=0
            c=get(q,m,h)*2*kappa(q)/((q-1)*(n//m))
            for u,l in enumerate(A):
                b=rnd(w*(w+2*sum(rnd(r,44,h) for r in l)),36,h)
                s[7+h+2*u]+=int(rnd(c*b,62,h)*2**62)
        old[i,n][p]=weight(x,i,m,K,size,0)
    for a,b in zip(data,sums):
        assert a==b,(a,b)
    print(Y,Z,len(cells),sum(s[2] for s in data),sum(s[3] for s in data),sum(s[5] for s in data),"PASS")

def test(exe):
    for a,b in [(20,300),(100,9600),(300,20000),(5000,24000),(129996,136000),(700000,711000)]:
        window(exe,a,b)

def read(path,previous):
    Y,Z,data=unpack(Path(path).read_text())
    assert (Y,Z)==(400000000,2000000000)
    hdr,other=Path(previous).read_text().split('\n',1)
    _,_,_,check=parse(other)
    assert int(hdr.split()[1])==sum(s[0] for s in data)==38443908
    def printbounds(a):
        print(" ".join(str((ceil if i%2 else int)(v*10**15)) for i,v in enumerate(a)))
    totals=[F(0)]*8
    for k,s in enumerate(data):
        assert s[1]==check[k][1]+check[k][6]
        assert s[7]<=check[k][-1]
        assert s[9]>=check[k][-1]
        row=[F(x,2**62) for x in s[7:]]
        print(k,*s[:7],end=" ")
        printbounds(row)
        for i,a in enumerate(row):totals[i]+=weights[k]*a
    print("all",*[sum(s[j] for s in data) for j in range(6)],max(s[6] for s in data))
    printbounds(totals)
    assert safety+limit<1
    assert totals[3]<limit<totals[6]
    print("analogue of (A12)",ceil((safety+totals[3])*10**15),ceil((safety+totals[5])*10**15))

if __name__=='__main__':
    assert __debug__
    {"test":test,"read":read}[sys.argv[1]](*sys.argv[2:])
