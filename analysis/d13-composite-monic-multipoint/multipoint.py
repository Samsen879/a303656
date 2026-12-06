"""Exact evaluation of a product of affine factors over Z/mZ.

No inverse of a node difference or a factor is taken. A zero polynomial is
represented by (), all other coefficient tuples are low-to-high and trimmed.
"""
from dataclasses import dataclass
from hashlib import sha256
from json import dumps
from math import gcd
from random import Random

def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)

def multiply(a,b,m,limit=None):
    if not a or not b or limit == 0:
        return ()
    out = len(a)+len(b)-1
    take = out if limit is None else min(out,limit)
    a,b = a[:take],b[:take]
    if len(a)*len(b) <= 36:
        result = [0]*take
        for i,x in enumerate(a):
            for j,y in enumerate(b[:take-i]):
                result[i+j] += x*y
        return trim(x%m for x in result)
    # Each ordinary coefficient is below the chosen power-of-256 radix.
    bits = max(a).bit_length()+max(b).bit_length()+(min(len(a),len(b))-1).bit_length()
    width = max(1,(bits+7)//8)
    def pack(xs):
        return int.from_bytes(b"".join(x.to_bytes(width,"little") for x in xs),"little")
    digits = memoryview((pack(a)*pack(b)).to_bytes(width*(len(a)+len(b)-1),"little"))
    return trim(int.from_bytes(digits[j*width:(j+1)*width],"little")%m for j in range(take))

def check_division(a,g,q,r,m):
    if m<=1 or len(g)<2 or g[-1]!=1 or len(r)>=len(g):
        return False
    if any(not all(type(x) is int and 0<=x<m for x in p) or trim(p)!=tuple(p)
           for p in (a,g,q,r)):
        return False
    value = list(multiply(q,g,m))
    value.extend([0]*max(0,len(r)-len(value)))
    for i,x in enumerate(r):
        value[i] = (value[i]+x)%m
    return trim(value)==tuple(a)

class Monic:
    def __init__(self,g,m,audit=False):
        if m<=1 or len(g)<2 or g[-1]!=1 or any(not 0<=x<m for x in g):
            raise ValueError("Expected a positive-degree monic divisor modulo m > 1")
        self.g,self.m,self.audit = g,m,audit
        self.degree = len(g)-1
        self.precision,self.inverse = 1,(1,)

    def reciprocal(self,limit):
        while self.precision < limit:
            n = min(2*self.precision,limit)
            error = list(multiply(self.g[::-1],self.inverse,self.m,n))
            error.extend([0]*(n-len(error)))
            error = [(-x)%self.m for x in error]
            error[0] = (error[0]+2)%self.m
            self.inverse = multiply(self.inverse,error,self.m,n)
            self.precision = n
        return self.inverse[:limit]

    def reduce(self,a):
        if len(a)<=self.degree:
            return a
        if self.degree==1 and not self.audit:
            x,v = (-self.g[0])%self.m,0
            for c in reversed(a):
                v = (v*x+c)%self.m
            return (v,) if v else ()
        n = len(a)-self.degree
        revq = multiply(a[::-1][:n],self.reciprocal(n),self.m,n)
        q = (revq+(0,)*(n-len(revq)))[::-1]
        low = multiply(q,self.g[:-1],self.m,self.degree)
        r = trim((x-(low[i] if i<len(low) else 0))%self.m
                 for i,x in enumerate(a[:self.degree]))
        if self.audit and not check_division(a,self.g,q,r,self.m):
            raise ArithmeticError("Monic quotient identity failed")
        return r

@dataclass(frozen=True)
class Node:
    polynomial: tuple
    children: tuple

def node_tree(points,m):
    if len(points)==1:
        return Node(((-points[0])%m,1),())
    k = len(points)//2
    left,right = node_tree(points[:k],m),node_tree(points[k:],m)
    return Node(multiply(left.polynomial,right.polynomial,m),(left,right))

def leaves(parent,r,m,audit):
    if not parent.children:
        yield r[0] if r else 0
        return
    for child in parent.children:
        yield from leaves(child,Monic(child.polynomial,m,audit).reduce(r),m,audit)

def evaluate_product(factors,points,m,*,audit=False):
    """Return (ordered values, root remainder) from independently supplied inputs."""
    if type(m) is not int or m<=1 or not points:
        raise ValueError("Expected m > 1 and a nonempty ordered node sequence")
    if any(type(x) is not int for x in points):
        raise ValueError("Expected integer nodes")
    root = node_tree(tuple(x%m for x in points),m)
    divide = Monic(root.polynomial,m,audit)
    # Binary carry merges keep at most one remainder at each subtree height.
    slots = []
    for a,b in factors:
        if type(a) is not int or type(b) is not int:
            raise ValueError("Expected integer affine factors")
        value = divide.reduce(trim((a%m,b%m)))
        k = 0
        while k<len(slots) and slots[k] is not None:
            value = divide.reduce(multiply(slots[k],value,m))
            slots[k] = None
            k += 1
        if k==len(slots):
            slots.append(value)
        else:
            slots[k] = value
    r = (1,)
    for value in slots:
        if value is not None:
            r = divide.reduce(multiply(r,value,m))
    return tuple(leaves(root,r,m,audit)),r

def verify_values(factors,points,m,claims,*,audit=False):
    if len(claims)!=len(points) or any(type(x) is not int or not 0<=x<m for x in claims):
        return False
    values,_ = evaluate_product(factors,points,m,audit=audit)
    return values==tuple(claims)

def scalar(factors,x,m):
    acc = 1
    for a,b in factors:
        acc = acc*(a+b*x)%m
    return acc

def digest(data):
    return sha256(dumps(data,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def self_test():
    rng = Random(20261203)
    for m in (4,6,8,15,35,143):
        for i in range(32):
            points = [rng.randrange(-m,m) for _ in range(1+i%15)]
            factors = [(rng.randrange(-m,m),rng.randrange(-m,m)) for _ in range(i)]
            expected = tuple(scalar(factors,x,m) for x in points)
            assert verify_values(factors,points,m,expected,audit=True)
    m = 15
    points = [0,5,15,10,1]
    factors = [(1,5),(3,2),(1,3)]
    results = tuple(scalar(factors,x,m) for x in points)
    assert gcd(points[1]-points[0],m)==5 and results[0]==results[2]
    assert verify_values(factors,points,m,results,audit=True)
    assert not verify_values(factors,points,m,(*results[:-1],(results[-1]+1)%m),audit=True)
    assert not verify_values(factors,points,m,results[:-1])
    # Over Z/6Z, x has no constant remainder on division by 2*x.
    assert not any(check_division((0,1),(0,2),(q,) if q else (),(),6) for q in range(6))
    try:
        Monic((0,2),6)
    except ValueError:
        pass
    else:
        raise AssertionError("A nonmonic divisor was accepted")
    # These two degree-<2 remainders agree at both nonunit-spaced nodes.
    assert [3*x%15 for x in (0,5)]==[0,0] and 3%15!=0
    divisor = (0,10,1)
    assert check_division(divisor,divisor,(1,),(),15)
    assert not check_division(divisor,divisor,(1,),(0,3),15)
    return {"tests":192,"nonunit_spaced_values":list(results)}
