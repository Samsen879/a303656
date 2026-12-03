#!/usr/bin/env python3
"""Independent arithmetic controls for the exact #3166 packet."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

PIN = "4af9a4612bd44797474b4403108df352bcbbd0f77fd3b3c17dbb57dd805ee335"
E, SH, q, qp = 1080, 13**2, 61, 53
X, H, K = 7**288, 7**192, 7**96


def crt(a,m,b,n):
    d = gcd(m,n)
    assert (b-a)%d==0
    return (a+m*((b-a)//d*pow(m//d,-1,n//d)%(n//d)))%lcm(m,n)


def norm(Q,u,z,w):
    return Q*Q+u*u+z*z+w*w-12


def at_top_bound(target,C):
    residue, step = crt(659,E,SH,13*SH), E*13*SH
    max_pivot = (C+isqrt(2*target-C*C))//2
    return max_pivot-(max_pivot-residue)%step, step


def actual_marks(Q,C,z0,p):
    u = Q-C
    stationary = crt(z0,E,-6*pow(u,-1,Q)%Q,Q)
    inv = pow(Q,-1,p)
    roots = []
    for bottom_mod in range(p):
        other_mod = (6+u*bottom_mod)*inv%p
        product_mod = norm(Q,u,bottom_mod,other_mod)
        if product_mod*(product_mod+24)%p:
            continue
        bottom = crt(stationary,E*Q,bottom_mod,p)
        roots.append(bottom)
    assert 0<len(roots)<=4
    return roots


def native(phase,z0,first_offset):
    # Set u=-C mod 13^2 so the unshifted pivot address zeta vanishes there.
    # This does not make the actual inverse variable E*zeta+z0 a nonunit.
    C = crt(3,E,6*pow(z0,-1,SH),SH)
    Q,step = at_top_bound(X//800000,C)
    Q -= first_offset*step
    A = Q*Q+(Q-C)**2
    Qp,_ = at_top_bound(A+H//2,C)
    while gcd(Qp,C)>1:
        Qp -= step
    Ap = Qp*Qp+(Qp-C)**2
    assert gcd(Q,Qp)==SH and gcd(q*qp,Q*Qp)==1
    assert X <= 10**6*A and 1000*Ap <= X
    assert F(49,100)*H<Ap-A<=F(1,2)*H and (Qp-Q)**48>X**7
    assert 49<=qp<q<98 and 7**3< X and q < 7**3
    c0, c1 = A+F(36,A)-12, Ap+F(36,Ap)-12
    roots1,roots2 = actual_marks(Q,C,z0,q),actual_marks(Qp,C,z0,qp)

    def genuine(top,p,roots):
        addresses = []
        for root in roots:
            zeta = (root-z0)//E
            assert (root-z0)%E==0 and zeta%SH==0
            assert (E*zeta+z0)*(top-C)%top==(-6)%top
            assert gcd(E*zeta+z0,top)==1
            for bottom in (root,root-E*top*p):
                other, remainder = divmod(6+(top-C)*bottom,top)
                m = norm(top,top-C,bottom,other)
                assert remainder==0 and (m%216,m%5,m*(m+24)%p)==(phase,3,0)
                assert m==(top-other)**2+((top-C)+bottom)**2
                addresses.append((zeta,bottom,other,m))
        return addresses

    f,bottom,other,m = next(a for a in genuine(Q,q,roots1) if X<3*(a[-1]-H) and a[-1]+H<X)
    zeta=f
    right = genuine(Qp,qp,roots2)[0][0]
    t_atom = (bottom-z0)//E
    assert (zeta-t_atom)%(q*Q)==0
    offset = F((Q*bottom+(Q-C)*other)**2,A)
    assert c0+offset==m
    assert int(offset<=m-c0)-int(offset<=m-H-c0)==1
    assert int(offset<=m+H-c0)-int(offset<=m-c0)==0
    r=pow(qp,-1,q)
    rp=(r*qp-1)//q
    k=next(k for k in range(K,K+20)
           if (q*k+r)%(Q//SH) and (qp*k+rp)%(Qp//SH)
           and (q*k+r)%13 and (qp*k+rp)%13)
    h,hp=q*k+r,qp*k+rp
    assert r and rp and F(h,q)-F(hp,qp)==F(1,q*qp)
    assert all(F(1200,7**48)<xi<F(1350,7**48)
               for xi in (F(h,q*Q), F(hp,qp*Qp)))
    # The frequencies survive the global projection, despite deterministic local
    # coincidence. Compute the exact grouping on prefix thresholds at a finite cut.
    Y=m
    disc = Qp**2*(Ap*(Y+12-Ap)-36)
    root = isqrt(disc)
    positive_edge = Q*bottom+(Q-C)*other > 0
    abscissa = root if positive_edge else -root-int(root*root<disc)
    right_num = abscissa-6*(Qp-C)-z0*Ap
    right_t = right_num//(E*Ap)
    if not positive_edge and root*root==disc and right_num%(E*Ap)==0:
        right_t -= 1
    # Upper-time disk, same geometric edge, opposite frequency signs.
    # At the lower geometric edge the subtracted prefix is strictly below f.
    left_t = t_atom if positive_edge else t_atom-1
    direct=F(h*(zeta-left_t),q*Q)-F(hp*(right-right_t),qp*Qp)
    grouped=k*(F(zeta-left_t,Q)-F(right-right_t,Qp))
    grouped+=F(r*(zeta-left_t),q*Q)-F(rp*(right-right_t),qp*Qp)
    assert direct==grouped
    for i in (0,1):
        for ip in (0,1):
            s=c1-c0+(i-ip)*H
            assert F(H,3)<abs(s)<2*H
    return phase,gcd(Q,Qp),len(roots1),len(roots2), (zeta%SH,right%SH)


def inverse_boxes():
    n=13**2*17
    # With a nonunit multiplier it is essential to retain the original
    # congruence. Units x=y=1 are a false solution of the multiplied test.
    gamma=1+n//13
    assert gcd(gamma,n)==1 and 13*(1-gamma)%n==0 and (1-gamma)%n
    sizes=[]
    for U,V,W,unit in ((827,1089,95,222),(-43,2820,130,491)):
        assert gcd(unit,n)==1
        g=1
        while (g+1)**3*W<=n:
            g+=1
        seen={}
        for i in range(g*g+1):
            cell=((i*U%n)*g//n,(i*V%n)*g//n)
            if cell in seen:
                t=i-seen[cell]
                break
            seen[cell]=i
        b,c=((v+n//2)%n-n//2 for v in (t*V,t*U))
        assert g*abs(b)<=n and g*abs(c)<=n
        groups={}
        by_inverse=set()
        for x in range(W+1):
            if gcd(U+x,n)==1:
                y=(unit*pow(U+x,-1,n)-V)%n
                if y<=W:
                    by_inverse.add((x,y))
        for x in range(W+1):
            for y in range(W+1):
                if ((U+x)*(V+y)-unit)%n:
                    continue
                v=t*x*y+b*x+c*y
                assert (v-t*(unit-U*V))%n==0
                assert (t*x+c)*(t*y+b)==t*v+b*c
                assert t*v+b*c!=0  # A zero line would force n|t.
                groups.setdefault(v,set()).add((x,y))
        assert by_inverse==set().union(*groups.values())
        assert all(len(group)==len({t*x+c for x,_ in group}) for group in groups.values())
        sizes.append(len(by_inverse))
    return sizes


if __name__ == "__main__":
    if len(sys.argv)>1:
        assert sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==PIN
    print("Composite inverse-box counts:",inverse_boxes())
    print("Native (phase, common divisor, mark counts, unshifted common digits):")
    print(native(73,272,13))
    print(native(181,22,1))
    assert F(19,15)+F(2,87)<F(4,3)
    assert F(7,6)<F(19,15) and F(1)+F(1,6)<F(19,15)
    assert F(4,3)-2*(F(17,20)-F(2,3))==F(29,30)
    print("PASS: composite boxes, shared nonunit digits, literal atoms, and projection")
