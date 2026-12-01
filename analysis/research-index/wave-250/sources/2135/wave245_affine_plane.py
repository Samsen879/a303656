from wave243_affine_check import *

def pw(a,b,n): return (a*pow(b,-1,n))%n
def hp(f,p,n,a):
    for j in range(1,n):
        g=p**j
        assert f.eval(a)%g == 0 and f.diff().eval(a)%p
        a -= g*pw(int(f.eval(a))//g,int(f.diff().eval(a)),p)
    return a%p**n
def integral_pair(i,l,a,b):
    k=P([a,b])
    return l*(U+i*V)+k*(W+i*Z), l*P([0,1])*(W-i*Z)-k*(U-i*V)
def screen(p,i):
    h=H.set_modulus(p)
    pts=[(1,a,b) for a,b in product(range(p),repeat=2)]+[(0,1,b) for b in range(p)]+[(0,0,1)]
    out={}
    for pt in pts:
        w=tuple(square_reads(f,h,p) for f in pair(p,i,*pt))
        if not any(e%2 and c==-1 for row in w for _,e,c in row): out[pt]=w
    return out
i5=hp(P([1,0,1]),5,8,2)
assert (G.TC()%5,(J.TC()//25)%5,J.nth(1)%5,H.LC()%5)==(1,1,4,1)
assert ((U-i5*V).TC()//25)%5==4 and (U-i5*V).TC()%25==0
z0=P([0,1]).set_modulus(5)
for i,expected in [(2,{(1,1,1),(1,2,2),(1,3,3)}),(-2,{(1,1,1),(1,2,2),(1,2,4),(1,4,4)})]:
    r=screen(5,i)
    assert set(r)==expected
    assert all(c==1 or (i==2 and q==z0) for w in r.values() for row in w for q,e,c in row)
f=integral_pair(i5,1,16,1)
assert f[0].TC()%25==0 and f[0].TC()%125!=0 and f[0].set_modulus(5)==P([0,0,0,2]).set_modulus(5)
a=hp(f[1],5,8,0)
assert (a,H.eval(a)%5**8)==(276650,218750)
f=integral_pair(i5,1,3,3)
a=hp(f[1],5,3,0)
assert a==50 and H.eval(a)%5**4==0 and pow(int(H.eval(a)//5**4)%5,2,5)==4

i17=hp(P([1,0,1]),17,3,4)
assert ((J.TC()//17)%17,J.nth(1)%17,G.TC()%17,
        ((U-i17*V).TC()//17)%17,(U-i17*V).nth(1)%17,(W-i17*Z).TC()%17,H.LC()%17)==(2,1,1,2,2,10,9)
for i,sgn,expected,forced_count in [(4,1,(54,29,{(1,5,10)}),10),(-4,-1,(52,0,{(1,15,12),(1,16,16)}),27)]:
    p=17
    x17=P([0,1]).set_modulus(p)
    w=screen(p,i); excl=0; defects=set(); forced=set()
    for pt,rows in w.items():
        l,a,b=pt
        assert l==1
        uv=pw(a,5-a,p) if a not in (0,5) else 0
        lag=(-uv*(2+uv))%p
        if sgn==1 and a not in (0,5) and pow(lag,8,p)==16:
            excl+=1;continue
        els=[]
        for j,row in enumerate(rows):
            for f,e,v in row:
                if e==1 and f.degree()==1 and f!=x17 and v==0:
                    els.append((j,hp(H,p,2,int(-f.TC())%p)))
        if els and not any(all(integral_pair(sgn*i17,l,a+17*c,b+17*d)[j].eval(r)%289==0
                                for j,r in els) for c,d in product(range(p),repeat=2)):
            defects.add(pt)
        if sgn==-1:
            if all(c==1 for row in rows for q,e,c in row): forced.add(pt)
        elif a not in (0,10) and all(c==1 or (j==1 and q==x17) for j,row in enumerate(rows) for q,e,c in row):
            if a!=5 and pow(lag,8,p)==1:
                forced.add(pt)
            elif a==5:
                de=integral_pair(i17,*pt)[1]
                assert de.TC()%17==0 and de.TC()%289!=0 and de.nth(1)%17==0 and de.nth(2)%17
                forced.add(pt)
    assert (len(w),excl,defects)==expected and len(forced)==forced_count
    if sgn==1:
        assert forced=={(1,a,b) for a,b in [(1,15),(2,1),(2,4),(3,5),(5,4),(5,12),(5,16),(8,11),(9,3),(9,10)]}

def emb(c,d,i,p):
    return (1,(c[0]+i*c[1])%p,(d[0]+i*d[1])%p)
c,d=(68877,24750),(75002,33750)
cc,dd=(7252,69375),(30377,23125)
for C,D in [(c,d),(cc,dd)]:
    for i in [i5,-i5]: assert emb(C,D,i,125)==(1,2,2)
    assert emb(C,D,4,17)==(1,2,1) and emb(C,D,-4,17)==(1,1,12)

for p,i,v in [(17,-4,(1,1,12)),(37,6,(1,2,2)),(37,-6,(1,1,4))]:
    for f,deg in zip(pair(p,i,*v),[3,4]):
        assert f.degree()==deg and good(f,H.set_modulus(p),p)
assert emb(c,d,6,37)==(1,2,2) and emb(c,d,-6,37)==(1,1,4)
assert emb(cc,dd,6,37)==(1,0,0)
assert veto((U+6*V).set_modulus(37),H.set_modulus(37),37)
assert P([6,2,1]).set_modulus(13) in veto(pair(13,5,*emb(c,d,5,13))[0],H.set_modulus(13),13)
assert pair(37,6,*emb(c,d,6,37))[0].gcd(pair(37,-6,*emb(c,d,-6,37))[1]).degree()==0
print("Affine plane residue classifiers and exact simultaneous controls passed.")
