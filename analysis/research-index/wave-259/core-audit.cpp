#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

constexpr int sieve_end = 1'000'000;
constexpr int core_end = 1 << 29;
constexpr std::uint64_t scale = 1'000'000'000'000;
std::vector<int> inert;
std::array<std::uint64_t, 30> counts{}, weights{};

void enumerate(int odd, std::size_t next) {
    for (int ternary : {1, 3, 9, 27}) {
        if (odd > core_end / ternary) break;
        for (int dyadic : {1, 4, 8}) {
            const int basic = odd * ternary;
            if (basic > core_end / dyadic) break;
            const auto core = static_cast<unsigned>(basic * dyadic);
            const auto bucket = std::bit_width(core - 1);
            counts[bucket] += 1;
            weights[bucket] += scale * (dyadic == 1 ? 1 : 4) / core;
        }
    }
    const int limit = core_end / odd;
    for (auto i = next; i < inert.size() && inert[i] <= limit; ++i) {
        enumerate(odd * inert[i], i + 1);
    }
}

int main() {
    // Euler's linear sieve. Expand dyadic and triadic factors only after
    // generating a squarefree odd part, once for the whole core universe.
    std::vector<int> least(sieve_end + 1);
    std::vector<int> primes;
    for (int x = 2; x <= sieve_end; ++x) {
        if (!least[x]) {
            least[x] = x;
            primes.push_back(x);
            if (x >= 7 && x % 4 == 3) inert.push_back(x);
        }
        for (int p : primes) {
            if (p > least[x] || p > sieve_end / x) break;
            least[p * x] = p;
        }
    }
    enumerate(1, 0);
    for (std::size_t j = 0; j < counts.size(); ++j) {
        std::cout << j << ' ' << counts[j] << ' ' << weights[j] << '\n';
    }
}
