"""Offline exact checks for normalized canonical wedge covers."""
from fractions import Fraction as F
from itertools import product
from math import gcd

from completion import check_box, density, progression
from geometry import (
    affine, bounds, cells, conditions, cover, mark_bilinear,
    mark_norm, norm_lines, satisfies,
)


# Rows of U1, U2-U1, V1, V2-V1 in the odd chart, up to positive factors.
ORIGINAL_FORMS=((1,1,-1,1),(0,-1,1,0),(-1,-1,-1,1),(0,1,1,0))
ROTATED_FORMS=tuple((d,-c,-b,a) for a,b,c,d in ORIGINAL_FORMS)


def rotate_back(M):
    a,b,c,d=M
    return d,-c,-b,a


def odd_coordinates(M):
    a,b,c,d=rotate_back(M)
    return ((d-c+a+b)//2,(d+c+a-b)//2),((d-c-a-b)//2,(d+c-a+b)//2)


def matrix_from_vectors(u,v):
    dx,dy=u[0]-v[0],u[1]-v[1]
    sx,sy=u[0]+v[0],u[1]+v[1]
    assert dx%2==dy%2==sx%2==sy%2==1
    return rotate_back(((dx+dy)//2,(dx-dy)//2,(sy-sx)//2,(sx+sy)//2))


def integers(interval,step,residue):
    lo,hi,lc,rc=interval
    return progression(lo,hi,step,residue,lc,rc)


def pinned_data(M,J):
    a,b,c,d=M
    g=gcd(a,b)
    A,B=a//g,b//g
    delta=J//g
    D,E=gcd(A,15),15//gcd(A,15)
    assert a*d-b*c==J==g*delta
    if A%2:
        assert B%2==c%2==0
        Q,e,step=D*A,D,2*E
        x,y=B//2,c//2
        multiplier=(A*d-delta)//4
        assert multiplier*4==A*d-delta
        xscale,yscale=F(A,2),F(a,2)
        stretch=2
    else:
        Q,e,step=4*D*A,4*D,E
        x,y=B,c
        multiplier=A*d-delta
        xscale,yscale=F(A),F(a)
        stretch=1
    assert (x*y-multiplier)%Q==0 and gcd(x,Q)==gcd(step,Q)==1
    return g,A,delta,Q,e,step,x,y,multiplier,xscale,yscale,stretch


def native_control(slabel,tlabel,n,u,v,K):
    s,t=(3**c+5**d for c,d in (slabel,tlabel))
    assert n%60==8 and (t-s)%4==2
    assert sum(i*i for i in u)==n-s and sum(i*i for i in v)==n-t
    M=matrix_from_vectors(u,v)
    assert odd_coordinates(M)==(u,v)
    a,b,c,d=M
    J=(t-s)//2
    z=F(J,a*a)
    assert a>max(map(abs,(b,c,d)))
    g,A,delta,Q,e,step,px,py,multiplier,xscale,yscale,stretch=pinned_data(M,J)
    assert 1<gcd(multiplier,Q)<Q

    # Enumerate the exact pinned graph in the containing signed square.
    horiz=integers((-xscale,xscale,True,True),step,px)
    vert=integers((-yscale,yscale,True,True),step,py)
    records=[]
    for x,y in product(horiz,vert):
        if gcd(x,Q)!=1 or (x-px)%e or (x*y-multiplier)%Q:
            continue
        B,C=stretch*x,stretch*y
        assert (delta+B*C)%A==0
        D=(delta+B*C)//A
        actual=(a,g*B,C,D)
        assert actual[0]*actual[3]-actual[1]*actual[2]==J
        assert all((r-t)%15==0 for r,t in zip((A,B,C,D),(A,b//g,c,d)))
        assert all((r-t)%4==0 for r,t in zip((A,B,C,D),(A,b//g,c,d)))
        p,q=odd_coordinates(actual)
        norm=sum(w*w for w in actual)
        assert norm%2==0
        m=s+J+norm//2
        assert m%60==8
        assert sum(i*i for i in p)==m-s and sum(i*i for i in q)==m-t
        canonical=0<=p[0]<=p[1] and 0<=q[0]<=q[1] and a>max(abs(g*B),abs(C),abs(D))
        records.append((F(x,xscale),F(y,yscale),m,canonical,actual))

    # Include n at the first upper cut, exclude it at the second lower cut,
    # and include it in a second physical window with upper cut exactly n.
    X=F(n)+F(3,4)
    X2=F(n,2)+F(1,4)
    cuts=((0,X.__floor__()),(X.__floor__(),(2*X).__floor__()),(X2.__floor__(),(2*X2).__floor__()))
    assert [L<n<=U for L,U in cuts]==[True,False,True]
    assert any(rec[-1]==M and rec[3] for rec in records)
    by_cut={}
    for tcut in sorted({x for pair in cuts for x in pair}):
        rho=F(2*(tcut-s-J),a*a)
        grid,lo,hi,marks=cover(K,z,rho,ROTATED_FORMS)
        actual=sum(m<=tcut and canonical for _,_,m,canonical,_ in records)
        bilinears=conditions(z,ROTATED_FORMS)
        assert actual==sum(satisfies(x,y,z,rho,bilinears) for x,y,_,_,_ in records)
        coeff=density(Q,e)*xscale*yscale/step**2
        def box_counts(boxes):
            count=F(0)
            error=F(0)
            total_area=F(0)
            for box in boxes:
                Xb,Yb=bounds(grid,box)
                xspan=integers(affine(Xb,xscale),step,px)
                yspan=integers(affine(Yb,yscale),step,py)
                q,_=check_box(Q,e,px,multiplier,xspan,yspan)
                area=(Xb[1]-Xb[0])*(Yb[1]-Yb[0])
                count+=q
                total_area+=area
                error+=abs(q-coeff*area)
            assert total_area==F(4*cells(boxes),K*K)
            return count,total_area,error
        nlo,alo,elo=box_counts(lo)
        nhi,ahi,ehi=box_counts(hi)
        assert nlo<=actual<=nhi
        assert ahi-alo<=F(4*marks,K*K)<=min(F(4),F(400,K)+F(256,K*K))
        assert max(abs(actual-coeff*alo),abs(actual-coeff*ahi))<=coeff*(ahi-alo)+max(elo,ehi)
        by_cut[tcut]=actual,nlo,nhi
        if tcut==n:
            print(f"  Closed upper cut, K={K}: {len(lo)} inner boxes, {len(hi)} outer boxes, area gap {ahi-alo}.")
    for L,U in cuts:
        C,inner,outer=by_cut[U]
        C0,inner0,outer0=by_cut[L]
        exact=sum(L<m<=U and canonical for _,_,m,canonical,_ in records)
        assert exact==C-C0 and inner-outer0<=exact<=outer-inner0
    rho=F(2*(n-s-J),a*a)
    x,y=F(b,a),F(c,a)
    assert satisfies(x,y,z,rho,conditions(z,ROTATED_FORMS))
    assert not satisfies(x,y,z,rho,conditions(z,ROTATED_FORMS),False)
    print(f"Native ({s},{t}) at n={n}: A={A}, Q={Q}, gcd={gcd(multiplier,Q)}. Covers checked on both cuts.")


def geometric_controls():
    # A native interior norm component whose boundary misses every grid line.
    s,t,n=2,652,3548
    u,v=(39,45),(36,40)
    assert n%60==8 and sum(x*x for x in u)==n-s and sum(x*x for x in v)==n-t
    a,b,c,d=matrix_from_vectors(u,v)
    assert (a,b,c,d)==(80,-5,1,4) and a//gcd(a,b)==16
    z=F((t-s)//2,a*a)
    rho=F(a*a+b*b+c*c+d*d,a*a)
    grid=tuple(F(i,3) for i in (-3,-1,1,3))
    assert 0<rho-1-z*z<(1-z)/9
    assert norm_lines(grid,z,rho)==set()
    assert (1,1) in mark_norm(grid,z,rho)
    assert satisfies(F(b,a),F(c,a),z,rho,conditions(z,ROTATED_FORMS))
    print("Native interior norm boundary: the 3-by-3 grid has no line crossings, and the discriminant marks its atom.")

    grid=tuple(F(i,3) for i in range(-3,4))
    marks=mark_bilinear(grid,(F(-1,15),F(1,3),F(-1,5),1))
    assert all((3,j) in marks for j in range(6))
    assert all((i,1) in marks and (i,2) in marks for i in range(6))
    assert affine((F(-3),F(1),True,False),-2,-1)==(F(-3),F(5),False,True)
    assert affine((F(-3),F(1),False,True),-2,-1)==(F(-3),F(5),True,False)
    print("Vertical exceptions, a whole horizontal grid line and reversed signed endpoints checked.")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    geometric_controls()
    native_control((1,0),(2,1),248,(10,12),(3,15),12)
    native_control((0,0),(3,4),2828,(15,51),(24,40),15)


if __name__=="__main__":
    main()
