#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <gmpxx.h>

using U = std::uint64_t;
using Wide = __uint128_t;
using Bits = std::vector<U>;
constexpr U STEP = 323323, WORD = 64, MAX_SPAN = U{1} << 39;
constexpr U MAX_VISITS = U{1} << 32, MAX_HITS = 1000000;

U inverse(U x, U m) {
    U a = m, b = x % m;
    __int128_t s = 0, t = 1;
    while (b) {
        const auto q = a / b, r = a % b;
        const auto z = s - q * t;
        a = b; b = r; s = t; t = z;
    }
    if (a != 1) throw 1;
    return (s % m + m) % m;
}

struct Gate {
    U p;
    Bits allowed;
};

struct Base {
    U period = 1;
    Bits residues{0};

    void add(const Gate& g) {
        const U iv = inverse(period, g.p);
        Bits next;
        for (U r = 0; r < g.p; ++r) if (g.allowed[r])
            for (U x : residues)
                next.push_back(x + period * (((r + g.p - x % g.p) % g.p) * iv % g.p));
        std::sort(next.begin(), next.end());
        if (std::adjacent_find(next.begin(), next.end()) != next.end()) throw 1;
        period *= g.p;
        residues = std::move(next);
    }

    U before(U value) const {
        return std::lower_bound(residues.begin(), residues.end(), value) - residues.begin();
    }
};

struct Atom {
    U count = 0, batch = 0;
    mpz_class value = 1, pending = 1;

    void flush(const mpz_class& m) {
        value = value * pending % m;
        pending = 1;
        batch = 0;
    }
    void add(const mpz_class& u, const mpz_class& m) {
        pending *= u;
        ++count;
        if (++batch == 64) flush(m);
    }
};

struct Work {
    U bands = 0, logical_words = 0, computed_words = 0, cache_hits = 0;
};

class BandCache {
    Base base;
    std::array<std::vector<Bits>,4> tables;
    std::vector<int> memo6, memo8;
    U p6 = 1, p8 = 1, step_inverse = 0;

    std::vector<Bits> rows(const Gate& g) const {
        std::vector<Bits> r(g.p, Bits((base.residues.size() + WORD - 1) / WORD));
        for (U k = 0; k < g.p; ++k)
            for (U i = 0; i < base.residues.size(); ++i)
                if (g.allowed[(base.residues[i] + k*base.period)%g.p])
                    r[k][i/WORD] |= U{1} << (i%WORD);
        return r;
    }

public:
    BandCache(const std::array<Gate,8>& g,const mpz_class& step) {
        for (U i=0;i<4;++i) base.add(g[i]);
        if (base.residues.empty()) throw 1;
        for (U i=0;i<4;++i) {
            tables[i]=rows(g[4+i]);
            p8*=g[4+i].p;
            if (i<2) p6*=g[4+i].p;
        }
        if (p8>2000000) throw 1;
        memo6.assign(p6,-1);
        memo8.assign(p8,-1);
        const U modulus=base.period*p8;
        step_inverse=inverse(mpz_fdiv_ui(step.get_mpz_t(),modulus),modulus);
    }

    void shape() const {
        std::cout<<"C "<<base.period<<' '<<base.residues.size()<<' '<<p6<<' '<<p8<<'\n';
    }

    // Projection from physical u to a unit-step lane in Z/(Q*p8).
    U normalized(const mpz_class& u) const {
        const U modulus=base.period*p8;
        return static_cast<Wide>(mpz_fdiv_ui(u.get_mpz_t(),modulus))*step_inverse%modulus;
    }

    template<class Emit>
    std::array<U,3> count_lane(U x,U n,bool scan,Work& w,Emit&& emit) {
        U k=x/base.period, r=x%base.period, offset=0;
        std::array<U,3> out{};
        while (n) {
            const U step=std::min(n,base.period-r);
            const bool whole = r==0 && step==base.period;
            const U low=whole?0:base.before(r);
            const U high=whole?base.residues.size():base.before(r+step);
            ++w.bands;
            if (low<high) {
                const U first=low/WORD,last=(high-1)/WORD;
                const U words=last-first+1;
                w.logical_words+=words;
                out[0]+=high-low;
                int& c6=memo6[k%p6];
                int& c8=memo8[k%p8];
                if (!scan && whole && c8>=0) {
                    if (c6<0) throw 1;
                    out[1]+=c6; out[2]+=c8;
                    ++w.cache_hits;
                } else {
                    const Bits& A=tables[0][k%tables[0].size()];
                    const Bits& B=tables[1][k%tables[1].size()];
                    const Bits& C=tables[2][k%tables[2].size()];
                    const Bits& D=tables[3][k%tables[3].size()];
                    U n6=0,n8=0;
                    w.computed_words+=words;
                    for (U i=first;i<=last;++i) {
                        U y=A[i]&B[i];
                        if (i==first) y&=(~U{0})<<(low%WORD);
                        if (i==last && high%WORD) y&=(U{1}<<(high%WORD))-1;
                        U z=y&C[i]&D[i];
                        n6+=__builtin_popcountll(y);
                        n8+=__builtin_popcountll(z);
                        if (scan) while (z) {
                            const U j=i*WORD+__builtin_ctzll(z);
                            emit(offset+base.residues[j]-r);
                            z&=z-1;
                        }
                    }
                    out[1]+=n6; out[2]+=n8;
                    if (whole) {
                        if ((c8>=0 && static_cast<U>(c8)!=n8) ||
                            (c6>=0 && static_cast<U>(c6)!=n6)) throw 1;
                        c6=static_cast<int>(n6); c8=static_cast<int>(n8);
                    }
                }
            }
            n-=step;
            offset+=step;
            ++k;
            r=0;
        }
        return out;
    }
};

