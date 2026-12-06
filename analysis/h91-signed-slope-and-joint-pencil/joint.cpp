#include <gmpxx.h>
#include <iostream>
#include <string>

using Z = mpz_class;
struct Q { Z a,b; };
Q add(Q x,Q y) { return {x.a+y.a,x.b+y.b}; }
Q sub(Q x,Q y) { return {x.a-y.a,x.b-y.b}; }
Q mul(Q x,Q y) {
    return {x.a*y.a-49284*x.b*y.b,x.a*y.b+x.b*y.a-356*x.b*y.b};
}
Z norm(Q x) { return x.a*x.a-356*x.a*x.b+49284*x.b*x.b; }
Z gc(Z a,Z b) {
    Z z;
    mpz_gcd(z.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    return z;
}
Q D(unsigned n,Q a) {
    Q x{2,0}, y=a;
    int b=31;
    while (b>0 && !((n>>b)&1)) --b;
    for (;b>=0;--b) {
        Q t=sub(mul(x,y),a);
        if ((n>>b)&1) {x=t;y=sub(mul(y,y),Q{2,0});}
        else {x=sub(mul(x,x),Q{2,0});y=t;}
    }
    return x;
}
Z signed_residue(Z d,Z g,Z m) {
    if (m==1) return 0;
    Z a=2,b=38,t,n=15*g*d;
    for (long i=mpz_sizeinbase(n.get_mpz_t(),2)-1;i>=0;--i) {
        t=(a*b-38)%m;
        if (mpz_tstbit(n.get_mpz_t(),i)) {a=t;b=(b*b-2)%m;}
        else {a=(a*a-2)%m;b=t;}
    }
    return a-1;
}
Q fricke(Q x,Q y,Q z) {
    return sub(add(add(mul(x,x),mul(y,y)),mul(z,z)),add(mul(mul(x,y),z),{4,0}));
}
int main(int argc,char** argv) {
    Z d,g;
    if (!(std::cin>>d>>g)) return 2;
    if (argc>1 && std::string(argv[1])=="slope") {
        for (unsigned m : {5u,25u}) {
            Q X=D(221*5*m,{0,1}), Y=D(221*13*11,{-356,-1});
            const Q factors[]={sub(X,Y),sub(add(add(mul(X,X),mul(X,Y)),mul(Y,Y)),{3,0})};
            for (int j=0; j<2; ++j) {
                Z n=norm(factors[j]);
                Z hit=gc(n,signed_residue(d,g,abs(n)));
                std::cout<<m<<" slope constituent "<<j<<" bits "<<mpz_sizeinbase(n.get_mpz_t(),2)
                         <<" signed "<<hit<<std::endl;
                if (hit!=1) return 1;
            }
        }
        return 0;
    }
    const unsigned h1=221,h2=221;
    Q H=D(576,{38,0});
    H.a=-H.a;
    for (unsigned m : {5u,25u}) {
        Q P{1,0},Q0{1,0};
        const Q X=D(h1*m,{0,1}),Y=D(11*h1,{-356,-1});
        const Q U=D(h2*m,{0,1}),W=D(22*h2,{-356,-1});
        for (unsigned r : {2u,5u,8u}) P=mul(P,fricke(D(h1*r,H),X,Y));
        for (unsigned t : {3u,6u,9u}) Q0=mul(Q0,fricke(D(h2*t,H),U,W));
        Z nP=norm(P),nQ=norm(Q0),nMix=norm(add(P,Q0))-nP-nQ;
        Z unsignedCap=gc(nP,nQ), C=gc(unsignedCap,nMix);
        Z joint=gc(C,signed_residue(d,g,C));
        std::cout<<m<<" norm bits "<<mpz_sizeinbase(nP.get_mpz_t(),2)
                 <<" "<<mpz_sizeinbase(nQ.get_mpz_t(),2)
                 <<" independent "<<unsignedCap
                 <<" pencil "<<C<<" signed "<<joint<<std::endl;
        if (joint!=1) return 1;
    }
}
