#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>

namespace {
constexpr int p_limit = 10'000'000;
constexpr int m_small_limit = 211;
constexpr int m_wide_limit = 2'000;
constexpr int k_wide_limit = 400;
constexpr int m_index2_limit = 100'000;

int mul(int a, int b, int p) {
    return static_cast<std::int64_t>(a) * b % p;
}

int power(int base, int exponent, int p) {
    int result = 1;
    while (exponent != 0) {
        if (exponent & 1) {
            result = mul(result, base, p);
        }
        base = mul(base, base, p);
        exponent /= 2;
    }
    return result;
}

std::vector<int> sieve(int limit) {
    std::vector<bool> prime(limit + 1, true);
    for (int i = 2; i * i <= limit; ++i) {
        if (prime[i]) {
            for (int j = i * i; j <= limit; j += i) {
                prime[j] = false;
            }
        }
    }
    std::vector<int> primes;
    for (int i = 2; i <= limit; ++i) {
        if (prime[i]) {
            primes.push_back(i);
        }
    }
    return primes;
}

std::vector<int> subgroup(int m, int p) {
    const int k = (p - 1) / m;
    int generator = 1;
    for (int candidate = 2; generator == 1; ++candidate) {
        generator = power(candidate, k, p);
    }
    std::vector<int> group(m, 1);
    for (int i = 1; i < m; ++i) {
        group[i] = mul(group[i - 1], generator, p);
    }
    return group;
}

int primitive_root(int p) {
    int residual = p - 1;
    std::vector<int> factors;
    for (int q = 2; q * q <= residual; ++q) {
        if (residual % q == 0) {
            factors.push_back(q);
            do {
                residual /= q;
            } while (residual % q == 0);
        }
    }
    if (residual > 1) {
        factors.push_back(residual);
    }
    for (int g = 2; g < p; ++g) {
        if (std::none_of(factors.begin(), factors.end(), [p, g](int q) {
                return power(g, (p - 1) / q, p) == 1;
            })) {
            return g;
        }
    }
    throw std::logic_error("primitive root unavailable");
}

std::ofstream output(const std::string& file) {
    std::ofstream stream;
    stream.exceptions(std::ios::failbit | std::ios::badbit);
    stream.open(file);
    return stream;
}

struct Maxima {
    int same = 0;
    int target = 0;
    int different = 1;

    void update_same(int count, int z) {
        if (count > same || (count == same && z < target)) {
            same = count;
            target = z;
        }
    }
};

struct Violation {
    int m;
    int p;
    int z;
    int v;
    std::vector<std::pair<int, int>> pairs;
};

class Census {
  public:
    Maxima check(int m, int p) {
        const std::vector<int> group = subgroup(m, p);
        return p <= m * m ? by_coset_table(m, p, group) : by_anchored_pairs(m, p, group);
    }

    void write_violations(const std::string& path) const {
        auto stream = output(path);
        stream << '[';
        const char* separator = "\n";
        for (const auto& [key, violation] : violations_) {
            const auto& [m, p, z, v, pairs] = violation;
            stream << separator << "  {\"kind\":\"" << (v == 1 ? "same" : "different")
                   << "\",\"M\":" << m << ",\"p\":" << p << ",\"z\":" << z
                   << ",\"v\":" << v << ",\"count\":" << pairs.size()
                   << ",\"bound\":" << (v == 1 ? (m + 1) / 2 : (m - 1) / 2)
                   << ",\"pairs\":[";
            const char* pair_separator = "";
            for (const auto& [x, y] : pairs) {
                stream << pair_separator << '[' << x << ',' << y << ']';
                pair_separator = ",";
            }
            stream << "]}";
            separator = ",\n";
        }
        if (!violations_.empty()) {
            stream << '\n';
        }
        stream << "]\n";
        stream.close();
    }

  private:
    // A single array is reused across inputs. The high bit marks subgroup members.
    static constexpr std::uint16_t member = 1U << 15;
    std::vector<std::uint16_t> counts_ = std::vector<std::uint16_t>(p_limit);
    std::vector<int> touched_;
    std::map<std::tuple<int, int, int, int>, Violation> violations_;

    void record_orbit(int m, int p, int target, int representative,
                      const std::vector<int>& group) {
        int v = p;
        for (int h : group) {
            v = std::min(v, mul(h, representative, p));
        }
        const int label = power(v, m, p);
        for (int h : group) {
            const int z = mul(h, target, p);
            const auto key = std::make_tuple(m, p, z, v);
            if (violations_.contains(key)) {
                continue;
            }
            Violation violation{m, p, z, v, {}};
            for (int x : group) {
                const int y = (z - x + p) % p;
                if (power(y, m, p) == label) {
                    violation.pairs.emplace_back(x, y);
                }
            }
            const auto threshold = static_cast<std::size_t>(v == 1 ? (m + 1) / 2 : (m - 1) / 2);
            if (violation.pairs.size() <= threshold) {
                throw std::logic_error("candidate violation did not reproduce");
            }
            std::sort(violation.pairs.begin(), violation.pairs.end());
            violations_.emplace(key, std::move(violation));
        }
    }

