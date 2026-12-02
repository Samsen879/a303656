// Independent linear trace recurrence and quadratic Pell residue for Wave 301.
#include <cassert>
#include <gmpxx.h>
#include <iostream>

using Z = mpz_class;
struct Pair { Z first, second; };

int main(int argc, char** argv) {
    assert(argc == 3);
    const Z e(argv[1]), s(argv[2]);
    Z g;
    mpz_gcd(g.get_mpz_t(), e.get_mpz_t(), s.get_mpz_t());
    const unsigned m = 13 * 4259;
    assert(g == 600836544ul && s % (657 * m * g) == 0);
    const Z tr = 7518364, nm("119702367086724");
    Pair prev{2, 0}, cur{0, 1};
    for (unsigned j = 1; j < m; ++j) {
        Pair next{-nm * cur.second - prev.first,
                  cur.first + tr * cur.second - prev.second};
        prev = std::move(cur);
        cur = std::move(next);
    }
    ++cur.first;
    Z N = cur.first * (cur.first + tr * cur.second) + nm * cur.second * cur.second;
    assert(mpz_sizeinbase(N.get_mpz_t(), 2) == 2589318);

    auto reduce = [&N](Z a) -> Z {
        mpz_mod(a.get_mpz_t(), a.get_mpz_t(), N.get_mpz_t());
        return a;
    };
    auto mul = [&reduce](const Pair& x, const Pair& y) -> Pair {
        return {reduce(x.first*y.first+250*x.second*y.second),
                reduce(x.first*y.second+x.second*y.first)};
    };
    const Z x=39480499, y=2496966;
    assert(x*x-250*y*y==1);
    Pair base{2*x*x-1, 2*x*y}, acc{1,0};
    for (Z j = 3*g*m; j > 0; j >>= 1) {
        if (mpz_odd_p(j.get_mpz_t())) acc=mul(acc,base);
        base=mul(base,base);
    }
    Z residue = reduce(2*acc.first+1), d, u, v;
    mpz_gcdext(d.get_mpz_t(),u.get_mpz_t(),v.get_mpz_t(),N.get_mpz_t(),residue.get_mpz_t());
    assert(d==1 && u*N+v*residue==1);
    std::cout << "independent Pell/linear recurrence 2589318 1\n";
}
