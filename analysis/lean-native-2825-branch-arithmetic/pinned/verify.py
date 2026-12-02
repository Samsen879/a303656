"""Two-dimensional signed-tail certificate in A303656 class 8 modulo 60."""
from argparse import ArgumentParser
from fractions import Fraction as F

from arithmetic import interval, lower_upper_mu
from phase_model import DIRECTED_SCALE, center, first_profile, kernel_tables, prefix_matrix
from polygon_certificate import (
    active_tail, add_matrix, coefficients, in_polygon, inner, maximize_quadratic,
    positivity_triangle, value, weights,
)
from ray_optimizer import lower_contraction, optimize_ray, sym_outer, upper_margin
from tail_reference import TAIL_ENVELOPES, recheck_envelopes
from transfer_input import CLASS, COARSE_CAP, RAW_SCORES, native_controls


def square_loss(score_weights):
    return tuple(tuple(a*b-1 for a in score_weights) for b in score_weights)


def square_credit(score_weights):
    return tuple(tuple(1-a*b for a in score_weights) for b in score_weights)


def show_point(point):
    text=[]
    for x in point:
        if x>=0:
            text.append(interval(x,x,12))
        else:
            lo,hi=interval(-x,-x,12).strip("[]").split(", ")
            text.append(f"[-{hi}, -{lo}]")
    return " ".join(text)


def directed_drop(prefix,tables,directions,point):
    score=square_credit(weights(directions,point))
    return lower_contraction(prefix,tables,TAIL_ENVELOPES,score,DIRECTED_SCALE)


def fixed_branch(prefix,tables,directions,seed):
    score=square_loss(weights(directions,seed))
    tail,types=active_tail(tables,TAIL_ENVELOPES,DIRECTED_SCALE,score)
    coeff=coefficients(add_matrix(prefix,tail),directions)
    assert value(coeff,seed)==directed_drop(prefix,tables,directions,seed)
    return coeff,types


def third_surplus(prefix,tables,g,proportions):
    ones=(F(1),)*len(g)
    hlo=lower_contraction(prefix,tables,TAIL_ENVELOPES,sym_outer(g,ones),DIRECTED_SCALE)
    assert hlo>0
    return hlo*hlo/inner(proportions,tuple(x*x for x in g))


def synthetic_controls():
    # Both axes have optimum 2/3, attained using just one of the two cheaper phases.
    directions=((F(1),F(-1),F(0)),(F(1),F(0),F(-1)))
    proportions=(F(1,3),)*3
    matrix=((F(4),F(0),F(0)),(F(0),F(2),F(0)),(F(0),F(0),F(2)))
    simplex=positivity_triangle(directions,proportions,((0,),(1,),(2,)))
    coeff=coefficients(matrix,directions)
    assert maximize_quadratic(coeff,simplex)==(F(4,5),(F(1,5),F(1,5)))
    for h in directions:
        d,t,_=optimize_ray(matrix,{}, {},h,F(1,2),1)
        assert (d,t)==(F(2,3),F(1,3))

    # A symmetric adverse off-diagonal kernel gives 2*max(0,s+t+s*t).
    sparse=((0,0,0),(0,0,1),(0,1,0))
    tables={(0,0,0):sparse,(0,0,2):sparse}
    envy={(0,0):F(1)}
    def penalty(x,y):
        return upper_margin(tables,envy,square_loss(weights(directions,(x,y))),1)
    mid=penalty(F(1,8),F(1,8))
    assert mid < (penalty(F(0),F(0))+penalty(F(1,4),F(1,4)))/2
    assert mid > (penalty(F(1,4),F(0))+penalty(F(0),F(1,4)))/2

    # A singular quadratic attains its interior value at a boundary point too.
    square=((F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(0),F(1)))
    assert maximize_quadratic((F(1,4),F(0),F(1),F(0),F(0)),square)[0]==F(1,16)
    print("Synthetic plane 4/5 beats both axes 2/3. The signed tail can have both curvatures.")


