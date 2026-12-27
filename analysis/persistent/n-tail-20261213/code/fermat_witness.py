#!/usr/bin/env python3
"""Here: python3 -I -B -S code/fermat_witness.py .work/fcrt .work/fbasis .work/fcrt.bin .work/fbasis.bin code/receipts/fcrt.txt code/receipts/fbasis.txt"""
import sys
from pathlib import Path
from subprocess import check_output, DEVNULL
from random import Random
from struct import pack
from tempfile import TemporaryDirectory
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

X,Y=10**9+7,10**9+9

def numbers(path,num):
    with open(path,'rb') as f:
        for j in range(num):
            h=f.read(4);assert len(h)==4
            m=int.from_bytes(h,'big',signed=True)
            z=f.read(abs(m));assert len(z)==abs(m)
            yield int.from_bytes(z,'big')*(-1 if m<0 else 1)
        assert not f.read(1)

def check(C,B,c,b,large=False):
    # No large multiplications here. The C++ verify modes check determinant
    # and reductions with the full integers. Check small cases both ways.
    M,R=numbers(C,2)
    assert M>1 and 0<=R<M
    x,y,t,u=numbers(B,4)
    d=M.bit_length()
    bits=max(abs(x)+abs(t),abs(y)+abs(u)).bit_length()
    assert list(map(int,c.split()[2:]))==[d,M%X,R%X,M%Y,R%Y]
    assert b.splitlines()[0]==f"basis {d} {M%X} {R%X}"
    assert len(b.splitlines())==6
    for i,a in enumerate((x,y,t,u)):
        assert list(map(int,b.splitlines()[i+1].split()))==[(a>0)-(a<0),a.bit_length(),a%X,a%Y]
    assert b.splitlines()[-1]==f"bound_bits {bits} gap_doubled {2*bits-d}"
    if large:
        assert c.split()[:2]==['fermat_crt','48780228']
        assert 1409767562<=d<=1409767562+48780228
        assert 9**100000<2**316993 and 25**250<2**1161
        assert 316993*250*47>=1161*32*100000
        H=594372000000
        assert 6*10**12*316993//3200000+10**7+80+38*1210<=H
        N=(1000*(d-1)-H+bits-1)//bits
        assert 1100<N<=1200
        print("M bits",d,"B bits",bits,"vanish through",N-1,"margin bits",
              1000*(d-1)-H-(N-1)*bits,"next margin",1000*(d-1)-H-N*bits)
        print("lower bound for nonzero vector norm 2^",d-2-bits)
        return
    assert abs(x*u-y*t)==M and (x*R-y)%M==(t*R-u)%M==0
    return M,R

def small(crt,basis):
    gen=Random(724182)
    primes=list(fk.inert_primes(7,25000))
    with TemporaryDirectory(dir='.work') as folder:
        A,C,B=[str(Path(folder,z)) for z in ('rows','crt','basis')]
        for n in [1,3,16,17,63,100,1111]:
            for mode in ['zero','random','short','actual']:
                M=1;R=0
                with open(A,'wb') as f:
                    for p in gen.sample(primes,n):
                        if mode=='zero':v=0
                        if mode=='random':v=gen.randrange(p)
                        if mode=='short':v=17*pow(5,-1,p)%p
                        if mode=='actual':
                            g,h=[a*((pow(a,p-1,p*p)-1)//p)%p for a in (9,25)]
                            if not g:continue
                            v=h*pow(g,-1,p)%p
                        f.write(pack('<II',p,v))
                        R+=M*((v-R)*pow(M,-1,p)%p);M*=p
                a,c=[check_output([crt,k,A,C],text=True,stderr=DEVNULL) for k in ['make','verify']]
                z,b=[check_output([basis,k,C,B],text=True,stderr=DEVNULL) for k in ['make','verify']]
                assert a==c and z==b and (M,R)==check(C,B,c,b)
    print("28 windows with exact determinant and both congruences PASS")
if __name__=='__main__':
    small(*sys.argv[1:3])
    if len(sys.argv)>3:
        check(*sys.argv[3:5],*(Path(f).read_text() for f in sys.argv[5:7]),large=True)
