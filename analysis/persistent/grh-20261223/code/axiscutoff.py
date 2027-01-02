"""Here: python3 -I -B -S code/axiscutoff.py"""
def low(a,j):
    n=1<<(a*j)
    l=1;h=1<<j
    while l+1<h:
        m=(l+h)//2
        if m**1000<=n:l=m
        else:h=m
    assert l**1000<=n<h**1000
    return l
if __name__=='__main__':
    for j in range(23,39):print(j,*(low(a,j) for a in [200,283,825,158,174]))
