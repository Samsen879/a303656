"""From here: python3 -I -B -S code/fullprojection.py"""
import csv,sys
from math import prod,gcd
from pathlib import Path
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nearhalf import fk,unite,prime_check

def scales():
    # Base case in (746)--(749). Keep exponents rather than any X.
    a=2**20
    s=1<<a
    assert s>10**16*a*a and 400*a+s*s*(2*s+1)<3*s**3
    assert s//400>400*a+10
    for j,f in [(10*s,10000*a),(10*s**5,10*s**3)]:
        assert j<=s**6 and 10**9*f<j
        assert j//10-100*f>10000*f and a*(100*f+1)<j
        assert (1<<2000)*(6*a+1)*2000<j
        assert 10000*a<=f and 2*(j//5)+j//10==j//2

def check_rows():
    seen=set()
    data=defaultdict(dict)
    path=Path(__file__).resolve().parent/'receipts'/'fullprojection.csv'
    with path.open() as stream:
        tbl=csv.reader(stream)
        assert next(tbl)==list('jpDCqrikub')
        for row in tbl:
            j,p,D,C,q,r,i,k,u,b=map(int,row)
            assert (1<<j)<p<2<<j and p==2*D*C+1 and p%4==3
            assert C not in seen and gcd(C,D)==1
            seen.add(C)
            assert fk.is_inert(p)
            prime_check(p)
            assert (j,q,r) in {(30,11,7),(30,13,7),(49,23,17),(49,23,19)}
            moduli,values=[15,q,r],[2,u,b]
            if j==30:
                assert not i and not k and 0<u<=(q-1)//2
            else:
                moduli+=[11,13]
                values+=[i,k]
                assert 6<=i<11 and 7<=k<13 and 0<u<q
            assert 0<b<r and D==prod(moduli)
            t=unite(moduli,values)
            assert gcd(t,D)==1 and all(t%d==e for d,e in zip(moduli,values,strict=True))
            h,g=fk.periods(p)
            assert min(h,g)>D and h%D==g%D==0 and pow(25,C,p)==pow(9,C*t,p)
            power=C*pow(C,-1,2*D)
            l,z=pow(3,power,p),pow(5,power,p)
            assert fk.order(l,p)==2*D and fk.order(z,p)==D
            assert pow(l,2*t,p)==z*z%p
            assert pow(l,C,p)==pow(3,C,p) and pow(z,C,p)==pow(5,C,p)
            assert pow(l,D,p)==p-1 and pow(z,D,p)==1
            x=(2*t-1)*pow(2,-1,D)%D
            assert (pow(l,2*x+1,p)+z*z)%p==0
            key=q,r,i,k,u
            assert b not in data[key]
            data[key][b]=(p,h,g)
    assert len(seen)==3993 and len(data)==1331 and all(len(v)==3 for v in data.values())
    return data

def match(data,q,r):
    candidates={k:v for k,v in data.items() if k[:2]==(q,r)}
    cnt=Counter(x for v in candidates.values() for x in v)
    cap=(max(cnt.values())+2)//3
    assigned={}
    def fill(row,visited):
        for b in candidates[row]:
            for j in range(cap):
                key=b,j
                if key not in visited:
                    visited.add(key)
                    if key not in assigned or fill(assigned[key],visited):
                        assigned[key]=row
                        return True
        return False
    for row in candidates:
        assert fill(row,set())
    use={row:b for (b,j),row in assigned.items()}
    assert set(use)==set(candidates)
    print('q,r,rows,peak,cap,actual peak',q,r,len(candidates),max(cnt.values()),cap,max(Counter(use.values()).values()))
    return use

def weight(alpha,bad):
    d=F(1,4)
    if bad:return F(0) if alpha<=d else (alpha-d)/(alpha*(1-d))
    return 1/(1-min(alpha,d))

def history(t):
    # Integrate on F7^2 before revealing either 11 or 13.
    A={11:range(6,11),13:range(7,13)}
    earlier=F(0);probs=Counter();mean=Counter()
    for a,z in product(range(7),repeat=2):
        cond={}
        for q in (11,13):
            lines=[u for u in range(1,(q+1)//2) if (a-t[q,7,0,0,u]*z)%7==0]
            bad={(u*y%q,y) for u in lines for y in range(q)}
            alpha=F(len(bad),q*q)
            assert len(bad)==(1+len(lines)*(q-1) if lines else 0)
            earlier+=F(4,3*15*49)*alpha**2
            mean[q]+=min(alpha,F(1,4))/49
            d={};total=0
            for x,y in product(range(q),repeat=2):
                mass=weight(alpha,(x,y) in bad)/(q*q)
                total+=mass
                if x==y==0:d[0]=mass
                elif y:
                    u=x*pow(y,-1,q)%q
                    if u in A[q]:d[u]=d.get(u,0)+mass
            assert total==1
            cond[q]=d
        for (i,y),(k,z0) in product(cond[11].items(),cond[13].items()):
            probs[i,k]+=y*z0/(15*49)
    G=sum(v for (i,k),v in probs.items() if i*k)
    H=sum(probs.values())
    lower=prod(F((q-1)**2,2*q*q)/(1-mean[q]) for q in (11,13))/15
    assert H>=G>=lower
    print('G, H, lower',G,H,lower)
    # Every point of the two later auxiliary blocks is represented by the
    # exact set of top lines it activates. Collapse only equal sets.
    q=23
    actual=interior=0
    single=1-F(16,17)*F(18,19)
    for (i,k),prob in probs.items():
        parts=[]
        for r in (17,19):
            mask=Counter()
            for x,y in product(range(r),repeat=2):
                m=0
                for ii,kk in product([i] if i else A[11],[k] if k else A[13]):
                    for u in range(1,q):
                        if (x-y*t[q,r,ii,kk,u])%r==0:m|=1<<u
                mask[m]+=1
            assert sum(mask.values())==r*r
            parts.append(mask)
        sq=first=0
        for (mask1,n),(mask2,l) in product(parts[0].items(),parts[1].items()):
            count=(mask1|mask2).bit_count()
            good=1+count*(q-1) if count else 0
            sq+=good**2*n*l;first+=count*n*l
        value=prob*F(4*sq,3*q**4*17**2*19**2)
        if i*k:
            assert first==single*(q-1)*17**2*19**2
            interior+=value
        actual+=value
    lower2=F(4,3)*G*(single*F((q-1)**2,q*q))**2
    assert actual>interior>=lower2>0
    print('early,late,interior,lower',earlier,actual,interior,lower2)
    print('total',earlier+actual,'floor x1e15',(earlier+actual)*10**15//1)
    print('selected q,r,i,k,u,b')
    for row in sorted(t):print(*row,t[row])

if __name__=='__main__':
    scales()
    data=check_rows()
    chosen={}
    for q,r in [(11,7),(13,7),(23,17),(23,19)]:
        chosen.update(match(data,q,r))
    history(chosen)
