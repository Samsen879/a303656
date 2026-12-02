"""The early-block moment ledger, with separate direct and comparison costs."""

from contextlib import redirect_stdout
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from io import StringIO
import re

from arithmetic import lower_upper_mu
from balanced_fibre import coefficient_table,heights
from block_tail import collision_split
from deviation_fibre import coefficient_table as direct_coefficients
from first_geometry import geometry_constants
from mass_prefix import retained_mass_charge
from native_tail import type_info
from pair_input import STATES
from parity_row_order import baseline_order,parity_order,parity_order_rows
from phase_bounds import first_cost,prefix_charge,tail_cost
from projected_prefix import projected_coefficients
from repeat_uniform import TINY,mark_line
from signed_endpoint import conditional_rows,drop_prefix_cost,first_difference_cap
from signed_tail import TYPES
from symmetric_linear_compare import mixed_linear_replacement


@dataclass(frozen=True)
class Result:
    support: F
    support_room: F
    margin: F
    cost: tuple


def repeat_charges(B,score):
    q=B.bit_length()-1
    assert B>=4096
    K=F(25,6*B**2)
    largest=max(abs(a) for row in score for a in row)
    good=[max(F(0),-score[i][i])*(a*B+b+TINY)
          for i,(a,b) in enumerate(map(mark_line,STATES))]
    lines=[mark_line(s) for s in range(0,120,2)]
    any_mark=max(a for a,_ in lines)*B+max(b for _,b in lines)+TINY
    return K*(F(1,8)+F(11,B))*sum(good)+K*F(5,B)*largest*any_mark \
        + K*K*B*((1+q//2)*max(good)+3*largest*any_mark)


def first_geometry(B,w,G):
    f,m,_,parts,_=first_cost(B.bit_length()-1,w,log_floor=B)
    G3,G5,E3,E5=G
    losses=sum(parts[k] for k in (
        "axis 3 head and cycles","axis 5 head and cycles","product"))
    losses+=F(5,3*B)*G3+F(5,2*B)*G5 \
        +F(25,6*B**2)*(F(3,2)*E3+F(5,4)*E5)+TINY
    lo,hi=lower_upper_mu()
    return max(m,f*lo-hi*losses-TINY)


def near_linear(typ,row,B):
    entries,transient=row
    gain=(F(1,8)+F(11,B))*sum(a for a,_ in entries)/B+F(10,B**2)*transient
    f,banned,scale=type_info(typ)
    density=F(1,f)
    for p in banned:
        density*=F(p-1,p)
    return gain*scale*density*F(7,10),gain*scale*F(2**(len(banned)+1),4096)


def saved_coefficients(workspace):
    replay=(workspace/"a303656-balanced-signed-prefix"/"ROOT_REPLAY.txt").read_text()
    rows=re.findall(r"Degree ([234]): previous \[[^\]]+\], typed absolute "
                    r"\[[^\]]+\], balanced \[[^,]+, ([^\]]+)\]",replay)
    assert [k for k,_ in rows]==list("234")
    return tuple(F(v) for _,v in rows)


class Ledger:
    def __init__(self,workspace):
        from common_order import tail_block_rows
        from verify import ledger_inputs

        with redirect_stdout(StringIO()):
            inp,self.limit=ledger_inputs(geometry_block=18,with_weighted_prefix=True)
        self.weights,self.scores,bases,self.rows,clocks=inp
        self.clocks=projected_coefficients(clocks)
        self.signed_cost=saved_coefficients(workspace)
        raw=(workspace/"a303656-shared-residual"/"ROOT_REPLAY.txt").read_text()
        shared=F(re.search(r"Shared exponent residue modulo 120 r>1 linear upper coefficient "
                           r"\[[^,]+, ([^\]]+)\]",raw)[1])
        r1=mixed_linear_replacement(self.scores[0],self.clocks[1])[2]
        self.linear_cost=r1+shared
        self.signed_caps=conditional_rows(self.scores[0])
        self.direct_clocks=(*self.clocks[:2],direct_coefficients()[0])
        self.geometry=geometry_constants(self.weights)
        self.orders=(*tuple(tail_block_rows(s,r)[1] for s,r in zip(self.scores[:2],self.rows[:2])),
                     parity_order_rows(self.scores[2],self.rows[2]))
        d,z,v=bases
        od,oz,ov=(sum(baseline_order(r).values())-sum(parity_order(32768,new)[0].values())
                  for r,new in zip(self.rows,self.orders))
        self.baseline=(d+od,z-oz,v-ov)
        self.largest=tuple(max(abs(a) for line in s for a in line) for s in self.scores)
        self.heights=tuple({t:heights(t,s)[0]*type_info(t)[2] for t in TYPES}
                           for s in self.scores)

    @cache
    def plan(self,block_start):
        assert block_start in (4096,8192)
        return tuple({
            t:collision_split(2*block_start,type_info(t)[0],
                              *near_linear(t,row[t],block_start), height[t])
            for t in TYPES
        } for row,height in zip(self.rows,self.heights))

    @cache
    def typed_direct_clocks(self):
        # Use the native weighted kernel only for the positive support upper energy.
        factor=2*self.largest[2]
        balanced=coefficient_table(self.scores[2])[1]
        new=tuple(min(a,b/factor) for a,b in zip(self.direct_clocks[2],balanced))
        assert all(F(0)<b<a for a,b in zip(self.direct_clocks[2],new))
        return (*self.direct_clocks[:2],new)

    def evaluate(self,B,mode="typed",*,direct_typed=False):
        q=B.bit_length()-1
        assert 4096<=B<=16384
        if mode=="typed":
            plan=self.plan(2**q)
        else:
            assert mode=="carried"

        signed=drop_prefix_cost(B,self.scores[0],self.clocks,self.signed_caps)
        signed["signed raw linear"]=self.linear_cost/B
        signed["projected raw higher"]=sum(x/B**k for k,x in enumerate(self.signed_cost,2))
        direct_clocks=self.typed_direct_clocks() if direct_typed else self.direct_clocks
        prefix=(sum(signed.values()),prefix_charge(q,self.scores[1],self.clocks,log_floor=B),
                retained_mass_charge(q,self.scores[2],self.limit,direct_clocks,log_floor=B)[2])
        costs=[]
        for k,(S,row) in enumerate(zip(self.scores,self.rows)):
            if mode=="typed":
                near=F(0)
                for t in TYPES:
                    slope,constant=near_linear(t,row[t],B)
                    near+=constant+slope*(plan[k][t][3]-12)
                far=sum(plan[k][t][2] for t in TYPES)
            else:
                near=sum(tail_cost(q,row,255,log_floor=B)[2].values())
                far=F(3,4)*self.largest[k]/2**27
            costs.append({
                "prefix":prefix[k],
                "repeat":repeat_charges(B,S),
                "order":sum(parity_order(B,self.orders[k])[1].values()),
                "near":near,
                "far":far,
                "pair analytic":TINY,
            })
        d,z,v=self.baseline
        d-=sum(costs[0].values())
        z+=sum(costs[1].values())
        v+=sum(costs[2].values())
        w=self.weights
        _,m,_,_,_=first_cost(q,w,log_floor=B)
        _,m0_lo,m0_hi,_,_=first_cost(q,(F(1),)*8,log_floor=B)
        ratio=max(m/m0_hi,1-first_difference_cap(B,w)/m0_lo)
        assert m>0 and m0_lo>0 and ratio>0 and z>0 and v>0
        margin=d-z*max(F(0),1-ratio**2)
        norm=60*first_geometry(B,w,self.geometry)**2/(1+F(1,2**40))
        return Result(norm/v,norm/F(217,250)-v,margin,tuple(costs))
