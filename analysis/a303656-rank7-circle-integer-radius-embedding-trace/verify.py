from fractions import Fraction as Q
from math import comb

r, T = 3**20, 5**5
A = 3**540 - 3**113 + 7986363
C0, rem = divmod(T**54-T**40+A, 441*39929)
assert rem == 0 and C0.bit_length() == 832

# Largest real root is 2*cos(2*pi/27). The polynomial is
# strictly increasing on [19/10, 2].
def poly(x):
    y = x**3-3*x
    return y**3-3*y+1

lo, hi = Q(19,10), Q(2)
assert poly(lo) < 0 < poly(hi)
for _ in range(100):
    mid = (lo+hi)/2
    if poly(mid) < 0:
        lo = mid
    else:
        hi = mid

x = (lo+hi)/2
cos2 = [Q(2), x]
for _ in range(2,14):
    cos2.append(x*cos2[-1]-cos2[-2])
# For the k-th recurrence polynomial the derivative is <= k^2 on [-2,2].
err = 13**2*(hi-lo)

def coeff(J, n):
    # Reduce sum(zeta**(j*n) for j in J) modulo Phi_27.
    a = [0]*18
    for j in J:
        k = j*n % 27
        if k < 18:
            a[k] += 1
        else:
            a[k-9] -= 1
            a[k-18] -= 1
    return a

rational_masks = 0
for mask in range(8192):
    J = {j for j in range(1,27) if mask >> (min(j,27-j)-1) & 1}
    a = coeff(J,1)
    val = -r*sum(cos2[min(j,27-j)] for j in J)/2
    if any(a[1:]):
        assert abs(val-round(val)) > Q(1,1024)+27*r*err
    else:
        rational_masks += 1
        assert a[0] in (0,-1)
        if a[0] or not J:
            continue
        assert not any(coeff(J,2))
        if any(coeff(J,3)):
            v = sum(cos2[min(3*j%27,(-3*j)%27)] for j in J)/2
            assert abs(v) > 1+27*err
        else:
            assert J == {j for j in range(1,27) if j%3}
            assert not any(any(coeff(J,k)) for k in range(1,9))
            assert coeff(J,9) == [-9]+[0]*17
assert rational_masks == 32

U, V = 2**75, 2**78
assert T*T < r and (54*r)**2 < U and 4*T*T*r < U
assert Q(3*r,U)+Q(3*T*T,U) < Q(1,4)
assert 27*(Q(4*T*T*r,U)+Q(1,r**6)) < Q(1,1024)

# Rouché bound in the scaled root equation.
assert abs(A-r**27)*100 < r**13
R = Q(1,r**7)
assert Q(1,27)+R < Q(1,20)
assert (sum(comb(27,k)*(R/20)**k for k in range(2,28))
        + R*sum(comb(20,k)*(R/20)**k for k in range(1,21))
        + R**2/100 < 27*R**2)

# Tail ratios and perturbations, uniformly over U < u < V.
for m in (3,9):
    assert Q(54*2**m*r,U)/(1-Q(2*r,U)) < Q(1,8)
L3, L9 = [2*T*T*Q(r,V)**m for m in (3,9)]
q, j = Q(2*r,U), Q(4*r,U)
assert 27*(Q(1,r**6)+Q(T*T,r**7)*j/(1-j)**2) < L3/8
assert 27*(Q(1,r**13)+Q(128*T*T,r**14)*q/(1-q)
           + Q(T*T,r**7)*j**7*(7-6*j)/(1-j)**2) < L9/8
print("8192 masks; 32 rational traces; orders 3/9 and error bounds passed")
