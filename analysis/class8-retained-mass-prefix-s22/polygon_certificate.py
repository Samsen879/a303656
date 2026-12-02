"""Exact quadratic majorants for a joint signed-tail envelope on a polygon."""
from fractions import Fraction as F


def inner(x,y):
    return sum(a*b for a,b in zip(x,y))


def difference(x,y):
    return tuple(a-b for a,b in zip(x,y))


def bilinear(matrix,left,right):
    return sum(a*inner(row,right) for row,a in zip(matrix,left))


def weights(directions,point):
    return tuple(1-inner(point,col) for col in zip(*directions))


def add_matrix(left,right):
    return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(left,right))


def active_tail(tables,envelopes,scale,loss_score):
    """Return one globally admissible branch attaining the tail at these weights."""
    n=len(loss_score)
    result=[[F(0)]*n for _ in range(n)]
    choices=[]
    for (b,i),envelope in envelopes.items():
        candidates=[]
        for k in (0,2):
            selected=[]
            value=F(0)
            for y,row in enumerate(tables[b,i,k]):
                losses=sorted(((coef*loss_score[y][x],x,coef)
                               for x,coef in enumerate(row)),reverse=True)
                for loss,x,coef in losses[:2]:
                    if loss>0:
                        selected.append((y,x,coef))
                        value+=loss
            candidates.append((value,k,selected))
        value,k,selected=max(candidates,key=lambda e:(e[0],e[1]))
        choices.append((b,i,k))
        for y,x,coef in selected:
            result[y][x]+=envelope*coef/scale
    return tuple(map(tuple,result)),tuple(choices)


def coefficients(matrix,directions):
    u,v=directions
    one=tuple(F(1) for _ in u)
    h=(bilinear(matrix,u,one)+bilinear(matrix,one,u))/2
    j=(bilinear(matrix,v,one)+bilinear(matrix,one,v))/2
    a=bilinear(matrix,u,u)
    b=(bilinear(matrix,u,v)+bilinear(matrix,v,u))/2
    c=bilinear(matrix,v,v)
    return h,j,a,b,c


def value(coeff,point):
    h,j,a,b,c=coeff
    x,y=point
    return 2*(h*x+j*y)-a*x*x-2*b*x*y-c*y*y


def cross(x,y):
    return x[0]*y[1]-x[1]*y[0]


def in_polygon(point,vertices):
    sides=[cross(difference(b,a),difference(point,a))
           for a,b in zip(vertices,vertices[1:]+vertices[:1])]
    return all(s>=0 for s in sides) or all(s<=0 for s in sides)


def maximize_quadratic(coeff,vertices):
    """Exact maximum for any quadratic on a nondegenerate convex cyclic polygon."""
    h,j,a,b,c=coeff
    candidates=list(vertices)
    for p,q in zip(vertices,vertices[1:]+vertices[:1]):
        x,y=difference(q,p)
        curvature=a*x*x+2*b*x*y+c*y*y
        if curvature>0:
            start_x,start_y=p
            t=((h-a*start_x-b*start_y)*x+(j-b*start_x-c*start_y)*y)/curvature
            if 0<t<1:
                candidates.append((start_x+t*x,start_y+t*y))
    det=a*c-b*b
    if a>0 and det>0:
        critical=((c*h-b*j)/det,(a*j-b*h)/det)
        if in_polygon(critical,vertices):
            candidates.append(critical)
    return max((value(coeff,point),point) for point in candidates)


def positivity_triangle(directions,proportions,groups):
    """The full centered triangle where all three distinct weights are >= 1/2."""
    representatives=[group[0] for group in groups]
    u,v=directions
    # The first two weight coordinates give an invertible chart.
    i,j=representatives[:2]
    det=u[i]*v[j]-u[j]*v[i]
    assert det
    simplex=[]
    for group in groups:
        probability=sum(proportions[k] for k in group)
        target=[F(1,2)]*len(proportions)
        for k in group:
            target[k]+=1/(2*probability)
        r,s=1-target[i],1-target[j]
        point=((r*v[j]-s*v[i])/det,(u[i]*s-u[j]*r)/det)
        assert weights(directions,point)==tuple(target)
        simplex.append(point)
    return tuple(simplex)
