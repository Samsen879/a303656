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
    if(!(std::cin>>d>>g) || g!=600836544 || d<=0 || d%13!=0) return 1;
    Z C=-scalar(1728*13,0);
    P Y=D(33*13,P{-356,-1},cn(2),mul,sub);
    for(int m:{5,25}) for(int u:{1,2,4}) {
        P X=D(3*13*u*m,P{0,1},cn(2),mul,sub);
        P xy=mul(X,Y),Q=sub(add(mul(X,X),mul(Y,Y)),cn(4));
        P L=sub(cn(C*C-3),Q),B=add(cn(C),xy);
        P F=add(add(mul(L,L),mul(mul(xy,L),B)),mul(Q,mul(B,B)));
        Z N=F[0]*F[0]-356*F[0]*F[1]+49284*F[1]*F[1];
        if(N<=0 || mpz_sizeinbase(N.get_mpz_t(),2)!=942936) return 2;
        Z r=scalar(15*g*d,N)-1,a;
        mpz_gcd(a.get_mpz_t(),N.get_mpz_t(),r.get_mpz_t());
        std::cout<<m<<" "<<u<<" "<<a<<"\n";
        if(a!=1) return 3;
    }
}
