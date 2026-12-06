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
    if(!(std::cin>>d>>g) || g!=600836544 || d<=0 || d%221!=0) return 1;
    Z C=scalar(6912,0);
    for(int m:{5,25}) for(int q:{13,17}) {
        int r=30-q,a=q+2*r,b=2*q-r;
        P X=D(3*a*m,P{0,1},cn(2),mul,sub);
        P Y=D(33*b,P{-356,-1},cn(2),mul,sub);
        P xy=mul(X,Y),Q=sub(add(mul(X,X),mul(Y,Y)),cn(4));
        for(int s:{1,-1}) {
            int k=s*(q-r);
            P F;
            if((a+b-k)%3==0) F=add(sub(cn(C*C),mul(cn(C),xy)),Q);
            else {
                P L=sub(cn(C*C-3),Q),B=add(cn(C),xy);
                F=add(add(mul(L,L),mul(mul(xy,L),B)),mul(Q,mul(B,B)));
            }
            Z N=F[0]*F[0]-356*F[0]*F[1]+49284*F[1]*F[1];
            if(N<=0) return 2;
            Z V=scalar(15*g*d,N)-1,z;
            mpz_gcd(z.get_mpz_t(),N.get_mpz_t(),V.get_mpz_t());
            std::cout<<m<<" "<<q<<" "<<s<<" "<<z<<"\n";
            if(z!=1) return 3;
        }
    }
}
