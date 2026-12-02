#include <gmpxx.h>
#include <iostream>
using Z = mpz_class;
struct Q { Z a,b; };

Q add(Q x,Q y) { return {x.a+y.a,x.b+y.b}; }
Q sub(Q x,Q y) { return {x.a-y.a,x.b-y.b}; }
Q mul(Q x,Q y) {
    return {x.a*y.a-49284*x.b*y.b,x.a*y.b+x.b*y.a-356*x.b*y.b};
}
Z norm(Q x) { return x.a*x.a-356*x.a*x.b+49284*x.b*x.b; }

Q D(unsigned n,Q t) {
    Q a{2,0},b=t;
    for (int j=31;j>=0;--j) {
        Q z=sub(mul(a,b),t);
        if ((n>>j)&1) { a=z; b=sub(mul(b,b),{2,0}); }
        else { a=sub(mul(a,a),{2,0}); b=z; }
    }
    return a;
}
Q fr(Q x,Q y,Q z) {
    return sub(add(add(mul(x,x),mul(y,y)),mul(z,z)),
               add(mul(mul(x,y),z),{4,0}));
}

int main() {
    Z d("124886984013317879722942091957552664314968475245668489273114216888918528554656899355011818276602946376280616697887180395725447156606173982191752267237061348865154705901088575912436309035881247710157288528519555618133335557671877");
    Z e=15*Z(600836544)*d;
    Q H=D(576,{38,0});
    H.a=-H.a;
    Q X=D(13,H),Y=D(975,{0,1}),W=D(143,{-356,-1});
    Q L=fr(X,Y,W), F=fr(D(3,X),D(3,Y),D(3,W));
    Q n=mul(F,{L.a-356*L.b,-L.b});
    Z N=norm(L);
    if (N==0 || n.a%N!=0 || n.b%N!=0) return 2;
    Q C{n.a/N,n.b/N}, check=mul(L,C);
    if (check.a!=F.a || check.b!=F.b) return 2;
    for (Q f : {L,C}) {
        Z M=norm(f),a=2,b=38,z;
        for (long j=mpz_sizeinbase(e.get_mpz_t(),2)-1;j>=0;--j) {
            z=(a*b-38)%M;
            if (mpz_tstbit(e.get_mpz_t(),j)) { a=z; b=(b*b-2)%M; }
            else { a=(a*a-2)%M; b=z; }
        }
        --a;
        mpz_gcd(z.get_mpz_t(),M.get_mpz_t(),a.get_mpz_t());
        std::cout << mpz_sizeinbase(M.get_mpz_t(),2) << ' ' << z << '\n';
        if (z!=1) return 1;
    }
}
