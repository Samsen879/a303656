from collections import defaultdict
from hashlib import sha256
from math import lcm
from support import support, Y, W13, P0, Q0
from catalog import sift, factor

def run():
    R,W,*_=support()
    H={p for p,(_,a,b,q,e) in R.items() if p>=q*q}
    F=H|W13|set().union(*(W[q] for q in W if 101<q<=2213))
    def h(q):
        e=1
        while 2*q**(e+1)<=Y:e+=1
        return e
    B={p for p in F if R[p][3]<=101 or R[p][4]<h(R[p][3])}
    U=F|{p for p,(_,a,b,q,e) in R.items() if q>101 and p<2*q**(e+1)}
    assert len(F)==66260 and len(B)==58496 and len(F-B)==7764 and len(U)==348431
    sp=sift(Y)
    depth=[{2:7},{2:7}]
    def add(p):
        for j,n in enumerate(R[p][1:3]):
            e=int(n%p==0)
            D=factor(n//p if e else n,sp)
            if e:D[p]=e
            for q,k in D.items():depth[j][q]=max(k,depth[j].get(q,0))
    for p in B:add(p)
    for q in W:
        if 101<q<=2213:
            assert all(D.get(q,0)<h(q) for D in depth)
    M,N=(lcm(128,*(R[p][i] for p in B)) for i in (1,2))
    assert M%P0==N%Q0==0
    Next=defaultdict(list)
    for p in U-B:
        m,a,b,q,e=R[p]
        assert q>101 and p<2*q**(e+1)
        if p==q:
            assert p%4==1 and e==1
        else:
            t,r=divmod(p-1,2*q**e)
            assert r==0 and 1<=t<q
        Next[q,e,1 if a%q**e==0 else 0].append(p)
    s=[]
    keys=defaultdict(int)
    for (q,e,label),P in sorted(Next.items()):
        i=1-label
        assert depth[i].get(q,0)<e and len(P)<q
        assert all(R[p][i+1]%q**e==0 for p in P)
        for p in P:add(p)
        keys[q,e]+=len(P)
        s.append((q-len(P),q,e,i,len(P)))
    assert all(k<q for (q,e),k in keys.items())
    print('frontier',len(F),len(B),len(U),'axis groups',len(Next),
          'combined groups',len(keys),'min slack',min(s))
    print('expanded prefix identities',sha256(''.join(f'{p}\n' for p in sorted(U)).encode()).hexdigest())
if __name__=='__main__':run()
