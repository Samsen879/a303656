"""Exact finite affine-orbit coset and polynomial quotient certificates."""
from dataclasses import dataclass
from math import prod


class Rejected(ValueError):
    pass


def require(ok, reason):
    if not ok:
        raise Rejected(reason)


def integers(values, n):
    require(type(values) is tuple and len(values) == n
            and all(type(x) is int for x in values), "malformed integer vector")


def evaluate(poly, point, modulus):
    value = 0
    for coefficient, exponents in poly:
        value += coefficient * prod(pow(x, e, modulus) for x,e in
                                    zip(point,exponents,strict=True))
        value %= modulus
    return value


@dataclass(frozen=True)
class Cell:
    label: str
    residue: tuple
    successor: str


@dataclass(frozen=True)
class Cycle:
    modulus: int
    seed: tuple
    matrix: tuple
    translation: tuple
    seed_label: str
    cells: tuple

    def verify(self):
        q = self.modulus
        require(type(q) is int and q > 0, "invalid modulus")
        n = len(self.seed)
        require(n > 0 and len(self.matrix) == n and self.cells, "empty state or cycle")
        integers(self.seed,n)
        integers(self.translation,n)
        for row in self.matrix:
            integers(row,n)
        labels = {}
        residues = set()
        for cell in self.cells:
            require(type(cell.label) is str and cell.label and cell.label not in labels,
                    "duplicate or malformed phase label")
            integers(cell.residue,n)
            require(all(0 <= x < q for x in cell.residue), "noncanonical residue")
            require(cell.residue not in residues, "duplicate residue")
            labels[cell.label] = cell
            residues.add(cell.residue)
        require(self.seed_label in labels and
                tuple(x % q for x in self.seed) == labels[self.seed_label].residue,
                "wrong seed phase")
        for cell in self.cells:
            require(type(cell.successor) is str and cell.successor in labels,
                    "missing claimed successor")
            image = tuple((sum(a*x for a,x in zip(row,cell.residue,strict=True))+b)%q
                          for row,b in zip(self.matrix,self.translation,strict=True))
            require(image == labels[cell.successor].residue, "wrong phase transition")
        visited = set()
        name = self.seed_label
        for _ in labels:
            require(name not in visited, "certificate contains an unreachable phase")
            visited.add(name)
            name = labels[name].successor
        require(name == self.seed_label, "claimed graph is not a cycle from the seed")

    def quotient(self, polynomial, denominator, offsets):
        self.verify()
        require(type(denominator) is int and denominator > 0
                and self.modulus % denominator == 0,
                "cycle precision does not determine denominator divisibility")
        require(type(offsets) is dict and set(offsets) == {c.label for c in self.cells}
                and all(type(x) is int for x in offsets.values()),
                "readout needs exactly one offset per phase")
        require(type(polynomial) is tuple, "wrong polynomial representation")
        for coefficient, exponents in polynomial:
            require(type(coefficient) is int, "noninteger polynomial coefficient")
            integers(exponents,len(self.seed))
            require(all(x >= 0 for x in exponents), "negative polynomial exponent")
        for cell in self.cells:
            value = evaluate(polynomial,cell.residue,denominator)
            require((value-offsets[cell.label])%denominator == 0,
                    f"readout fails on phase {cell.label}")
