#!/usr/bin/env python3
"""Second-normal correction on two genuine #693 q=4 chart pairs."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import prod
from pathlib import Path
import sys

P = 11
ROWS = (14,15,28,29,30,31)
ZERO = (0,)*5
PREVIOUS = "930eea7b28c61052125bed966783635a647f398be5cdbbbd646c9a26767d514a"
TANGENT_PLANE = ((3,6,1,0,0),(5,7,0,1,0),ZERO,ZERO,ZERO)

def prior(path):
    assert sha256(path.read_bytes()).hexdigest() == PREVIOUS
    spec = spec_from_file_location("q4_coefficient_obstruction",path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def evaluate(H, y, mod):
    n = len(next(iter(H.values())))
    out = [0]*n
    for powers, coefficients in H.items():
        term = prod(pow(value,power,mod) for value,power in zip(y,powers)) % mod
        out = [(a+term*b)%mod for a,b in zip(out,coefficients)]
    return tuple(out)

def partial(poly,j):
    return {tuple(x-(i==j) for i,x in enumerate(a)):c*a[j]%P
            for a,c in poly.items() if a[j] and c*a[j]%P}

def restrict(v,poly,w,eta):
    if not poly:
        return {}
    result = v.in_coordinates({a:(c,) for a,c in poly.items()},(*w,eta),TANGENT_PLANE)[0]
    return v.divided(result,0)

def scalar(poly):
    assert not (poly.keys() - {ZERO})
    return poly.get(ZERO,0)

def plane(v,H,chart,w):
    Y0 = (0,4 if chart==9 else 2,0,0,0)
    H0 = v.in_coordinates(H,Y0)
    coeff = [v.divided(row,1) for row in H0[:2]]
    assert all(a[-1]<=1 for a in coeff[0]) and all(not a[-1] for a in coeff[1])
    C14 = {a:c for a,c in coeff[0].items() if not a[-1]}
    M = scalar(restrict(v,partial(coeff[0],4),w,0))
    assert M and not restrict(v,coeff[1],w,0)
    t = scalar(restrict(v,partial(coeff[1],0),w,0))
    assert t
    eta_poly = {a:-c*pow(M,-1,P)%P for a,c in restrict(v,C14,w,0).items()}
    eta = eta_poly.get(ZERO,0)
    assert all(v.eval_poly(row,(*w,eta)) == 0 for row in coeff)
    matrix = tuple(tuple(v.eval_poly(partial(row,i),(*w,eta)) for i in range(5))
                   for row in coeff)
    assert matrix[0][-1]==M and matrix[1][-1]==0 and matrix[1][0]==t
    tail = [v.divided(row,3) for row in H0[2:]]
    assert all(not a[-1] for row in tail for a in row)
    carry = scalar(restrict(v,tail[0],w,eta))
    assert carry and all(not row for row in tail[1:])
    return v.lift_coordinates(Y0,w,eta), eta, matrix, carry, eta_poly

def check_original(F, H, original, y):
    x = original(y)
    f = F(x,P**11)
    assert all(a%P**7==0 for a in f)
    assert all(f[i]==0 for i in range(33) if i not in ROWS)
    assert tuple(f[i]//P**7 for i in ROWS) == evaluate(H,y,P**4)
    return x,f

def correct(v,F,H,original,y,matrix,carry,expected):
    b,M,t = matrix[0][0],matrix[0][-1],matrix[1][0]
    for level, (expected_gate,expected_digits) in zip((2,3),expected):
        h = evaluate(H,y,P**(level+1))
        assert all(a%P**level==0 for a in h)
        d14,d15 = (a//P**level for a in h[:2])
        assert (d14,d15) == expected_gate
        u = -d15*pow(t,-1,P)%P
        v_normal = -(d14+b*u)*pow(M,-1,P)%P
        assert (u,v_normal) == expected_digits
        y = v.add(v.add(y,v.TANGENT[0],P**(level-1)*u),v.E,P**level*v_normal)
        assert evaluate(H,y,P**(level+1)) == (0,0,*h[2:])
        check_original(F,H,original,y)
    x,f = check_original(F,H,original,y)
    assert f == tuple(carry*P**10 if i==28 else 0 for i in range(33))
    return y,x

def rank(rows):
    A = [list(row) for row in rows]
    k = 0
    for j in range(len(A[0])):
        pivot = next((i for i in range(k,len(A)) if A[i][j]%P),None)
        if pivot is None:
            continue
        A[k],A[pivot] = A[pivot],A[k]
        inv = pow(A[k][j]%P,-1,P)
        A[k] = [x*inv%P for x in A[k]]
        for i in range(k+1,len(A)):
            c = A[i][j]
            A[i] = [(x-c*y)%P for x,y in zip(A[i],A[k])]
        k += 1
    return k

def fixed_digit_obstruction(v,F,x,gate):
    # Unlike the moving packet correction, this fixes x mod p^9.
    f = F(x,P**10)
    assert f == tuple((gate[0] if i==14 else gate[1] if i==15 else 0)*P**9
                      for i in range(33))
    baseline = F(x,P**2)
    assert not any(baseline)
    columns = []
    for i in range(32):
        jet = F(v.add(x,v.unit(32,i),P),P**2)
        assert all(a%P==0 for a in jet)
        columns.append(tuple(a//P for a in jet))
    J = tuple(zip(*columns))
    assert J[14] == J[15] == J[28] == (0,)*32
    assert rank(J) == 25
    assert rank([(*row,res//P**9) for row,res in zip(J,f)]) == 26

def main(prior_path,root):
    v = prior(prior_path)
    charts,F = v.stages(root)
    t9,H9,o9 = charts[9]
    t10,H10,o10 = charts[10]
    assert t9 == (841,1347,73,1336,124,9,9)
    assert t10 == (878,1414,76,1401,130,10,9)

    _, eta_src, _, carry_src, eta_src_poly = plane(v,H9,9,(10,1,0,0))
    start, eta, M, carry, eta_dst_poly = plane(v,H10,10,(10,0,0,0))
    assert (eta_src, carry_src)==(3,7)
    assert v.subtract(eta_dst_poly,eta_src_poly)=={ZERO:5}
    assert set(eta_dst_poly)-{ZERO}
    assert (eta,carry) == (8,7) and M == ((0,6,2,10,8),(6,5,7,1,0))
    bad = (857,10320,1023,0,0)
    x0,_ = check_original(F,H10,o10,bad)
    fixed_digit_obstruction(v,F,x0,(8,8))
    final,x1 = correct(v,F,H10,o10,bad,M,carry,(((8,8),(6,10)),((10,8),(6,7))))
    assert final == (1649,20847,1023,0,0)
    assert all((a-b)%P**4==0 for a,b in zip(x0,x1))
    assert any((a-b)%P**5 for a,b in zip(x0,x1))
    print("carry 7: target gates (8,8), (10,8); increments (6,10), (6,7); all 33 rows pass modulo 11^10")

    s9,e9,M9,c9,poly9 = plane(v,H9,9,(7,7,0,0))
    s10,e10,M10,c10,poly10 = plane(v,H10,10,(7,6,0,0))
    assert v.subtract(poly10,poly9)=={ZERO:4}
    assert set(poly10)-{ZERO}
    assert (e9,e10,c9,c10) == (8,1,5,5)
    assert M9 == ((2,1,5,4,3),(9,8,2,9,0))
    assert M10 == ((6,8,6,1,3),(9,8,2,9,0))
    ready,_ = correct(v,F,H9,o9,s9,M9,c9,(((10,2),(1,7)),((5,3),(7,1))))
    assert ready == (865,2340,7,0,0)
    pasted = v.add(v.add(ready,s10),s9,-1)
    assert pasted == (865,2251,6,0,0)
    x2,_ = check_original(F,H10,o10,pasted)
    fixed_digit_obstruction(v,F,x2,(4,1))
    final,_ = correct(v,F,H10,o10,pasted,M10,c10,(((4,1),(6,5)),((4,4),(2,2))))
    assert final == (1173,5518,6,0,0)
    print("carry 5: distinct roots (7,7)->(7,6), normal 8->1; increments (6,5), (2,2); row 28 retains 5*11^10")
    print("both controls: fixed-x modulo 11^9 rank 25 vs augmented rank 26")

if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=3:
        raise SystemExit("usage: python3 -I -B verify.py PREVIOUS_VERIFY_PY STAGED_ROOT")
    main(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