def run(check_order):
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    synthetic_controls()
    if check_order:
        recheck_envelopes()
        print("Pinned weighted order recurrence verified.")
    f,proportions=first_profile(CLASS)
    assert f==F(7,480)
    directions=tuple(center(raw,proportions) for raw in RAW_SCORES.values())
    assert len(directions)==2 and all(inner(proportions,g)==0 for g in directions)
    profiles=tuple(zip(*directions))
    groups=tuple(tuple(k for k,tag in enumerate(profiles) if tag==profile)
                 for profile in dict.fromkeys(profiles))
    polygon=positivity_triangle(directions,proportions,groups)
    assert polygon==((F(21,13),F(-21,26)),(F(-105,16),F(105,16)),(F(-105,64),F(0)))
    tables=kernel_tables(CLASS)
    prefix=prefix_matrix(tables)

    axes=[]
    for g in directions:
        for sign in (1,-1):
            direction=tuple(sign*x for x in g)
            res=optimize_ray(prefix,tables,TAIL_ENVELOPES,direction,1/(2*max(direction)),DIRECTED_SCALE)
            axes.append(res[:2])
    assert axes[1][0]==axes[3][0]==0 and axes[2][0]>axes[0][0]
    ray_drop,ray_step=axes[2]

    cone=((F(0),F(0)),(1/(2*max(directions[0])),F(0)),(F(0),1/(2*max(directions[1]))))
    coeff,_=fixed_branch(prefix,tables,directions,(F(0),ray_step))
    cone_max,cone_point=maximize_quadratic(coeff,cone)
    assert cone_point==(0,ray_step) and cone_max==ray_drop
    print("Best single-ray drop and nonnegative-cone optimum:",interval(ray_drop,ray_drop,15))

    seed=(F(-3,20),F(9,20))
    assert in_polygon(seed,polygon)
    coeff,types=fixed_branch(prefix,tables,directions,seed)
    h,j,a,b,c=coeff
    assert a>0 and a*c>b*b
    maximum,point=maximize_quadratic(coeff,polygon)
    assert point[0]<0<point[1] and maximum>0 and maximum>ray_drop
    assert inner((a,b),point)==h and inner((b,c),point)==j
    assert in_polygon(point,polygon) and min(weights(directions,point))>F(1,2)
    assert directed_drop(prefix,tables,directions,point)==maximum
    print("Active tail type choices:",types)
    print("Plane coefficients:",show_point(point))
    print("Global optimum of the directed square-drop certificate:",interval(maximum,maximum,15))

    score_weights=weights(directions,point)
    native_controls(tables,proportions,score_weights)
    assert inner(proportions,score_weights)==1
    mu_lo,mu_hi=lower_upper_mu()
    var=third_surplus(prefix,tables,tuple(inner(point,g) for g in profiles),proportions)
    assert var>max(third_surplus(prefix,tables,g,proportions) for g in directions)
    print("Lower third surplus at the same mixed score:",interval(var/(f*mu_hi),var/(f*mu_lo),15))
    cap=COARSE_CAP
    mix_increment=f*f*maximum/(cap*(cap-maximum))
    ray_increment=f*f*ray_drop/(cap*(cap-ray_drop))
    print("Mixed support increment on the full denominator:",interval(mix_increment*mu_lo**2,mix_increment*mu_hi**2,15))
    gain=mix_increment-ray_increment
    print("Extra over the single ray on the full denominator:",interval(gain*mu_lo**2,gain*mu_hi**2,15))
    floor=f*f/(cap-maximum)
    print("Improved support floor within the class:",interval(60*floor*mu_lo**2,60*floor*mu_hi**2,15))


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--recheck-order",action="store_true",help="Replay the pinned order-envelope arithmetic")
    run(parser.parse_args().recheck_order)
