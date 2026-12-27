#include <array>
#include <cassert>
#include <iostream>
#include <vector>

int main() {
    for (int target : {87, 103}) {
        std::vector<int> norms;
        int hits3 = 0, hits7 = 0, demand = 0;
        for (int x = 1; x < target; x *= 3) {
            for (int y = 1; x + y < target; y *= 5) {
                bool selected = target == 87
                    ? ((x == 1 && (y == 1 || y == 5)) || (x == 9 && y == 1))
                    : (y == 1 && (x == 1 || x == 9 || x == 81));
                if (!selected) continue;
                int r = target - x - y;
                assert(r % 4 == 1 && r < 11 * 19);
                demand += r < 3 * 11 ? 2 : 1;
                for (int p : {3, 7}) {
                    int t = r, e = 0;
                    while (t % p == 0) { t /= p; ++e; }
                    (p == 3 ? hits3 : hits7) += e % 2;
                }
                for (int a = 0, b = r; a <= b; ++a) {
                    while (b >= a && a*a + b*b > r) --b;
                    if (a <= b && a*a + b*b == r) {
                        norms.push_back(r);
                        break;
                    }
                }
            }
        }
        if (target == 87) {
            assert((norms == std::vector<int>{85,81}));
            assert(hits3 == 0 && hits7 == 1 && demand == 3);
        } else {
            assert((norms == std::vector<int>{101}));
            assert(hits3 == 2 && hits7 == 1 && demand == 4);
        }
    }
    std::cout << "Independent C++ square and odd-valuation checks passed.\n";
}
