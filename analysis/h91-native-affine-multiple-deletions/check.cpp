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
    if(!(std::cin>>d>>g) || g!=600836544 || d<=0 || d%(29*37)!=0) return 1;
    for(int h:{1,29,37}) for(int m:{5,25}) {
        Z C=scalar(h==1?3456:1728*h,0);
        if(h!=1) C=-C;
        P X=D(3*h*m*(h==37?4:1),P{0,1},cn(2),mul,sub);
        P Y=D(33*h*(h==1?1:2),P{-356,-1},cn(2),mul,sub);
        P a=mul(X,Y), b=sub(add(mul(X,X),mul(Y,Y)),cn(4));
        for(int j=1;j<=(h==1?2:1);++j) {
            P f=add(sub(cn(C*C),mul(cn(C),a)),b);
            if(j==2) {
                P L=sub(cn(C*C-3),b), B=add(cn(C),a);
                f=add(add(mul(L,L),mul(mul(a,L),B)),mul(b,mul(B,B)));
            }
            Z N=f[0]*f[0]-356*f[0]*f[1]+49284*f[1]*f[1];
            if(N<=0) return 2;
            Z v=scalar(15*g*d,N)-1,u;
            mpz_gcd(u.get_mpz_t(),N.get_mpz_t(),v.get_mpz_t());
            std::cout<<h<<" "<<m<<" "<<j<<" "<<mpz_sizeinbase(N.get_mpz_t(),2)
                     <<" "<<u<<std::endl;
            if(u!=1) return 3;
        }
    }
}
