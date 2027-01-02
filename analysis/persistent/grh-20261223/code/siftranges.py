"""Here: python3 -I -B -S code/siftranges.py 251 8 > .work/siftranges251_8.txt"""
import math,sys
from fractions import Fraction as F
S=1<<150
def fourth(v):
    x=math.isqrt(math.isqrt(v))
    assert x**4<=v<(x+1)**4
    return x
def quarter(k,j):
    # x = 2^(k+j/4), log x >= (k+j/4)*.693.
    x=F(fourth(S**4<<(4*k+j)),S)
    z=F(fourth(int(x*S**4)),S)
    d=F(693*(4*k+j),4000)
    return (F(2,4*k+j)+F(192,100)/(z*d),1/x,
           (F(16,100)+F(96,100)/z)/(x*d))
def tag(q):
    return sum(q>b for b in [97,997,9973,2**18,2**21,2**24,2**28,2**32,2**40,2**48])
def generate(P,u,parts=False):
    kind=tag
    if parts:
        from pathlib import Path
        from bisect import bisect_right
        sys.path.insert(0,str(Path(__file__).resolve().parent))
        from cost39 import cuts
        def kind(q):return min(30,bisect_right(cuts,q)-1)
    assert P>=31 and u in (4,8,12,16)
    Q=1<<24
    f=bytearray(Q+1)
    data={}
    for q in range(3,Q,2):
        if f[q]:continue
        if q*q<Q:f[q*q::2*q]=bytes([1])*len(range(q*q,Q+1,2*q))
        if q<=P:continue
        j=(kind(q),(q**u).bit_length())
        t=data.setdefault(j,[0,0,0])
        t[0]+=(2*S+q-1)//q
        t[1]=max(t[1],(S+q-1)//q)
        t[2]+=(S+q*q-1)//(q*q)
    for k in range(24,64):
        for h in range(4):
            b=u*k+u//4*(h+1)
            j=(kind((1<<k)+1),b)
            assert j not in data
            data[j]=[math.ceil(S*x) for x in quarter(k,h)]
    print(P,u,len(data),S)
    for (g,b),(s,r,w) in data.items():
        assert 0<r<=s and s+r<S and w>0
        print(g,b,s,r,w)
if __name__=='__main__':generate(*map(int,sys.argv[1:3]),parts=sys.argv[3:]==['parts'])
