"""Here: python3 -I -B -S code/native.py code/receipts/native_11_14_7_3_97.csv"""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,lcm,ceil
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import ds,invI,price,fac,fk
from compare import sqhi

scale=1<<64
def constants():
    # Upper bounds uniform in x>1/4.
    v=F("2.16");w=F("1.47");t=F(".39");y=F("6.4")
    assert t**3<1/16 and v<w*w and y<F('2.53')**2
    assert F('1.415')**2>2+F(1,300001)
    assert v**3/16>(F(1,2)+F('1.415')/4)**3 and v>F('.5')+F('1.415')
    assert (v-F("2.08"))**3>F(1,300001)
    assert F("2.08")**3/16>F(2,3)**3
    assert max(v*v,v/t+t,v/6+6,F('4.327')*w,F('.327')*w+8*v/(9*t))<y
    assert 4*v/18+max(4*w,8*v/54)<y
    assert 41**3*2**108+2**54<2**128
    assert F('2.53')<F(41,16) and 41**3>16**4
    tests=0
    for D in (300003,500159,1000005,9999999999999,2**54-1):
        for k in ds(D):
            if 16*k*k<=D:continue
            g=fee16(D,k,1<<30)
            assert (g-1)**3*D<41**3*k*k<=g**3*D
            tests+=1
    print('2.53 bound and rounded roots',tests)

def targets():
    tests=hard=0
    for p in (606131,608659,615343,1084103,1164811,2161279,2161927):
        assert p%4==3 and fk.is_prime(p)
        h,g=fk.periods(p);D=lcm(h,g);n=gcd(h,g);k=D//n
        assert D>300001 and 16*k*k>D and D>max(h,g)
        hard+=int(k*k>216*D)
        q,r=tag(D);s=fee16(D,k,D//max(h,g))
        a=3;left={}
        for i in range(h):left[a]=i;a=a*9%p
        v=1;hits=[]
        for j in range(g):
            if (4-v)%p in left:hits.append((left[(4-v)%p],j))
            v=25*v%p
        assert hits and (0,0) in hits
        for e in ds(r):
            counts=Counter((i%gcd(e,h),j%gcd(e,g)) for i,j in hits)
            w=F(gcd(e,n)*sum(u*u for u in counts.values()),n*n)
            assert w<=F(s,16)**2 and w<=F(D,max(h,g))**2
            assert w**3<=F('2.53')**6*F(k*k,D)**2
            tests+=1
    print('large k',hard,tests)

def fee16(D,k,t):
    if D<=300001:return 16*t
    if 16*k*k<=D:return 16
    a=0;b=16*t
    while b-a>1:
        c=(a+b)//2
        if c**3*D>=41**3*k*k:b=c
        else:a=c
    return b

def tag(D):
    h=fac(D);q=max(h)
    return q,D//q**h[q]
def readfile(file):
    lo,b,c,l,h=map(int,Path(file).stem.split('_')[1:])
    rows={}
    for row in csv.DictReader(open(file)):
        v={k:int(a) for k,a in row.items()};q=v['q']
        assert q not in rows and 0<v['r']<=v['orders']
        rows[q]=v
        assert 0<=v['special']<=v['hits']<=v['tests']<=v['orders']*(c+1)//2
        assert v['c1']<=v['c7']<=v['hits'] and v['cmax']<=c
        assert v['hits']*16<=v['weight16'] and v['plus']<=v['r']
        assert v['lo']<=v['hi'] and v['dl']<=v['dh']<=v['hi'] and v['ul']<=v['uh']
    assert list(rows)==[q for q in fk.primes_upto(h) if l<=q<=h]
    return (lo,b,c,l,h),rows
def brute(args,rows,center=None):
    lo,b,C,L,H=args
    assert b<=18
    A={};B=Counter();T=Counter();R=defaultdict(set)
    for q in rows:A[q]=Counter()
    for p in fk.inert_primes((1<<lo)+1,2*C*(1<<b)+1):
        h,g=fk.periods(p);D=lcm(h,g);c=p//2//D
        if c>C or D>=1<<b:continue
        q,r=tag(D)
        if q not in A:continue
        t=D//max(h,g);k=D//gcd(h,g);a=A[q]
        u=fee16(D,k,t)
        B[D]+=1;T[D]+=u
        a['hits']+=1;a['c1']+=c==1;a['c7']+=c<=7
        a['weight16']+=u;a['special']+=u>16
        a['cmax']=max(a['cmax'],c);a['tmax']=max(a['tmax'],t)
        a['multiplicity']=max(a['multiplicity'],B[D])
    z=defaultdict(lambda:[0]*4)
    for D in range(3,1<<b,2):
        q,r=tag(D)
        if q not in A:continue
        R[q].add(r);a=A[q];a['orders']+=1
        a['tests']+=sum(2*c*D+1>1<<lo for c in range(1,C+1,2))
        w=F(scale,D)/invI(r)
        if center is None:
            vl=vh=w/16 if 2*D>=1<<lo else F()
        else:
            vl,vh=[w*b for b in center(D,lo,C)]
        for e in ds(r):
            s=z[q,e];s[0]+=int(w*B[D]);s[1]+=ceil(w*T[D]/16)
            s[2]+=int(vl);s[3]+=ceil(vh)
    for (q,e),(x,y,r,s) in z.items():
        j=price(e)*(1<<32)
        assert j.denominator==1
        a=A[q];a['plus']+=x>s
        for name,m in zip(('lo','hi','dl','dh','ul','uh'),(x,y,max(x-s,0),max(y-r,0),r,s)):
            a[name]+=m*m*int(j)
    for q,r in rows.items():
        A[q]['r']=len(R[q]);A[q]['q']=q
        for k,v in r.items():assert A[q][k]==v,(q,k,v,A[q][k])
    print('brute rows',len(rows),'tested primes',sum(x['hits'] for x in A.values()),'transformed',len(z))
def bill(rows):
    return {k:sum(F(v[k],1<<160)*(F(4,3) if q<=31 else 1) for q,v in rows.items())
            for k in ('lo','hi','dl','dh','ul','uh')}
def output(path,center=None):
    args,rows=readfile(path)
    if args[1]<=18:brute(args,rows,center)
    fees=bill(rows)
    print(Path(path).stem,*(str(k)+'='+str(sum(r[k] for r in rows.values())) for k in
        ('orders','r','tests','hits','c1','c7','special','weight16','plus')))
    print(*(str(k)+'='+str(max(r[k] for r in rows.values())) for k in ('cmax','tmax','multiplicity')))
    print('squares x 1e18',*(k+'='+str((int if k in ('lo','dl','ul') else ceil)(v*10**18)) for k,v in fees.items()))
    print('norm upper x1e9',ceil(10**9*sqhi(fees['hi'])))
if __name__=='__main__':
    constants();targets()
    for path in sys.argv[1:]:
        assert Path(path).name.startswith('native_')
        output(path)
