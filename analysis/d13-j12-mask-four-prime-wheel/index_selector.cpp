#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>

using U = std::uint64_t;

struct Gate {
    U prime;
    std::vector<unsigned char> allowed;
};

int main() {
    U length, step, starts_count, gate_count;
    if (!(std::cin >> length >> step >> starts_count >> gate_count) ||
        length == 0 || step == 0 || step > 1000000000 || gate_count > 16)
        return 2;

    std::vector<U> starts(starts_count);
    std::vector<unsigned char> seen(step, 0);
    for (U& start : starts) {
        if (!(std::cin >> start) || start >= length || seen[start % step])
            return 2;
        seen[start % step] = 1;
    }

    std::vector<Gate> gates;
    for (U g = 0; g < gate_count; ++g) {
        U p, n;
        if (!(std::cin >> p >> n) || p < 2 || p > 1000 || n > p)
            return 2;
        Gate gate{p, std::vector<unsigned char>(p, 0)};
        for (U r = 0; r < n; ++r) {
            U value;
            if (!(std::cin >> value) || value >= p || gate.allowed[value])
                return 2;
            gate.allowed[value] = 1;
        }
        gates.push_back(std::move(gate));
    }

    std::vector<U> hits;
    U visits = 0;
    for (U start : starts) {
        for (U x = start; x < length;) {
            if (visits == std::numeric_limits<U>::max())
                return 2;
            ++visits;
            bool passes = true;
            for (const Gate& gate : gates) {
                if (!gate.allowed[x % gate.prime]) {
                    passes = false;
                    break;
                }
            }
            if (passes) hits.push_back(x);
            if (length-x <= step) break;
            x += step;
        }
    }
    std::sort(hits.begin(), hits.end());
    std::cout << visits << ' ' << hits.size() << '\n';
    for (U hit : hits) std::cout << hit << '\n';
}
