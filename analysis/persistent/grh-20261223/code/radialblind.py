"""After bash code/radialrows.sh 1024 1025 3 1:
python3 -I -B -S code/radialblind.py | cmp - code/receipts/radialblind.txt"""
from fractions import Fraction as F
from math import isqrt,prod,ceil,lcm
from collections import Counter,defaultdict
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallead import fk,fac,ray,invI,active
from radiallevels import read,local
def logstep(x):
    t=(x-1)/(x+1)
    return 2*sum(t**k/k for k in range(1,65,2))
def lnlo(n):
    k=n.bit_length()-1
    return k*logstep(F(2))+logstep(F(n,2**k))
def threshold(l):
    b=F(7,6)*(F(202,100)*lnlo(4*l*(l-1))-F(9,10))
    assert b>F(64,10)
    den=b*isqrt(2**41)-42*F(694,1000)
    return ceil(2**39*42*F(694,1000)/den)
def audit():
    assert prod(F((a+1)**4,p**a) for p,a in [(3,3),(5,2),(7,1),(11,1),(13,1)])<F(7,2)**4
    assert F(7,2)**4/3<F(8,3)**4
    def t(r):
        return (2+F(r+1,16))*F(8,3)*ceil4(2**r)
    def ceil4(n):
        h=isqrt(isqrt(n*10**24))
        return F(h+(h**4<n*10**24),10**6)
    j=38
    a=sum(2*t(r)*(r+1)*F(694,1000) for r in [j-1,j])/isqrt(2**j)
    b=sum(64*t(r)*(r+1)**2 for r in [j,j+1])/(isqrt(2**j)*F(693,1000)*j*j)
    assert a<F(8,5) and b<4 and F(39,38)**12<2
    print('r=38 discrepancy ratios x1e6 ceiling',ceil(10**6*a),ceil(10**6*b))
    n=sum(x[3] for x in read('code/receipts/radialrows_1024_1056_3_0.csv')[2].values())
    assert n==262993 and n*30 < F(64,10)*isqrt(2**41)
    print('all 32 blocks active',n)
    for l in [3,5,7,11,31,37,101,239]:
        print('l cutoff qe',l,threshold(l))
Z=2**128
J=2**32
primes=fk.primes_upto(240)[1:]
C=lcm(*(l+1 for l in primes))
U=J*C*Z*Z
cuts={l:threshold(l) for l in primes}
def lines(p,u,c):
    tiles=[(1,J)]
    for l,h in sorted(fac(u).items()):
        x,y=ray(l,p)
        assert (x==y==1)==(c%l==0)
        d=-1
        if x!=1:
            v=1
            for i in range(l):
                if v==y:d=i;break
                v=v*x%p
            assert d>=0 and pow(x,d,p)==y
        elif y!=1:d=l
        I=invI(l)
        add=[]
        for a in range(1,h+1):
            m=l**a
            r=(m*I-1) if a==1 else (m-m//l)*I
            for k,t in tiles:
                j=t*r.numerator
                assert j%r.denominator==0
                j//=r.denominator
                add.append((k*m,j))
                if d>=0:yield k*m,j,l,d
        tiles+=add
    assert sum(j for e,j in tiles)==u*invI(u)*J
def run():
    audit()
    head,rows,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3] and sum(map(len,rows.values()))==8376
    detail=Counter()
    for q in sorted(rows):
        by={}
        for p,h,g,v in rows[q]:
            M,D,_=local(p,h,g,q)
            u=M
            while u%q==0:u//=q
            a=invI(u)
            z=Z*a.denominator//(a.numerator*M)
            for e,j,l,d in lines(p,u,M//D):
                if e not in by:by[e]=[j,l,[]]
                t,m,A=by[e]
                assert t==j and m==l
                A.append((v,d,z))
        for e,(j,l,A) in by.items():
            f=j*(C//(l+1))
            for s in (1,2,3):
                S=off=diag=same=n=0;vec=Counter()
                for v,d,z in A:
                    if not (v&s).bit_count()%2:continue
                    off+=2*S*z;same+=2*vec[d]*z;diag+=z*z
                    S+=z;vec[d]+=z;n+=1
                if not n:continue
                assert off+diag==S*S and same+diag==sum(t*t for t in vec.values())
                for mode in range(1+int(q in (101,127,211,241))):
                    key=mode,s
                    detail[key,'rows']+=1
                    detail[key,'diag']+=f*l*diag
                    detail[key,'off']+=f*((l+1)*same-off)
                    detail[key,'aligned']+=f*l*off
                    detail[key,'tol']+=f*(l+1)*n*(2*S+n)
                    if q*e>=cuts[l]:
                        detail[key,'blind']+=f*l*off
                        detail[key,'diagblind']+=f*l*diag
                        detail[key,'many']+=int(n>=2)
                    detail[key,'multi']+=int(n>=2)
        del by
    for mode in (1,0):
        for s in (1,2,3):
            x=lambda a:detail[(mode,s),a]
            print('mode s rows multi many',mode,s,x('rows'),x('multi'),x('many'))
            print('x1e27 floor ceiling')
            for a in ('diag','off','aligned','blind','diagblind','true','max'):
                t=x('diag')+x('off'if a=='true'else'aligned') if a in ('true','max') else x(a)
                lo=(t-x('tol'))*10**27//U;hi=-((x('tol')+t)*(-10**27)//U)
                assert hi-lo<=2
                print(a,lo,hi)
                if mode==1 and a in ('true','off'):
                    r=Path('code/receipts/radialleadreal.txt').read_text().splitlines()
                    i=0 if a=='true'else 2
                    vals=next(t.split()[2:]for t in r if t.startswith(str(s)+' known1 '))
                    assert [lo,hi]==list(map(int,vals[i:i+2]))
            print('blind/aligned off x1e6 floor',10**6*(x('blind')-x('tol'))//(x('aligned')+x('tol')))
    print('PASS')
if __name__=='__main__':run()
