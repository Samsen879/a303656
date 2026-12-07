// Aggregate the pinned kernel stream. All numerical endpoints are integers.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
#include <zlib.h>

using U64 = uint64_t;
using Wide = __uint128_t;
constexpr U64 scale = 1000000000000000000ULL;
constexpr uint32_t cutoff = 200000;
constexpr uint32_t shard_width = 50000000;
constexpr std::array<uint32_t, 4> thresholds{13, 31, 100, 1000};

struct Interval {
    U64 lo = 0;
    uint32_t width = 0;
    void add(U64 numerator, U64 denominator) {
        const Wide scaled = Wide(numerator) * scale;
        const U64 floor = scaled / denominator;
        const bool remainder = scaled % denominator != 0;
        if (Wide(lo) + floor + width + remainder > UINT64_MAX)
            throw std::overflow_error("round mass exceeds uint64 storage");
        lo += floor;
        width += remainder;
    }
    U64 upper() const { return lo + width; }
    bool operator==(const Interval&) const = default;
};

struct Bound { Wide lo = 0, hi = 0; };
using Stats = std::array<std::array<Bound, 6>, 4>;
struct Prime { uint32_t top, power, h, p; };
struct Exact { uint32_t h3, h5; std::array<uint32_t, 4> counts; };

class ShardWriter {
    std::string prefix;
    gzFile stream = nullptr;
    uint32_t current = UINT32_MAX;

public:
    explicit ShardWriter(std::string name) : prefix(std::move(name)) {}
    ~ShardWriter() { if (stream) gzclose(stream); }
    void close() {
        if (stream) {
            const int result = gzclose(stream);
            stream = nullptr;
            if (result != Z_OK) throw std::runtime_error("gzip close failed");
        }
    }
    template<class ...Values>
    void write(uint32_t round, Values... values) {
        const auto shard = round / shard_width;
        if (shard != current) {
            close();
            stream = gzopen((prefix + std::to_string(shard) + ".bin.gz").c_str(), "wb4");
            if (!stream || gzbuffer(stream, 1 << 16) != 0)
                throw std::runtime_error("gzip open failed");
            current = shard;
        }
        std::array<unsigned char, (sizeof(round) + ... + sizeof(values))> record{};
        auto pos = record.begin();
        const auto encode = [&pos](auto value) {
            for (size_t i = 0; i < sizeof(value); ++i) {
                *pos++ = value & 255;
                value >>= 8;
            }
        };
        encode(round);
        (encode(values), ...);
        if (gzwrite(stream, record.data(), record.size()) != int(record.size()))
            throw std::runtime_error("gzip write failed");
    }
};

std::string decimal(Wide value) {
    std::string digits;
    do {
        digits += char('0' + value % 10);
        value /= 10;
    } while (value);
    std::reverse(digits.begin(), digits.end());
    return digits;
}

Stats aggregate(std::vector<Prime>& rows, const std::map<uint32_t, Exact>& exact,
                const std::string& directory, bool power) {
    const auto round = [power](const Prime& row) { return power ? row.power : row.top; };
    std::sort(rows.begin(), rows.end(), [&round](const Prime& a, const Prime& b) {
        return round(a) < round(b);
    });
    const std::string label = power ? "top_pp" : "top";
    ShardWriter profile(directory + "/" + label + "-profile-");
    ShardWriter classes(directory + "/" + label + "-classes-");
    ShardWriter joint(directory + "/joint-");
    Stats stats{};
    for (size_t i = 0; i < rows.size();) {
        const size_t first = i;
        const uint32_t k = round(rows[i]);
        std::array<Interval, 4> weights{};
        std::array<uint32_t, 32> histogram{};
        do {
            const auto& row = rows[i++];
            if (row.p <= cutoff) {
                const auto& item = exact.at(row.p);
                for (size_t c = 0; c < weights.size(); ++c)
                    weights[c].add(item.counts[c], U64(item.h3) * item.h5);
            } else {
                for (auto& w : weights)
                    w.add(1, row.h);
            }
            if (!power)
                ++histogram[std::bit_width(row.h) - 1];
        } while (i < rows.size() && round(rows[i]) == k);
        profile.write(k, uint32_t(i - first), weights[0].lo, weights[0].width);
        if (!std::all_of(weights.begin() + 1, weights.end(), [&](auto w) { return w == weights[0]; }))
            classes.write(k, weights[1].lo, weights[1].width, weights[2].lo, weights[2].width,
                          weights[3].lo, weights[3].width);
        for (uint32_t j = 0; j < histogram.size(); ++j)
            if (histogram[j]) joint.write(k, j, histogram[j]);
        for (size_t c = 0; c < weights.size(); ++c) {
            const auto& w = weights[c];
            auto& s = stats[c];
            s[0].lo += w.lo;
            s[0].hi += w.upper();
            const Wide lo_sq = Wide(w.lo) * w.lo;
            const Wide hi_sq = Wide(w.upper()) * w.upper();
            const Bound squared{lo_sq / scale, hi_sq / scale + (hi_sq % scale != 0)};
            for (size_t t = 0; t < 5; ++t) {
                if (t && k <= thresholds[t - 1]) continue;
                s[t + 1].lo += squared.lo;
                s[t + 1].hi += squared.hi;
            }
        }
    }
    profile.close();
    classes.close();
    joint.close();
    return stats;
}

