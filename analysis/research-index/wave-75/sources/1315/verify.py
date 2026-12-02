from fractions import Fraction as F

tags = [3**(4+6*i)+5**d for i in range(21) for d in (5,23)]
diff = [s-t for s in tags for t in tags]

def kernel1(p,h):
    return F(p*p-1+p*(h%p == 0),p*p)

def avg(v):
    return sum(v)/len(v)

A = [kernel1(19,h) for h in diff]
B = [kernel1(127,h) for h in diff]
joint = avg([a*b for a,b in zip(A,B)])
gap = joint-avg(A)*avg(B)
assert (joint,gap) == (F(1737415747,1711835286),F(1,168021))
print(joint,gap)

