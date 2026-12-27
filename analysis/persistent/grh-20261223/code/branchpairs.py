"""Here: python3 -I -B -S code/branchpairs.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds

def parameters():
    s=F('.00422');eps=F('.0000003');V=10**77
    t=F(205,814);r=F(407,216)
    assert (F(162,120))**7>8
    assert 4*400*128==204800 and 12+32+920+8<1200
    assert 20+2+8*204800+8*13<2000000
    assert 2000000**4<(5**8-1200)**5
    assert logbounds(20)[1]<F(42,10)
    assert F('.251')<t-F(2,15)*s-eps<t<F('.252')
    assert F(2,15)*r>F('.249') and r>F('1.1')
    print('a*',float(t),'base',float(t-F(2,15)*s-eps),
          'beta',float((F('2.5')-F('.75')*s-5*eps)/7))
    # All conditions on this rectangle follow by linearity, separately for
    # the two pieces bounding d. Lower bounds for K and U use d<=d2.
    for a in (F('.251'),F('.252')):
        h=1-a
        y0=F(1,4)+a/2
        assert F('.37')<=y0<=F('.49')
        assert 3*h-2+F(1,100)<3*h/5 and 4*h-3+F(1,100)<4*h/7
        assert a+eps+logbounds(4)[1]/V<(1-s)*F('.26')
        assert a+eps+logbounds(5)[1]/V+(h-F('.98'))/3<(1-s)*(F('.5')-a)
        for y in (F('.37'),F('.49')):
            d1=(25*y-9)/108;d2=y/15-h/35
            k=4*y/3-16*d2;u=y-10*d2
            assert 0<d1 and 0<d2<F('.012')
            assert k>F('.301') and k>3*h-2+F('.01')
            assert u>F('.25') and u>8*h/5-1+F('.01')
            assert y>10*d2 and y-(3*h-2)>8*d2 and 3*y-1>8*d2
            assert 3-25*y/3+36*d1==0 and 2*y/3-2*h/7==10*d2
    for a in (F('.251'),t):
        y=F(1,4)+a/2;h=1-a
        gap1=(25*y-9)/108-2*a+F('.5')
        gap2=y/15-h/35-2*a+F('.5')
        assert gap1==r*(t-a) and gap2==F(407,210)*(t-a)
    assert F(25,108)<2*(1-s)
    for L in (180,256,512,1024,4096,100000):
        cap=10**77
        sh=logbounds(2)[1]/(L-3*logbounds(L)[1])
        eh=(42+12*(L+1))/cap+2*sh*(L+5)/L**3
        assert 0<sh<s and 0<eh<eps
        print('L',L,'s,eps upper',float(sh),float(eh),
              'a,beta lower',float(t-F(2,15)*sh-eh),float((F('2.5')-3*sh/4-5*eh)/7))

def condition():
    # Empty three-shift classes contribute zero identically.
    c=Counter()
    for p in (7,11,19,23,31):
        for H in (h for h in range(1,p) if (p-1)%h==0):
            m=(p-1)//H;tab=[pow(i,H,p) for i in range(p)]
            c['groups']+=1
            for k in range(2,p):
                cls=defaultdict(list)
                for y in range(2,p):
                    if y!=k: cls[tab[y],tab[y-1],tab[y-k]].append(y)
                c['classes']+=m**3
                for ys in cls.values():
                    n=len(ys);c['active']+=1
                    add=Counter((u,tab[y-u]) for y in ys for u in range(p) if u!=y)
                    assert sum(add.values())==n*(p-1)
                    assert sum(v*(v-1) for v in add.values())==n*(n-1)*(H-1)
                    var=p*sum(v*v for v in add.values())-m*(n*H)**2
                    assert var==(p-H)*n*(p-n)
                    for U in (2*H*n,3*H*n,4*H*n):
                        tail=sum(v for (u,_),v in add.items() if u not in (0,1,k) and v*p>U)
                        assert tail*U<=4*var
                        c['positive tails']+=tail>0
                    c['extensions']+=p*m
    print('variance',c)

def physical():
    p=26251;t=12;f,H=fk.periods(p)
    assert f==75 and H==4375 and 2*f*f<p
    B=[pow(9,i,p) for i in range(f)]
    S=[w for w in B if pow(t-w,H,p)==1]
    labels=[pow(i,H,p) for i in range(p)]
    mask=(1<<p)-1;bits=defaultdict(int)
    for x in range(1,p): bits[labels[x]]|=1<<x
    assert len(bits)==6 and all(b.bit_count()==H for b in bits.values())
    def points(k,R):
        b=bits[labels[R-k]]
        return ((b<<k)&mask)|(b>>(p-k))
    sums=defaultdict(list)
    for x,y in product(S,repeat=2): sums[x*y%p].append((x+y)%p)
    r={v:len(sums[v]) for v in B};n4=sum(x**4 for x in r.values());n5=sum(x**5 for x in r.values())
    assert len(S)==17 and n4==51809 and n5==357679
    assert n4*f**3>=len(S)**8
    # Cut below the analytic one to exercise the continuation of large classes.
    n3=Counter();nlong=Counter();b=Counter();cnt=Counter()
    for v in B:
        Z=(t+v*pow(t,-1,p))%p
        for a,x,y,z in product(sums[v],repeat=4):
            if len({a,x,y,z})<4:
                cnt['deg3']+=1
                continue
            R=(a-x)*pow(a-y,-1,p)%p
            def M(w):return R*(w-y)*pow(w-x,-1,p)%p
            assert M(a)==1 and M(y)==0 and Z!=x
            T=M(Z);k=M(z)
            A=points(0,R)&points(1,R)&points(k,R)
            assert (A>>R)&1 and (A>>T)&1
            N=A.bit_count();n3[N]+=1
            assert N**5<=16**5*H**3 or N*p*p<=96*H**3
            if N<=120: continue
            b[v]+=1
            for w in sums[v]:
                if w in {a,x,y,z}:
                    cnt['deg4 high']+=1
                    continue
                k4=M(w);Q=A&points(k4,R)
                assert (Q>>R)&1 and (Q>>T)&1
                L=Q.bit_count();nlong[L]+=1
                assert L**7<=162**7*H**4 or L*p**3<=15000*H**4
    assert sum(n3.values())+cnt['deg3']==n4
    total=sum(b[v]*r[v] for v in B)
    assert total==cnt['deg4 high']+sum(nlong.values()) and total**4*f>=sum(b.values())**5
    assert 0<sum(b.values())<sum(n3.values()) and nlong
    print('physical',cnt,'n3',min(n3),max(n3),sum(n3.values()),'above 120',sum(b.values()),
          'extensions',total,'n4',min(nlong),max(nlong),sum(nlong.values()))
if __name__=='__main__':
    parameters();condition();physical()
