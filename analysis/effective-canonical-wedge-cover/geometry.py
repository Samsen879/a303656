"""Exact rational square-grid covers for one normalized determinant chart."""
from fractions import Fraction as F


def quadratic_value(coeff,x):
    c,b,a=coeff
    return c+x*(b+a*x)


def has_root(coeff,lo,hi):
    """Whether a real polynomial of degree <= 2 vanishes on [lo,hi]."""
    c,b,a=coeff
    values=[quadratic_value(coeff,lo),quadratic_value(coeff,hi)]
    if a:
        vertex=-F(b,2*a)
        if lo<vertex<hi:
            values.append(quadratic_value(coeff,vertex))
    return min(values)<=0<=max(values)


def root_bins(grid,test):
    """Closed bins meeting the zero set, with exact interval decisions."""
    todo=[(0,len(grid)-1)]
    while todo:
        left,right=todo.pop()
        if not test(grid[left],grid[right]):
            continue
        if right-left==1:
            yield left
        else:
            mid=(left+right)//2
            todo.extend(((left,mid),(mid,right)))


def adjacent(j,K):
    return tuple(i for i in (j-1,j) if 0<=i<K)


def line_bins(grid,coeff):
    if not any(coeff):
        return range(len(grid)-1)
    return root_bins(grid,lambda lo,hi:has_root(coeff,lo,hi))


def mark_lines(grid,vertical,horizontal):
    K=len(grid)-1
    result=set()
    for j,z in enumerate(grid):
        for row in line_bins(grid,vertical(z)):
            result.update((col,row) for col in adjacent(j,K))
        for col in line_bins(grid,horizontal(z)):
            result.update((col,row) for row in adjacent(j,K))
    return result


def mark_bilinear(grid,polynomial):
    a,b,c,d=polynomial
    assert any(polynomial)
    K=len(grid)-1
    result=mark_lines(grid,lambda x:(a+b*x,c+d*x,0),lambda y:(a+c*y,b+d*y,0))
    # If c+d*x vanishes identically, the function is a vertical condition.
    special=(c,d,0) if c or d else (a,b,0)
    for col in line_bins(grid,special):
        result.update((col,row) for row in range(K))
    assert len(result)<=12*K+8
    return result


def norm_lines(grid,z,rho):
    def restriction(t):
        return (1+t*t+z*z-rho,2*z*t,1+t*t)
    return mark_lines(grid,restriction,restriction)


def mark_norm(grid,z,rho):
    K=len(grid)-1
    result=norm_lines(grid,z,rho)
    discriminant=(rho-1-z*z,rho-2,-1)  # One quarter of the discriminant, in x^2.
    def special(lo,hi):
        first,last=sorted((lo*lo,hi*hi))
        return has_root(discriminant,0 if lo<=0<=hi else first,last)
    for col in root_bins(grid,special):
        result.update((col,row) for row in range(K))
    assert len(result)<=24*K+16
    return result


def conditions(z,linear_forms):
    result=[((1-z,0,0,-1),True),((1+z,0,0,1),True)]
    for a,b,c,d in linear_forms:
        result.append(((a+d*z,b,c,d),False))
    return result


def satisfies(x,y,z,rho,bilinears,norm_closed=True):
    if not (-1<x<1 and -1<y<1):
        return False
    norm=1+x*x+y*y+(x*y+z)**2
    if norm>rho or (norm==rho and not norm_closed):
        return False
    for (a,b,c,d),strict in bilinears:
        value=a+b*x+c*y+d*x*y
        if value<0 or (value==0 and strict):
            return False
    return True


def cover(K,z,rho,linear_forms,norm_closed=True):
    assert K>=1 and len(linear_forms)<=4
    grid=tuple(F(2*i,K)-1 for i in range(K+1))
    bilinears=conditions(z,linear_forms)
    if any(not (b or c or d) and (a<0 or (strict and not a))
           for (a,b,c,d),strict in bilinears):
        return grid,(),(),0
    marks=mark_norm(grid,z,rho)
    for polynomial,_ in bilinears:
        if any(polynomial[1:]):
            marks.update(mark_bilinear(grid,polynomial))
    marks.update((i,j) for i in (0,K-1) for j in range(K))
    marks.update((i,j) for i in range(K) for j in (0,K-1))
    assert len(marks)<=min(K*K,100*K+64)

    columns=[[] for _ in range(K)]
    for i,j in marks:
        columns[i].append(j)
    inner=[]
    outer=[]
    for i,marked in enumerate(columns):
        marked.sort()
        x=(grid[i]+grid[i+1])/2
        accepted=[]
        for left,right in zip([-1,*marked],[*marked,K]):
            lo,hi=left+1,right
            if lo<hi:
                y=(grid[lo]+grid[lo+1])/2
                if satisfies(x,y,z,rho,bilinears,norm_closed):
                    accepted.append((lo,hi))
        if accepted:
            lo,hi=accepted[0][0],accepted[-1][1]
            block=(i,lo,hi)
            inner.append(block)
            outer.append(block)
        else:
            lo=hi=0
        outer.extend((i,j,j+1) for j in marked if not lo<=j<hi)
    assert len(inner)<=K and len(outer)<=K+len(marks)
    assert cells(outer)-cells(inner)<=len(marks)
    return grid,tuple(inner),tuple(outer),len(marks)


def cells(boxes):
    return sum(hi-lo for _,lo,hi in boxes)


def bounds(grid,box):
    i,lo,hi=box
    return (grid[i],grid[i+1],i==0,True),(grid[lo],grid[hi],lo==0,True)


def affine(interval,scale,shift=0):
    """Affine interval image, preserving closure under either orientation."""
    assert scale
    lo,hi,left_closed,right_closed=interval
    if scale<0:
        lo,hi,left_closed,right_closed=hi,lo,right_closed,left_closed
    return scale*lo+shift,scale*hi+shift,left_closed,right_closed
