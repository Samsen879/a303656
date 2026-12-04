from math import gcd, lcm
def main():
    M = 216*13**2
    for b,t,v,phase in [(255727,146239,1,73),(401581,219085,2,181)]:
        w = lcm(b,M,5)
        target = 24*pow(t,-1,b)%b
        q = next(1+j*M for j in range(w//M) if (1+j*M)%b==target and (1+j*M)%5==v)
        c = (t*q-24)//b
        N = (t-q)**2+(b+c)**2
        assert gcd(q,w)==1 and 2*t>b and 5*t<3*b
        assert t*q-b*c==24 and c%M==1
        assert N%4==0 and N//4%216==phase
        assert (N//4)%13==0 and (N//4)%169!=0
        assert N%5==3 and ((t+q)**2+(b-c)**2)%5==4
    print("Both asymptotic CRT charts give the required alpha, v13 and nonvanishing at 5.")
if __name__ == "__main__":
    main()
