import ctypes, ctypes.util, sys
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
import numpy as np

sys.path.insert(0, "independent")
from rebuild import A,S,B,C,reconstructed
from plus_stock import stock
from plus_joint_certificate import P0 as P,P1 as Q
from phase_quotient import psi,MOD,PERIOD

N,V = 22610,isqrt(2*B*B+25)
bar,m = MOD//2,12*293*883
assert m==3104628 and bar%m==0 and PERIOD==1292
assert pow(3,(Q-1)//2,Q)==Q-1
pm = stock()

def chi(n):
    assert n%2
    return 1 if n%8 in (1,7) else -1

def sig(d):
    leg = 1 if pow(d,(Q-1)//2,Q)==1 else -1
    return psi(d%P,d%Q)%bar,chi(d)*leg

def pack(blocks):
    data = [(0,1,1,0)]
    base = 1
    for p,e in blocks:
        k,t = sig(p)
        data = [((j+z*k)%bar,s*t**z,d*p**z,a+base*z)
                for j,s,d,a in data for z in range(e+1)]
        base *= e+1
    return data

left,right = pack(pm[:16]),pack(pm[16:])
assert (len(left),len(right))==(98304,8192)
assert len({(q,t) for q,t,_,_ in left})==len(left)

W = 2*V-2*A
dd = isqrt(W*W-4*S*S)
lo,hi = isqrt((W-dd+1)//2-1)+1,isqrt((W+dd)//2)
leftmax = prod(p**e for p,e in pm[:16])
records = []
for l,h in ((2,N-2),(1,N-1)):
    low,high = (lo+3**h-1)//3**h,hi//3**l
    records.append({r[3] for r in right
                    if r[2]<=high and r[2]*leftmax>=low})
assert records[0]==records[1] and len(records[0])==1000
assert prod(p**e for p,e in pm[:-2])<low
assert pm[-1][0]*pm[-2][0]>high
assert sha256(b"".join(k.to_bytes(2,"little")
                       for k in sorted(records[0]))).hexdigest()==(
    "853e06ffa763de97c4ae9e7fa4e475af58b4aff56bd92f23c6c563304d5127cc")
groups = {k:[r for r in right if r[3] in records[0] and (r[3]>>11)==k]
          for k in (1,2)}
assert [len(z) for z in groups.values()]==[500,500]

# The GMP integer layout used by the executor's libgmp.
class Z(ctypes.Structure):
    _fields_ = [("alloc",ctypes.c_int),("size",ctypes.c_int),
                ("data",ctypes.c_void_p)]

gmp = ctypes.CDLL(ctypes.util.find_library("gmp"))
I,sz = ctypes.POINTER(Z),ctypes.c_size_t
gmp.__gmpz_init.argtypes = [I]
gmp.__gmpz_clear.argtypes = [I]
gmp.__gmpz_mul.argtypes = [I,I,I]
gmp.__gmpz_import.argtypes = [
    I,sz,ctypes.c_int,sz,ctypes.c_int,sz,ctypes.c_void_p]
gmp.__gmpz_export.argtypes = [
    ctypes.c_void_p,ctypes.POINTER(sz),ctypes.c_int,sz,ctypes.c_int,sz,I]
gmp.__gmpz_export.restype = ctypes.c_void_p
for name in ("init","clear","mul","import"):
    getattr(gmp,"__gmpz_"+name).restype = None

def arr(rows,sgn):
    out = np.zeros(m,dtype="<u4")
    for k,t,_,_ in rows:
        if t==sgn:
            out[k%m]+=1
    return out

def conv(u,v):
    mass = int(u.sum())*int(v.sum())
    assert mass<2**32
    buf = np.zeros(2*m,dtype="<u4")
    a,b,c = Z(),Z(),Z()
    for x in (a,b,c):
        gmp.__gmpz_init(ctypes.byref(x))
    try:
        for x,f in ((a,u),(b,v)):
            gmp.__gmpz_import(ctypes.byref(x),m,-1,4,-1,0,f.ctypes.data)
        gmp.__gmpz_mul(ctypes.byref(c),ctypes.byref(a),ctypes.byref(b))
        nout = sz()
        gmp.__gmpz_export(buf.ctypes.data,ctypes.byref(nout),
                          -1,4,-1,0,ctypes.byref(c))
        assert nout.value<=2*m-1
    finally:
        for x in (a,b,c):
            gmp.__gmpz_clear(ctypes.byref(x))
    out = buf[:m]+buf[m:]
    assert int(out.sum())==mass
    return out

lefts = [arr(left,s) for s in (1,-1)]
tot = [np.zeros(m,dtype="<u4") for _ in (0,1)]
for sector,rs in groups.items():
    ds = [arr(rs,s) for s in (1,-1)]
    for i in (0,1):
        val = conv(lefts[0],ds[i])+conv(lefts[1],ds[1-i])
        k = int(val.argmax())
        direct = sum(int(lefts[j][(k-x)%m])*int(ds[j^i][x])
                     for j in (0,1) for x in np.flatnonzero(ds[j^i]))
        assert direct==int(val[k])==25
        tot[i]+=val
        print("CHAMBER",sector,(1,-1)[i],25,k)
assert [int(x.max()) for x in tot]==[38,41]

def decode(n):
    d = 1
    for p,e in pm:
        n,j = divmod(n,e+1)
        d *= p**j
    assert not n
    return d

for k in (238971123,246541220):
    d = decode(k)
    assert sig(d)==(347121453,1)
    assert k//len(left) not in records[0]
    print("COLLISION OUTSIDE HEIGHT",k,d.bit_length())

G = A//(16*C*P*Q)
assert gcd(G,6*P*Q)==1 and G*16*C*P*Q==A
cases = 0
for rec,(a,_,_,_) in reconstructed():
    D = a//3**rec["phase"]
    for p in (2,P,Q):
        while D%p==0:
            D//=p
    assert G%D==0
    g = psi(D%P,D%Q)
    for v,i,j in product((1,3),(0,1),(0,1)):
        t = 2**v*P**i*Q**j
        tp = 16*P*Q//t
        a0,b0 = t*D,tp*(G//D)
        e0,e1 = (1 if not i else -1),(1 if not j else -1)
        x = (a0 if e0==1 else b0*pow(3,N,P))%P
        y = (a0 if e1==1 else b0*pow(3,N,Q))%Q
        u = t%P if e0==1 else pow(tp*(G%P)*pow(3,N,P),-1,P)
        w = t%Q if e1==1 else pow(tp*(G%Q)*pow(3,N,Q),-1,Q)
        assert psi(pow(x,e0,P),pow(y,e1,Q))==(g+psi(u,w))%MOD
        cases+=1
assert cases==80
print("SHIFT",cases,"CANONICAL ENDPOINT CAP",16*25)
