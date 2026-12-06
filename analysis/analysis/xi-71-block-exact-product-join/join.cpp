#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <unordered_set>
#include <vector>

using U = uint64_t;
struct Term { U value, inverse, code; };
struct Atom { int start, cap, shift; U r, ri; };
U mod;

U mul(U x, U y) { return (__uint128_t)x * y % mod; }

void make(const std::vector<Atom>& atoms, unsigned i, int budget,
          Term x, std::vector<Term>& out) {
    if (i == atoms.size()) {
        out.push_back(x);
        return;
    }
    const auto& a = atoms[i];
    for (int e = 0; e <= a.cap; ++e) {
        int cost = e > a.start ? e - a.start : a.start - e;
        if (cost <= budget)
            make(atoms, i + 1, budget - cost,
                 {x.value, x.inverse, x.code | (U(e) << a.shift)}, out);
        x.value = mul(x.value, a.r);
        x.inverse = mul(x.inverse, a.ri);
    }
}

int main() {
    int cap, branches;
    U q;
    if (!(std::cin >> mod >> q >> cap >> branches) || !q || mod % q)
        return 1;
    std::vector<Term> sides[2];
    for (auto& v : sides) {
        int n, shift = 0;
        std::cin >> n;
        std::vector<Atom> atoms(n);
        for (auto& a : atoms) {
            std::cin >> a.start >> a.cap >> a.r >> a.ri;
            a.shift = shift;
            shift += a.cap == 2 ? 2 : 1;
        }
        if (shift > 64) return 2;
        make(atoms, 0, cap, {1, 1, 0}, v);
    }

    const auto& right = sides[1];
    std::vector<int> head, next;
    std::unordered_multimap<U, int> sparse;
    bool dense = q <= 6000000;
    if (dense) {
        head.assign(q, -1);
        next.resize(right.size());
        for (int i = 0; i < (int)right.size(); ++i) {
            U r = right[i].value % q;
            next[i] = head[r];
            head[r] = i;
        }
        for (auto& x : sides[0]) x.inverse %= q;
    } else {
        sparse.reserve(right.size());
        for (int i = 0; i < (int)right.size(); ++i)
            sparse.emplace(right[i].value % q, i);
    }

    U keys = 0, probes = 0, pairs = 0, hits = 0;
    for (int b = 0; b < branches; ++b) {
        int n;
        std::cin >> n;
        keys += n;
        std::unordered_set<U> targets, projected;
        for (int j = 0; j < n; ++j) {
            U r;
            std::cin >> r;
            targets.insert(r);
            projected.insert(r % q);
        }
        probes += projected.size() * sides[0].size();
        for (U r : projected) for (auto x : sides[0]) {
            auto check = [&](int i) {
                ++pairs;
                if (!targets.count(mul(x.value, right[i].value))) return;
                ++hits;
                std::cout << b << ' ' << x.code << ' ' << right[i].code << '\n';
            };
            if (dense) {
                for (int i = head[r * x.inverse % q]; i != -1; i = next[i])
                    check(i);
            } else {
                U y = (__uint128_t)r * (x.inverse % q) % q;
                auto [lo, hi] = sparse.equal_range(y);
                for (; lo != hi; ++lo) check(lo->second);
            }
        }
    }
    std::cout << "counts " << sides[0].size() << ' ' << right.size() << ' '
              << keys << ' ' << hits << ' ' << probes << ' ' << pairs << '\n';
}