void emit_record(U index,U tag) {
    char s[9];
    for (U i=0;i<8;++i) s[i]=static_cast<char>((index>>(i*8))&255);
    s[8]=static_cast<char>(tag);
    std::cout.write(s,9);
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    static_assert(sizeof(unsigned long)==8);
    mpz_class d,mod;
    U jobs;
    if (!(std::cin>>d>>mod>>jobs)||d<=0||mod<2||jobs<1||jobs>8) return 2;
    std::array<Gate,8> gates;
    std::array<bool,128> seen{};
    for (auto& gate:gates) {
        U p,n;
        if (!(std::cin>>p>>n)||p<2||p>=128||n>p||seen[p]) return 2;
        seen[p]=true;
        const auto step=mpz_fdiv_ui(d.get_mpz_t(),p);
        if (std::gcd(step,p)!=1) return 2;
        gate={p,Bits(p)};
        for (U i=0;i<n;++i) {
            U r;
            if (!(std::cin>>r)||r>=p) return 2;
            const U q=r*inverse(step,p)%p;
            if (gate.allowed[q]) return 2;
            gate.allowed[q]=1;
        }
    }
    try {
        BandCache cache(gates,d);
        cache.shape();
        for (U id=0;id<jobs;++id) {
            mpz_class a,b;
            U lo,hi,count,go,repeats;
            if (!(std::cin>>a>>b>>lo>>hi>>count>>go>>repeats)||a<=0||b<=0||
                d!=b*STEP||lo>hi||count>STEP||go>1||go!=repeats||
                (go && hi-lo>=MAX_SPAN)) return 2;
            std::vector<unsigned char> marked(STEP);
            std::array<Atom,64> atoms;
            std::vector<std::pair<U,U>> record;
            std::array<std::array<U,4>,64> ranks{};
            std::array<U,4> sum{};
            Work work;
            U visited=0;
            for (U i=0;i<count;++i) {
                U x,t;
                if (!(std::cin>>x>>t)||x<lo||x>hi||!t||t>=64||marked[x%STEP]) return 2;
                marked[x%STEP]=1;
                const U steps=1+(hi-x)/STEP;
                visited+=steps;
                if (go && visited>MAX_VISITS) return 2;
                const mpz_class u=a+b*x;
                auto r=cache.count_lane(cache.normalized(u),steps,go,work,[&](U j) {
                    if (j>=steps||record.size()>=MAX_HITS) throw 1;
                    atoms[t].add(u+d*j,mod);
                    record.emplace_back(x+STEP*j,t);
                });
                ranks[t][0]+=steps;
                for (U j=0;j<3;++j) ranks[t][j+1]+=r[j];
            }
            for (const auto& row:ranks)
                for (U j=0;j<4;++j) sum[j]+=row[j];
            std::cout<<"K "<<id<<' '<<sum[0]<<' '<<sum[1]<<' '<<sum[2]<<' '<<sum[3]<<' '
                     <<work.bands<<' '<<work.logical_words<<' '<<work.computed_words<<' '<<work.cache_hits<<'\n';
            for (U t=1;t<64;++t) if (ranks[t][0])
                std::cout<<"U "<<t<<' '<<ranks[t][0]<<' '<<ranks[t][1]<<' '<<ranks[t][2]<<' '<<ranks[t][3]<<'\n';
            if (!go) continue;
            if (record.size()!=sum[3]) return 3;
            std::cout<<"BIN\n";
            for (auto [x,t]:record) emit_record(x,t);
            emit_record(~U{0},0);
            std::cout<<"R 8 "<<sum[3]<<' '<<sum[3]<<" 0\n";
            for (U t=1;t<64;++t) {
                if (atoms[t].count!=ranks[t][3]) return 3;
                if (!atoms[t].count) continue;
                atoms[t].flush(mod);
                std::cout<<"A "<<t<<' '<<atoms[t].count<<' '<<atoms[t].value.get_str(16)<<'\n';
            }
        }
    } catch (int) { return 2; }
}
