#!/usr/bin/env python3
"""Exact original-scale #768 extension and independent bounded-formula checks."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, gcd, prod
import json

C,U,V=20186395111860173428050,696150,156026934144900
P=prod((103,127,131,151))
R=(P+1)//2
S=6*P
G=2*S*S
K=C-U*R
LABELS=((C,C),(C-U*(R-1),C-V*R),(C-U*R,C-V*(R-1)))
MARKS=((512,128),(243,198),(103**3,0),(127**3,127**2),(131**3,0),(151**3,0))
EARLY=((103,85,40),(127,1,122),(131,15,70),(151,30,36))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def log_series(numerator, denominator=1):
    """Rational interval for ln(numerator/denominator), all ratios <= 2."""
    t=F(numerator-denominator,numerator+denominator)
    square=t*t
    value=F(0)
    for j in range(96):
        value += t/(2*j+1)
        t *= square
    return 2*value,2*value+2*t/(193*(1-square))


def compositions(length, budget):
    if length==1:
        yield (budget,)
    else:
        for first in range(budget+1):
            for tail in compositions(length-1,budget-first):
                yield (first,*tail)


def formal_lift():
    require(all(e%2==0 for pair in LABELS for e in pair),'label half powers')
    exps=tuple(z for i,j in LABELS for z in ((i//2,0),(0,j//2)))
    expected=((C//2,0),(0,C//2),((K+U)//2,0),(0,U//2),(K//2,0),(0,(U+V)//2))
    require(exps==expected,'original labels differ from formal variables')
    log2=log_series(2)
    log3=tuple(a+b for a,b in zip(log2,log_series(3,2)))
    log5=tuple(2*a+b for a,b in zip(log2,log_series(5,4)))
    # Slack variable pads to total degree six. Interval summation uses the
    # natively computed powers, with normalized log ratios unlike the PRs.
    intervals=[]
    for monomial in compositions(7,6):
        e3,e5=(sum(k*z[i] for k,z in zip(monomial,exps)) for i in (0,1))
        intervals.append(tuple(e3*a+e5*b for a,b in zip(log3,log5)))
    intervals.sort()
    gap=min(y[0]-x[1] for x,y in zip(intervals,intervals[1:]))
    certified=gap//log2[1]
    terms=comb(9,6)
    l1_factor=4*terms**2+4
    require(len(intervals)==924 and certified>=38000 and l1_factor<2**26,'bounded coefficient lift')

    # Diagonal matrices directly from the original disjoint square supports.
    labels=[tuple(int(j//2==i) for j in range(6)) for i in range(3)]
    differences=[tuple(a-b for a,b in zip(labels[0],h)) for h in labels[1:]]
    ranks=[sum(a!=0 for a in q) for q in differences]
    pencil=tuple(a+b for j,(a,b) in enumerate(zip(*differences)) if j!=1)
    require(ranks==[4,4] and pencil==(2,-1,-1,-1,-1),'native pencil ranks')
    return dict(monomials=len(intervals),minimum_log2_gap_strict_integer_lower_bound=certified,
                numerator_monomials=terms,l1_multiplier_bound=l1_factor,coeff_exponent=18000,
                native_half_power_exponents=exps,label_exponents=LABELS,
                rank_label_differences=ranks,pencil_diagonal_at_Y0_zero=pencil)


def label(i,m):
    a,b=LABELS[i]
    return (pow(3,a,m)+pow(5,b,m))%m


@cache
def delta(i,m):
    dividend=(label(0,G*m)-label(i,G*m))%(G*m)
    q,r=divmod(dividend,G)
    require(r==0,'literal label difference integrality')
    return q


def combine(old, mod, goal, other):
    require(gcd(mod,other)==1,'CRT moduli')
    return old+mod*((goal-old)*pow(mod,-1,other)%other)


def xmod(ell,y,mod):
    numerator=(delta(2,2*mod)-delta(1,2*mod)-1-ell**2+y**2)%(2*mod)
    require(numerator%2==0,'X must be an integer')
    return numerator//2


def native_control():
    old=64*27*P*529
    prime=47
    s=prime**2
    new=old*s
    # Keep both residues of the passing-23 branch from #768.
    ell=combine(178906780665668,old,2,s)
    y=combine(203254117135490,old,4,s)

    def evaluate(mod):
        x=xmod(ell,y,mod)
        receiver=(G*(x*x+y*y)-label(0,mod)+label(1,mod))%mod
        early=(G*(x*x+y*y)%mod,G*((x+1)**2+ell**2)%mod)
        require((early[1]-early[0])%mod==(label(1,mod)-label(2,mod))%mod,'raw second difference')
        return receiver,early

    marks=[[m,evaluate(m)[0]] for m,_ in MARKS]
    require(marks==[list(v) for v in MARKS],'six physical receiver marks')
    early_marks=[[p,*evaluate(p**3)[1]] for p,_,_ in EARLY]
    require(early_marks==[[p,a*p*p,b*p*p] for p,a,b in EARLY],'literal early cubic marks')
    normalized=lambda m:(xmod(ell,y,m)**2+y*y-delta(1,m))%m
    require(normalized(529)==262 and normalized(s)==1833 and evaluate(s)[0]==2021,'inert marks')
    require(gcd(G,23*47)==1 and 2021==43*47,'exact odd valuation')
    require((delta(2,3182)-delta(1,3182))%3182==1591,'#765 parity and old factor')

    # Short integer comparisons used by the exact root selection in README.
    require(K>1000 and C>6000 and 6*K>5*C and 2*(U+V)<K-1,'original large exponents')
    require(243**1000>1024*G*125**1000,'T > 16 sqrt(delta1)')
    require(3**1000>10**4*new**2*G,'sqrt(T) > 100 M')
    require(5**1000>2*10**8*new**6*3**1000,'sqrt(delta1) > 10^4 M^3 sqrt(T)')
    require(9**4*4*G*new**6<10**144 and 25**250>10**36*3**250,'ordinary height')
    return dict(old_modulus=old,crt_modulus=new,L_residue=ell,Y_residue=y,
                X_mod_47_squared=xmod(ell,y,s),receiver_marks=marks,early_cubic_marks=early_marks,
                normalized_third_mod_529=262,normalized_third_mod_2209=1833,
                physical_third_mod_2209=2021,v23=0,v47=1,
                exact_height_comparisons=True,height_constant_power10=36,
                construction='exact root selector in README; CRT classes are representatives, not the full giant point')


if __name__=='__main__':
    print(json.dumps({'coefficient_lift':formal_lift(),'new_47_control':native_control()},indent=2))
