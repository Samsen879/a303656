for y in range(9):
    g, h = 1+y*y, 1+y**4
    assert (1-y*y)*g+h == 2
    assert pow(g,6,9) == pow(h,6,9) == 1

assert [
    sum(((9*x)**2+81**2)%q == (x**4+81**2)%q == 0
        for x in range(0,q,9))
    for q in (3**8,3**9,3**10)
] == [729,0,0]
print('real-residue vs coefficient-support controls pass')
