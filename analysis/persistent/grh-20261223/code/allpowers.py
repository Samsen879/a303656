"""Here: python3 -I -B -S code/allpowers.py | cmp - code/receipts/allpowers.txt"""
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
from math import gcd,factorial,comb,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nearhalf import prime_check,fk,unite

def scales():
    assert F(1,1000)+F(16,36)<F('.446')
    assert F('.446')+F(1,2)+F('.003')==F('.949')
    assert F(2)*F('.003')+F('.02')+F('.001')<F(1,36)
    assert F(3,8)<128*F('.003') and F('.37')>F(129,400)
    assert (1+F(45,1600))*(F(7,10)+F(100,16*69))+F(1,65536)<1
    assert F(8,factorial(6))/(1-F(1,56))<F('.012')
    assert 2*(1+32*F('.7')+F(13800,69))<4*138
    assert 20*60*3*10000<10**60
    assert F(128,1)*F('.007')==F('.896')
    a=1<<20
    # The largest allowed H is s^3. Compare exponents, without constructing X.
    assert 1000000*a<1<<a
    assert 32*2**32*1000<1<<a
    assert 256*2**3<(1<<a)
    assert 1+3*a<7*(1<<a)
    # Compare the lower sieve polynomial with actual subsets, not probabilities.
    pol=[]
    for j in range(5):
        row=[]
        for b in range(19):
            r=6+2*j
            u=sum((-1)**i*comb(b,i) for i in range(r+1))
            assert u-comb(b,r)<=int(b==0)<=u
            row.append((u,comb(b,r),int(b==0)))
        pol.append(row)
    n=0
    for w in product(*pol[:4]):
        a=b=1;d=0
        for u,k,r in w:
            d=d*u+a*k
            a*=u;b*=r
        assert a-d<=b
        n+=1
    print('sieve tuples PASS',n)

def choose():
    # Distinct large factors; half their predecessor is also prime.
    T=256
    safe=[q for q in fk.primes_upto(200000) if q>5000 and fk.is_prime(q//2)]
    prior=[];used=set()
    for D,lifts in [(15,[1]),(105,[unite([3,5,7],[1,v,u]) for v in [2,3,4] for u in range(1,7)])]:
        for t in lifts:
            # p' is never +-1 modulo a new safe prime. Its order is thus >T.
            eligible=[q for q in safe if q not in used and all(p%q not in (0,1,q-1) for p in prior)]
            tests=0;ok=False
            for l,r in combinations(eligible,2):
                b=l*r
                p=2*D*b+1
                if not fk.is_inert(p):continue
                tests+=1
                y=pow(9,b,p)
                if any(pow(y,D//q,p)==1 for q in fk.factorize(D)):continue
                if pow(y,t,p)!=pow(25,b,p):continue
                h,g=fk.periods(p)
                if h%D or g%D or any(h*g%q for q in (l,r)):continue
                prime_check(p)
                assert p>10**7 and min(h,g)**2>p
                assert all(pow(z,k,q)!=1 for z in prior for q in (l,r) for k in range(1,T+1))
                a=unite([2*D,b],[1,0])
                w,z=pow(9,a,p),pow(25,a,p)
                assert pow(w,t,p)==z and pow(w,D,p)==1
                assert all(pow(w,D//q,p)!=1 for q in fk.factorize(D)) and gcd(t,D)==1
                # Direct check of the entire zero set.
                m,n=pow(3,a,p),pow(5,a,p)
                assert pow(m,p//2,p)==p-1 and pow(n,p//2,p)==1
                u=[m*pow(w,i,p)%p for i in range(D)];v=[pow(z,i,p) for i in range(D)]
                assert all(((u[i]+v[j])%p==0)==((2*i+1-2*j*t)%D==0)
                           for i in range(D) for j in range(D))
                print('row',D,t,p,l,r,a,h,g,tests)
                prior.append(p);used.update([l,r])
                yield D,t,p,l,r
                ok=True;break
            assert ok

def compare(rows):
    print('rows',len(rows),'earlier-power checks',len(rows)*(len(rows)-1)*256)
    # Exact orbit means in dimensions 1 and in products. A character on a
    # direction with nonzero projection has value -1/(l-1) after averaging.
    active=[q for _,_,_,l,r in rows for q in (l,r)]
    least=min(active)
    bound=F(least,least-1)
    count=0;peak=F()
    sets=[]
    for i in range(1,4):
        sets.extend(combinations(active,i))
    valid={}
    owners={}
    for i,(_,_,p,l,r) in enumerate(rows):
        owners[l]=owners[r]=i
        for q in active:
            valid[p,q]=sum(1<<(t-1) for t in range(1,257) if pow(p,t,q)==1)
    for A in sets:
        ans=F()
        for i in set(owners[q] for q in A):
            d,t,p,l,r=rows[i]
            mask=(1<<256)-1
            for q in A:mask&=valid[p,q]
            if mask:
                delta=max(abs(1-prod(F(-1,q-1) if a else F(1) for q,a in zip(A,bits)))
                          for bits in product((0,1),repeat=len(A)) if all(not a or q in (l,r) for q,a in zip(A,bits)))
                ans+=delta
            count+=1
        assert ans<=bound
        peak=max(peak,ans)
    assert peak==bound
    print('supports',len(sets),'owner blocks',count,'bound attained',bound)
    # Check a higher-conductor example directly. Minimal m=l^2 for axis 9.
    l=11
    for d in range(3,50000,2):
        p=2*l*l*d+1
        if d%l==0 or not fk.is_inert(p):continue
        h,g=fk.periods(p)
        if h%l or h%(l*l)==0:continue
        prime_check(p)
        m=l*l
        z=pow(9,(p-1)//m,p)
        y=pow(9,unite([2*d,m],[1,0]),p)
        assert z!=1 and pow(z,l,p)==pow(y,(p-1)//m,p)==1
        # Traces as fixed point counts on l^2 minus those on l.
        assert F(m-l-(0-l),m-l)==F(l,l-1)
        print('square conductor',m,p,d,h,g,z,F(l,l-1))
        break
    else:raise AssertionError

def cost(rows):
    # Enumerate all history states x,y mod 105. The two rounds use the same sample.
    delta=F(1,4);kappa=F(4,3)
    def bad(d,x,y):
        return any((2*x+1-2*y*t)%D==0 for D,t,*_ in rows if d==D)
    den=F();a=b=base=F()
    for x in range(3):
        for y in range(3):
            prev=[(i,j) for i in range(x,15,3) for j in range(y,15,3)]
            u=F(sum(bad(15,i,j) for i,j in prev),25)
            a+=kappa*u*u/9
            for i,j in prev:
                r=1/(1-delta)
                if u<=delta:r=F(0) if bad(15,i,j) else 1/(1-u)
                elif bad(15,i,j):r=(u-delta)/(u*(1-delta))
                v=F(sum(bad(105,l,k) for l in range(i,105,15) for k in range(j,105,15)),49)
                den+=r/225
                b+=r*kappa*v*v/225
                base+=kappa*v*v/225
    assert den==1 and a<F(1,25)<b and b!=base,(den,a,b,base)
    print('cost',a,b,'combined',a+b,'second under Haar',base)
if __name__=='__main__':
    scales()
    rows=list(choose())
    compare(rows)
    cost(rows)
