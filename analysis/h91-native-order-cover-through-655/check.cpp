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
int main(int argc,char **argv) {
    if(argc!=3) return 1;
    int m=std::stoi(argv[1]),u=std::stoi(argv[2]);
    if((m!=5 && m!=25) || (u!=1 && u!=2 && u!=4)) return 1;
    Z d,g;
    if(!(std::cin>>d>>g) || g!=600836544 || d<=0) return 1;
    int h,e,count=0;
    while(std::cin>>h>>e) {
        if(h<1 || h>655 || d%h!=0) return 2;
        P F=sub(D(u*m*h,P{0,1},cn(2),mul,sub),
                D(11*h,P{-356,-1},cn(2),mul,sub));
        Z N=F[0]*F[0]-356*F[0]*F[1]+49284*F[1]*F[1];
        if(N<=0) return 2;
        Z r=scalar(15*g*d,N)-1, result;
        mpz_gcd(result.get_mpz_t(),N.get_mpz_t(),r.get_mpz_t());
        std::cout<<h<<" "<<e<<" "<<mpz_sizeinbase(N.get_mpz_t(),2)
                 <<" "<<result<<"\n";
        if(result!=1) return 3;
        ++count;
    }
    return count==63 ? 0 : 4;
}
