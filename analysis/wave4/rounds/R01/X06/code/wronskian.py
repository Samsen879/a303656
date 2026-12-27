"""Direct finite-field cell scan for the reported degree-five Wronskian control."""
from collections import Counter

p,m=4987,831
assert all(p%d for d in range(2,71))
def label(x):
    return pow(x,m,p)

cells=Counter((label(x),label(1-x)) for x in range(2,p))
peak=max(size for (a,b),size in cells.items() if a!=1 and b!=1 and a!=-b%p)
def bound(d):
    r=d*(d+3)//2
    return (d*m+3*d-d*(d+1)*(d+2)//2+r*(r-1)//2)//r
assert (bound(2),bound(5),peak)==(333,212,150)
print("S2 Wronskian witness p=4987 M=831 flags=0: degree 2/5 bounds 333/212, peak 150")
