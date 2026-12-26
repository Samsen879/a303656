// Replay from wall-20261223: python3 -I -B -S code/moments.py
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

static int power(std::int64_t x, int e, int p) {
    std::int64_t ans = 1;
    while (e) {
        if (e & 1) ans = ans * x % p;
        x = x * x % p;
        e >>= 1;
    }
    return int(ans);
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int p, h, g;
    while (std::cin >> p >> h >> g) {
        assert(p <= 2000000 && p % 4 == 3 && h > 0 && g > 0);
        assert((p-1) % (2*h) == 0 && (p-1) % (2*g) == 0);
        const int t = std::gcd(h, g), step = power(9, h/t, p);
        const int A = power(3, h, p), B = power(5, g, p);
        assert((A == 1 || A == p-1) && (B == 1 || B == p-1));
        std::vector<int> cls(p, -1), rep{0};
        cls[0] = 0;
        for (int i=1; i<p; ++i) {
            if (cls[i] != -1) continue;
            const int id = int(rep.size());
            rep.push_back(i);
            std::int64_t u = i;
            for (int j=0; j<t; ++j) {
                assert(cls[u] == -1);
                cls[u] = id;
                u = u * step % p;
            }
            assert(u == i);
        }
        assert(int(rep.size()-1)*t == p-1);
        std::vector<int> plus(rep.size()), minus(rep.size()), col(g);
        std::int64_t y = 1;
        for (int &b: col) {
            b = int(y);
            y = y * 25 % p;
        }
        assert(y == 1);
        std::int64_t x = 1;
        for (int a=0; a<h/t; ++a) {
            for (int b: col) {
                int s = int(x)+b, d = int(x)-b;
                ++plus[cls[s >= p ? s-p : s]];
                ++minus[cls[d < 0 ? d+p : d]];
            }
            x = x * 9 % p;
        }
        assert(x == step && plus[0] == 0 && minus[0] == 1);
        std::cout << p << ' ' << h << ' ' << g << ' ' << (A == 1 ? 1 : -1)
                  << ' ' << (B == 1 ? 1 : -1);
        for (const auto *v: {&plus, &minus}) {
            assert(std::accumulate(v->begin(), v->end(), 0LL) == std::int64_t(h/t)*g);
            const auto it = std::max_element(v->begin()+1, v->end());
            std::cout << ' ' << *it << ' ' << rep[it - v->begin()];
        }
        std::cout << '\n';
    }
    return 0;
}
