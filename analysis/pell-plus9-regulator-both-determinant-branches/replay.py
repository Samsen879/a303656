p = 79
R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
from decimal import Decimal as D, localcontext
def lift(n):
    Q=p**n
    a=31
    for _ in range((n-1).bit_length()):
        a=(a+250*pow(a,-1,Q))*pow(2,-1,Q)%Q
    assert a*a%Q==250%Q
    lam=pow(39480499+2496966*a,4,Q)
    g=pow(lam,M,Q)
    x=pow(lam,R,Q)
    y=pow(x,-1,Q)
    gi=pow(g,-1,Q)
    a300=pow(300,-1,Q)
    k,b=0,1
    assert (x+y+298)%p==0
    for i in range(1,n):
        step=b*p
        res=(x+y+298)*a300%(step*p)
        assert res%step==0
        digit=(-(res//step)*pow(13,-1,p))%p
        x=x*pow(g,digit,Q)%Q
        y=y*pow(gi,digit,Q)%Q
        assert (x+y+298)%(step*p)==0
        k+=b*digit
        b=step
        if i+1<n:
            g,gi=pow(g,p,Q),pow(gi,p,Q)
    assert x==pow(lam,R+M*k,Q)
    return k

k=0
got=[]
for _ in range(4):
    m=R+M*k
    d=len(str(m))
    assert d>100
    h=1
    while 10**20*(7*d)**3*p**h<27*m:
        h+=1
    z=lift(2*h)
    assert z>k and z<p**(2*h-1)
    k=z
    got.append((h,len(str(k))-1))
assert got==[(48,179),(142,536),(329,1246),(703,2665)]
with localcontext() as ctx:
    ctx.prec=65
    def pref(f):
        return D('1.4')*30**6*(D(3)**4*D(3).sqrt())*f*f*(1+D(f).ln())
    assert pref(2)<10**12 and pref(4)<D('5.5e12')
    E=D(10)**50
    assert 6*E.sqrt()*((4*E).ln()+2)<D('7.2e27')
    E=D(10)**45
    assert 6*E.sqrt()*((4*E).ln()+2)<D('2.031e25')
    b=D('3e70')
    assert 10**12*9*D('7.2e27')*D('7.3e27')*(1+(200*b).ln())<4*b
    m=D('2e116')
    assert D('5.5e12')*150*D('4.1e25')*D('6.1e72')*(1+(200*m).ln())<m/2
    assert 4*D('5.5e12')*150*160*170<10**20
print('PASS: exact native digit checks:',got)
print('PASS: independent conservative height constant comparisons')
