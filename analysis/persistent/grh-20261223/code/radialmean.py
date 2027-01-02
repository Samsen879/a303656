"""Here after bash code/radialmeancheck.sh, then bash code/radialmean.sh 4..7:
python3 -I -B -S code/radialmean.py check | cmp - code/receipts/radialmean_check.txt
python3 -I -B -S code/radialmean.py price | cmp - code/receipts/radialmean_price.txt"""
import sys
from fractions import Fraction as F
from math import prod,gcd,ceil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialmix import B,E,invI,read,rho,fac,active,tail,sqrt_hi,extraction,T
from radialfilter import reconstruct
from radial import fk
from radialpowercost import base,total,V
unit=1<<52
def table(s,small):
    p=Path('.work'if small else'code/receipts')/('radialmean_'+str(s+4)+('.small'if small else'.csv'))
    head,label,*lines=p.read_text().splitlines()
    if small:
        assert head==f'# {s+4} 137 3 9 105 32 8 {unit} 20192 31 43 109 1000'
    else:
        assert head==f'# {s+4} 30000000 20 40 15015 1857858 1857834 {unit} 39087128307 2500 50000 1300000 7000000'
    assert label=='d,i,numerator,terminal' and len(lines)==28
    out=[tuple(map(int,r.split(',')))for r in lines]
    u,L=(3,9)if small else (20,40)
    for d,(e,i,x,y)in zip(range(1,56,2),out):
        assert d==e and i==u*L-(d**u).bit_length()+1 and min(x,y)>=0
    return out
def fee(d,short):
    return prod((F(p-1,p-2)for p in ((11,13,17)if short else(17,19,23,29,31))if d%p==0),start=F(1))
def knap(short):
    u,v,P,N,M=(3,4,23,48,13) if short else(20,8,97,320,668)
    # Forward by primes, optional repetitions at each prime. Compare with the
    # threshold recursion using *all* primes as possible last factors.
    W=[0]*M;z=[0]*(M+1)
    pairs=[((p**u).bit_length(),(p**v).bit_length())for p in fk.primes_upto(P)[1:]]
    for x,y in pairs:
        for i in range(x,M):W[i]=max(W[i],W[i-x]+y)
    for j in range(1,M+1):
        z[j]=max([1]+[z[j-x]+y for x,y in pairs if x<j])
        assert z[j]==W[j-1]+1
    k=max(j for j in range(M+1)if z[j]<=N)
    print('resolution',u,v,M,k,z[k],z[-1])
def direct():
    L=[[[0]*8 for d in range(28)]for s in range(4)]
    ps=fk.primes_upto(137)[25:]
    assert len(ps)==8
    labels=terms=over=0
    for n in range(1,65536,2):
        q=max(fac(n),default=1)
        if q not in ps:continue
        labels+=1
        y=n//q**fac(n)[q]
        for j,d in enumerate(range(1,56,2)):
            if d*n<512 or gcd(2*d*n+1,105*11*13*17)>1:continue
            a=invI(y)*prod(F(4,3)for p in (3,5,7)if y%p==d%p==0)
            assert 1/invI(y*d)<=1/(a*invI(d))
            z=F(unit,n*a)
            over+=a>invI(y)
            terms+=1
            for s in range(4):L[s][j][ps.index(q)]+=int(z*(1 if active(s,d*n)else B))
    print('labels, d pairs, repeated factors',labels,terms,over)
    for s in range(4):
        hits=0
        for j,(d,i,x,y)in enumerate(table(s,True)):
            assert 0<sum(a*a for a in L[s][j])<=fee(d,True)**2*x
            hits+=fee(d,True)>1
        print('s, columns, artificial class columns',s,len(L[s]),hits)
def prices():
    head,Z=extraction('code/receipts/radialcross.csv')
    assert head==(15015,251,8,4)
    U=F(sum(Z[40][1:]),T)+F(3610,10**12)
    mix=E*U/2
    var=F(25133298033554,10**18)*B/F('.5001')
    med=F(15184133345695+62640303759,10**18)
    print('s, short, long, A, R, saving x1e18. examples D=0,.02 x1e15')
    for s in range(4):
        old,_=read(s+4,False)
        f=h=of=oh=F()
        for (d,i,x,y),(d1,i1,X,Y)in zip(table(s,False),old):
            assert (d,i)==(d1,i1)
            assert x<=X and y<=Y
            g=fee(d,False)
            t=rho(d)/unit**2
            cap=min(g*g*x,X)
            f+=t*cap;of+=t*X
            h+=rho(d)*tail((min(g*y,F(Y))/unit)**2,30000000,4,F(2),0)
            oh+=rho(d)*tail(F(Y,unit)**2,30000000,4,F(2),0)
        a=f+h+med;r=a+var+mix*bool(s)
        old_r=of+oh+med+var+mix*bool(s)
        u=ceil(r*10**18);w=ceil(old_r*10**18)
        assert w==[253656697373490,483639456032706,630413999980905,549283309270499][s]
        print('row',s,*(ceil(v*10**18)for v in(f,h,a,r)),w-u,*(ceil(sqrt_hi(r+F(i,10**6))*10**15)for i in(0,400)))
        if s:
            for z in [28,32,40]:
                A,t,H,J=base(s,z);A+=u-w
                print('fixed',s,z,A,total((A,t,H,J),ceil(F(V[s],2**16))))
if __name__=='__main__':
    if sys.argv[1:]==['check']:
        reconstruct(4);knap(True);knap(False);direct()
    else:
        assert sys.argv[1:]==['price'];prices()
    print('PASS')
