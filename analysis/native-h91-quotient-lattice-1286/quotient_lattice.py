"""Exact affine lattices and division-free total-degree readout certificates."""
from dataclasses import dataclass

from inductive_menu import add, require, scale


def mv(matrix, vector):
    return tuple(sum(a*b for a,b in zip(row,vector,strict=True)) for row in matrix)


def columns(matrix):
    return tuple(zip(*matrix, strict=True))


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))


def minus(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))


@dataclass(frozen=True)
class Lattice:
    offset: tuple
    basis: tuple
    cofactor: tuple
    modulus: int

    def verify(self):
        n = len(self.offset)
        require(n > 0 and all(type(t) is int for t in self.offset), "invalid offset")
        require(type(self.modulus) is int and self.modulus > 0, "invalid lattice modulus")
        for matrix in (self.basis,self.cofactor):
            require(len(matrix) == n and all(len(row) == n and
                    all(type(x) is int for x in row) for row in matrix),
                    "invalid lattice matrix")
        expected = tuple(tuple(self.modulus * (i == j) for i in range(n))
                         for j in range(n))
        require(tuple(mv(self.cofactor,col) for col in columns(self.basis)) == expected
                and tuple(mv(self.basis,col) for col in columns(self.cofactor)) == expected,
                "basis and cofactor do not give the modulus times identity")

    def point(self,z):
        return plus(self.offset,mv(self.basis,z))

    def contains(self,x):
        return all(t % self.modulus == 0 for t in
                   mv(self.cofactor,minus(x,self.offset)))


def identity_lattice(n):
    eye = tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
    return Lattice((0,)*n,eye,eye,1)


def affine_orbit(lattice, seed_residue, matrix_residue, translation_residue):
    """Inputs may be known only modulo lattice.modulus."""
    lattice.verify()
    n = len(lattice.offset)
    require(len(seed_residue) == len(translation_residue) == len(matrix_residue) == n
            and all(type(x) is int for x in (*seed_residue,*translation_residue))
            and all(len(row) == n and all(type(x) is int for x in row)
                    for row in matrix_residue), "invalid affine residues")
    require(lattice.contains(seed_residue), "seed not in claimed coset")
    at_offset = plus(mv(matrix_residue,lattice.offset),translation_residue)
    require(lattice.contains(at_offset), "affine offset is not preserved")
    for col in columns(lattice.basis):
        image = mv(matrix_residue,col)
        require(lattice.contains(plus(lattice.offset,image)), "lattice direction escapes")


def simplex(dim, degree):
    if dim == 0:
        yield ()
    else:
        for k in range(degree+1):
            for tail in simplex(dim-1,degree-k):
                yield (k,*tail)


def readout(ring, numerators, denominator, source, target, degree):
    """Prove P(x)/denominator lies in target for every x in source."""
    source.verify()
    target.verify()
    require(type(denominator) is int and denominator > 0, "invalid denominator")
    require(type(degree) is int and degree >= 0, "invalid total degree")
    require(len(ring.names) == len(source.offset) and len(numerators) == len(target.offset),
            "readout arity mismatch")
    for polynomial in numerators:
        for monomial, coefficient in polynomial.items():
            require(len(monomial) == len(ring.names) and
                    all(type(e) is int and e >= 0 for e in monomial) and
                    sum(monomial) <= degree and type(coefficient) is int,
                    "readout is not a bounded-degree integer polynomial")
    divisor = target.modulus * denominator
    offset = tuple(denominator * x for x in target.offset)
    count = 0
    for z in simplex(len(ring.names),degree):
        x = source.point(z)
        state = dict(zip(ring.names,x,strict=True))
        values = tuple(ring.evaluate(p,state) for p in numerators)
        checked = mv(target.cofactor,minus(values,offset))
        require(all(value % divisor == 0 for value in checked),
                f"readout divisibility fails at parameter {z}")
        count += 1
    return count


def residue(ring, polynomials, modulus, residues, source, degree):
    require(len(residues) == len(polynomials) and all(type(x) is int for x in residues),
            "wrong residue arity")
    shifted = tuple(add(p,scale(ring.one,-r)) for p,r in
                    zip(polynomials,residues,strict=True))
    return readout(ring,shifted,modulus,source,identity_lattice(len(shifted)),degree)
