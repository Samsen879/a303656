"""Independent (Claude) recomputation of Theorem R(K) budgets, fast version.
- Orders/supports/catalogue rows re-verified from scratch (pow checks).
- Exact masses (Haar or nu0-weighted) recomputed here for every prime with h3*h5 <= EXACT.
- For larger primes: m_p = rho(g3,g5) * maxN_producer/(h3*h5)  (producer's Haar maxima, spot-checked separately).
- Budgets: C_M + top_t(active) + top_{K-t}(inactive) < 1 with placeholders tau = rho_max/B, all in units of 1e-15 rounded up.
"""
import json, sys, math, os, time
from fractions import Fraction as Fr
import numpy as np
UNIT=10**15
def up(fr): return -((-fr.numerator*UNIT)//fr.denominator)
def factor_small(n):
    f=[];d=2
    while d*d<=n:
        if n%d==0:
            f.append(d)
            while n%d==0:n//=d
        d+=1
    if n>1:f.append(n)
    return f
def is_prime(n):
    if n<2:return False
    if n%2==0:return n==2
    d=3
    while d*d<=n:
        if n%d==0:return False
        d+=2
    return True
def check_order(b,p,o):
    assert pow(b,o,p)==1
    for q in factor_small(o): assert pow(b,o//q,p)!=1
def maxfibre(p,h3,h5,c,W=None):
    A=np.array([pow(3,c[0]+2*i,p) for i in range(h3)],dtype=np.int64)
    B=np.array([pow(5,c[1]+2*j,p) for j in range(h5)],dtype=np.int64)
    Z=((A[:,None]+B[None,:])%p).ravel()
    if W is None:
        _,cnt=np.unique(Z,return_counts=True); return int(cnt.max())
    u,inv=np.unique(Z,return_inverse=True)
    s=np.bincount(inv,weights=W.ravel().astype(np.float64))
    cand=np.argsort(-s)[:4]
    return max(int(W.ravel()[inv==j].sum()) for j in cand)   # exact integer recheck of the top candidates
def main():
    cat,wpath,K,mode=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
    EXACT=int(os.environ.get('EXACT','4000000'))
    classes=os.environ.get('CLS','00,01,10,11').split(',')
    rows=[r for r in json.load(open(cat))['rows'] if r.get('mod4')==3 and r['p']>3]
    prodN={r['p']:r for r in json.load(open(wpath))['rows']}
    for r in rows:
        check_order(9,r['p'],r['h3']); check_order(25,r['p'],r['h5'])
        r['supp']=sorted(set(factor_small(r['h3']))|set(factor_small(r['h5']))); r['Pp']=max(r['supp']); r['H']=max(r['h3'],r['h5'])
        assert r['supp']==prodN[r['p']]['supp'], r['p']
    B=1<<(max(r['H'] for r in rows)).bit_length()
    out={}
    for cs in classes:
        t0=time.time(); c=(int(cs[0]),int(cs[1]))
        if mode=='haar': nu=None;N0=1;tot=1;rho_max=Fr(1)
        else:
            cert=json.load(open(sys.argv[5+['00','01','10','11'].index(cs)])); assert cert['class']==cs
            nu=np.array(cert['nu0'],dtype=np.int64);N0=cert['N0'];tot=int(nu.sum())
            rho_max=Fr(int(nu.max())*N0*N0,tot)
        margc={}
        def marg(g3,g5):
            if (g3,g5) not in margc:
                m=np.zeros((g3,g5),dtype=np.int64)
                for x in range(N0):
                    for y in range(N0): m[x%g3,y%g5]+=nu[x,y]
                margc[(g3,g5)]=(m,Fr(int(m.max())*g3*g5,tot))
            return margc[(g3,g5)]
        tau=up(rho_max/B); mass={}; how={}
        for r in rows:
            p,h3,h5=r['p'],r['h3'],r['h5']
            weighted = nu is not None and bool(set(r['supp'])&{3,5})
            if h3*h5<=EXACT:
                if weighted:
                    g3,g5=math.gcd(h3,N0),math.gcd(h5,N0); m,_=marg(g3,g5)
                    W=m[np.arange(h3)[:,None]%g3, np.arange(h5)[None,:]%g5]
                    mass[p]=up(Fr(maxfibre(p,h3,h5,c,W)*g3*g5, tot*h3*h5)); how[p]='exact-mu'
                else:
                    mass[p]=up(Fr(maxfibre(p,h3,h5,c),h3*h5)); how[p]='exact-haar'
            else:
                w=Fr(prodN[p]['cls'][cs]['maxN'],h3*h5)
                if weighted:
                    g3,g5=math.gcd(h3,N0),math.gcd(h5,N0); _,rr=marg(g3,g5); w=rr*w
                mass[p]=up(w); how[p]='producer-maxN'
        Pp={r['p']:r['Pp'] for r in rows}
        def pre(pred):
            ws=sorted((mass[p] for p in mass if pred(p)),reverse=True); ws=[w for w in ws if w>tau]
            acc=[0]
            for w in ws: acc.append(acc[-1]+w)
            return acc
        def top(acc,k):
            n=len(acc)-1
            return acc[k] if k<=n else acc[n]+(k-n)*tau
        worst=(sum(mass[p] for p in mass if p<=7)+top(pre(lambda p:p>7 and Pp[p]<=7),K),'base'); nb=1; rowlog={}
        for M in [m for m in range(11,K+1) if is_prime(m)]:
            core=sum(mass[p] for p in mass if p<=M); act=pre(lambda p:p>M and Pp[p]==M); ina=pre(lambda p:p>M and Pp[p]<M)
            for t in range(M,K+1):
                v=core+top(act,t)+top(ina,K-t); nb+=1
                if v>worst[0]: worst=(v,(M,t))
                if (M,t) in [(83,83),(61,61),(13,13),(17,17)]: rowlog[f'{M},{t}']=dict(core=core,active=top(act,t),inactive=top(ina,K-t),total=v)
        out[cs]=dict(n_budgets=nb,worst=worst[0]/UNIT,worst_int=worst[0],at=worst[1],tau=tau/UNIT,rho_max=float(rho_max),
                     n_exact=sum(1 for h in how.values() if h.startswith('exact')),n_producer=sum(1 for h in how.values() if h=='producer-maxN'),
                     PASS=worst[0]<UNIT,rows=rowlog,secs=round(time.time()-t0,1))
        print(cs,json.dumps({k:v for k,v in out[cs].items() if k!='rows'}),flush=True)
        json.dump({cs:out[cs]},open(f'r146fast_{mode}_K{K}_{cs}'+os.environ.get('OUTTAG','')+'.json','w'),indent=1)
if __name__=='__main__': main()
