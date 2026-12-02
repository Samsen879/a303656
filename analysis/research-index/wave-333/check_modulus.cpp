#include <gmpxx.h>

#include <cassert>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>

class Product {
public:
    void add(mpz_class factor) {
        std::size_t i = 0;
        while (i < bins.size() && bins[i] != 0) {
            factor *= bins[i];
            bins[i] = 0;
            ++i;
        }
        if (i == bins.size())
            bins.emplace_back(std::move(factor));
        else
            bins[i] = std::move(factor);
    }

    mpz_class finish() const {
        mpz_class out = 1;
        for (const auto& block : bins)
            if (block != 0)
                out *= block;
        return out;
    }

private:
    std::vector<mpz_class> bins;
};

mpz_class exact_div(const mpz_class& n, const mpz_class& d) {
    assert(mpz_divisible_p(n.get_mpz_t(),d.get_mpz_t()));
    mpz_class q;
    mpz_divexact(q.get_mpz_t(),n.get_mpz_t(),d.get_mpz_t());
    return q;
}

mpz_class common(const mpz_class& a, const mpz_class& b) {
    mpz_class g;
    mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    return g;
}

mpz_class join(const mpz_class& a, const mpz_class& b) {
    mpz_class q;
    mpz_lcm(q.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    return q;
}

std::size_t bits(const mpz_class& n) {
    return mpz_sizeinbase(n.get_mpz_t(),2);
}

mpz_class quotient_band(unsigned base, int top, int bottom) {
    std::vector<int> mu(top+1,1);
    std::vector<bool> seen(top+1);
    for (int p=2;p<=top;++p) {
        if (seen[p])
            continue;
        for (int n=p;n<=top;n+=p) {
            seen[n]=true;
            mu[n]=-mu[n];
        }
        if (p<=top/p)
            for (int n=p*p;n<=top;n+=p*p)
                mu[n]=0;
    }
    mu[0]=0;
    for (int n=2;n<=top;++n)
        mu[n]+=mu[n-1];
    Product pos,neg;
    mpz_class pow=1;
    for (int i=1;i<=top;++i) {
        pow*=base;
        const int count=mu[top/i]-mu[bottom/i];
        if (count==0)
            continue;
        mpz_class v=pow-1;
        mpz_pow_ui(v.get_mpz_t(),v.get_mpz_t(),count<0 ? -count : count);
        (count<0 ? neg : pos).add(std::move(v));
    }
    return exact_div(pos.finish(),neg.finish());
}

std::pair<mpz_class,mpz_class> prime_towers(unsigned z, unsigned t) {
    std::vector<bool> composite(t/2);
    for (unsigned p=3;p<=t/p;p+=2)
        if (!composite[p/2])
            for (unsigned n=p*p;n<t;n+=2*p)
                composite[n/2]=true;

    Product low,high;
    mpz_class a=z,b=t;
    unsigned acount=1,bcount=1;
    for (unsigned i=1;i<composite.size();++i) {
        if (composite[i])
            continue;
        const unsigned p=2*i+1;
        if (p<=z) {
            unsigned v=p;
            while (v<=z/p)
                v*=p;
            a*=v;
            if (++acount==256) {
                low.add(std::move(a));
                a=1;
                acount=0;
            }
        }
        unsigned v=p;
        while (v<=t/p)
            v*=p;
        b*=v;
        if (++bcount==256) {
            high.add(std::move(b));
            b=1;
            bcount=0;
        }
    }
    low.add(std::move(a));
    high.add(std::move(b));
    return {low.finish(),high.finish()};
}

mpz_class trim(mpz_class x, const mpz_class& support) {
    for (mpz_class overlap=common(x,support);overlap!=1;overlap=common(x,support))
        x=exact_div(x,overlap);
    return x;
}

int main() {
    const auto [qz,qt]=prime_towers(1u<<26,1u<<28);
    const auto r3=quotient_band(3,27225,0);
    const auto low5=quotient_band(5,9000,0);
    const auto band=quotient_band(5,10000,9000);
    const mpz_class r5=low5*band;
    const auto q3=join(qz,r3);
    const auto q=join(q3,r5);
    const auto r=trim(trim(trim(band,r3),low5),qt);
    const auto qp=exact_div(q,r);
    assert(common(qp,r)==1);
    for (const auto* keep : {&qz,&r3,&low5})
        assert(mpz_divisible_p(qp.get_mpz_t(),keep->get_mpz_t()));
    assert(common(q,qt)==common(qp,qt));
    assert(bits(qz)==96817986 && bits(qt)==387272489 && bits(r3)==357097712);
    assert(bits(r5)==70580784 && bits(q3)==453562528 && bits(q)==523994786);
    assert(bits(band)==13411390 && bits(r)==13395334 && bits(qp)<=510599453);
    std::cout << "exact bit lengths qz qt r3 r5 q3 Q: "
              << bits(qz) << ' ' << bits(qt) << ' ' << bits(r3) << ' '
              << bits(r5) << ' ' << bits(q3) << ' ' << bits(q) << '\n';
    std::cout << "exact stripping band removed Qprime: "
              << bits(band) << ' ' << bits(r) << ' ' << bits(qp) << '\n';
}
