#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <gmpxx.h>
using Z = mpz_class;

Z power5(unsigned n) {
    Z r;
    mpz_ui_pow_ui(r.get_mpz_t(), 5, n);
    return r;
}
Z mod(const Z& a, const Z& m) {
    Z r;
    mpz_mod(r.get_mpz_t(), a.get_mpz_t(), m.get_mpz_t());
    return r;
}
Z inv(const Z& a, const Z& m) {
    Z r;
    int ok = mpz_invert(r.get_mpz_t(), a.get_mpz_t(), m.get_mpz_t());
    assert(ok);
    return r;
}
Z p3(const Z& e, const Z& m) {
    Z a = 3, r;
    mpz_powm(r.get_mpz_t(), a.get_mpz_t(), e.get_mpz_t(), m.get_mpz_t());
    return r;
}
Z nearest(const Z& a, const Z& b) {
    Z r, n = 2*a+b, d = 2*b;
    mpz_fdiv_q(r.get_mpz_t(), n.get_mpz_t(), d.get_mpz_t());
    return r;
}
struct G { Z a,b; };
G operator+(const G& x,const G& y) { return {x.a+y.a,x.b+y.b}; }
G operator-(const G& x,const G& y) { return {x.a-y.a,x.b-y.b}; }
G operator*(const G& x,const G& y) {
    return {x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a};
}
G conj(const G& x) { return {x.a,-x.b}; }
Z norm(const G& x) { return x.a*x.a+x.b*x.b; }
G gp(G x,unsigned n) {
    G r{1,0};
    while(n) {
        if(n&1) r=r*x;
        x=x*x;
        n/=2;
    }
    return r;
}
int main() {
    Z E("20186395111860173428050"), U(696150);
    Z K=E-U*(Z(127)*103*131*151+1)/2;
    constexpr unsigned depth=40000;
    Z m=power5(depth), root=2;
    for(unsigned j=1;j<depth;) {
        j=std::min(2*j,depth);
        Z p=power5(j);
        root=mod(root-(root*root+1)*inv(2*root,p),p);
    }
    assert(mod(root*root+1,m)==0);
    // All three original 5-powers in the differences vanish mod m.
    Z delta2=mod(p3(E,m)-p3(K,m),m);
    Z delta1=mod(p3(E,m)-p3(K+U,m),m);
    assert(delta1%3125==625 && delta2%5==3);
    Z Q=mod(delta1*inv(delta2,m),m);

    using Row=std::array<G,2>;
    Row a{gp({2,-1},depth),G{0,0}}, b{G{Q,0},G{1,0}};
    Z A=norm(a[0])+norm(a[1]);
    long swaps=0;
    while(true) {
        G h=b[0]*conj(a[0])+b[1]*conj(a[1]);
        G u{nearest(h.a,A),nearest(h.b,A)};
        for(int j=0;j<2;++j) b[j]=b[j]-u*a[j];
        Z len=norm(b[0])+norm(b[1]);
        if(len>=A) break;
        std::swap(a,b);
        A=len;
        ++swaps;
    }
    auto ev=[&](const G& z)->Z { return mod(z.a+root*z.b,m); };
    assert(mod(ev(a[0])-Q*ev(a[1]),m)==0);
    assert(mod(ev(b[0])-Q*ev(b[1]),m)==0);
    assert(norm(a[0]*b[1]-a[1]*b[0])==m);
    Z box=Z(1)<<37966;
    assert(A>box && m>box*A);
    Z perp=m/A;
    std::cout << "BASIS";
    for (const auto& row : std::array<Row,2>{a,b})
        for (const auto& v : row)
            std::cout << " " << v.a.get_str(16) << " " << v.b.get_str(16);
    std::cout << "\n";

    std::cout << mpz_sizeinbase(A.get_mpz_t(),2) << " "
              << mpz_sizeinbase(perp.get_mpz_t(),2)
              << " PASS " << swaps << "\n";
}

