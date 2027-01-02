# Replay: TMPDIR="$PWD/.work" timeout 7200 python3 -I -B -S code/siftrest_full.py | cmp - code/receipts/siftrest_full.txt
"""Repeat the weighted cell calculation with the exact common index C=d."""
import sys
from pathlib import Path
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from siftrest import G,RG,LG,NMAX,prepare,cell,precalc,up

def local():
    ps=[7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67]
    assert prod(ps)*71>2**80
    a=18
    assert (3**6)*5**3 < 18**4
    for p in ps:
        c=next(k for k in range(1000,1500) if k**(p-1)>=p*1000**(p-1))
        a*=c
    assert a<256*1000**len(ps)
    print('local',prod(ps)*71,a,1000**len(ps))
    qs=[p for p in range(3,98,2) if all(p%q for q in range(3,p,2))]
    b=97*prod(p*(p-1)+1 for p in qs)
    c=96*prod(p*(p-1) for p in qs)
    assert 100*b<131*c
    print('euler',b,c)

def weights():
    N=18
    phi=list(range(1<<N))
    for d in range(3,1<<N,2):
        if phi[d]==d:
            for i in range(d,1<<N,2*d):
                phi[i]-=phi[i]//d
    out={}
    for n in range(7,81):
        T=1<<(n-1)
        if n<=N:
            D=range(T+1,2*T,2)
            out[n]=(len(D),sum(up(G,d*d*phi[d]) for d in D),sum(up(G,d) for d in D))
        else:
            assert 1310*(3*T+16*(1+n))<=246*16*T
            assert 1000*2<=6*T
            out[n]=(T//2,up(246*G,1000*T*T),up(35*G,100))
    return out

def anchored(j,n):
    T=1<<(n-1)
    assert 6*(n-1)<j
    if 6*n<=j:
        H=2*T
    else:
        lo,hi=T,2*T
        while lo+1<hi:
            m=(lo+hi)//2
            if m**6>=1<<j:
                hi=m
            else:
                lo=m
        H=hi
        assert (H-1)**6 < 1<<j <= H**6
    x=H//2
    count=up(x*x-(T//2)**2,2*T)
    Z=up(G*(x-T//2),2*T)
    Y=up(131*G*(2*H*(n+1)+T*(H-T)),400*T**3*H)
    return count,Y,Z

def main():
    prep=prepare()
    W=weights()
    prep=(prep[0],W,*prep[2:])
    tab=precalc(prep[0],prep[3][-1])
    print('scale',G,RG,LG,NMAX)
    local()
    count=0
    for n in range(7,81):
        print('index',n,*W[n])
        for j in range(max(41,16*(n-1)//5+1),256):
            val=cell(j,n,prep,tab,full_index=True)
            print('cell',j,n,*(up(v*RG) for v in val))
            count+=1
    nanch=0
    for n in range(19,44):
        for j in range(max(184,6*(n-1)+1),256):
            W[n]=anchored(j,n)
            val=cell(j,n,prep,tab,full_index=True)
            print('anchor',j,n,*(up((v<<n)*RG) for v in val))
            nanch+=1
    print('done',count,nanch)
if __name__=='__main__':
    main()
