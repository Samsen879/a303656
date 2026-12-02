#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
#include <vector>
#include <gmpxx.h>

using U = std::uint64_t;
struct Gate {
    U p,A,B;
    std::vector<unsigned char> pass;
    bool allows(U x) const { return pass[(A+B*(x%p))%p]!=0; }
};

static U inverse(U a,U m) {
    long t=0,nt=1;
    U r=m,nr=a%m;
    while (nr) {
        const U q=r/nr, rest=r%nr;
        const long u=t-static_cast<long>(q)*nt;
        t=nt;nt=u;r=nr;nr=rest;
    }
    if (r!=1) throw 1;
    return static_cast<U>((t%static_cast<long>(m)+static_cast<long>(m))%static_cast<long>(m));
}

int main() {
    static_assert(sizeof(unsigned long)==8);
    U lo,hi,step,n_starts,n_gates,paint;
    if (!(std::cin>>lo>>hi>>step>>n_starts>>n_gates>>paint) ||
        hi<lo || hi-lo>=(U{1}<<34) || step<1 || step>1000000 ||
        n_starts>step || n_gates!=8 || paint>1) return 2;
    mpz_class a,b,modulus;
    if (!(std::cin>>a>>b>>modulus) || a<=0 || b<=0 || modulus<=1) return 2;
    std::vector<U> starts(n_starts);
    std::vector<unsigned char> seen(step,0);
    U visits=0;
    for (U& x:starts) {
        if (!(std::cin>>x) || x<lo || x>hi || seen[x%step]) return 2;
        seen[x%step]=1;
        visits+=1+(hi-x)/step;
        if (visits>(U{1}<<29)) return 2;
    }
    std::vector<Gate> tests;
    std::vector<unsigned char> prime_seen(128,0);
    for (U i=0;i<n_gates;++i) {
        U p,k;
        if (!(std::cin>>p>>k) || p<2 || p>=128 || k>p ||
            prime_seen[p] || std::gcd(step,p)!=1) return 2;
        prime_seen[p]=1;
        Gate test{p,mpz_fdiv_ui(a.get_mpz_t(),p),mpz_fdiv_ui(b.get_mpz_t(),p),
                  std::vector<unsigned char>(p,0)};
        for (U j=0;j<k;++j) {
            U residue;
            if (!(std::cin>>residue) || residue>=p || test.pass[residue]) return 2;
            test.pass[residue]=1;
        }
        tests.push_back(std::move(test));
    }

    // Represent y=x/step in the wheel. Extend its allowed classes
    // by exact CRT rather than enumerating the raw candidate positions.
    U period=1;
    std::vector<U> allowed{0};
    try {
        for (U i=0;i<3;++i) {
            const auto& t=tests[i];
            const U p=t.p,iv=inverse(period,p);
            std::vector<U> next;
            for (U y=0;y<p;++y) {
                if (!t.allows((step%p)*y%p)) continue;
                for (U x:allowed) {
                    const U delta=(y+p-x%p)%p;
                    next.push_back(x+period*(delta*iv%p));
                }
            }
            period*=p;
            if (period>1000000) return 2;
            allowed.swap(next);
        }
        std::sort(allowed.begin(),allowed.end());
        if (std::adjacent_find(allowed.begin(),allowed.end())!=allowed.end()) return 3;
        for (U y:allowed)
            for (U i=0;i<3;++i)
                if (!tests[i].allows(step*y)) return 3;
        const U wi=inverse(step,period);
        const auto begin=std::chrono::steady_clock::now();
        U wheel_visits=0,hits=0;
        mpz_class product=1,u;
        if (!allowed.empty()) {
            for (U start:starts) {
                const U max_k=(hi-start)/step;
                const U r=(start%period)*wi%period;
                auto pos=std::lower_bound(allowed.begin(),allowed.end(),r);
                U k;
                if (pos==allowed.end()) {
                    pos=allowed.begin();
                    k=period+*pos-r;
                } else {
                    k=*pos-r;
                }
                while (k<=max_k) {
                    ++wheel_visits;
                    const U x=start+step*k;
                    bool pass=true;
                    for (U i=3;i<tests.size();++i) {
                        if (!tests[i].allows(x)) {
                            pass=false;
                            break;
                        }
                    }
                    if (pass) {
                        ++hits;
                        mpz_mul_ui(u.get_mpz_t(),b.get_mpz_t(),x);
                        u+=a;
                        product*=u;
                        product%=modulus;
                        if (paint) std::cout<<"T "<<x<<'\n';
                    }
                    const U previous=*pos;
                    ++pos;
                    U gap;
                    if (pos==allowed.end()) {
                        pos=allowed.begin();
                        gap=period+*pos-previous;
                    } else {
                        gap=*pos-previous;
                    }
                    if (gap>max_k-k) break;
                    k+=gap;
                }
            }
        }
        rusage stats{};
        if (getrusage(RUSAGE_SELF,&stats)) return 3;
        const auto micros=std::chrono::duration_cast<std::chrono::microseconds>(
            std::chrono::steady_clock::now()-begin).count();
        std::cout<<"R "<<visits<<' '<<wheel_visits<<' '<<hits<<' '
                 <<product.get_str(16)<<' '<<micros<<' '<<stats.ru_maxrss<<' '
                 <<period<<' '<<allowed.size()<<'\n';
    } catch (int) {
        return 2;
    }
}