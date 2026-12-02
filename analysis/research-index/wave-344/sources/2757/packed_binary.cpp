#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <sys/resource.h>
#include <vector>
#include <utility>
#include <gmpxx.h>

using U = std::uint64_t;
constexpr U WIDTH=256;
constexpr U WORDS=WIDTH/64;
constexpr U BATCH=32;
constexpr U MAX_NATIVE=U{1}<<39;
constexpr U MAX_VISITS=U{1}<<32;
using Bits=std::array<U,WORDS>;

struct Gate {
    U p,advance;
    std::vector<Bits> table;
};
struct Rule {
    unsigned long m;
    mpz_class floor;
};
struct Product {
    mpz_class value{1}, pending{1};
    U count=0,factors=0;
    void flush(const mpz_class& modulus) {
        if (!factors) return;
        value*=pending;
        value%=modulus;
        pending=1;
        factors=0;
    }
    void add(const mpz_class& u,const mpz_class& modulus) {
        pending*=u;
        ++count;
        if (++factors==BATCH) flush(modulus);
    }
};

static void point(U x,U tag){
    char raw[9];
    for(unsigned i=0;i<8;++i)raw[i]=static_cast<char>((x>>(8*i))&255);
    raw[8]=static_cast<char>(tag);
    std::cout.write(raw,9);
}
int main() {
    std::ios::sync_with_stdio(false);std::cin.tie(nullptr);
    static_assert(sizeof(unsigned long)==8);
    U lo,hi,step,n_starts,n_gates,n_rules;
    if (!(std::cin>>lo>>hi>>step>>n_starts>>n_gates>>n_rules) ||
        hi<lo || hi-lo>=MAX_NATIVE || step==0 || step>1000000 ||
        n_starts>step || n_gates>16 || n_rules!=0) return 2;
    mpz_class a,b,modulus;
    if (!(std::cin>>a>>b>>modulus) || a<=0 || b<=0 || modulus<=1) return 2;
    const U jump=WIDTH*step;
    std::vector<U> starts(n_starts),tags(n_starts);
    {
        std::vector<unsigned char> seen(step,0);
        for (U i=0;i<n_starts;++i) {
            U& start=starts[i];
            if (!(std::cin>>start>>tags[i]) || !tags[i] || tags[i]>=64 ||
                start<lo || start>hi || seen[start%step]) return 2;
            seen[start%step]=1;
        }
    }
    U expected=0;
    for (U start:starts) {
        expected+=1+(hi-start)/step;
        if (expected>MAX_VISITS) return 2;
    }
    std::vector<Gate> gates;
    for (U g=0;g<n_gates;++g) {
        U p,n;
        if (!(std::cin>>p>>n) || p<2 || p>128 || n>p) return 2;
        std::vector<unsigned char> allow(p,0);
        for (U i=0;i<n;++i) {
            U r;
            if (!(std::cin>>r) || r>=p || allow[r]) return 2;
            allow[r]=1;
        }
        Gate gate{p,jump%p,std::vector<Bits>(p)};
        for (U r=0;r<p;++r) {
            U x=r;
            for (U t=0;t<WIDTH;++t) {
                if (allow[x]) gate.table[r][t/64]|=U{1}<<(t%64);
                x=(x+step)%p;
            }
        }
        gates.push_back(std::move(gate));
    }
    std::vector<Product> atoms(64);
    std::vector<U> residues(gates.size());
    mpz_class u;
    U visits=0,blocks=0,hits=0,si=0;
    std::cout<<"BIN\n";
    const auto start_scan=std::chrono::steady_clock::now();
    for (U start:starts) {
        U tag=tags[si++];
        U x=start;
        U remaining=1+(hi-x)/step;
        for (U i=0;i<gates.size();++i) residues[i]=x%gates[i].p;
        for (;;) {
            const U terms=remaining<WIDTH?remaining:WIDTH;
            visits+=terms;
            ++blocks;
            Bits hit{~U{0},~U{0},~U{0},~U{0}};
            for (U i=0;i<gates.size();++i) {
                const auto& word=gates[i].table[residues[i]];
                for (U j=0;j<WORDS;++j) hit[j]&=word[j];
            }
            for (U j=0;j<WORDS;++j) {
                if (terms<=64*j) break;
                const U suffix=terms-64*j;
                U bits=hit[j];
                if (suffix<64) bits&=(U{1}<<suffix)-1;
                while (bits) {
                    const U index=x+step*(64*j+__builtin_ctzll(bits));
                    if (index>hi) return 3;
                    mpz_mul_ui(u.get_mpz_t(),b.get_mpz_t(),index);
                    u+=a;
                    atoms[tag].add(u,modulus);
                    ++hits;
                    point(index,tag);
                    bits&=bits-1;
                }
            }
            if (remaining<=WIDTH) break;
            remaining-=WIDTH;
            x+=jump;
            for (U i=0;i<gates.size();++i) {
                residues[i]+=gates[i].advance;
                if (residues[i]>=gates[i].p) residues[i]-=gates[i].p;
            }
        }
    }
    point(~U{0},0);
    if (visits!=expected) return 3;
    const auto micros=std::chrono::duration_cast<std::chrono::microseconds>(
        std::chrono::steady_clock::now()-start_scan).count();
    for (U i=1;i<atoms.size();++i) {
        auto& v=atoms[i];
        if (!v.count) continue;
        v.flush(modulus);
        std::cout<<"A "<<i<<' '<<v.count<<' '<<v.value.get_str(16)<<'\n';
    }
    rusage stats{};
    if (getrusage(RUSAGE_SELF,&stats)) return 3;
    std::cout<<"R "<<visits<<' '<<blocks<<' '<<hits<<' '<<micros<<' '<<stats.ru_maxrss<<'\n';
}

