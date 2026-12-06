"""Directed rational first moments and display intervals."""
from fractions import Fraction as F

def arctan_sum(x, terms):
    return sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(terms))

def lower_upper_mu():
    return tuple((arctan_sum(F(1,2),n)+arctan_sum(F(1,3),n))/2 for n in (24,25))


def interval(lo,hi,places=12):
    scale = 10**places
    a,b = (lo*scale).__floor__(), (hi*scale).__ceil__()
    def fmt(v):
        return f"{v//scale}.{v%scale:0{places}d}"
    return f"[{fmt(a)}, {fmt(b)}]"


