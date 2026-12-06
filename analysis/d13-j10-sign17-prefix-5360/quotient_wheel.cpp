#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
#include <gmpxx.h>

using U = std::uint64_t;
using Wide = __uint128_t;
constexpr U STEP = 323323;
constexpr U MAX_SPAN = U{1} << 39;
constexpr U MAX_VISITS = U{1} << 32;

struct Gate {
    U prime, advance;
    std::vector<unsigned char> allowed;
};

U inverse(U a, U modulus) {
    std::int64_t x = 0, y = 1;
    U r = modulus, s = a % modulus;
    while (s) {
        const U quotient = r / s, next = r % s;
        const auto z = x - static_cast<std::int64_t>(quotient) * y;
        x = y;
        y = z;
        r = s;
        s = next;
    }
    if (r != 1) throw 1;
    const auto m = static_cast<std::int64_t>(modulus);
    return (x % m + m) % m;
}

struct Wheel {
    U period = 1;
    std::vector<U> residues{0};

    void extend(const Gate& gate) {
        const U p = gate.prime, iv = inverse(period, p);
        std::vector<U> next;
        for (U r = 0; r < p; ++r) {
            if (!gate.allowed[gate.advance * r % p]) continue;
            for (U a : residues)
                next.push_back(a + period * (((r + p - a % p) % p) * iv % p));
        }
        std::sort(next.begin(), next.end());
        if (std::adjacent_find(next.begin(), next.end()) != next.end()) throw 1;
        period *= p;
        residues = std::move(next);
    }

    U lower(U r) const {
        return std::lower_bound(residues.begin(), residues.end(), r) - residues.begin();
    }

    U prefix(U x) const {
        return (x / period) * residues.size() + lower(x % period);
    }
};

using Bits = std::vector<U>;

std::vector<Bits> bands(const Wheel& wheel, const Gate& g) {
    const U p = g.prime, words = (wheel.residues.size() + 63) / 64;
    std::vector<Bits> rows(p, Bits(words));
    for (U k = 0; k < p; ++k) {
        const U offset = k * (wheel.period % p) % p;
        for (U i = 0; i < wheel.residues.size(); ++i) {
            const U r = (offset + wheel.residues[i] % p) % p;
            if (g.allowed[g.advance * r % p]) rows[k][i / 64] |= U{1} << (i % 64);
        }
    }
    return rows;
}

class QuotientWheel {
    const Wheel& base;
    std::vector<Bits> a, b;
    std::vector<U> totals;
    U modulus, inverse_step;

    template<class UseWord>
    void words(U k, U lo, U hi, UseWord&& use) const {
        if (lo == hi) return;
        const Bits& x = a[k % a.size()];
        const Bits& y = b[k % b.size()];
        for (U i = lo / 64, last = (hi - 1) / 64; i <= last; ++i) {
            U word = x[i] & y[i];
            if (i == lo / 64) word &= (~U{0}) << (lo % 64);
            if (i == last && hi % 64) word &= (U{1} << (hi % 64)) - 1;
            if (word) use(i, word);
        }
    }

    U band_count(U k, U lo, U hi) const {
        U n = 0;
        words(k, lo, hi, [&](U, U word) { n += __builtin_popcountll(word); });
        return n;
    }

    U prefix(U x) const {
        const U turns = x / modulus, coordinate = x % modulus;
        const auto [k, r] = std::pair{coordinate / base.period, coordinate % base.period};
        return turns * totals.back() + totals[k] + band_count(k, 0, base.lower(r));
    }

public:
    QuotientWheel(const Wheel& w, const Gate& fifth, const Gate& sixth, const mpz_class& d)
        : base(w), a(bands(w, fifth)), b(bands(w, sixth)),
          totals(fifth.prime * sixth.prime + 1),
          modulus(w.period * fifth.prime * sixth.prime),
          inverse_step(inverse(mpz_fdiv_ui(d.get_mpz_t(), modulus), modulus)) {
        for (U k = 0; k + 1 < totals.size(); ++k)
            totals[k + 1] = totals[k] + band_count(k, 0, base.residues.size());
    }

    const auto& first_bands() const { return a; }
    const auto& second_bands() const { return b; }
    U period() const { return modulus; }
    U size() const { return totals.back(); }

    U root(const mpz_class& u) const {
        return static_cast<Wide>(mpz_fdiv_ui(u.get_mpz_t(), modulus)) * inverse_step % modulus;
    }

    U rank(U r, U n) const { return prefix(r + n) - prefix(r); }

