#include <array>
#include <chrono>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

// Independent maximal-3-valuation state producer for the NEW near-s56 point.
// Checked exact 128-bit positive integers.  Inclusion sources with the same
// destination are aggregated BEFORE division, unlike R8's per-source ceil.
using Z = unsigned __int128;
constexpr int last=1048576, height=180, states=10;
using Row=std::array<Z,height+1>;

Z plus(Z x,Z y) {
    if((~Z(0))-x<y) throw std::overflow_error("checked histogram addition");
    return x+y;
}
std::string decimal(Z n) {
    if(n<10) return std::string(1,char('0'+int(n)));
    return decimal(n/10)+char('0'+int(n%10));
}

int main(int argc,char**argv) {
    if(argc!=2) return 2;
    auto begin=std::chrono::steady_clock::now();
    // Odd-only sieve; inert p has p=3 mod 4.  The p=3 coordinate is excluded.
    std::vector<unsigned char> composite(last/2+1);
    for(int odd=3;1LL*odd*odd<=last;odd+=2) {
        if(composite[odd/2]) continue;
        for(long long k=1LL*odd*odd;k<=last;k+=2*odd) composite[k/2]=1;
    }
    std::array<Row,states> rows{};
    Z scale=1;
    for(int j=0;j<35;++j) scale*=10;
    rows[0][0]=scale;
    int primes=0;
    for(int p=7;p<=last;p+=4) {
        if(composite[p/2]) continue;
        ++primes;
        long long unit=(p-1)/2;
        int e=0;
        while(unit%3==0) {unit/=3;++e;}
        if(e>=states) return 3;
        long long target=unit*unit;
        int shift=0;
        long long power=1;
        while(power<target) {power*=2;++shift;}
        std::array<Row,states> added{};
        Row common{};
        for(int source=0;source<=e;++source)
            for(int j=0;j<=height;++j) common[j]=plus(common[j],rows[source][j]);
        for(int source=e;source<states;++source) {
            const auto &from=(source==e ? common : rows[source]);
            for(int j=0;j<=height;++j) {
                if(from[j]==0) continue;
                int dest=std::min(height,j+shift);
                added[source][dest]=plus(added[source][dest],from[j]/p+(from[j]%p!=0));
            }
        }
        for(int i=0;i<states;++i)
            for(int j=0;j<=height;++j) rows[i][j]=plus(rows[i][j],added[i][j]);
    }
    if(primes!=41071) return 4;
    Z total=0;
    for(auto &row:rows) for(auto &n:row) total=plus(total,n);
    auto elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-begin).count();
    std::ofstream file(argv[1]);
    file<<"{\"schema\":\"R9 independent grouped exact-integer histogram\",\"B0\":"<<last
        <<",\"height\":"<<height<<",\"scale\":\""<<decimal(scale)<<"\",\"prime_count\":"<<primes
        <<",\"total_mass\":\""<<decimal(total)<<"\",\"rows\":[";
    for(int e=0;e<states;++e) {
        if(e)file<<',';
        file<<'[';
        for(int j=0;j<=height;++j) {if(j)file<<',';file<<'\"'<<decimal(rows[e][j])<<'\"';}
        file<<']';
    }
    file<<"],\"elapsed_seconds\":"<<elapsed<<"}\n";
    std::cout<<"all inert primes="<<primes<<"; exact positive states="<<states
             <<"; total mass="<<decimal(total)<<"/"<<decimal(scale)<<"; seconds="<<elapsed<<'\n';
    return file.good()?0:5;
}
