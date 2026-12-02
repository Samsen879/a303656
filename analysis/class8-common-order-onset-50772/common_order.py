"""Common-order row and column capacities for signed parity blocks."""

from fractions import Fraction as F
from itertools import permutations, product
from math import lcm

from finite_arithmetic import axis_clock, integer_availability, powers
from native_tail import type_info
from pair_input import STATES, compatible, kernel_numerator, valuations
from parity_row_order import PARITY
from signed_tail import TYPES
from transfer_input import CLASS, phase_tag

HEIGHTS = tuple(tuple(x for x in STATES if PARITY[x]==p) for p in (0,1))
STATE_INDEX = {x:i for i,x in enumerate(STATES)}


def assignment_dual(matrix):
    """Exact nonnegative row and column potentials for a square loss matrix."""
    n=len(matrix)
    inds=tuple(range(n))
    assert n and all(len(row)==n and all(x>=0 for x in row) for row in matrix)
    perm=max(permutations(inds),key=lambda p:sum(matrix[i][p[i]] for i in inds))
    match=tuple(matrix[i][perm[i]] for i in inds)
    u=(F(0),)*n
    for _ in range(n-1):
        u=tuple(max(u[j]+matrix[i][perm[j]]-match[j] for j in inds) for i in inds)
    v=[F(0)]*n
    for i in inds:
        v[perm[i]]=match[i]-u[i]
    assert min(u)>=0 and min(v)>=0
    assert all(u[i]+v[j]>=matrix[i][j] for i,j in product(inds,repeat=2))
    assert sum(u)+sum(v)==sum(match)
    return tuple(u),tuple(v)


def signed_value(typ,score,x,y):
    if not compatible(*typ,x,y):
        return F(0)
    return score[STATE_INDEX[x]][STATE_INDEX[y]]*F(kernel_numerator(*typ,CLASS,x,y),720)


def marked_residues(typ):
    f=type_info(typ)[0]
    M=lcm(120,f)
    h3,p3=axis_clock(3,M)
    h5,p5=axis_clock(5,M)
    found={x:set() for x in STATES}
    assert p3%4==p5%2==0
    for c,d in product(range(1,h3+p3),range(1,h5+p5)):
        found[phase_tag(c,d)].add((pow(3,c,f)+pow(5,d,f))%f)
    return found


def tail_block_rows(score,pinned):
    plain,marked={},{}
    for typ in TYPES:
        marks=marked_residues(typ)
        total=total_marked=F(0)
        for p,q in product((0,1),repeat=2):
            X,Y=HEIGHTS[p],HEIGHTS[q]
            # Evaluate ordered (p,q) and (q,p) separately, without a transpose assumption.
            signed=tuple(tuple(signed_value(typ,score,x,y) for y in Y) for x in X)
            loss=tuple(tuple(max(F(0),-value) for value in row) for row in signed)
            restricted=tuple(tuple(loss[i][j] if marks[x]&marks[y] else F(0)
                                   for j,y in enumerate(Y)) for i,x in enumerate(X))
            old_columns=sum(max(row[j] for row in loss) for j in range(len(Y)))
            u,v=assignment_dual(loss)
            u_marked,v_marked=assignment_dual(restricted)
            cap,cap_marked=sum(u)+sum(v),sum(u_marked)+sum(v_marked)
            assert 0<=cap_marked<=cap<=old_columns
            total+=cap
            total_marked+=cap_marked
        plain[typ]=total,pinned[typ][1]
        marked[typ]=total_marked,pinned[typ][1]
    return plain,marked


def synthetic_controls():
    f=((F(-8),F(-8)),(F(0),F(2)))
    reverse=((F(-17),F(2)),(F(0),F(0)))
    f_loss=tuple(tuple(max(F(0),-x) for x in row) for row in f)
    r_loss=tuple(tuple(max(F(0),-x) for x in row) for row in reverse)
    u,v=assignment_dual(f_loss)
    r,s=assignment_dual(r_loss)
    assert sum(u)+sum(v)==8 < sum(max(row[j] for row in f_loss) for j in range(2))==16
    assert sum(r)+sum(s)==17 and 2*(sum(u)+sum(v))<8+17
    # With unit mass at (0,0) in each orientation the doubling bound fails.
    assert f[0][0]+reverse[0][0]==-25 < -16


def native_blocks(score):
    X=F(723,4)
    seen_signs=set()
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        W=U-L
        assert integer_availability(L,U,U)==1 and integer_availability(L,U,U+1)==0
        points=[(c,d,a+b,phase_tag(c,d))
                for c,a in enumerate(powers(3,U)) for d,b in enumerate(powers(5,U)) if a+b<=U]
        assert sorted(x for c,d,s,x in points if s==28)==[28,52]
        assert any(s==6 and x==86 for c,d,s,x in points)
        good=[(d,s,x) for c,d,s,x in points if c and d]
        for r in (7,9,13,16,25):
            b,i,k=valuations(r)
            typ=min(b,4),min(i,2),min(k,2)
            ell=axis_clock(3,r)[1]
            marks=marked_residues(typ)
            for p,q in product((0,1),repeat=2):
                source=[(d,s,x) for d,s,x in good if d%2==p]
                target=[(d,t,y) for d,t,y in good if d%2==q]
                Xtags,Ytags=HEIGHTS[p],HEIGHTS[q]
                cnt=[[F(0) for _ in Ytags] for _ in Xtags]
                for (_,s,x),(_,t,y) in product(source,target):
                    if s!=t and (s-t)%r==0:
                        assert marks[x]&marks[y]
                        length=integer_availability(L,U,max(s,t))
                        assert 0<=length<=W
                        cnt[Xtags.index(x)][Ytags.index(y)]+=F(length,W)
                Xn,Yn=len(source),len(target)
                Xd,Yd=len({d for d,_,_ in source}),len({d for d,_,_ in target})
                row_caps=[sum(z==x for _,_,z in source)*(F(Yn,ell)+Yd) for x in Xtags]
                col_caps=[sum(z==y for _,_,z in target)*(F(Xn,ell)+Xd) for y in Ytags]
                assert all(sum(row)<=cap for row,cap in zip(cnt,row_caps))
                assert all(sum(row[j] for row in cnt)<=cap for j,cap in enumerate(col_caps))
                signed=tuple(tuple(signed_value(typ,score,x,y) for y in Ytags) for x in Xtags)
                losses=tuple(tuple(max(F(0),-value) for value in row) for row in signed)
                u,v=assignment_dual(losses)
                value=sum(cnt[i][j]*signed[i][j] for i,j in product(range(4),repeat=2))
                assert value>=-(sum(x*y for x,y in zip(u,row_caps))+sum(x*y for x,y in zip(v,col_caps)))
                seen_signs.update(1 if signed[i][j]>0 else -1 for i,j in product(range(4),repeat=2)
                                  if cnt[i][j] and signed[i][j])
    assert seen_signs=={-1,1}
