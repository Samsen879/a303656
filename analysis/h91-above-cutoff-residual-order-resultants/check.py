from math import gcd, isqrt, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
b, B = 399680053537090, 2136761495307287
p, D, R = 20278919, 457*2017, 10**7

def mul(a,b,m):
    x,z=a
    y,w=b
    return (x*y+250*z*w)%m, (x*w+y*z)%m

def pell(k,m):
    a,g=(1,0),(39480499,2496966)
    while k:
        if k&1:
            a=mul(a,g,m)
        g=mul(g,g,m)
        k//=2
    return a

def n(j):
    return E+S*(b+B*j)

def read(j,m):
    z=pell(n(j),m)[1]
    return (100*z**4+36*z*z+5)%m

assert all(all(r%d for d in range(2,isqrt(r)+1)) for r in (p,457,2017))
assert p==22*D+1 and p%4==3 and 457%4==2017%4==1
assert gcd(B,D)==1 and pow(250,(p-1)//2,p)==1
assert pell(S*D,p)==(1,0)
assert all(pell(S*(D//ell),p)!=(1,0) for ell in (457,2017))
x,z=pell(S*D,p*p)
assert x==1 and z%p==0 and z!=0

js=[53566,341072,534570,822076]
assert D>341073 and R<p
assert [read(j,p*p)//p for j in js]==[7686968,9093280,9303858,7307430]
assert all(read(j,p*p)%p==0 and gcd(D,2*n(j))==1 for j in js)
assert [pell(2*n(j),p)[0] for j in js]==[13386832,6891909,6891909,13386832]
i,j=js[:2]
x=pell(2*(n(j)-n(i)),p)[0]
y=pell(2*(n(j)+n(i)),p)[0]
assert (x+y)%p==24642 and x*y%p==7041
assert read(53567,p)!=0

q=90227
assert [read(j,q*q) for j in (11745,44661)]==[59203*q,65857*q]
assert pell(2*(n(11745)+n(44661)),q)==(1,0)
assert pow(5,(q-1)//2,q)==q-1

lim=(R-1)//22
spf=list(range(lim+1))
for ell in range(2,isqrt(lim)+1):
    if spf[ell]==ell:
        for k in range(ell*ell,lim+1,ell):
            if spf[k]==k:
                spf[k]=ell
small=[ell for ell in range(2,isqrt(R)+1) if spf[ell]==ell]
prefix=[]
for d in range(2,lim+1):
    u=d
    labels=[]
    while u>1 and len(labels)<3:
        ell=spf[u]
        labels.append(ell)
        while u%ell==0:
            u//=ell
    r=22*d+1
    if (len(labels)==2 and all(ell%4==1 and B%ell for ell in labels)
        and r%5 in (1,4) and all(r%ell for ell in small if ell*ell<=r)):
        prefix.append(r)
assert len(prefix)==1160
P=prod(prefix)
for j in [53567,*js]:
    assert gcd(read(j,P),P)==1
    assert read(j,1621**2)==1224*1621
    assert read(j,161263**2)==99101*161263
print("PASS")