int main(int argc, char** argv) try {
    if (argc != 4) throw std::runtime_error("usage: aggregate X EXACT.tsv OUTPUT");
    const auto x = std::stoul(argv[1]);
    if (x != 10000000 && x != 100000000 && x != 1000000000)
        throw std::runtime_error("unexpected cutoff");
    const std::string directory = argv[3];
    std::ifstream source(argv[2]);
    std::string header;
    if (!std::getline(source, header) || header != "p\th3\th5\tn00\tn01\tn10\tn11")
        throw std::runtime_error("bad exact-prefix header");
    std::map<uint32_t, Exact> exact;
    uint32_t p, h3, h5, top, power, h;
    Exact item{};
    while (source >> p >> item.h3 >> item.h5 >> item.counts[0] >> item.counts[1]
                  >> item.counts[2] >> item.counts[3]) {
        if (p > cutoff || !item.h3 || !item.h5 ||
            std::any_of(item.counts.begin(), item.counts.end(), [&](uint32_t n) {
                return !n || n > std::min(item.h3, item.h5);
            }) || !exact.emplace(p, item).second)
            throw std::runtime_error("invalid exact-prefix row");
    }
    if (!source.eof() || exact.size() != 9005)
        throw std::runtime_error("invalid exact-prefix population");
    std::vector<Prime> rows;
    rows.reserve(x == 10000000 ? 340000 : x == 100000000 ? 2900000 : 26000000);
    uint32_t last = 0, exact_seen = 0;
    while (true) {
        const int fields = scanf("%u%u%u%u%u%u", &p, &h3, &h5, &top, &power, &h);
        if (fields == EOF) break;
        if (fields != 6 || p <= last || p > x || p % 4 != 3 || p < 7 ||
            !h3 || !h5 || h != std::max(h3, h5) || top < 3 || power < top ||
            power > h || rows.size() == 35000000)
            throw std::runtime_error("bad or oversized kernel stream");
        last = p;
        if (p <= cutoff) {
            ++exact_seen;
            const auto& pinned = exact.at(p);
            if (pinned.h3 != h3 || pinned.h5 != h5)
                throw std::runtime_error("kernel and pinned exact orders disagree");
        }
        rows.push_back({top, power, h, p});
    }
    if (ferror(stdin) || exact_seen != exact.size())
        throw std::runtime_error("kernel input failed or exact prefix incomplete");
    const auto top_stats = aggregate(rows, exact, directory, false);
    const auto pp_stats = aggregate(rows, exact, directory, true);
    std::ofstream out(directory + "/masses.json");
    out << "{\n  \"X\": " << x << ",\n  \"inert_count\": " << rows.size()
        << ",\n  \"exact_through\": " << cutoff << ",\n  \"exact_count\": " << exact_seen
        << ",\n  \"crude_count\": " << rows.size() - exact_seen
        << ",\n  \"crude_weight\": \"1/H_p upper bound\",\n  \"scale\": " << scale
        << ",\n  \"metrics\": [\"sum\", \"sum_sq\", \"tail_gt_13\", \"tail_gt_31\", "
           "\"tail_gt_100\", \"tail_gt_1000\"],\n  \"classes\": [\"00\", \"01\", \"10\", \"11\"],\n  \"orders\": {\n";
    for (const auto* stats : {&top_stats, &pp_stats}) {
        out << (stats == &top_stats ? "    \"top\": [\n" : "    \"top_pp\": [\n");
        for (size_t c = 0; c < stats->size(); ++c) {
            out << "      [";
            for (size_t m = 0; m < (*stats)[c].size(); ++m) {
                const auto bound = (*stats)[c][m];
                out << (m ? ", " : "") << '[' << decimal(bound.lo) << ", " << decimal(bound.hi) << ']';
            }
            out << (c + 1 == stats->size() ? "]\n" : "],\n");
        }
        out << (stats == &top_stats ? "    ],\n" : "    ]\n");
    }
    out << "  }\n}\n";
    out.close();
    if (!out) throw std::runtime_error("aggregate summary write failed");
    return 0;
} catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 1;
}
