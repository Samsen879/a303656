E = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
for (a, d, s, t, u), expected in (
    ((639, 105, 742, 133, 349), False),
    ((668, 424, 249, 626, 523), True),
):
    assert (a*s%841, d*t%841, a*d%841, s*t%841) == (655, 509, 656, 289)
    assert (169*(a*a+d*d)+s*s+t*t-26*u)%841 == 0
    z = [(u*u-pow(3,e,841))%841 for e in E]
    assert [j for j,x in enumerate(z,1) if x%29 == 0] == [1, 2, 5, 6]
    assert all(z) == expected
