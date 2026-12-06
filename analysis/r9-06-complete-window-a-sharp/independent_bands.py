#!/usr/bin/env python3
"""Independent 62-band extension of the fresh near-s56 3-primary histogram.

This file imports only this audit's own rational arithmetic, never a producer
or previous-round implementation.  The terminal QI band is always retained.
"""
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
import argparse, hashlib, importlib.util, json, time

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('own_scalar',HERE/'independent_ledger.py')
sc=importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)


def clock_majorant(x):
    if x<=0:
        return Q()
    return max(min(x/4,Q(171573,10**6)),1-1/x)


def make_envelopes(c):
    a,b=Q(91,100)*c,Q(621,1000)*c
    heights=[sc.root(Q(2**j)) for j in range(180)]
    integer_grid=10**75
    rows=[]
    generic=Q(140,27)/b+Q(20,3)/(a*a)
    for e in range(10):
        values=[]
        for j in range(181):
            if j==180:
                c3=Q(1)
                c5=Q(1)+Q(1,3)+Q(1,9)+Q(1,27)
            else:
                c3=clock_majorant(2*3**e*heights[j]/(a-3))
                c5=sum((clock_majorant(2*3**max(e,k-1,0)*heights[j]/b)/3**k for k in range(4)),Q())
            native=Q(3,2)*(Q(100,27)*c3/a+Q(40,9)/(a*a)+Q(5,2)*c5/b)
            values.append(sc.upper_integer(integer_grid*min(generic,native)))
        rows.append(values)
    return rows,integer_grid


def run(z,exponent,w,hist_path,C_override=None):
    started=time.perf_counter()
    raw=hist_path.read_bytes()
    h=json.loads(raw)
    assert (h['B0'],h['height'],h['prime_count'])==(2**20,180,41071)
    scale=int(h['scale'])
    assert scale==10**35
    cumulative=[[int(n) for n in row] for row in h['rows']]
    assert len(cumulative)==10 and all(len(row)==181 for row in cumulative)
    assert sum(map(sum,cumulative))==int(h['total_mass'])
    par=sc.scalar(z,exponent,w,C_override)
    envelopes,costscale=make_envelopes(par['c'])
    a=Q(91,100)*par['c']

    def price(block):
        mass=Q(sum(map(sum,block)),scale)
        numerator=sum(v*cost for row,costrow in zip(block,envelopes) for v,cost in zip(row,costrow))
        energy=Q(numerator,scale*costscale)
        return (sc.root(energy)+sc.root(Q(50,9)*mass)/a)**2,mass

    bound,mass=price(cumulative)
    bands=[bound]
    masses=[mass]
    prime_caps=[]
    x=2**20
    for step in range(41,101):
        y=isqrt(2**step)
        lx,ux=sc.logarithm(x)
        ly,uy=sc.logarithm(y)
        epsilon=Q(1,840) if x>=8*10**9 else Q(3,125)
        # Exact same Abel endpoints; independent log enclosures and grid.
        cap=sc.logarithm(uy/lx)[1]/2+epsilon*(Q(3,2)/(lx*lx)+Q(1,2)/(ly*ly)+1/lx-1/uy)
        cap=Q(sc.upper_integer(cap*10**50),10**50)
        assert 0<cap<1
        prime_caps.append(cap)
        coefficients=[cap**r/factorial(r) for r in range(1,9)]
        block=[]
        for source in cumulative:
            target=[0]*181
            for r,coef in enumerate(coefficients,1):
                displacement=r*(step-2)
                for j,value in enumerate(source):
                    if not value:
                        continue
                    dest=min(180,j+displacement)
                    target[dest]+=sc.upper_integer(value*coef)
            target[180]+=sc.upper_integer(2*cap**9*sum(source)/factorial(9))
            block.append(target)
        bound,mass=price(block)
        bands.append(bound)
        masses.append(mass)
        cumulative=[[old+new for old,new in zip(row,inc)] for row,inc in zip(cumulative,block)]
        x=y
    bands.append(par['phi_I'])
    assert len(bands)==62 and len(prime_caps)==60 and len(par['tails'])==63
    out={'status':'fresh independent histogram and complete all-band reconstruction',
         'binary_exponent':exponent,'w':str(w),'Z':z,'C_lower':str(par['C']),
         'histogram_sha256':hashlib.sha256(raw).hexdigest(),
         'band_bounds':list(map(str,bands)),
         'band_masses':list(map(str,masses)),
         'prime_capacities':list(map(str,prime_caps)),
         'tail_caps':list(map(str,par['tails'])),
         'terminal_band_retained':True}
    out['elapsed_seconds']=time.perf_counter()-started
    return out
