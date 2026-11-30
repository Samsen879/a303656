#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <vector>

using U = uint64_t;
using Z = mpz_class;
static_assert(sizeof(unsigned long) >= 8);

Z power(unsigned a, unsigned e) {
    Z z;
    mpz_ui_pow_ui(z.get_mpz_t(), a, e);
    return z;
}

unsigned mod(const Z& z, unsigned q) {
    return mpz_fdiv_ui(z.get_mpz_t(), q);
}

struct Gate {
    unsigned pos = 0;
    std::vector<U> words;
    double density;
};

Gate make_gate(const Z& A, const Z& L, const Z& M, unsigned q) {
    std::vector<bool> square(q), allowed(q);
    for (unsigned i=0; i<q; ++i) square[(U(i)*i)%q] = true;
    unsigned a=mod(A,q), b=mod(L,q), c=mod(-M,q), count=0;
    for (unsigned t=0; t<q; ++t) {
        allowed[t] = square[(a+U(t)*b+U(t)*t*c)%q];
        count += allowed[t];
    }
    Gate g{0, std::vector<U>(q), double(count)/q};
    for (unsigned w=0; w<q; ++w)
        for (unsigned j=0; j<64; ++j)
            if (allowed[(64*w+j)%q]) g.words[w] |= U(1)<<j;
    return g;
}

std::vector<U> scan(const Z& n, const Z& M, const Z& r, U W,
                    const std::vector<unsigned>& moduli, const char* label) {
    auto start = std::chrono::steady_clock::now();
    Z A=n-r*r, L=-2*r, last=r+M*(W-1), value;
    assert(A%M==0 && last*last<=n);
    A /= M;

    std::vector<Gate> gates;
    for (unsigned q: moduli) gates.push_back(make_gate(A,L,M,q));
    std::sort(gates.begin(), gates.end(),
              [](auto& x, auto& y){return x.density<y.density;});

    U survivors=0;
    std::vector<U> hits;
    for (U left=0; left<W; left+=64) {
        U mask=~U(0);
        for (auto& g: gates) {
            mask &= g.words[g.pos];
            if (++g.pos==g.words.size()) g.pos=0;
        }
        unsigned len=std::min(U(64), W-left);
        if (len<64) mask &= (U(1)<<len)-1;
        while (mask) {
            auto t=(unsigned long)(left+__builtin_ctzll(mask));
            mask &= mask-1;
            ++survivors;
            value=(L-M*t)*t+A;
            if (mpz_perfect_square_p(value.get_mpz_t())) hits.push_back(t);
        }
    }
    std::cout << label << " " << W << " " << survivors << " "
              << hits.size() << " "
              << std::chrono::duration<double>(
                     std::chrono::steady_clock::now()-start).count()
              << "\n";
    return hits;
}

int main() {
    Z N=power(3,540)+power(5,270)+7986363-power(3,113)-power(5,200);
    assert(N%(441UL*39929)==0);
    Z C=N/(441UL*39929);
    assert(mpz_sizeinbase(C.get_mpz_t(),2)==832);
    Z n=39929*C, M=power(5,170), r=1, m=5;
    assert(mod(n,5)==1);
    while (m<M) {
        Z diff=n-r*r;
        assert(diff%m==0);
        r+=m*(3*mod(diff/m,5)%5);
        m*=5;
    }
    assert((n-r*r)%M==0);
    const std::vector<unsigned> base={81,125},
        panel={256,81,125,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61};

    auto a=scan(n,M,r,1<<22,base,"base");
    auto b=scan(n,M,r,1<<22,panel,"panel");
    assert(a.empty() && b.empty());

    Z x=r+110*M, y=sqrt((n-x*x)/M);
    if (mod(y,5)==0) ++y;
    Z positive=x*x+M*y*y;
    assert(positive!=n && mod(y,5));
    auto control=scan(positive,M,r,1<<22,panel,"positive");
    assert(control==std::vector<U>{110});

    Z R=sqrt(n);
    for (int h: {85,84}) {
        if (h==84) { M/=25; r%=M; }
        std::vector<Z> roots={r,M-r};
        for (const Z& root: roots) {
            Z width=(R-root)/M+1;
            assert(mpz_fits_ulong_p(width.get_mpz_t()));
            auto hits=scan(n,M,root,width.get_ui(),panel,
                           h==85 ? "literal85" : "literal84");
            assert(hits.empty());
        }
    }
}
