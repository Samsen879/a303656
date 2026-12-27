"""Exact cross-correlation on a subgroup of a two-axis cyclic quotient."""
from collections import defaultdict
from dataclasses import dataclass
from math import gcd


@dataclass
class Chart:
    d: int
    e: int
    a: int
    b: int
    twist: int
    cells: dict
    shifts: tuple

    def inverse(self, i, j):
        return (self.a-i, (-j-self.twist)%self.b) if i else (0,-j%self.b)

    def difference(self, x, y):
        i,j = y[0]-x[0],y[1]-x[1]
        return (i+self.a,(j-self.twist)%self.b) if i<0 else (i,j%self.b)


def chart(d,e,generators):
    if d<1 or e<1:
        raise ValueError("invalid quotient dimensions")
    zero = (0,0)
    group, queue = {zero}, [zero]
    for x,y in queue:
        for u,v in generators:
            z = ((x+u)%d,(y+v)%e)
            if z not in group:
                group.add(z)
                queue.append(z)
    dx = gcd(d,*(x for x,_ in group))
    dy = gcd(e,*(y for x,y in group if x==0))
    dy0 = min(y for x,y in group if x==dx%d)
    a,b = d//dx,e//dy
    twist = (a*dy0%e)//dy
    shifts = tuple((i*dx,(i*dy0+j*dy)%e) for i in range(a) for j in range(b))
    if set(shifts)!=group or len(shifts)!=len(group):
        raise ArithmeticError("subgroup chart is incomplete")
    cells = {}
    for x in range(d):
        for y in range(e):
            origin = (x,y)
            if origin in cells:
                continue
            for index,(u,v) in enumerate(shifts):
                cells[( (x+u)%d,(y+v)%e )] = (origin,divmod(index,b))
    return Chart(d,e,a,b,twist,cells,shifts)


def profile(histogram, structure):
    result = defaultdict(dict)
    for cell,count in histogram.items():
        if not isinstance(count,int) or count<0:
            raise ValueError("histogram counts must be nonnegative integers")
        if count:
            coset,coords = structure.cells[cell]
            result[coset][coords] = count
    return result


def sparse(first,second,structure):
    out = [0]*len(structure.shifts)
    products = 0
    for coset in first.keys() & second.keys():
        for x,n in first[coset].items():
            for y,m in second[coset].items():
                i,j = structure.difference(x,y)
                out[i*structure.b+j] += n*m
                products += 1
    return out, products


def packed(first,second,structure):
    """Sum carry-free linear products, then reduce the two wrap relations."""
    a,b,t = structure.a,structure.b,structure.twist
    groups = first.keys() & second.keys()
    bound = sum(sum(first[c].values())*sum(second[c].values()) for c in groups)
    if not bound:
        return [0]*(a*b),(0,0,0)
    width = 2*b-1
    nbytes = (bound.bit_length()+7)//8
    input_digits = (a-1)*width+b
    output_digits = (2*a-1)*width

    def encode(source, reverse):
        data = bytearray(input_digits*nbytes)
        for coords,n in source.items():
            i,j = structure.inverse(*coords) if reverse else coords
            at = (i*width+j)*nbytes
            data[at:at+nbytes] = n.to_bytes(nbytes,"little")
        return int.from_bytes(data,"little")

    total = sum(encode(first[c],True)*encode(second[c],False) for c in groups)
    data = total.to_bytes(output_digits*nbytes,"little")
    out = [0]*(a*b)
    for index in range(output_digits):
        i,j = divmod(index,width)
        if i>=a:
            i -= a
            j += t
        at = index*nbytes
        out[i*b+j%b] += int.from_bytes(data[at:at+nbytes],"little")
    return out,(len(groups),output_digits,nbytes)
