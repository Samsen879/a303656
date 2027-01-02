"""Here: python3 -I -B -S code/bridgeaudit.py 12 sieve code/receipts/bridgeshare12_sieve.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil,isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mixplancheck import prefix,prices,high,big,inspect,cuts,cover,Z,u
root=Path(__file__).resolve().parent/'receipts'
def upper(n):
    den=10**24
    if not n:return F()
    assert n>0
    x=isqrt((n.numerator*den**2-1)//n.denominator)+1
    assert (x-1)**2*n.denominator<n.numerator*den**2<=x*x*n.denominator
    return F(x,den)
def euclid(v):return upper(sum(x*x for x in v))
def bound(A,profile):
    # For X>=0, |X|<=1 and X_i<=profile_i/100, use A.X<=|a|+(A-a).caps.
    caps=[F(z,100) for z in profile]
    assert len(A)==len(caps) and min(A)>0
    candidates=[]
    for mask in range(1<<len(A)):
        K=[k for k in range(len(A)) if (mask>>k)&1]
        s=F(1)-sum(caps[k]**2 for k in K)
        if s<=0:continue
        t=upper(sum(x*x for j,x in enumerate(A) if j not in K)/s)
        a=[min(x,t*y) for x,y in zip(A,caps)]
        assert all(0<=y<=x for x,y in zip(A,a))
        candidates.append(euclid(a)+sum((x-y)*z for x,y,z in zip(A,a,caps)))
    return min(candidates)
def summary(v):
    c,m,old,d,l,x,y,z,i,j,k=v
    assert min(v[2:])>0
    out=[]
    for w,caps in [([x,y,z],[10,100,30]),([x,y,z],[20,100,40]),([x,i,j,k,z],[10,55,100,100,30])]:
        p=ceil(bound(w,caps))
        # All amounts, including p, are in units 10^-12. Round the root outwards.
        assert p>0
        q=sum(t*t for t in w)
        def price(r):
            return u//5-d-l-isqrt(q+r*r+2*p*r)-1
        rhs=u//5-d-l
        rmax=isqrt(rhs*rhs+p*p-q)-p-1
        assert price(rmax)>=0
        out.extend((p,price(7*u//100),rmax))
    return out
def run(sig,method,fn,active):
    name=str(sig)+'_'+method+('_'+'-'.join(map(str,active))if active else '')
    b=high(method)
    plans=iter((root/f'mixplan{name}.txt').read_text().splitlines())
    assert next(plans).split()==['prefix',str(sig),'high',str(b),'slices',*map(str,active)]
    stamps=iter(Path(fn).read_text().splitlines())
    assert next(stamps)==name+' x1e12 col m whole D outside low other high mid1 mid2 mid3'
    pref=prices(sig,active,True)
    if pref is None:
        base,tab=prefix(sig)
        pref=[[base[i],F()]+[t*t for t in tab[i][2:]]for i in range(4)]
    assert [cuts[i] for i in (0,2,3,8,14,20)]==[3,37,101,1001,9974,100001]
    print(name,'x1e12 col m (p S70 Gmax) for tight loose detail')
    results={}
    for c in range(4):
        for m in range(4):
            w=next(plans).split()
            assert w[:4]==['result',str(c),str(m),'x1e12']
            n=int(w[-1])
            assert n>0
            aa=list(map(int,next(stamps).split()))
            assert aa[:3]==[c,m,int(w[-2])] and len(aa)==11
            _,_,_,d,l,x,y,z,i,j,k=aa
            fixed=sum(F(t)for t in ('.00005277','.0000011','.00000141','.000369633',
                       '.000652790895','.000192225784'))+F(1,2**22)+F(1,2**90)+F(1,10**15)+F(1,10**24)
            rows={'P':[(pref[c][t],cover(cuts[t],cuts[t+1]))for t in range(20,35)],
                  'A':[(F(v,10**9)**2,list(range(a,f))) for a,f,v in zip([1,4,7,11,15],
                      [4,7,11,15,32],[1585083,1019090,722950,439286,5290136])],
                  'B':[(F('.0002931')**2,list(range(4,32)))],
                  'R':[(F(b,u)**2,[31])]}
            low=[F()]*20
            if m:
                tail,H=big(m)
                fixed+=tail
                assert all(g==[0]for a,g in H[:20])
                rows['H']=H[20:]
                low=[a for a,g in H[:20]]
            # Verify U,V via componentwise upward roots and a fresh sum of squares.
            bins=[(0,2)]+[(t,t+1) for t in range(2,20)]
            vals={t:(upper(sum(pref[c][t:h]))+upper(sum(low[t:h])))**2 for t,h in bins}
            for a,f,rate in [(0,3,x),(3,20,y),(3,8,i),(8,14,j),(14,20,k)]:
                val=sum(v for t,v in vals.items()if a<=t<f)
                assert (rate-1)**2<val*u**2<=rate**2
            outside=F(38860,10**9);total=0
            for t in range(n):
                h,ticket,mask,*plan=next(plans).split()
                assert h=='plan' and int(ticket)>0
                total+=int(ticket)
                scale=F(int(ticket),10**8)
                v,rr=inspect([0,1,0,2][c],mask,list(map(int,plan)))
                fixed+=v*scale/Z
                assert rr[0][1]==[0] and all(0 not in q for _,q in rr[1:])
                outside+=scale*upper(F(rr[0][0],Z))
                rows['T'+str(t)]=[(F(a,Z)*scale**2,q) for a,q in rr[1:]]
            assert total==10**8 and ceil(u*fixed)==d and ceil(u*outside)==l
            weights={}
            for name in sorted(rows):
                s,f,*v=next(plans).split()
                assert s=='weights' and f==name and len(v)==32
                weights[name]=list(map(int,v))
                assert min(weights[name])>=0
            viable={t:{j for amt,ids in rr if amt for j in ids} for t,rr in rows.items()}
            sums=[sum(weights[t][j]for t in rows if j in viable[t])for j in range(32)]
            charge=F()
            for t,rr in rows.items():
                for amt,ids in rr:
                    assert amt>=0 and ids
                    if amt:
                        assert min(weights[t][j]for j in ids)>0
                        charge+=max(amt*sums[j]/weights[t][j]for j in ids)
            assert (z-1)**2<charge*u**2<=z*z
            results[c,m]=summary(aa)
            print(c,m,*results[c,m],flush=True)
    assert not list(stamps) and not list(plans)
    for m in range(4):
        print('min',m,*(min(results[c,m][i]for c in range(4)) for i in [1,2,4,5,7,8]))
    print('PASS')
if __name__=='__main__':run(int(sys.argv[1]),sys.argv[2],sys.argv[3],list(map(int,sys.argv[4:])))
