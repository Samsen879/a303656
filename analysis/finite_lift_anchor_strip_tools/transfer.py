from replay import *

def lift_data(C,q):
    B={p:ab for p,ab in C.items() if all(a%q for a in ab)}
    M,N=(lcm(*(ab[i] for ab in B.values())) for i in (0,1))
    classes=defaultdict(list)
    for p,(a,b) in C.items():
        if p in B: continue
        if p%4!=3 or q*M%a or q*N%b: return None
        x,y=pow(9,M,p),pow(5,18*N,p)
        assert (x,y)!=(1,1) and pow(x,q,p)==pow(y,q,p)==1
        if 1 in (x,y):
            classes['x' if y==1 else 'y'].append((p,0))
            continue
        d=next(k for k in range(1,q) if pow(y,k,p)==x)
        G=[pow(x,j,p) for j in range(q)]
        rep={}
        for z in range(1,p):
            if z not in rep:
                for v in G: rep[z*v%p]=z
        cap=max(Counter((rep[z],rep[(1-z)%p]) for z in range(2,p)).values())
        classes[d].append((p,cap))
    return tuple(classes.values())

def optimize(q, C):
    profiles={():0}
    for group in C:
        caps=sorted((v for _,v in group),reverse=True)
        nxt={}
        for sizes,old in profiles.items():
            for i in range(len(caps)+1):
                key=tuple(sorted(sizes+(i,))) if i else sizes
                v=old+sum(caps[:len(caps)-i])
                nxt[key]=max(nxt.get(key,-1),v)
        profiles=nxt
    best={}
    for sizes,P in profiles.items():
        m=sum(sizes)
        d=max(sizes,default=0)
        prev=q*m+P-d*(m-d)
        new=bound(q,m,list(sizes),P) if len(sizes)>=2 else prev
        o,n=best.get(m,(-1,-1))
        best[m]=max(o,prev),max(n,new)
    return best
if __name__=='__main__':
    for Y,q in ((20483,19),(25000,19),(30000,23),(35803,23),(40000,23)):
        C=lift_data(reduced_core(Y),q)
        best=optimize(q,C)
        if Y==20483:
            assert [best[m] for m in (20,21,22)]==[(363,359),(363,360),(375,371)]
        useful=[(m,a,b) for m,(a,b) in best.items() if a>=q*q>b]
        imp=[(m,a,b) for m,(a,b) in best.items() if a>=q*q and b<a]
        print(Y,q,len(sum(C,[])) if isinstance(C,list) else sum(map(len,C)),'closures',sorted(useful),'other',sorted(imp)[:8])