    template<class Visit>
    void enumerate(U root, U n, Visit&& visit) const {
        U j = 0, x = root;
        U k = x / base.period, r = x % base.period;
        while (j < n) {
            const U span = std::min(base.period - r, n - j);
            words(k, base.lower(r), base.lower(r + span), [&](U i, U word) {
                while (word) {
                    const U v = base.residues[i * 64 + __builtin_ctzll(word)];
                    visit(j + v - r);
                    word &= word - 1;
                }
            });
            j += span;
            r = 0;
            ++k;
        }
    }
};

// Count the full eight-gate set by visiting quotient bands, not hits.
// The native j11 lanes are short compared with the full eight-prime period.
class AllBandRank {
    const Wheel& base;
    const std::vector<Bits>& a;
    const std::vector<Bits>& b;
    std::vector<Bits> c, d;
    U modulus, inverse_step;

public:
    AllBandRank(const Wheel& w, const QuotientWheel& six, const Gate& seventh,
                const Gate& eighth, const mpz_class& step)
        : base(w), a(six.first_bands()), b(six.second_bands()),
          c(bands(w, seventh)), d(bands(w, eighth)),
          modulus(six.period() * seventh.prime * eighth.prime),
          inverse_step(inverse(mpz_fdiv_ui(step.get_mpz_t(), modulus), modulus)) {}

    // Return the exact hit count, native quotient bands and 64-bit words.
    std::array<U,3> rank(const mpz_class& u, U n) const {
        if (n >= modulus) throw 1;  // Scope of the bounded native counting plan.
        const U root = static_cast<Wide>(mpz_fdiv_ui(u.get_mpz_t(), modulus))
            * inverse_step % modulus;
        U k = root / base.period, r = root % base.period;
        std::array<U,3> result{};
        while (n) {
            const U span = std::min(base.period - r, n);
            const U lo = base.lower(r), hi = base.lower(r + span);
            ++result[1];
            if (lo < hi) {
                const Bits& A = a[k % a.size()];
                const Bits& B = b[k % b.size()];
                const Bits& C = c[k % c.size()];
                const Bits& D = d[k % d.size()];
                const U first = lo / 64, last = (hi - 1) / 64;
                result[2] += last - first + 1;
                auto word = [&](U i) { return A[i] & B[i] & C[i] & D[i]; };
                if (first == last) {
                    U bits = word(first) & ((~U{0}) << (lo % 64));
                    if (hi % 64) bits &= (U{1} << (hi % 64)) - 1;
                    result[0] += __builtin_popcountll(bits);
                } else {
                    result[0] += __builtin_popcountll(word(first) & ((~U{0}) << (lo % 64)));
                    for (U i = first + 1; i < last; ++i)
                        result[0] += __builtin_popcountll(word(i));
                    const U tail = hi % 64 ? (U{1} << (hi % 64)) - 1 : ~U{0};
                    result[0] += __builtin_popcountll(word(last) & tail);
                }
            }
            n -= span;
            ++k;
            r = 0;
        }
        return result;
    }
};

struct Line {
    U index, tag, span, root;
    mpz_class u;
};

struct Atom {
    U count = 0, pending_count = 0;
    mpz_class value = 1, pending = 1;

    void flush(const mpz_class& mod) {
        if (!pending_count) return;
        value *= pending;
        value %= mod;
        pending = 1;
        pending_count = 0;
    }

    void add(const mpz_class& u, const mpz_class& mod) {
        ++count;
        pending *= u;
        if (++pending_count == 64) flush(mod);
    }
};

