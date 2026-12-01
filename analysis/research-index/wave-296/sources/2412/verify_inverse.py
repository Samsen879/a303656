from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
root=Path(__file__).resolve().parent
q=run_path(str(root/'verify_axes.py'))
A,S,B=q['A'],q['S'],q['B'];V=isqrt(2*B*B+25);W=26*V
assert gcd(A,S)==3**22610 and W**2<9*(169*B**2)
def div(x,y):
    z,r=divmod(x,y);assert not r;return z
def lim(v):
    g=gcd(v,S);m,T=div(v,g),div(S,g);E=div(A,m);D=gcd(g,E)
    e=0
    while D>1:D=div(D,3);e+=1
    return g,m,T,E,e
def alloc(v,i):
    g,m,T,E,e=lim(v)
    assert 0<=i<=e
    j=3**i
    a,d,s,t=m*j,div(g,j),div(E,j),T*j
    assert (a*d,s*t,a*s,d*t)==(v,div(A*S,v),A,S)
    return a,d,s,t
def inv(v):
    g,m,T,E,e=lim(v)
    L,R=169*m*m+T*T,169*g*g+E*E;M=L*R
    assert M==(169*v-div(A*S,v))**2+169*B*B and 9*M>W*W
    if W*W<4*M:return []
    d=isqrt(W*W-4*M)
    lo,hi=(W-d+1)//2,(W+d)//2
    u,vv=0,e+1
    while u<vv:
        k=(u+vv)//2
        if L*9**k<lo:u=k+1
        else:vv=k
    if u>e or L*9**u>hi:return []
    assert u==e or L*9**(u+1)>hi
    return [(u,alloc(v,u))]
def trace(a,d,s,t):
    x=div(3*s+2*t-13*(3*a+2*d),26)
    y=div(-2*s+3*t-13*(-2*a+3*d),26)
    U=B+2*(x*x+y*y)
    assert 26*U==169*a*a+s*s+169*d*d+t*t
    return U
for row,ex,expected in zip(q['axes'],(19486,21179),(1694572635,337744603)):
    a=int(row['a_hex'],16);d=row['q']*3**ex*prod(q['phi_at_3'](n) for n in row['J'])
    s,t=div(A,a),div(S,d); v=a*d
    [item]=inv(v); i,data=item
    assert data==(a,d,s,t) and trace(*data)%2**32==expected
    print(expected,i,"unique positive height allocation")
    if expected==337744603:
        options={j:(b,c,s-8*t) for j in range(39)
                 for b,c,s,t in [alloc(v,i-j)] if (s-8*t)%13==0}
        assert len(options)==13
        for sign,jj in ((39,[0]),(-39,[36])):
            assert [k for k,(bb,cc,r) in options.items() if r%169==sign%169]==jj
        for j in (36,39):
            b,c,s,t=alloc(v,i-j)
            assert (s-8*t)%169==(-39 if j==36 else 39)%169
            assert trace(b,c,s,t)>V
        print("signed +39 and -39 separate; width-39 +39 repetition true")
