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
    if(!(std::cin>>d>>g) || g!=600836544 || d<=0 || d%(793*799)!=0)
        return 1;
    Z C=-scalar(1728,0);
    for(int m:{5,25}) for(int s:{793,799}) {
        P X=D(18*m,P{0,1},cn(2),mul,sub);
        P Y=D(33*s,P{-356,-1},cn(2),mul,sub);
        P F=add(sub(cn(C*C),mul(cn(C),mul(X,Y))),
                sub(add(mul(X,X),mul(Y,Y)),cn(4)));
        Z N=F[0]*F[0]-356*F[0]*F[1]+49284*F[1]*F[1];
        if(N<=0) return 2;
        Z v=scalar(15*g*d,N)-1,z;
        mpz_gcd(z.get_mpz_t(),N.get_mpz_t(),v.get_mpz_t());
        std::cout<<m<<" "<<s<<" "<<mpz_sizeinbase(N.get_mpz_t(),2)
                 <<" "<<z<<"\n";
        if(z!=1) return 3;
    }
}
