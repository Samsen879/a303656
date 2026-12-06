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
    Q a{2,0}, b=t;
    for (int j=31;j>=0;--j) {
        Q z=sub(mul(a,b),t);
        if ((n>>j)&1) { a=z; b=sub(mul(b,b),{2,0}); }
        else { a=sub(mul(a,a),{2,0}); b=z; }
    }
    return a;
}

int main() {
    Z d("124886984013317879722942091957552664314968475245668489273114216888918528554656899355011818276602946376280616697887180395725447156606173982191752267237061348865154705901088575912436309035881247710157288528519555618133335557671877");
    Z g=600836544, e=15*g*d;
    Q H=D(576,{38,0});
    H.a=-H.a;
    const unsigned rows[][3]={{3,1,2},{7,3,2},{1,1,6},{2,1,2}};
    for (unsigned m : {5u,25u}) for (auto &r : rows) {
        Q X=D(13*r[2],H), Y=D(13*m*r[0],{0,1});
        Q W=D(13*11*r[1],{-356,-1});
        Q F=sub(add(add(mul(X,X),mul(Y,Y)),mul(W,W)),
                add(mul(mul(X,Y),W),{4,0}));
        Z M=norm(F), a=2, b=38, z;
        for (long j=mpz_sizeinbase(e.get_mpz_t(),2)-1;j>=0;--j) {
            z=(a*b-38)%M;
            if (mpz_tstbit(e.get_mpz_t(),j)) { a=z; b=(b*b-2)%M; }
            else { a=(a*a-2)%M; b=z; }
        }
        --a;
        mpz_gcd(z.get_mpz_t(),M.get_mpz_t(),a.get_mpz_t());
        std::cout << m << ' ' << mpz_sizeinbase(M.get_mpz_t(),2)
                  << ' ' << z << '\n';
        if (z!=1) return 1;
    }
}
