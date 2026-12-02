"""Wave 45 pin, exact arithmetic, and finite algebra controls.

The uniform polynomial deductions are proved in README.md.
"""
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import combinations_with_replacement, product
import json
from math import prod
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def read(p):
    return (ROOT/p).read_text()


def data(p):
    return json.loads(read(p))


def digest(p):
    return sha256((ROOT/p).read_bytes()).hexdigest()


def pins():
    for row in data('source-map.json'):
        b=(ROOT/row['file']).read_bytes()
        assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==row['blob'],row
    if (ROOT/'manifest.json').exists():
        for f,h in data('manifest.json').items():
            assert digest(f)==h,f
    for n,row in data('receipts/runs.json').items():
        assert row['exit_code']==0 and digest(row['output'])==row['sha256'],n
        if 'stderr' in row:
            assert read(row['stderr'])==''
    assert read('receipts/1160.stdout').splitlines()==[
        '2 1 [5, 7] [False, False]','3 1 [9, 7] [False, False]',
        'positive 2 14 5','positive 3 20 6']
    p='inputs/split/qr20_rounded.out'
    assert digest(p)==data('inputs/split/wave43-receipt.json')['rounded_matrix_sha256']
    assert '38a8d767040aa176df2a690f71340665aeb02945fa76166acc4fefe5d42dea59' in read('sources/1116/replay.txt')
    assert read('inputs/split/wave43.stdout')==read('receipts/1116-readback.stdout')
    assert '224885250841757' in read('sources/367/README.md')
    assert '227577731963248' in read('sources/367/README.md')
    print('exact source blobs, both Pell boxes, and frozen split matrix')


def log_bounds(n):
    q=F(n-1,n+1)
    f=sum(2*q**(2*i+1)/(2*i+1) for i in range(128))
    return f,f+2*q**257/(257*(1-q*q))


def arithmetic():
    C,U,W,B=20186395111860173428050,696150,156026934144900,18981
    R=(prod((127,103,131,151))+1)//2
    K=C-U*R
    a,b,N,d=U//2,(U+W)//2,C//2,170000
    M=4*84**2*2**(2*B)
    assert C-W*R==U and C>K+U>K and not any(k%2 for k in (C,U,W,K))
    assert a==348075 and b==78013467420525 and b-a==78013467072450
    assert N>3*b+d and (a+1)//2>d and (b+1)//2>3*a+d and a>d
    weights=sorted(u*a+v*b for u in range(4) for v in range(4-u))
    assert min(y-x for x,y in zip(weights,weights[1:]))>d
    _,u2=log_bounds(2)
    l3,u3=log_bounds(3)
    l5,u5=log_bounds(5)
    assert (3*K//2)*l3>(C+b)*u5+4*u2
    assert N*u3+3*b*u5+(2*B+24)*u2<N*l5
    assert b-a>6 and 5**6>64
    assert 8*M<2**38647 and (4+129**2)*M<2**38647
    # Using w>=1 and rho<1, uniform coefficients in the two error inequalities.
    norm_err=2*(2*2**(B+3)*2**(B+8)+2**(2*B+16))
    assert norm_err<2**(2*B+18)
    assert norm_err+4*2**13<2**(2*B+24)
    assert F(5,2)*128+F(9,4)*3 < 2**13
    print('native two-scale bound, endpoint factor 6, and literal split thresholds')


def polynomial_controls():
    # Check the support assertion for all allowed monomials. When the X-degree is
    # two, no monomial retains Y, and its low-coordinate coefficient is affine.
    mons=set()
    for i in range(4):
        for indices in combinations_with_replacement(range(6),i):
            powers=tuple(indices.count(j) for j in range(6))
            if i==3 and not (powers[4] or powers[5]):continue
            mons.add(powers)
    for y,x0,x1,x2,z,w in mons:
        if x0+x1+x2==2:
            assert y==0 and z+w<=1
        if y==2:
            assert x0==x1==x2==0 and z+w<=1
        if y==1:
            assert x0+x1+x2<=1
    # Vertical lines at nonzero z_* include the exceptional ordering in which
    # the second offset vanishes identically. The first offset remains nonzero.
    for z0,m in product((1,2,7),(-1,1)):
        wvals=(0,2*z0,3*z0)
        off1=[(m*w)**2-z0*z0 for w in wvals]
        off2=[(m*w)**2-w*w for w in wvals]
        assert off2==[0,0,0] and any(off1)
        for w in wvals:
            assert off1[wvals.index(w)]-off2[wvals.index(w)]==w*w-z0*z0
    # Signed odd-power elimination, after expressing the three slopes in a basis.
    for e1,e2,v0,v1,v2 in product(range(-2,3),repeat=5):
        row1=(v1,0,-v0)
        row2=(0,v2,-v0)
        assert tuple(e2*x-e1*y for x,y in zip(row1,row2))==(e2*v1,-e1*v2,(e1-e2)*v0)
    print('shifted-basepoint support, offset ordering, and odd-power controls')


if __name__=='__main__':
    pins()
    arithmetic()
    polynomial_controls()
