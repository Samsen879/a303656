"""Independent ramified exhaustions and trace-mask reconstruction."""
from itertools import product
from hashlib import sha256

from degree16_base import (G,J,Hminus as H,t,F0,mul,shift,rem,bits,digits,
                           bitrem,bitmul,divide,inverse_mod,q)

assert sha256(open("sources/mod16/classifier.py","rb").read()).hexdigest()==(
    "8d7871d90415bf482333e90502aec08b5edbbbbb14001714ce991b085847f3c0")
S=[10,8,8,8,0,0,0,0,0,0,2,0,1,1,5,1,1]
k=-F0//4

def split(f,n,pow2):
    """Hensel lift with the correction obtained by polynomial CRT."""
    a=[0]*n+[1]
    top=[x%2 for x in f[n:]]
    bv=bits(top)
    av=1<<n
    ia=inverse_mod(bv,av)
    ib=inverse_mod(av,bv)
    for j in range(1,pow2):
        m=1<<j
        old=mul(a,top)
        assert all((x-y)%m==0 for x,y in zip(f,old))
        error=bits([(x-y)//m for x,y in zip(f,old)])
        da=digits(bitrem(bitmul(ia,error),av))
        db=digits(bitrem(bitmul(ib,error),bv))
        for z,x in enumerate(da): a[z]+=m*x
        for z,x in enumerate(db): top[z]+=m*x
    assert not any(rem(f,a,1<<pow2)) and a[0]%4==2
    return a

def valuation_truncated(v,n,e):
    if not v: return 1000
    return e*((v&-v).bit_length()-1)+n

def ramified_square(B,a,squares):
    e=len(B)-1
    N=2*e+5
    modulus=1<<((N+e-1)//e)
    tgt=rem(a,B,modulus)
    assert min(valuation_truncated(x,i,e) for i,x in enumerate(tgt))==4
    cut=[1<<max(0,(N-i+e-1)//e) for i in range(e)]
    target=tuple(x%m for x,m in zip(tgt,cut))
    for poly in squares:
        value=rem(poly,B,modulus)
        if all(x%m==y for x,m,y in zip(value,cut,target)):
            return True
    return False

def unit_squares(e):
    out=[]
    for w in product((0,1),repeat=e):
        u=[1]+list(w)
        out.append([0]*4+mul(u,u))
    return out

def change(a,b=0):
    v=S.copy()
    for i in range(5): v[i]+=4*((a>>i)&1)
    v[0]+=8*b
    return v

s4,s12=unit_squares(4),unit_squares(12)
j4=split(shift(J,-t),4,4)
assert j4==[14,14,6,6,1]
ordin=[a for a in range(32) if ramified_square(split(change(a),12,3),H,s12)]
branch=[(a,b) for a in range(32) for b in (0,1)
        if ramified_square(j4,mul([-5*k*t,5*k],change(a,b)),s4)]
assert ordin==[0,15,20,27]
assert branch==[(0,0),(4,1),(11,0),(15,1),(16,1),(20,0),(27,1),(31,0)]

def trace(a,f):
    s=0
    for _ in range(f.bit_length()-1):
        s^=a
        a=bitrem(bitmul(a,a),f)
    assert s in (0,1)
    return s

def mask(a,f):
    return sum(trace(bitrem(a<<i,f),f)<<i for i in range(16))

f8,f4=505,31
f19,r=divide(bits(G),f8)
assert not r
dH=bits([i*x for i,x in enumerate(H)][1:])
dS=bits([i*x for i,x in enumerate(S)][1:])
U=bitrem(bitmul(bitrem(dH,f4),inverse_mod(bitrem(bitmul(dS,bits(H)),f4),f4)),f4)
masks=[65535,mask(inverse_mod(bitrem(bits(S),f8),f8),f8),
       mask(inverse_mod(bitrem(bits(S),f19),f19),f19),mask(U,f4)]
assert masks==[0xffff,0x8fd6,0x9710,0x18c6]

# The earlier exact witness fixes the affine constants of the trace equations.
star=shift(q,-t)
star=[x*pow(star[-1],-1,16)%16 for x in star]
delta=[(a-b)%16 for a,b in zip(star,S)]
assert all(x%4==0 for x in delta)
a=sum(((v//4)&1)<<i for i,v in enumerate(delta[:16]))
assert all((a&m).bit_count()%2==0 for m in masks) and (a&31,delta[0]//8)==(15,1)
kept={(a,b):sum(1 for q0 in range(a,65536,32) if all((q0&m).bit_count()%2==0 for m in masks))
      for a,b in branch if a in ordin}
assert kept=={(0,0):256,(15,1):256,(20,0):256,(27,1):256}
assert sum(kept.values())*2**15==33554432
print("trace masks",[hex(a) for a in masks])
print("passing low patterns",kept,"mod-16 classes",sum(kept.values())*2**15)
