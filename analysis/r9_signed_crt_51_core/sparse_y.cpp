#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
struct Row { int p,a,b; int digits=0; std::vector<int> hit; };
std::array<int64_t,1<<18> weight;
int n, known[64], bits[64], residues[64], g[64][64];
uint64_t forward[64];
int64_t clique(uint64_t S, int d, int sign) {
    int64_t z = sign * weight[d];
    while (S) {
        int i=std::countr_zero(S); S &= S-1;
        z += clique(S & forward[i],d | bits[i], -sign);
    }
    return z;
}
int main() {
    std::ios_base::sync_with_stdio(false);
    std::cin >> n;
    if (n<1 || n>62) throw std::runtime_error("row count");
    std::vector<Row> rows(n);
    int X=1,Y=1;
    for (auto &r:rows) {
        std::cin >> r.p >> r.a >> r.b;
        X=std::lcm(X,r.a);Y=std::lcm(Y,r.b);r.hit.resize(r.a);
        for (int &i:r.hit) {
            std::cin >> i;
            if(i < -1 || i>=r.b) throw std::runtime_error("bad hit");
        }
    }
    std::stable_sort(rows.begin(),rows.end(),[](Row const &a,Row const &b){return a.b<b.b;});
    std::vector<int> digit_primes;
    int y=Y;
    for(int q=2;q<=y;++q) while(y%q==0) {digit_primes.push_back(q);y/=q;}
    if (digit_primes.size()>18) throw std::runtime_error("too many digits");
    for (int i=0;i<n;++i) {
        int b=rows[i].b,mask=0;
        for (int j=0;j<int(digit_primes.size());++j)
            if (b%digit_primes[j]==0) { b/=digit_primes[j]; mask|=1<<j; }
        if (b!=1) throw std::runtime_error("digit encoding");
        rows[i].digits=mask;
        for(int j=0;j<n;++j) g[i][j]=std::gcd(rows[i].b,rows[j].b);
    }
    for (int s=0;s<(1<<digit_primes.size());++s) {
        int a=1;
        for (int i=0;i<int(digit_primes.size());++i) if (s>>i&1) a*=digit_primes[i];
        weight[s]=Y/a;
    }
    int64_t survivors=0;
    std::vector<int> cur(n);
    int64_t rejected_slices=0;
    const auto start=std::chrono::steady_clock::now();
    for (int x=0;x<X;++x) {
        int m=0;
        bool reject=false;
        for (int i=0;i<n;++i) {
            const auto &r=rows[i];
            const int k=r.hit[cur[i]];
            if (++cur[i]==r.a) cur[i]=0;
            if(k<0 || reject) continue;
            if(r.b==1) {reject=true; continue;}
            known[m]=i;residues[m]=k;bits[m]=r.digits;forward[m]=0;++m;
        }
        if (reject) {++rejected_slices;continue;}
        for (int i=0;i<m;++i) for(int j=i+1;j<m;++j) {
            const int q=g[known[i]][known[j]];
            if (q==1 || (residues[i]-residues[j])%q==0)
                forward[i]|=uint64_t(1)<<j;
        }
        const auto count = clique((uint64_t(1)<<m)-1,0,1);
        if (count<0 || count>Y) throw std::runtime_error("broken inclusion exclusion");
        survivors+=count;
    }
    std::cout<<X<<" "<<Y<<" "<<survivors<<" rejected_slices "<<rejected_slices
             <<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";
}
