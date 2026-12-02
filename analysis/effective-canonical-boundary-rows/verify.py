"""Independent canonical chart checks for the boundary rows."""
from fractions import Fraction as F
from itertools import product
from math import gcd

from boundary import (
    Boundary, boundaries, boundary_cap, component_cap,
    mod60_components, representations,
)


def native_shift(label):
    c,d=label
    return 3**c+5**d


def original_chart(u,v):
    Dx,Dy=(u[i]-v[i] for i in range(2))
    Sx,Sy=(u[i]+v[i] for i in range(2))
    assert Dx%2==Dy%2==Sx%2==Sy%2
    if Dx%2:
        return "O",((Dx+Dy)//2,(Dx-Dy)//2,(Sy-Sx)//2,(Sx+Sy)//2)
    return "E",(Dx//2,Dy//2,-Sy//2,Sx//2)


def rotate_positive(matrix,index):
    a,b,c,d=matrix
    rot=((a,b,c,d),(b,-a,d,-c),(c,d,-a,-b),(d,-c,-b,a))[index]
    return rot if rot[0]>0 else tuple(-x for x in rot)


def independent_boundary(n,u,v):
    chart,matrix=original_chart(u,v)
    peak=max(map(abs,matrix))
    indices=[i for i,x in enumerate(matrix) if abs(x)==peak]
    if len(indices)>1:
        return Boundary(n,u,v,chart,"zero tie" if v==(0,0) else "diagonal tie")
    a,b,_,_=rotate_positive(matrix,indices[0])
    if a//gcd(a,b)==1:
        return Boundary(n,u,v,chart,"A=1")
    return None


def all_pairs(s,t,L,U,m,j):
    start=max(t,L.__floor__()+1)
    start+=(j-start)%m
    for n in range(start,U.__floor__()+1,m):
        for u,v in product(representations(n-s),representations(n-t)):
            yield n,u,v


def verify_window(s,t,L,U):
    expected=[a for n,u,v in all_pairs(s,t,L,U,60,8)
              if (a:=independent_boundary(n,u,v)) is not None]
    actual=list(boundaries(s,t,L,U))
    assert len(actual)==len(set(actual)) and set(actual)==set(expected)
    assert len(actual)<=boundary_cap(s,t,L,U)

    # The inherited signed components reconstruct the full count. Their omitted
    # boundary counts are priced individually because the chart can change.
    direct=sum(1 for _ in all_pairs(s,t,L,U,60,8))
    components=mod60_components(s,t,L,U,8)
    assert direct==sum(sign*sum(1 for _ in all_pairs(a,b,l,u,m,j))
                       for sign,a,b,l,u,m,j in components)
    used=sum(len(tuple(boundaries(a,b,l,u,m,j))) for _,a,b,l,u,m,j in components)
    assert used<=component_cap(s,t,L,U,8)


def native_controls():
    fixtures=(
        ((1,0),(1,1),8,(0,2),(0,0),"E","zero tie"),
        ((0,1),(1,1),8,(1,1),(0,0),"O","zero tie"),
        ((0,1),(1,3),128,(1,11),(0,0),"O","zero tie"),
        ((0,1),(4,1),248,(11,11),(9,9),"E","diagonal tie"),
        ((1,0),(3,1),68,(0,8),(0,6),"E","A=1"),
        ((0,1),(1,3),1928,(31,31),(30,30),"O","A=1"),
    )
    for a,b,n,u,v,chart,reason in fixtures:
        s,t=native_shift(a),native_shift(b)
        row=Boundary(n,u,v,chart,reason)
        assert independent_boundary(n,u,v)==row
        X=F(n)+F(3,4)
        Y=F(n,2)+F(1,4)
        cuts=((0,X.__floor__()),(X.__floor__(),(2*X).__floor__()),
              (Y.__floor__(),(2*Y).__floor__()))
        assert tuple(U-L for L,U in cuts)==(n,n+1,n//2)
        assert [row in tuple(boundaries(s,t,L,U)) for L,U in cuts]==[True,False,True]
        for L,U in cuts:
            verify_window(s,t,L,U)
        print(f"Native ({s},{t}) at n={n}: {chart} {reason}. Both physical cuts and inherited components checked.")

    # A native opposite tie with zero product and the same case with negative product.
    assert original_chart((1,1),(0,0))==("O",(1,0,0,1))
    assert original_chart((1,11),(0,0))==("O",(6,-5,5,6))
    # Axis and diagonal qualifications cannot be interchanged between the charts.
    assert independent_boundary(1928,(31,31),(30,30)).reason=="A=1"
    assert independent_boundary(248,(11,11),(9,9)).reason=="diagonal tie"
    print("Native opposite ties include both zero and negative signed products.")


def duplicate_and_pin_controls():
    labels=((1,2),(3,0))
    assert [native_shift(label) for label in labels]==[28,28]
    t=native_shift((1,3))
    labeled=[(label,atom) for label in labels
             for atom in boundaries(native_shift(label),t,t-1,t)]
    assert len(labeled)==4 and len({atom for _,atom in labeled})==2
    assert all(a.n==128 and a.reason=="zero tie" for _,a in labeled)
    print("Two distinct labels of shift 28 contribute four ordered-label boundary atoms at 128.")

    # At A=1 the mod-15 class count is 225, not the full reduced class count.
    delta=1
    odd_part={(1,B,c,(delta+B*c)%15) for B,c in product(range(15),repeat=2)}
    two_part={(1,B,c,delta%4) for B,c in product((0,2),repeat=2)}
    assert len(odd_part)==225 and len(two_part)==4
    assert all((A*d-B*c-delta)%15==0 for A,B,c,d in odd_part)
    assert all((A*d-B*c-delta)%4==0 for A,B,c,d in two_part)
    assert F(len(odd_part)*len(two_part),4*225)==1
    print("The refined A=1 arithmetic weight uses exactly the same aggregate cap as the mod-15 weight.")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact controls execute.")
    native_controls()
    duplicate_and_pin_controls()


if __name__=="__main__":
    main()
