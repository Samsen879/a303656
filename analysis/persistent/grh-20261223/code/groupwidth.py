"""Here: python3 -I -B -S code/groupwidth.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import lcm,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors
from dense import Aff,DIM,positive

def affine():
    Q=[Aff([F(i==t) for t in range(DIM)]) for i in range(DIM)]
    _,s,h,g,E,l,a,c,f,R,u,v,z,_=Q
    x=F('.2')+s;rho=(1-l+3*x)/2
    S=rho-h;y=h+R
    T=F('.1')+s/2-h/2-g
    eps=F(1,2**219)
    for row in ('I0','I1','Ip','II'):
        delta=row=='I1'
        # E is the exponent error and l = 1 - log_X M.
        b=[s+E/2**19,F('.001')-s,h,g,E,eps-E,l,E/2**20-l,a,c,f,R,u,v,R-S/4]
        C=rho+y-c-2*x+g-a/2+delta*f-E
        B=2*x-y-f-g-a/2+E
        goals=[5*s/2+20*E-3*h-8*g]
        if row=='II':
            b += [R-f,R-2*u,3*f+2*u-S,
                  2*u+h-2*c-a,1+c-rho+a-z,z-F('.5')-y-g+2*x-a/2+2*E]
            goals += [T+20*E-R+u,u-F('.1')-h/10-3*g/5+20*E,T+20*E-u,
                      f-F('.2')-s/6-2*g/3+20*E,2*T+20*E-f,
                      S-2*u-2*f-F('.2')+3*s/2-2*h-6*g+20*E,
                      5*s/4-h/2-g+2*E-B]
        else:
            b += [8*f-S,2*f-R,7*R-2*(S-u),h-2*c,u+7*f-S]
            goals += [T+20*E-f,f-F('.0998')]
            if row=='Ip':
                # u=t1, v=t6, t7=R-f, f=t8. Marked pair is bounded by t6+t7.
                b += [R-f-v,v+R-f+h-2*c-a,F('.5')+E-C] # (994) before rounding
                goals += [2*T+20*E-R+v-f,u-F('.1')+2*s-5*h/2-7*g+20*E,
                          25*s/16-7*h/8-2*g+4*E-B]
            else:
                b += [h-2*c-a, v-u, f-v, R-u-v, 3*R+u+v-S,
                      u+delta*v-C+F('.5')+E/2]
                if not delta:b += [R-u-f]
                goals += [C-F('.6')+s/8-h/4-g-delta*f+2*E,
                          T+2*E-R+u-delta*(f-v),u-F('.1')+s/18-h/6-7*g/9+20*E,
                          5*s/4-h/2-g-a/2+3*E-B+S/8-E/2,
                          F('.1')+23*s/16-5*h/8-g-a/2+3*E-B-E/2]
                if delta:
                    goals += [u+v-F('.2')-s/6-2*g/3+20*E,C-F('.7')-s/16-h/8-g+3*E]
        sizes=[]
        for i,G in enumerate(goals):
            try:sizes.append(positive(b,G))
            except AssertionError:
                print(row,'fail',i);raise
        print(row,'exact certificates',len(sizes),'nonzero terms',sum(sizes))
    s=F('.001')
    assert F('.1')-s/18-20*eps>F('.099944')
    assert F('.1')-2*s-20*eps>F('.097999')
    assert F('.2')-3*s/2-20*eps>F('.198499')
    assert 25*s/16+4*eps<F('.001563')
    assert F('.1')-5*s/4-5*eps>F('.098749')
    assert 2*F('.099944')>F('.19988')
    assert F('.1')+23*s/16-2*F('.19988')+4*eps<F('-.298')
    assert F('.2')-6*eps>F('.199999')
    assert F(271,2**262)<F(((1<<34)+4608)*263,2**263)
    print('decimal checks PASS')

def kernel(p,D,e):
    if e==1:return (0,0)
    U=pow(9,D//e,p);V=pow(25,D//e,p)
    for i in range(e):
        for k in range(e):
            if gcd(i,k,e)==1 and pow(U,i,p)*pow(V,k,p)%p==1:
                return (i,k)
    raise AssertionError('no primitive generator')
def sample(limit=300000):
    c=Counter(); tab=defaultdict(list)
    for p in fk.inert_primes(7,limit):
        M=p//2;h,g=fk.periods(p);D=lcm(h,g)
        q=fk.top_prime(p)
        if D%(q*q)==0:continue
        n=gcd(h,g);k=D//n
        delta=int(bool(k%q))
        if k==1:continue
        mac=max(fac(k))
        assert (mac==q)==(delta==0)
        for dd in divisors(D//q):
            if dd>81:break
            if delta and dd%mac==0:continue
            Z=M//(q*dd);j=p.bit_length()-1
            assert Z*q*dd==M
            c['members']+=1
            for v in divisors(Z):
                if v>85:break
                c['new factors']+=1
                c['overlap']+=gcd(q*dd,v)>1
                for e in divisors(dd*q**delta):
                    if e>17:break
                    i,k0=kernel(p,D,e)
                    assert pow(9,i*(p-1)//e,p)*pow(25,k0*(p-1)//e,p)%p==1
                    B=q*dd*(v if not delta else lcm(v,mac));m=mac*e
                    assert M%B==B%m==0 and gcd(e,mac)==1
                    assert pow(9,(p-1)//mac,p)==1 or pow(25,(p-1)//mac,p)==1
                    c['plain' if not delta else 'extra']+=1
                    c['extra divides factor']+=delta and v%mac==0
                    tab[j,q,dd,delta,e,i,k0,v].append(Z)
                    if m<=13:
                        a,b=(1,0) if pow(9,(p-1)//mac,p)==1 else (0,1)
                        W={((t*mac*i+l*e*a)%m,(t*mac*k0+l*e*b)%m) for t in range(e) for l in range(mac)}
                        assert len(W)==m and all(pow(9,x*(p-1)//m,p)*pow(25,y*(p-1)//m,p)%p==1 for x,y in W)
                        c['subgroups']+=1
    for (j,q,dd,delta,e,i,k0,v),vals in tab.items():
        assert len(vals)==len(set(vals)) and len(vals)*q*dd*v<=2**j
        c['repeated cell']+=len(vals)>1
    print('sample',limit,'cells',len(tab),sorted(c.items()))
    assert min(c['extra divides factor'],c['repeated cell'],c['overlap'])>0
if __name__=='__main__':
    affine()
    sample()
