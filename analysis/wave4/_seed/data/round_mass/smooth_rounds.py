import numpy as np, sys
X=10_000_000
is_p=np.ones(X+1,dtype=bool); is_p[:2]=False
for i in range(2,int(X**0.5)+1):
    if is_p[i]: is_p[i*i::i]=False
from sympy import factorint
def order(b,p):
    m=(p-1)//2; o=m
    for r in factorint(m):
        while o%r==0 and pow(b,o//r,p)==1: o//=r
    return o
out={3:[],5:[],7:[]}
for p in np.nonzero(is_p)[0]:
    p=int(p)
    if p%4!=3 or p<7: continue
    m=(p-1)//2
    # quick filter: need m to have a divisor structure; compute orders only if p-1 smooth-ish
    h3=order(9,p); h5=order(25,p)
    fs=set(factorint(h3))|set(factorint(h5))
    t=max(fs)
    if t<=7: out[t].append((p,h3,h5))
for t in out: print(t, len(out[t]), out[t][:25])
