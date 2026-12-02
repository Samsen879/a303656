"""Wave 43 exact arithmetic and replay receipt checks.

The unrestricted polynomial deductions within the bounded model are in README.md.
"""
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def read(path):
    return (ROOT/path).read_text()


def load(path):
    return json.loads(read(path))


def file_hash(path):
    return sha256((ROOT/path).read_bytes()).hexdigest()


def sources():
    for row in load('source-map.json'):
        b=(ROOT/row['file']).read_bytes()
        assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==row['blob'],row
    if (ROOT/'manifest.json').exists():
        for f,h in load('manifest.json').items():
            assert file_hash(f)==h,f
    for n in (765,768,1105,1110,1116,1137):
        r=load(f'receipts/{n}-run.json')
        assert r['exit_code']==0 and file_hash(r['output'])==r['sha256']
        assert read(r['stderr'])==''
    for n in (1105,1110):
        assert read(f'receipts/{n}.stdout')==read(f'sources/{n}/replay.txt')
    pinned=read("sources/1116/replay.txt").splitlines()
    assert read("receipts/1116.stdout").splitlines()==pinned[:2]
    for p,row in zip(("split/qr.cpp","split/qr20.cpp","split/qr20_rounded.out"),pinned[2:5]):
        assert file_hash(p)==row.split()[0]


def native_parameters():
    C,U,W=20186395111860173428050,696150,156026934144900
    p=prod((103,127,131,151))
    R=(p+1)//2
    K=C-U*R
    assert C-W*R==U and not any(x%2 for x in (C,U,W,K))
    a,b,d=U//2,(U+W)//2,170000
    assert a==348075 and b==78013467420525
    weights=sorted(i*a+j*b for i in range(4) for j in range(4-i))
    assert min(y-x for x,y in zip(weights,weights[1:]))>d
    assert (a+1)//2> d and b>3*a+d and C//2>3*b+d
    for coefficient in range(1,65):
        q,n=coefficient,0
        while q%5==0:
            n+=1
            q//=5
        assert n<=2 and a+n<b
    print('native arithmetic: exponents, split separation and mixed denominator depths')


def rank(rows):
    m=[list(map(F,r)) for r in rows]
    nr,nc=len(m),len(m[0])
    n=0
    for i in range(nc):
        p=next((j for j in range(n,nr) if m[j][i]),None)
        if p is None:
            continue
        m[n],m[p]=m[p],m[n]
        for j in range(n+1,nr):
            s=m[j][i]/m[n][i]
            m[j]=[x-s*y for x,y in zip(m[j],m[n])]
        n+=1
    return n


def algebra_controls():
    # A valid negative-sign high-layer model, with no higher low-layer constraints.
    for y,x0,x1,x2 in product(range(-2,3),repeat=4):
        rows=[y*y*(y*y+x0*x0),y*y*x1*x1,y*y*x2*x2]
        for i,xi in enumerate((x1,x2),1):
            assert rows[i]-rows[0]==-y*y*(y*y+x0*x0-xi*xi)
    # At fixed nonzero z and ell, these are the two obstructing homogenized forms.
    for z,ell in product((-3,-1,1,4),(-2,-1,1,3)):
        for diag in ((1,-1,(ell*z)**2),(-1,1,-z*z)):
            q=[[x*(i==j) for j in range(3)] for i,x in enumerate(diag)]
            assert rank(q)==3
        # Dropping the actual -Y1^2 from the early difference loses rank.
        assert rank([[-1,0,0],[0,1,0],[0,0,0]])==2
    # Check the exact odd/even coefficient expansion independently by convolution.
    for A,B,U,d,V in product(range(-2,3),repeat=5):
        re=(A,B,d)
        im=(0,U,V)
        n=[sum(re[j]*re[l]+im[j]*im[l] for j in range(3) for l in range(3) if j+l==k)
           for k in range(5)]
        assert n==[A*A,2*A*B,B*B+U*U+2*A*d,2*(B*d+U*V),d*d+V*V]
    # The coefficient-elimination combination has these three signed entries
    # in the independent u_1,u_2,u_0 basis.
    for eta1,eta2,v0,v1,v2 in product(range(-2,3),repeat=5):
        e1=(v1,0,-v0)
        e2=(0,v2,-v0)
        got=tuple(eta2*x-eta1*y for x,y in zip(e1,e2))
        assert got==(eta2*v1,-eta1*v2,(eta1-eta2)*v0)
    print('negative Gram, rank-3 affine controls, and odd-power elimination')


def boolean_controls():
    assert F(17,100)<F(48,100)*F(361,100)
    V=[line.split() for line in read('receipts/1137.stdout').splitlines()]
    assert len(V)==4
    for k,row in enumerate(V):
        r,half,n,low,high,true,gap=map(int,row[:7])
        assert (r,half)==(10+4*(k//2),k%2)
        assert gap==low-high and 0<true<high<low<=n
        assert F(row[7])==F(7,8)*low-true
    a,b=1568,1526
    u,v=934,961
    assert [int(x[3]) for x in V]==[a,b,a,b]
    assert [int(x[5]) for x in V]==[u,v,u,v]
    mu=F(u+v,a+b)
    have=max(abs(mu*a-u),abs(mu*b-v))
    assert have==F(abs(b*u-a*v),a+b)==F(40782,1547)
    X,A,p=80_000_000_000_000,968,80039
    delta=(3**4-3**12)//9
    for q in (114799,116239):
        assert all(q%d for d in range(2,1+isqrt(q)))
        m=A*p*q+delta
        assert gcd(A*p*q,abs(delta))==8 and m%32==8
        for d0 in (0,1):
            n=3**4+5**d0+9*A*p*q
            assert X<n<=2*X and n%24==10+4*d0
        if q==114799:
            assert 127<383<=1024 and m%383==0 and m%383**2!=0
        else:
            assert m==33878**2+3000798**2
    print('#1137 physical half-windows, exact minimax, and marked/true contrast')


if __name__=="__main__":
    sources()
    native_parameters()
    algebra_controls()
    boolean_controls()