void emit(U index, U tag) {
    char b[9];
    for (unsigned i = 0; i < 8; ++i) b[i] = static_cast<char>((index >> (8 * i)) & 255);
    b[8] = static_cast<char>(tag);
    std::cout.write(b, 9);
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    static_assert(sizeof(unsigned long) == 8);
    mpz_class d, modulus;
    U jobs;
    if (!(std::cin >> d >> modulus >> jobs) || d <= 0 || modulus < 2 || jobs < 1 || jobs > 8)
        return 2;
    std::vector<Gate> gates;
    std::array<bool,128> seen{};
    for (U i = 0; i < 8; ++i) {
        U p, n;
        if (!(std::cin >> p >> n) || p < 2 || p >= 128 || n > p || seen[p]) return 2;
        seen[p] = true;
        Gate g{p, mpz_fdiv_ui(d.get_mpz_t(), p), std::vector<unsigned char>(p)};
        if (std::gcd(g.advance, p) != 1) return 2;
        for (U k = 0; k < n; ++k) {
            U r;
            if (!(std::cin >> r) || r >= p || g.allowed[r]) return 2;
            g.allowed[r] = 1;
        }
        gates.push_back(std::move(g));
    }
    try {
        Wheel base;
        for (U i = 0; i < 4; ++i) base.extend(gates[i]);
        QuotientWheel wheel(base, gates[4], gates[5], d);
        const AllBandRank complete(base, wheel, gates[6], gates[7], d);
        const U expected = base.residues.size()
            * std::count(gates[4].allowed.begin(), gates[4].allowed.end(), 1)
            * std::count(gates[5].allowed.begin(), gates[5].allowed.end(), 1);
        if (wheel.size() != expected) return 3;
        std::cout << "W " << base.period << ' ' << base.residues.size() << ' '
                  << wheel.period() << ' ' << wheel.size() << '\n';
        for (U id = 0; id < jobs; ++id) {
            U lo, hi, count, go, repeats;
            mpz_class a, b;
            if (!(std::cin >> a >> b >> lo >> hi >> count >> go >> repeats)
                || a <= 0 || b <= 0 || d != b * STEP || hi < lo || count > STEP
                || go > 1 || go != repeats || (go && hi - lo >= MAX_SPAN)) return 2;
            std::vector<Line> lines;
            std::vector<unsigned char> marked(STEP);
            std::array<std::array<U,3>,64> totals{};
            std::array<U,3> sum{}, full{};
            std::array<U,64> full_by_mask{};
            for (U i = 0; i < count; ++i) {
                U x, tag;
                if (!(std::cin >> x >> tag) || x < lo || x > hi || !tag || tag >= 64
                    || marked[x % STEP]) return 2;
                marked[x % STEP] = 1;
                const mpz_class u = a + b * x;
                const U n = 1 + (hi - x) / STEP;
                const U root = wheel.root(u), r4 = root % base.period;
                const U n4 = base.prefix(r4 + n) - base.prefix(r4);
                const U n6 = wheel.rank(root, n);
                if (n6 > n4 || n4 > n) return 3;
                totals[tag][0] += n;
                totals[tag][1] += n4;
                totals[tag][2] += n6;
                const auto rank = complete.rank(u, n);
                if (rank[0] > n6) return 3;
                full_by_mask[tag] += rank[0];
                for (U z = 0; z < 3; ++z) full[z] += rank[z];
                lines.push_back({x, tag, n, root, u});
            }
            for (const auto& row : totals)
                for (U i = 0; i < 3; ++i) sum[i] += row[i];
            std::cout << "J " << id << ' ' << sum[0] << ' ' << sum[1] << ' ' << sum[2] << '\n';
            for (U t = 1; t < 64; ++t) if (totals[t][0])
                std::cout << "M " << t << ' ' << totals[t][0] << ' ' << totals[t][1]
                          << ' ' << totals[t][2] << '\n';
            std::cout << "H " << id << ' ' << full[0] << ' ' << full[1] << ' '
                      << full[2] << '\n';
            for (U t = 1; t < 64; ++t)
                if (totals[t][0]) std::cout << "T " << t << ' ' << full_by_mask[t] << '\n';
            if (!go) continue;
            if (sum[0] > MAX_VISITS) return 2;
            std::array<Atom,64> atoms{};
            U visits = 0, hits = 0;
            std::cout << "BIN\n";
            for (const Line& line : lines) {
                const Gate& g = gates[6];
                const Gate& h = gates[7];
                const U rg = mpz_fdiv_ui(line.u.get_mpz_t(), g.prime);
                const U rh = mpz_fdiv_ui(line.u.get_mpz_t(), h.prime);
                wheel.enumerate(line.root, line.span, [&](U j) {
                    ++visits;
                    if (!g.allowed[(rg + g.advance * (j % g.prime)) % g.prime]
                        || !h.allowed[(rh + h.advance * (j % h.prime)) % h.prime]) return;
                    const mpz_class u = line.u + d * j;
                    atoms[line.tag].add(u, modulus);
                    ++hits;
                    emit(line.index + STEP * j, line.tag);
                });
            }
            if (visits != sum[2] || hits != full[0]) return 3;
            emit(~U{0}, 0);
            std::cout << "R 6 " << visits << ' ' << hits << " 0\n";
            for (U t = 1; t < 64; ++t) {
                if (atoms[t].count != full_by_mask[t]) return 3;
                if (!atoms[t].count) continue;
                atoms[t].flush(modulus);
                std::cout << "A " << t << ' ' << atoms[t].count << ' '
                          << atoms[t].value.get_str(16) << '\n';
            }
        }
    } catch (int) {
        return 2;
    }
}
