from fractions import Fraction as F

RHO=[F(8,17)*d/5**eps for d in [F(1),F(1,10),F(1,20),F(1,40)] for eps in [0,1]]
QOLD=F(81565607,5000000000)
QNEW=F(31823253,2500000000)


def allocation_check(proposal,markers):
    p=[[F(v) for v in row] for row in proposal['allocation_mod8']]
    assert len(p)==8 and all(len(row)==8 and all(v>0 for v in row) for row in p)
    # Regenerate the actual low Gaussian kernel by counting all 64 pairs.
    counts=[0]*8
    for x in range(8):
        for y in range(8):counts[(x*x+y*y)%8]+=1
    nu=[F(n,8) for n in counts]
    assert nu==[1,2,2,0,1,2,0,0]
    def weighted_mass(sector,source,companion):
        j,eps=divmod(sector,2)
        low=8 if not j else 2**(j+3)
        # Build dyadic primitive kernel literally, then average its square.
        kernel=nu if not j else [F(int(n==low//4)-int(n==3*low//4)) for n in range(low)]
        mass=sum((sum(p[(n+source+t)%8][sector] for t in companion)/len(companion)
                  *kernel[n]**2 for n in range(low)),F())/low
        old_coefficient=F(5,2) if not j else F(4,low)
        return F(4,5)**eps*mass/old_coefficient
    gammas=[]
    for sources,companion in [([1,3],[1,5]),([1,5],[1,3])]:
        gammas.append([max(weighted_mass(i,s,companion) for s in sources) for i in range(8)])
    totals=[sum(row,F()) for row in gammas]
    assert max(totals)==F(3,4)
    worst=F();at=[]
    for row in markers['rows']:
        r=row['history'][2]
        value=sum((rho*F(en)/pi for rho,en,pi in zip(RHO,row['energies'],p[r])),F())
        if value>worst:worst=value;at=[row['history']]
        elif value==worst:at.append(row['history'])
    b=F(10**10)
    inflation=(b/(b-1))**6*(1+1/b)
    assert worst*inflation<QNEW**2
    return {'status':'own literal Gaussian masses and own Walsh energies certify the proposed actual-mod8 allocation',
            'gamma3':list(map(str,gammas[0])),'gamma5':list(map(str,gammas[1])),
            'Gamma3':str(totals[0]),'Gamma5':str(totals[1]),
            'C2':str(worst),'safe_factor':str(QNEW),'length_threshold_b':str(b),
            'length_parity_inflation':str(inflation),
            'strict_factor_squared_margin':str(QNEW**2-worst*inflation),
            'maximizing_histories':at}
