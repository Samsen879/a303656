"""One-class eight-phase A303656 label contrast and directed replay."""
from fractions import Fraction as F
from itertools import product
from pair_input import (
    KERNELS, STATES, compatible, divisor_weight, joint_counts, kernel_numerator, valuations
)
from allocation_input import first_profiles
from baseline import interval, lower_upper_mu
from fine_input import prefix as fine_prefix, first_split, r as norm_count
from mixed_input import TAIL_ENVELOPES, optimize
from moment_inputs import GROUP60

J=10
N=len(STATES)
one=(1,)*N


def first_profile():
    values=[sum((a*a+b*b+s-J)%60==0 for a,b in product(range(60),repeat=2))
            for s in STATES]
    total=sum(values)
    f=F(total,8*60**2)
    proportions=tuple(F(v,total) for v in values)
    return f, proportions


def prefix_matrix():
    M=[[F(0) for _ in STATES] for _ in STATES]
    idx={x:i for i,x in enumerate(STATES)}
    for m in range(1,4097):
        b,i,k=valuations(m)
        w=divisor_weight(m,b)
        if not w or i==1 or k==1:
            continue
        typ=min(b,4),min(i,2),min(k,2)
        counts,den=joint_counts(m)
        for (x,y),values in KERNELS[typ].items():
            c=values[J]
            if c:
                dot=sum(a*b for a,b in zip(counts[x],counts[y]))
                v=w*F(dot*c,720*den**2)
                M[idx[x]][idx[y]]+=v
                if x!=y:
                    M[idx[y]][idx[x]]+=v
    return tuple(map(tuple,M))


def kernel_tail_tables():
    out={}
    for b,i,k in product((0,4),(0,2),(0,2)):
        out[b,i,k]=tuple(tuple(kernel_numerator(b,i,k,J,x,y)
                                     if compatible(b,i,k,x,y) else 0
                                     for x in STATES) for y in STATES)
    return out


def upper_margin(tbl, S):
    total=0
    for (b,i),w in TAIL_ENVELOPES.items():
        variants=[]
        for k in (0,2):
            M=tbl[b,i,k]
            variants.append(sum(sum(sorted(max(0,a*b) for a,b in zip(row,weights))[-2:])
                                for row,weights in zip(M,S)))
        total+=w*max(variants)/11520
    return total

def center(raw, p):
    mu=sum(a*b for a,b in zip(raw,p))
    return tuple(x-mu for x in raw)


BASE, GROUPS = (0, -3, -5, -2), ({8,32}, {14,86}, {28,52}, {34,106})


def score_from_bilinear(g, h):
    return tuple(tuple((x*w+y*z)/2 for x,z in zip(g,h)) for y,w in zip(g,h))


def negative(score):
    return tuple(tuple(-x for x in row) for row in score)


def contract(matrix, score):
    return sum(x*y for row, weights in zip(matrix,score) for x,y in zip(row,weights))


def directed(matrix, tables, score):
    average = contract(matrix,score)
    loss = upper_margin(tables,negative(score))
    extra = upper_margin(tables,score)
    return average-loss, average+extra


def print_intervals(matrix, tables):
    for i,x in enumerate(STATES):
        entries = []
        for j,y in enumerate(STATES):
            basis_i = tuple(F(k==i) for k in range(N))
            basis_j = tuple(F(k==j) for k in range(N))
            score = score_from_bilinear(basis_i,basis_j)
            lo,hi = directed(matrix,tables,score)
            assert matrix[i][j]==lo and lo<=hi
            if (x in GROUPS[0] and y in GROUPS[2]) or (x in GROUPS[2] and y in GROUPS[0]):
                assert lo==hi==0
            entries.append(interval(10**6*lo,10**6*hi,4))
        print(f"{x:3} " + " ".join(entries))


