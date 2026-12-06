E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
p,q,D = 10079,161263,5039
L = 811*1621
A,H = (3043,3975),(3013,5656)

def mul(a,b,m):
    x,z=a
    y,w=b
    return (x*y+250*z*w)%m,(x*w+y*z)%m

def pell(n,m):
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g,m)
        g=mul(g,g,m)
        n//=2
    return a

def W(z):
    return 100*z**4+36*z*z+5

def read(t,m):
    return W(pell(E+S*t,m)[1])%m

for r,d,expected in ((p,D,A),(q,p,H)):
    start=state=pell(E,r)
    step=pell(S,r)
    hits=[]
    for t in range(d):
        if W(state[1])%r==0:
            hits.append(t)
        state=mul(state,step,r)
        assert (state==start)==(t==d-1)
    assert tuple(hits)==expected
    x,z=pell(S*d,r*r)
    assert x==1 and z%r==0 and z!=0
    assert pell(2*(2*E+S*sum(expected)),r)==(1,0)

matrix=[]
for a in A:
    row=[]
    for b in H:
        t=a+D*((b-a)*pow(D,-1,p)%p)
        z=read(t,p*p)
        assert z%p==0
        row.append(z//p)
    matrix.append(row)
assert matrix==[[2760,9473],[9473,2760]]
assert -2*E*pow(S,-1,p)%p==sum(H)==8669

M=L*D*p*q*q
assert M==1736341487280386939320759
assert pell(S*M,p*p)==pell(S*M,q**3)==(1,0)
for t,a in ((1313426764122900551627086,3043),
            (1239686522353104400602152,0)):
    assert (t%L,t%D,t%p)==(43494,a,3013)
    assert read(t,1621**2)==1224*1621
    assert read(t,q**3)==73016*q*q
    if a:
        assert read(t,p*p)==2760*p
    else:
        assert read(t,p)!=0

r=4259
z=pell(E,r*r)[1]
assert pell(S,r*r)==(1,0)
assert (2*(500*z**4+180*z*z)+73)%(r*r)==4017*r
print("PASS")
