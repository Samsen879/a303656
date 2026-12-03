#!/usr/bin/env python3
"""Export the complete unminimized new-A bucket data for conditional pricing.

No new graph bound or changed cap is claimed by this data export.  Every
old generic branch, native 3/2 branch, ternary transient, high prime tail,
and the complete terminal band is represented explicitly.
"""
from fractions import Fraction as F
from pathlib import Path
from math import factorial,isqrt
import argparse,gzip,hashlib,importlib.util,json,time

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('own_bands',HERE/'independent_bands.py')
bb=importlib.util.module_from_spec(spec);spec.loader.exec_module(bb)
sc=bb.sc


def run(hist_path):
    start=time.perf_counter()
    raw=hist_path.read_bytes();hist=json.loads(raw)
    assert (hist['B0'],hist['height'],hist['prime_count'])==(2**20,180,41071)
    scale=int(hist['scale']);assert scale==10**35
    par=sc.scalar(2**55,71682264820174295,F(273,1250),49686359756255167)
    a,b=F(91,100)*par['c'],F(621,1000)*par['c']
    heights=[sc.root(F(2**j)) for j in range(180)]
    costscale=10**75
    upper=lambda x:F(sc.upper_integer(x*costscale),costscale)
    G=upper(F(140,27)/b+F(20,3)/a**2)
    global_rows=[]
    for e in range(10):
        row=[]
        for j in range(181):
            if j==180:
                c3=F(1);c5=sum((F(1,3**k) for k in range(4)),F())
            else:
                c3=bb.clock_majorant(2*3**e*heights[j]/(a-3))
                c5=sum((bb.clock_majorant(2*3**max(e,k-1,0)*heights[j]/b)/3**k
                        for k in range(4)),F())
            E3=upper(F(100,27)*c3/a+F(40,9)/a**2)
            E5=upper(F(5,2)*c5/b)
            native=F(3,2)*(E3+E5)
            row.append({'E3':str(E3),'E5':str(E5),'native_three_halves':str(native),
                        'old_min':str(min(G,native))})
        global_rows.append(row)
    # Use one global list of rational prices and per-band integer masses.
    cumulative=[[int(v) for v in row] for row in hist['rows']]
    records=[]
    def add_band(matrix,index,label,cap=None):
        mass=F(sum(map(sum,matrix)),scale)
        E3=E5=old=F()
        for row,weights in zip(matrix,global_rows):
            for count,entry in zip(row,weights):
                if not count:continue
                amount=F(count,scale)
                E3+=amount*F(entry['E3']);E5+=amount*F(entry['E5'])
                old+=amount*F(entry['old_min'])
        native=F(3,2)*(E3+E5)
        transient=F(50,9)*mass/a**2
        full=(sc.root(old)+sc.root(transient))**2
        records.append({'index':index,'label':label,'mass':str(mass),
                        'E3':str(E3),'E5':str(E5),'native_three_halves':str(native),
                        'generic_mass':str(G*mass),'old_cyclic_min_integral':str(old),
                        'old_outer_three_transient_squared':str(transient),
                        'old_full_band_bound':str(full),
                        'prime_capacity':None if cap is None else str(cap),
                        'bucket_numerators':[[str(v) for v in row] for row in matrix]})
    add_band(cumulative,0,'initial inert primes <=2^20')
    x=2**20
    for step in range(41,101):
        y=isqrt(2**step)
        lx,ux=sc.logarithm(x);ly,uy=sc.logarithm(y)
        epsilon=F(1,840) if x>=8*10**9 else F(3,125)
        cap=sc.logarithm(uy/lx)[1]/2+epsilon*(F(3,2)/lx**2+F(1,2)/ly**2+1/lx-1/uy)
        cap=F(sc.upper_integer(cap*10**50),10**50)
        block=[]
        for source in cumulative:
            target=[0]*181
            for r in range(1,9):
                coefficient=cap**r/factorial(r)
                for j,value in enumerate(source):
                    if value:target[min(180,j+r*(step-2))]+=sc.upper_integer(value*coefficient)
            target[180]+=sc.upper_integer(2*cap**9*sum(source)/factorial(9))
            block.append(target)
        add_band(block,step-40,f'largest prime in ({x},{y}]',cap)
        cumulative=[[v+w for v,w in zip(row,delta)] for row,delta in zip(cumulative,block)]
        x=y
    wi=par['WI']
    terminal={'index':61,'label':'complete original QI terminal',
              'old_full_band_bound':str(par['phi_I']),
              'axis_sum_upper':str(wi*(F(25,9)/par['c']+F(25,27)/par['c']**2)),
              'native_three_halves':str(F(3,2)*wi*(F(25,9)/par['c']+F(25,27)/par['c']**2)),
              'old_outer_three_transient_squared':str(F(3,2)*wi/a**2),
              'scope':'whole QI, every added inert prime; no bucket truncation'}
    assert len(records)==61
    return {'status':'complete unminimized original positive branch data for the frozen new A point',
            'C_lower':str(par['C']),'binary_exponent':71682264820174295,'w':'273/1250',
            'scale':str(scale),'cost_scale':str(costscale),
            'rounding':'Each E3, E5, and generic per-mass price is rounded upward independently at cost_scale.',
            'histogram_sha256':hashlib.sha256(raw).hexdigest(),
            'length3_lower':str(a),'length5_lower':str(b),'generic_per_mass':str(G),
            'bucket_shape':[10,181],'global_bucket_prices':global_rows,
            'bands':records,'terminal':terminal,'tail_caps':list(map(str,par['tails'])),
            'warning':'This file does not authorize multiplying the old minimum by a new graph coefficient.',
            'elapsed_seconds':time.perf_counter()-start}
