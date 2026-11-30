#include <cassert>
#include <chrono>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <vector>

using U = uint64_t;
using Z = mpz_class;
using Words = std::vector<U>;
static_assert(sizeof(unsigned long) >= 8);

Z pw(unsigned a, unsigned h) {
    Z z;
    mpz_ui_pow_ui(z.get_mpz_t(), a, h);
    return z;
}
unsigned mod(const Z& z, unsigned q) {
    return mpz_fdiv_ui(z.get_mpz_t(), q);
}

Words gate(const Z& A, const Z& L, const Z& M, unsigned q) {
    std::vector<bool> squares(q), ok(q);
    for (unsigned j=0; j<q; ++j) squares[U(j)*j%q] = true;
    unsigned a=mod(A,q), b=mod(L,q), c=mod(-M,q);
    for (unsigned j=0; j<q; ++j)
        ok[j] = squares[(a+U(b)*j+U(c)*j*j)%q];

    Words result(q/std::gcd(q,64u));
    for (U i=0; i<result.size(); ++i)
        for (unsigned j=0; j<64; ++j)
            if (ok[(64*i+j)%q]) result[i] |= U(1)<<j;
    return result;
}

Words group(const std::vector<Words>& gates, unsigned lo, unsigned hi) {
    U len=1;
    for (unsigned i=lo; i<hi; ++i)
        len=std::lcm(len,U(gates[i].size()));
    Words result(len,~U(0));
    for (unsigned i=lo; i<hi; ++i) {
        const auto& g=gates[i];
        for (U off=0; off<len; off+=g.size())
            for (U j=0; j<g.size(); ++j) result[off+j] &= g[j];
    }
    return result;
}

std::vector<U> scan(const Z& n, const Z& M, const Z& r,
                    U W, int mode, const char* name) {
    auto start=std::chrono::steady_clock::now();
    assert(W && r>0);
    Z A=n-r*r, L=-2*r, z, last=r+M*(W-1);
    assert(A%M==0 && last*last<=n);
    A/=M;

    std::vector<Words> gates;
    for (unsigned q:{256,81,125,13,17,19,23,7,11,29,31,37,41,43,47,53,59,61})
        gates.push_back(gate(A,L,M,q));

    U tests=0, reach=0, words=(W+63)/64;
    std::vector<U> hits;
    auto finish=[&](U w,U mask) {
        U left=64*w;
        if (W-left<64) mask &= (U(1)<<(W-left))-1;
        while (mask) {
            unsigned long t=left+__builtin_ctzll(mask);
            mask &= mask-1;
            ++tests;
            z=(L-M*t)*t+A;
            if (mpz_perfect_square_p(z.get_mpz_t())) hits.push_back(t);
        }
    };

    if (mode) {
        auto a=group(gates,0,3), b=group(gates,3,7), c=group(gates,7,9),
             d=group(gates,9,12), e=group(gates,12,15), f=group(gates,15,18);
        assert(a.size()==40500 && b.size()==96577 && c.size()==77
               && d.size()==33263 && e.size()==82861 && f.size()==190747);
        if (mode==2) {
            for (U w=0; w<words; ++w)
                finish(w,a[w%40500]&b[w%96577]&c[w%77]
                         &d[w%33263]&e[w%82861]&f[w%190747]);
        } else {
            for (U w=0; w<words; ++w) {
                U mask=a[w%40500]&b[w%96577];
                if (!mask || !(mask&=c[w%77])) continue;
                ++reach;
                if (!(mask&=d[w%33263]) || !(mask&=e[w%82861])
                    || !(mask&=f[w%190747])) continue;
                finish(w,mask);
            }
        }
    } else {
        std::vector<U> pos(gates.size());
        for (U w=0; w<words; ++w) {
            U mask=~U(0);
            for (unsigned i=0; i<gates.size(); ++i) {
                mask &= gates[i][pos[i]];
                if (++pos[i]==gates[i].size()) pos[i]=0;
            }
            finish(w,mask);
        }
    }

    std::cout << name << " " << W << " " << tests << " " << hits.size()
              << " " << reach << " "
              << std::chrono::duration<double>(
                     std::chrono::steady_clock::now()-start).count()
              << std::endl;
    return hits;
}

int main(int argc,char** argv) {
    Z N=pw(3,540)+pw(5,270)+7986363-pw(3,113)-pw(5,200);
    assert(N%(441UL*39929)==0);
    Z C=N/(441UL*39929);
    assert(mpz_sizeinbase(C.get_mpz_t(),2)==832);
    Z n=39929*C, M=pw(5,166), r=1, m=5;
    assert(mod(n,5)==1);
    while (m<M) {
        Z v=n-r*r;
        assert(v%m==0);
        r+=m*(3*mod(v/m,5)%5);
        m*=5;
    }
    assert((n-r*r)%M==0);

    if (argc==1) {
        auto a=scan(n,M,r,1ULL<<31,0,"baseline");
        auto b=scan(n,M,r,1ULL<<31,2,"group_all");
        auto c=scan(n,M,r,1ULL<<31,1,"group_early");
        assert(a==b && b==c && a.empty());

        // 改变 n 构造同尺度正控，第二坐标的 5-赋值恰为 83。
        Z x=r+110*M, y=sqrt((n-x*x)/M);
        if (mod(y,5)==0) ++y;
        Z np=x*x+M*y*y;
        assert(np!=n && mod(y,5));
        auto p=scan(np,M,r,1ULL<<22,1,"positive");
        assert(p==std::vector<U>{110});
    } else {
        assert(argc==2 && (argv[1][0]=='0'||argv[1][0]=='1') && !argv[1][1]);
        Z root=argv[1][0]=='0' ? r : Z(M-r);
        Z R=sqrt(n), W=(R-root)/M+1;
        assert(mpz_fits_ulong_p(W.get_mpz_t()));
        assert(root+M*(W-1)<=R && root+M*W>R);
        std::cout << "root " << argv[1] << " " << root << std::endl;
        auto hits=scan(n,M,root,W.get_ui(),1,argv[1]);
        for (U t:hits) std::cout << "hit " << t << "\n";
        assert(hits.empty());
    }
}
