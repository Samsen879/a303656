"""Directed finite tail via exact divisor types and forced-residue fibers."""
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, prod

from finite_arithmetic import label_grid, powers
from pair_input import STATES
from phase_model import PREFIX_CUTOFF
from signed_tail import TYPES, features, largest_three, loss_parts, loss_value
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS, phase_tag

MOD=3600
PRECISION=2**32
TAIL_POWER=62
T=2**TAIL_POWER

@lru_cache(maxsize=None)
def type_info(typ):
    f=prod(p**e for p,e in zip((2,3,5),typ))
    banned=tuple(p for p,e in zip((2,3,5),typ) if not e)
    scalar=F(3,8) if typ[0] else F(1,16)
    return f,banned,scalar


def typed_harmonic(typ,lower_power=12,upper_power=TAIL_POWER):
    """Bound the sum of 1/r for exactly this type, on (2**a,2**b]."""
    f,banned,_=type_info(typ)
    density=prod(F(p-1,p) for p in banned)
    return F(density,f)*F(7,10)*(upper_power-lower_power)+F(2**(len(banned)+1),2**lower_power)


class Native:
    def __init__(self,U):
        self.grid=label_grid(U)
        self.N=self.grid.size
        self.good=Counter()
        self.trans=Counter()
        self.good_fiber={}
        self.tag_fiber={}
        self.all_fiber={}
        fs=tuple(type_info(typ)[0] for typ in TYPES)
        for f in fs:
            self.good_fiber[f]=Counter()
            self.tag_fiber[f]=Counter()
            self.all_fiber[f]=Counter()

        a,b=powers(3,U),powers(5,U)
        a_res=[x%MOD for x in a]
        c_tags=tuple(tuple(phase_tag(c,d) for c in range(len(a))) for d in (0,1))
        for d,y in enumerate(b):
            imax=bisect_right(a,U-y)
            v=y%MOD
            phases=c_tags[d%2]
            arow=Counter()
            if d:
                for c in range(1,imax):
                    arow[phases[c],(a_res[c]+v)%MOD]+=1
            self.good.update(arow)
            trow=Counter()
            if d==0:
                for c in range(imax):
                    trow[phases[c],(a_res[c]+v)%MOD]+=1
            elif imax:
                trow[phases[0],(1+v)%MOD]+=1
            self.trans.update(trow)
            for f in fs:
                tagged={(x,z%f) for x,z in arow}
                residues={z for _,z in tagged}
                self.tag_fiber[f].update(tagged)
                self.good_fiber[f].update(residues)
                self.all_fiber[f].update(residues|{z%f for _,z in trow})
        gf,_,_,_,_,tr=features(self.grid)
        assert sum(self.good.values())+sum(self.trans.values())==self.N
        assert all(x==z%120 for x,z in self.good)
        assert all(sum(n for (x,z),n in self.good.items() if x==tag)==gf[tag]*self.N
                   for tag in STATES)
        tr_actual=Counter()
        for (tag,z),n in self.trans.items():
            tr_actual[tag,z%120]+=n
        assert {k:F(v,self.N) for k,v in tr_actual.items()}==tr
        self.endpoint=tuple(sorted({(x,z%120) for x,z in self.good|self.trans}))
        self.masses={}
        for f in fs:
            bins=defaultdict(Counter)
            for (x,z),n in (self.good+self.trans).items():
                bins[z%f][x,z%120]+=n
            self.masses[f]=dict(bins)

    def near_and_marked_far(self,score,typ):
        f,_,_=type_info(typ)
        def loss(x,y):
            return loss_value(typ,CLASS,score,x,y)
        top={}
        for y in STATES:
            losses=tuple(loss((x,x),(y,y)) for x in STATES)
            a,b,L1,L2,L3=largest_three(losses)
            top[y]=(STATES[a],STATES[b],L1,L2,L3)
        h=F(0)
        for (y,z),n in self.good.items():
            a,b,L1,L2,L3=top[y]
            t=z%f
            coeff=(L3*self.good_fiber[f][t]+(L1-L3)*self.tag_fiber[f][a,t]
                   +(L2-L3)*self.tag_fiber[f][b,t])
            h+=n*coeff
        for (y,z),n in self.trans.items():
            endpoint=(y,z%120)
            rows=max(loss(endpoint,x) for x in self.endpoint)
            cols=max(loss(x,endpoint) for x in self.endpoint)
            h+=n*self.all_fiber[f][z%f]*(rows+cols)
        far=sum(a*b*loss(x,y) for counts in self.masses[f].values()
                 for x,a in counts.items() for y,b in counts.items())
        return h/self.N**2,far/self.N**2


def prime_support(cap):
    """All primes outside {2,3,5} through the maximal primorial count."""
    chosen=[]
    primorial=1
    p=7
    while True:
        if all(p%d for d in range(2,isqrt(p)+1)):
            if primorial*p>cap:
                return chosen,primorial,p
            chosen.append(p)
            primorial*=p
        p+=1


def inverse_sqrt_upper(p):
    """Rational in (1/sqrt(p), 1/sqrt(p)+2^-32]."""
    lower=isqrt(PRECISION**2//p)
    assert lower**2*p<=PRECISION**2<(lower+1)**2*p
    return F(lower+1,PRECISION)


@lru_cache(maxsize=None)
def far_product(cap):
    ps,primorial,nxt=prime_support(cap)
    assert primorial<=cap<primorial*nxt
    return prod(1/(1-inverse_sqrt_upper(p)) for p in ps),len(ps),nxt


@lru_cache(maxsize=None)
def special_product(typ):
    return prod(F(1,p**(e//2))/(1-inverse_sqrt_upper(p))
                for p,e in zip((2,3,5),typ) if e)


def bounds(data,score):
    """(limiting packed envelope, finite order, harmonic, large remainder)."""
    masses,per_d,_,e,_,trans=features(data.grid)
    previous={typ:loss_parts(typ,CLASS,score,masses,per_d,e,trans) for typ in TYPES}
    baseline=sum(E*max(previous[b,i,k][0] for k in (0,2))
                 for (b,i),E in TAIL_ENVELOPES.items())
    order=sum(E*max(previous[b,i,k][1] for k in (0,2))
              for (b,i),E in TAIL_ENVELOPES.items())
    near=far=F(0)
    P,_,_=far_product(2**2049)
    for typ in TYPES:
        _,_,coeff=type_info(typ)
        H,FAR=data.near_and_marked_far(score,typ)
        assert H<=previous[typ][2]
        near+=coeff*H*typed_harmonic(typ)
        far+=coeff*FAR*special_product(typ)*P/2**(TAIL_POWER//2)
    return baseline,order,near,far