    Maxima by_anchored_pairs(int m, int p, const std::vector<int>& group) {
        for (int h : group) {
            counts_[h] = member;
        }
        touched_.clear();
        for (int r : group) {
            if (r == 1) {
                continue;
            }
            const int inverse = power(p + 1 - r, p - 2, p);
            for (int i = 1; i < m; ++i) {
                const int y = mul(group[i] - 1, inverse, p);
                if (y == p - 1) {
                    continue;
                }
                auto& stored = counts_[y];
                if ((stored & (member - 1)) == 0) {
                    touched_.push_back(y);
                }
                ++stored;
            }
        }
        Maxima result;
        for (int y : touched_) {
            const int stored = counts_[y];
            const int count = 1 + (stored & (member - 1));
            const int z = y + 1;
            if (stored & member) {
                result.update_same(count, z);
                if (count > (m + 1) / 2) {
                    record_orbit(m, p, z, 1, group);
                }
            } else {
                result.different = std::max(result.different, count);
                if (count > (m - 1) / 2) {
                    record_orbit(m, p, z, y, group);
                }
            }
            counts_[y] = 0;
        }
        for (int h : group) {
            counts_[h] = 0;
        }
        return result;
    }

    Maxima by_coset_table(int m, int p, const std::vector<int>& group) {
        const int k = (p - 1) / m;
        const int g = primitive_root(p);
        std::vector<int> label(p, -1);
        std::vector<int> representative(k, 1);
        for (int i = 0; i < k; ++i) {
            if (i != 0) {
                representative[i] = mul(representative[i - 1], g, p);
            }
            for (int h : group) {
                label[mul(representative[i], h, p)] = i;
            }
        }
        std::vector<int> table(k * k, 0);
        for (int x = 2; x < p; ++x) {
            ++table[label[x] * k + label[p + 1 - x]];
        }
        Maxima result;
        for (int i = 0; i < k; ++i) {
            for (int j = 0; j < k; ++j) {
                const int n = table[i * k + j];
                if (i == j) {
                    const int z = power(representative[i], p - 2, p);
                    result.update_same(n, z);
                    if (n > (m + 1) / 2) {
                        record_orbit(m, p, z, 1, group);
                    }
                } else {
                    result.different = std::max(result.different, n);
                    if (n > (m - 1) / 2) {
                        const int z = power(representative[i], p - 2, p);
                        record_orbit(m, p, z, mul(z, representative[j], p), group);
                    }
                }
            }
        }
        return result;
    }
};

void write_row(std::ofstream& stream, Census& census, int m, int p) {
    const auto [same, z, different] = census.check(m, p);
    if (same < 2 || z <= 0 || z >= p || same > m || different > m) {
        throw std::logic_error("invalid census maxima");
    }
    stream << m << ',' << p << ',' << (p - 1) / m << ',' << same << ',' << z
           << ',' << different << '\n';
}

void run(const std::string& directory) {
    const auto primes = sieve(p_limit);
    std::vector<bool> is_prime(p_limit + 1, false);
    for (int p : primes) {
        is_prime[p] = true;
    }
    Census census;
    const std::string header = "M,p,k,Nmax,argmax_z,Ndiff\n";
    auto small = output(directory + "/census_small.csv");
    small << header;
    std::size_t small_rows = 0;
    for (int m : primes) {
        if (m == 2) {
            continue;
        }
        if (m > m_small_limit) {
            break;
        }
        for (int p = 2 * m + 1; p <= p_limit; p += 4 * m) {
            if (is_prime[p]) {
                write_row(small, census, m, p);
                ++small_rows;
            }
        }
        small.flush();
        std::cerr << "small M=" << m << " prefix_rows=" << small_rows << '\n';
    }
    small.close();

    auto wide = output(directory + "/census_wide.csv");
    wide << header;
    std::size_t wide_rows = 0;
    for (int m : primes) {
        if (m == 2) {
            continue;
        }
        if (m > m_wide_limit) {
            break;
        }
        for (int k = 2; k <= k_wide_limit; k += 4) {
            const int p = k * m + 1;
            if (is_prime[p]) {
                write_row(wide, census, m, p);
                ++wide_rows;
            }
        }
    }
    wide.close();

    auto index2 = output(directory + "/index2.csv");
    index2 << "M,p,Nmax,(M+1)/2,match\n";
    std::size_t index2_rows = 0;
    for (int m : primes) {
        if (m == 2) {
            continue;
        }
        if (m > m_index2_limit) {
            break;
        }
        const int p = 2 * m + 1;
        if (is_prime[p]) {
            // For nonzero z, 4 N(z) = p - 1 - 2 chi(z).
            const int n = (p + 1) / 4;
            const int bound = (m + 1) / 2;
            index2 << m << ',' << p << ',' << n << ',' << bound << ','
                   << (n == bound ? "true" : "false") << '\n';
            ++index2_rows;
        }
    }
    index2.close();
    census.write_violations(directory + "/violations.json");
    std::cout << "census_small rows=" << small_rows << "\ncensus_wide rows=" << wide_rows
              << "\nindex2 rows=" << index2_rows << '\n';
}
}  // namespace

int main(int argc, char** argv) {
    if (argc != 2) {
        std::cerr << "usage: census EXISTING_OUTPUT_DIRECTORY\n";
        return 2;
    }
    try {
        run(argv[1]);
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
