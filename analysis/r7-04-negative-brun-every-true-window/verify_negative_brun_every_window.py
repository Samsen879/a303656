#!/usr/bin/env python3
"""Actual original-weight controls with H=X^(2/3), v=X^(1/128).

No factorization, floating arithmetic or modified Brun coefficients.
The complete exact outputs are reproducible on stdout.
"""
from fractions import Fraction as F
from math import isqrt, prod
import json
import argparse


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def norm(s):
    return 2*s*s+10*s+73


def elementary(values):
    e=[F(1)]+[F(0)]*len(values)
    for value in values:
        for j in range(len(e)-1,0,-1):
            e[j]+=value*e[j-1]
    return e


def original_brun(v,N,primes):
    boxes={}
    for p in primes:
        j=0
        while p**(1<<(j+1))<=v:
            j+=1
        boxes.setdefault(j,[])
        if N%p==0:
            boxes[j].append(F(p+1,2*p-1))
    data=[]
    for j,values in sorted(boxes.items()):
        e=elementary(values)
        cutoff=13+2*j
        U=sum(((-1)**r*e[r] for r in range(min(cutoff,len(e)))),F(0))
        V=e[cutoff] if cutoff<len(e) else F(0)
        assert U>0
        data.append((j,U,V,len(values)))
    result=prod(U for j,U,V,k in data)*(1-sum((V/U for j,U,V,k in data),F(0)))
    return result,data


def crt_class(phase,forced):
    a,M=(0 if phase==73 else 54),108
    for p in forced:
        i=next(i for i in range(p) if (i*i+1)%p==0)
        r=(11*i-5)*pow(2,-1,p)%p
        a+=M*((r-a)*pow(M,-1,p)%p)
        M*=p
        a%=M
    return a,M


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--beta-denominator',type=int,default=128,choices=(128,512))
    beta_den=parser.parse_args().beta_denominator
    X,H,v=6**(3*beta_den),6**(2*beta_den),6**3
    assert H**3==X**2 and v**beta_den==X
    primes=[p for p in range(5,v+1,4) if prime(p)]
    forced=[p for p in primes if p*p>v][:14]
    assert len(forced)==14
    records=[]
    for k in (1,2,3):
        assert k*X%3==0
        Z=k*X//3
        assert X//3<=Z<=X
        s_min=(isqrt(2*Z-121)-5)//2+1
        assert norm(s_min-1)<=Z<norm(s_min)
        for phase in (73,181):
            a,M=crt_class(phase,forced)
            s=s_min+(a-s_min)%M
            m=norm(s)
            assert Z<m<=Z+H and m%216==phase
            assert (s-3)**2+(s+8)**2==m
            assert (s-4)**2+(s+9)**2==m+24
            assert all(m%p==0 for p in forced)
            w,boxes=original_brun(v,m*(m+24),primes)
            assert w<0
            assert boxes[0][1]-boxes[0][2]<0
            records.append({
                'Z':str(Z),'phase':phase,'parameter_s':str(s),'m':str(m),
                'left_square_coordinates':[str(s-3),str(s+8)],
                'right_square_coordinates':[str(s-4),str(s+9)],
                'w_numerator':str(w.numerator),'w_denominator':str(w.denominator),
                'top_box_actual_event_count':boxes[0][3],
                'actual_split_divisors_at_most_v':[p for p in primes if m*(m+24)%p==0],
                'exact_window_phase_boolean_weight_checks':'PASS'
            })
    print(json.dumps({'X':str(X),'H':str(H),'v':v,'beta':'1/'+str(beta_den),'C':1,
        'forced_top_box_primes':forced,'records':records,'PASS':True},indent=2))


if __name__=='__main__':
    main()
