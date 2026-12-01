#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <tuple>
#include <vector>

using U = uint64_t;
using S = int64_t;
struct Atom { int e; U r, ri; S l, h; };
struct State { U r, code; S l, h; };
U mod;

U mul(U a, U b) { return (__uint128_t)a * b % mod; }

void enumerate(const std::vector<Atom>& a, size_t i, State x,
               std::vector<State>& out, bool inverse) {
    if (i == a.size()) {
        out.push_back(x);
        return;
    }
    auto q = a[i];
    U r = inverse ? q.ri : q.r;
    x.code *= q.e + 1;
    for (int k = 0; k <= q.e; ++k) {
        enumerate(a, i+1, x, out, inverse);
        x.r = mul(x.r, r);
        ++x.code;
        x.l += q.l;
        x.h += q.h;
    }
}

int main() {
    int n;
    S low, high, width = 0;
    if (!(std::cin >> mod >> low >> high >> n)) return 1;
    std::vector<U> targets(n);
    for (auto& x : targets) std::cin >> x;
    std::vector<State> sides[2];
    for (int side = 0; side != 2; ++side) {
        std::cin >> n;
        std::vector<Atom> a(n);
        U count = 1;
        for (auto& q : a) {
            std::cin >> q.e >> q.r >> q.ri >> q.l >> q.h;
            if (side) width += q.e * (q.h - q.l);
            count *= q.e + 1;
        }
        sides[side].reserve(count);
        enumerate(a, 0, {1,0,0,0}, sides[side], side == 0);
    }
    auto &L = sides[0], &R = sides[1];
    auto by = [](State a, State b) {
        return std::tie(a.r, a.l) < std::tie(b.r, b.l);
    };
    std::sort(R.begin(), R.end(), by);
    constexpr unsigned buckets = 1u << 21;
    const U step = (mod + buckets - 1) / buckets;
    std::vector<unsigned> offset(buckets+1);
    assert(R.size() < (1ULL << 32));
    size_t j = 0;
    for (unsigned b = 0; b <= buckets; ++b) {
        while (j < R.size() && R[j].r < step*b) ++j;
        offset[b] = j;
    }
    U hits = 0;
    for (auto x : L) for (U target : targets) {
        U v = mul(x.r, target);
        auto begin = R.begin() + offset[v/step];
        auto end = R.begin() + offset[v/step+1];
        auto i = std::lower_bound(begin, end,
            State{v,0,low-x.h-width,0}, by);
        for (; i != end && i->r == v && i->l <= high-x.l; ++i) {
            if (i->h+x.h < low) continue;
            ++hits;
            std::cout << x.code << ' ' << i->code << '\n';
        }
    }
    std::cerr << L.size() << ' ' << R.size() << ' ' << hits << '\n';
}