def finite_controls(g, v):
    phase = {(c%4,d%2):(3**c+5**d)%120 for c,d in product(range(1,5),range(1,3))}
    assert [phase[(1,0)],phase[(3,0)]]==[28,52]
    labels = [(0,0),(0,1),(1,0),(1,1),(2,0),(0,2),(1,2),(3,0),(3,1)]
    shifts = tuple(3**c+5**d for c,d in labels)
    tags = tuple(STATES.index(phase[c%4,d%2]) for c,d in labels)
    assert shifts[6]==shifts[7]==28 and tags[6]!=tags[7]
    x = F(173,4)
    atoms = 0
    target = []
    score = tuple(tuple(1-a*b for a in v) for b in v)
    for low,high in ((F(0),x),(x,2*x)):
        for n in range(low.__floor__()+1,high.__floor__()+1):
            reps = tuple(norm_count(n-s) for s in shifts)
            A = sum(reps)
            C = sum(r*g[k] for r,k in zip(reps,tags))
            weighted = sum(r*v[k] for r,k in zip(reps,tags))
            assert (A>0)==(weighted>0)
            assert weighted==A-C/6
            if n==28:
                atoms += sum(reps[a]*reps[b] for a,b in product(range(len(labels)),repeat=2)
                             if {shifts[a],shifts[b]}=={26,28})
            if n%60==J:
                target.append(n)
                assert sum(score[t][u]*a*b for (a,t),(b,u) in product(zip(reps,tags),repeat=2))==A*A-weighted**2
                for i,j in product(range(len(tags)),repeat=2):
                    if STATES[tags[i]] in GROUPS[0] and STATES[tags[j]] in GROUPS[2]:
                        assert not reps[i]*reps[j]
            if n==10:
                assert (A,C,weighted,A*A-weighted**2)==(4,F(3,5),F(39,10),F(79,100))
    assert atoms==4 and target==[10,70]
    counts, den = joint_counts(9)
    joint = F(sum(a*b for a,b in zip(counts[28],counts[34])),den**2)
    marginal = [sum(counts[s][r] for s in STATES) for r in range(9)]
    product_law = F(sum(a*a for a in marginal),64*den**2)
    assert joint==F(1,192) and product_law==F(1,384)
    assert kernel_numerator(0,2,0,J,28,34)>0
    print("Native mod-9 collision at (28,34): joint 1/192, factored 1/384.")
    print("Both physical cuts and the distinct phase tags of the two shift-28 labels checked.")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    mlo,mhi = lower_upper_mu()
    f,proportions=first_profile()
    assert f==F(1,90)
    pos={phase:i for i,states in enumerate(GROUPS) for phase in states}
    raw=tuple(BASE[pos[phase]] for phase in STATES)
    g=center(raw,proportions)
    expect=tuple((F(19,10),F(-11,10),F(-31,10),F(-1,10))[pos[p]] for p in STATES)
    assert g==expect and sum(a*b for a,b in zip(g,proportions))==0
    v=tuple(1-a/6 for a in g)
    assert min(v)>0 and sum(a*b for a,b in zip(v,proportions))==1
    finite_controls(g,v)

    matrix=prefix_matrix()
    tables=kernel_tail_tables()
    assert matrix==tuple(zip(*matrix))
    print("Entry intervals in units of 1e-6. Column phases:",*STATES)
    print_intervals(matrix,tables)

    contrast=score_from_bilinear(g,one)
    h,_=directed(matrix,tables,contrast)
    spread=sum(p*x*x for p,x in zip(proportions,g))
    assert spread==F(289,100) and h>0
    lift3=h*h/(f*spread)
    print("Lower bound for centered mixed moment:",interval(h,h,15))
    print("Lower bound for third surplus:",interval(lift3/mhi,lift3/mlo,15))

    score=tuple(tuple(1-a*b for a in v) for b in v)
    d,_=directed(matrix,tables,score)
    U=GROUP60[J][1]
    assert 0<d<U
    lift2=f*f*d/(U*(U-d))
    print("Directed drop in class second moment:",interval(d,d,15))
    print("Guaranteed added support mass:",interval(lift2*mlo*mlo,lift2*mhi*mhi,15))

    selected=tuple(F(p in GROUPS[0]) for p in STATES)
    incumbent=center(selected,proportions)
    old_h,_=directed(matrix,tables,score_from_bilinear(incumbent,one))
    old_var=sum(p*x*x for p,x in zip(proportions,incumbent))
    old3=old_h**2/(f*old_var)
    old2=4*f*f*old_h**2/U**3
    assert old_h>0 and lift3>old3 and lift2>old2
    print("New divided by old third surplus certificate:",interval(lift3/old3,lift3/old3,9))
    print("New divided by old support increment:",interval(lift2/old2,lift2/old2,9))

    lower,_=fine_prefix(128)
    split=first_split()
    _, optimum=optimize(lower[62],split,first_profiles(),mhi)
    print("Support certificate with the new contrast:",
          interval((optimum+lift2)*mlo*mlo,(optimum+lift2)*mhi*mhi,15))


if __name__=="__main__":
    main()
