"""Division-free Newton-state evaluation of products of affine polynomials."""

from math import gcd
from random import Random

def seed(factors,m,start=0):
    """Return (P(start), Delta P(start), ...), with step one."""
    if type(m) is not int or m<=1 or type(start) is not int:
        raise ValueError("Expected a modulus greater than one and integer start")
    state = [1]
    for a,b in factors:
        if type(a) is not int or type(b) is not int:
            raise ValueError("Expected integer affine coefficients")
        a,b = (a+b*start)%m,b%m
        next_state = [a*state[0]%m]
        for k,x in enumerate(state[1:],1):
            next_state.append(((a+b*k)*x+b*k*state[k-1])%m)
        next_state.append(b*len(state)*state[-1]%m)
        state = next_state
    return state

def advance(state,m):
    """Move the given canonical Newton state forward by one index in place."""
    for k in range(len(state)-1):
        x = state[k]+state[k+1]
        state[k] = x-m if x>=m else x

def blocks(state,m,width,count):
    """Evaluate contiguous groups, multiplying each consecutive width together."""
    if (type(m) is not int or m<=1 or type(width) is not int or width<=0
            or type(count) is not int or count<0 or not state
            or any(type(x) is not int or not 0<=x<m for x in state)):
        raise ValueError("Invalid modulus, interval or Newton state")
    state = list(state)
    products = []
    for _ in range(count):
        value = 1
        for _ in range(width):
            value = value*state[0]%m
            advance(state,m)
        products.append(value)
    return products,state

def scalar(factors,m,x):
    value = 1
    for a,b in factors:
        value = value*(a+b*x)%m
    return value

def scalar_seed(factors,m,start=0):
    """Independent triangular differences from degree+1 literal samples."""
    row = [scalar(factors,m,start+j) for j in range(len(factors)+1)]
    answers = []
    while row:
        answers.append(row[0])
        row = [(b-a)%m for a,b in zip(row,row[1:])]
    return answers

def verify(factors,m,start,width,claims):
    if any(type(x) is not int or not 0<=x<m for x in claims):
        return False
    values,_ = blocks(seed(factors,m,start),m,width,len(claims))
    return values==list(claims)

def self_test():
    rng = Random(20261203)
    for m in (4,6,8,12,15,35):
        for trial in range(32):
            start = rng.randrange(-2*m,2*m)
            factors = [(rng.randrange(-m,m),rng.randrange(-m,m)) for _ in range(trial%13)]
            init = seed(factors,m,start)
            assert init==scalar_seed(factors,m,start)
            values,end = blocks(init,m,3,9)
            expected = []
            for j in range(9):
                value = 1
                for k in range(3):
                    value = value*scalar(factors,m,start+3*j+k)%m
                expected.append(value)
            assert values==expected and end==seed(factors,m,start+27)
    factors,m = [(2,4),(3,6),(1,-1)],12
    initial = seed(factors,m)
    expected = [6,0,6,0,6,0,6,0]
    assert gcd(6,m)==6 and gcd(factors[0][1],m)==4
    assert verify(factors,m,0,1,expected)
    forged = list(initial)
    forged[1] = (forged[1]+6)%m
    wrong,_ = blocks(forged,m,1,8)
    assert wrong[0]==expected[0] and wrong[1]!=expected[1]
    assert not verify(factors,m,0,1,wrong)
    return dict(trials=192,composite_values=expected,forged_first_point_preserved=True)
