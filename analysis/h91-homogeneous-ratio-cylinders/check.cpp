#include <array>
#include <iostream>
#include <gmpxx.h>

using Z = mpz_class;
using P = std::array<Z,2>;
P cn(Z a) { return {a,0}; }
P add(P a,P b) { return {a[0]+b[0],a[1]+b[1]}; }
P sub(P a,P b) { return {a[0]-b[0],a[1]-b[1]}; }
P mul(P a,P b) {
    return {a[0]*b[0]-49284*a[1]*b[1],
            a[0]*b[1]+a[1]*b[0]-356*a[1]*b[1]};
}
template<class T,class M,class S>
T D(Z n,T t,T two,M m,S s) {
    T u=two,v=t;
    for(char bit:n.get_str(2)) {
        T mid=s(m(u,v),t);
        if(bit=='1') { u=mid; v=s(m(v,v),two); }
        else { u=s(m(u,u),two); v=mid; }
    }
    return u;
}
Z scalar(Z n,Z mod) {
    return D(n,Z(38),Z(2),
        [&](Z a,Z b)->Z { a*=b; if(mod!=0) a%=mod; return a; },
        [](Z a,Z b)->Z { return a-b; });
}
int main() {
    Z d,g;
    if(!(std::cin>>d>>g) || g!=600836544 || d<=0 || d%221!=0)
        return 1;
    for(int m:{5,25}) for(int a:{1,2}) {
        int b=3-a;
        P X=D(3*221*m*a,P{0,1},cn(2),mul,sub);
        P Y=D(33*221*b,P{-356,-1},cn(2),mul,sub);
        P F=sub(add(add(mul(X,X),mul(X,Y)),mul(Y,Y)),cn(3));
        Z N=F[0]*F[0]-356*F[0]*F[1]+49284*F[1]*F[1];
        if(N<=0 || mpz_sizeinbase(N.get_mpz_t(),2)>1048576) return 2;
        Z v=scalar(15*g*d,N)-1,r;
        mpz_gcd(r.get_mpz_t(),N.get_mpz_t(),v.get_mpz_t());
        std::cout<<m<<" "<<a<<" "<<b<<" "<<mpz_sizeinbase(N.get_mpz_t(),2)
                 <<" "<<r<<"\n";
        if(r!=1) return 3;
    }
}

