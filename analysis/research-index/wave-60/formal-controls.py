from itertools import product


def norm(x):
    return x.real*x.real + x.imag*x.imag


# All differences are degree <=4 in each variable. The integer grid is unisolvent.
for x,u,v,z,w in product(range(5),repeat=5):
    Z=z+w
    a,b=complex(u,v),complex(Z,v)
    A,B=a*b,a*b.conjugate()
    assert norm(A)==norm(B)
    assert norm(A)-norm(A+complex(0,v*x)) == -v*v*x*(x+2*u+2*Z)
    assert norm(A)-norm(A-complex(0,v*v)) == v**3*(2*u+2*Z-v)

    early=A+complex(0,2*v*x)
    anchor=B+complex(0,v*x)
    assert norm(early)-norm(anchor)==v*v*x*(3*x+6*u+2*Z)
    # Clear the denominator at x=-2u-2Z/3 before comparison.
    sx=-6*u-2*Z
    assert 3*A+complex(0,2*v*sx) == complex(3*u,-v)*complex(Z,-3*v)
    assert 3*B+complex(0,v*sx) == complex(3*u,v)*complex(Z,-3*v)

C,U=20186395111860173428050,696150
K=C-U*(127*103*131*151+1)//2
gap=C//2+K//2-2*((K+U)//2)
assert gap==45033118214175 and gap>19000
assert 3**19000 > 40*2**18981
print("1234/1235 independent leading packet identities and directed x-support gap",gap)
