"""Independent (Claude) recomputation of the Theorem R(K) budgets of PR #50.
Written from the definitions in REPORT.md 3.3, without importing producer code.
Inputs used from the producer: the catalogue prime list (p, h3, h5) and the nu0 tables.
Everything else (orders, supports, fibre maxima, masses, rho, budgets) is recomputed here.
Exact fibre maxima are computed lazily: a prime starts with a rigorous upper bound and is
computed exactly only if it enters a top-k sum of some budget row.
"""
import json, sys, math
from fractions import Fraction as Fr
import numpy as np

UNIT = 10**15
def up(fr): return -((-fr.numerator*UNIT)//fr.denominator)

def factor_small(n):
    f=[]; d=2
    while d*d<=n:
        if n%d==0:
            f.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: f.append(n)
    return f

def is_prime(n):
    if n<2: return False
    if n%2==0: return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True

def exact_order(b,p,cand):
    # cand = claimed order; verify b^cand == 1 and minimality
    assert pow(b,cand,p)==1
    for q in factor_small(cand):
        assert pow(b,cand//q,p)!=1
    return cand

def load_catalogue(path):
    rows=json.load(open(path))['rows']
    out=[]
    for r in rows:
        if r.get('mod4')!=3 or r['p']<=3: continue
        p,h3,h5=r['p'],r['h3'],r['h5']
        assert p%4==3 and h3%2==1 and h5%2==1
        exact_order(9,p,h3); exact_order(25,p,h5)
        supp=sorted(set(factor_small(h3))|set(factor_small(h5)))
        out.append(dict(p=p,h3=h3,h5=h5,H=max(h3,h5),supp=supp,Pp=max(supp)))
    return out

def fibre_weighted_max(p,h3,h5,c,wtab=None,g3=1,g5=1):
    """max_z sum over (a,b) in Z/h3 x Z/h5 with 3^c1 9^a + 5^c2 25^b = z of weight(a mod g3, b mod g5).
    Returns an exact Fraction relative to total weight (i.e. a probability)."""
    A=np.array([pow(3,c[0]+2*i,p) for i in range(h3)],dtype=np.int64)
    B=np.array([pow(5,c[1]+2*j,p) for j in range(h5)],dtype=np.int64)
    Z=(A[:,None]+B[None,:])%p
    if wtab is None:
        _,cnt=np.unique(Z.ravel(),return_counts=True)
        return Fr(int(cnt.max()),h3*h5)
    W=wtab[np.arange(h3)[:,None]%g3, np.arange(h5)[None,:]%g5]   # integer weights
    u,inv=np.unique(Z.ravel(),return_inverse=True)
    s=np.bincount(inv,weights=W.ravel().astype(np.float64))
    # exact recheck of the argmax in integers
    k=int(np.argmax(s)); zs=int(u[k])
    mask=(Z==zs)
    tot_cell=int(W[mask].sum())
    # guard against float ties: recheck top few
    order=np.argsort(-s)[:5]
    best=max(int(W[(Z==int(u[j]))].sum()) for j in order)
    return Fr(best, int(wtab.sum())*(h3//g3)*(h5//g5)) if False else Fr(best*g3*g5, int(wtab.sum())*h3*h5)

def marginal(nu0,N0,g3,g5):
    m=np.zeros((g3,g5),dtype=np.int64)
    for x in range(N0):
        for y in range(N0):
            m[x%g3,y%g5]+=nu0[x][y]
    return m

def run(catalogue, K, mode, nu_paths=None, exact_limit=2_000_000, lazy_limit=40_000_000):
    rows=load_catalogue(catalogue)
    Bcut=max(r['H'] for r in rows)+1
    B=1<<(Bcut-1).bit_length()
    report={}
    import os
    CLS=os.environ.get('CLS','00,01,10,11').split(',')
    for idx,cs in enumerate(['00','01','10','11']):
        if cs not in CLS: continue
        c=(int(cs[0]),int(cs[1]))
        if mode=='haar':
            nu=None; N0=1; rho_cache={}; rho_max=Fr(1)
        else:
            cert=json.load(open(nu_paths[idx])); assert cert['class']==cs
            nu=cert['nu0']; N0=cert['N0']; rho_cache={}
            tot=sum(map(sum,nu))
            rho_max=Fr(max(max(r) for r in nu)*N0*N0, tot)
        def rho(g3,g5):
            if (g3,g5) not in rho_cache:
                m=marginal(nu,N0,g3,g5) if nu is not None else np.ones((1,1),dtype=np.int64)
                rho_cache[(g3,g5)]=(Fr(int(m.max())*g3*g5,int(m.sum())), m)
            return rho_cache[(g3,g5)]
        tau=up(rho_max/B)
        mass={}; status={}
        def exact_mass(r):
            p,h3,h5=r['p'],r['h3'],r['h5']
            if nu is None or not (set(r['supp'])&{3,5}):
                return fibre_weighted_max(p,h3,h5,c)
            g3,g5=math.gcd(h3,N0),math.gcd(h5,N0)
            _,m=rho(g3,g5)
            return fibre_weighted_max(p,h3,h5,c,m,g3,g5)
        for r in rows:
            if r['h3']*r['h5']<=exact_limit:
                mass[r['p']]=up(exact_mass(r)); status[r['p']]='exact'
            else:
                g3,g5=(math.gcd(r['h3'],N0),math.gcd(r['h5'],N0)) if nu is not None else (1,1)
                rr=rho(g3,g5)[0] if nu is not None else Fr(1)
                mass[r['p']]=up(rr*Fr(1,r['H'])); status[r['p']]='bound'
        Pp={r['p']:r['Pp'] for r in rows}; byp={r['p']:r for r in rows}
        primesM=[M for M in range(11,K+1) if is_prime(M)]
        def pool(pred):
            ws=sorted(((mass[p],p) for p in mass if pred(p)),reverse=True)
            return ws
        def topk(ws,k):
            vals=[w for w,_ in ws if w>tau]
            s=sum(vals[:k]); 
            if k>len(vals): s+=(k-len(vals))*tau
            return s
        def refine(ws,k):
            # make the top-k (by current upper bounds) exact, repeat until stable
            changed=True
            while changed:
                changed=False
                ws.sort(reverse=True)
                for w,p in ws[:k]:
                    if status[p]=='bound' and byp[p]['h3']*byp[p]['h5']<=lazy_limit:
                        mass[p]=up(exact_mass(byp[p])); status[p]='exact'; changed=True
                if changed:
                    ws[:]=[(mass[p],p) for _,p in ws]
            return ws
        rows_out=[]; worst=(0,None)
        core7=sum(mass[p] for p in mass if p<=7)
        base_pool=refine(pool(lambda p:p>7 and Pp[p]<=7),K)
        v=core7+topk(base_pool,K); rows_out.append(('base',v)); worst=max(worst,(v,'base'),key=lambda x:x[0])
        for M in primesM:
            core=sum(mass[p] for p in mass if p<=M)
            act=pool(lambda p:p>M and Pp[p]==M); ina=pool(lambda p:p>M and Pp[p]<M)
            for t in range(M,K+1):
                a=refine(act,t); i=refine(ina,K-t)
                v=core+topk(a,t)+topk(i,K-t)
                if v>worst[0]: worst=(v,(M,t))
        report[cs]=dict(worst=worst[0]/UNIT,at=worst[1],tau=tau/UNIT,rho_max=float(rho_max),
                        exact=sum(1 for s in status.values() if s=='exact'),
                        pass_=worst[0]<UNIT)
        print(cs,report[cs],flush=True)
    return report

if __name__=='__main__':
    cat=sys.argv[1]; K=int(sys.argv[2]); mode=sys.argv[3]
    nus=sys.argv[4:8] if mode!='haar' else None
    rep=run(cat,K,mode,nus)
    json.dump(rep,open(f'r146_{mode}_K{K}.json','w'),indent=1)
