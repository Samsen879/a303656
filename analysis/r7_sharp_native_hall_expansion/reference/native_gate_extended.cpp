#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

// Self-contained extended native gate.  No files or external libraries are read.
// Compile: g++ -std=c++20 -O3 -Wall -Wextra -pedantic native_gate_extended.cpp -o native_gate_extended
// Run:     ./native_gate_extended [N]    (default N=10000000)
// Domain: integer x>=34, H>=33, x+H<=N.  Inner source interval is
// [x-1, x+H-34], equivalently (x-2, x+H-34].
// The only tested coefficients are 3/1 and 405/134.  A finite pass is not a
// statement about any larger N.  All products and interval counts use 64 bits.

using i64=std::int64_t;
using u64=std::uint64_t;
using u32=std::uint32_t;
using Clock=std::chrono::steady_clock;
constexpr std::array<u32,9> S={2,4,6,8,10,14,26,28,34};

double seconds(Clock::time_point a,Clock::time_point b) {
    return std::chrono::duration<double>(b-a).count();
}

struct Window {
    i64 slack=std::numeric_limits<i64>::max();
    u32 x=0,y=0,U=0,B=0;
};

struct Gate {
    i64 p,q;
    i64 maximum=std::numeric_limits<i64>::min();
    u32 arg=0;
    Window minimum,first_negative;
    u64 negative_endpoints=0;
    Gate(i64 numerator,i64 denominator):p(numerator),q(denominator){}
    void step(u32 y,const std::vector<u32>& C,const std::vector<u32>& P) {
        // At endpoint y, allowable starts are exactly 34<=x<=y-33.
        const u32 x=y-33;
        const i64 right=q*i64(P[x])-p*i64(C[x-2]);
        if(right>maximum){maximum=right;arg=x;}
        const i64 delta=q*i64(P[y])-p*i64(C[y-34])-maximum;
        Window w{delta,arg,y,P[y]-P[arg],C[y-34]-C[arg-2]};
        if(q*i64(w.U)-p*i64(w.B)!=delta)
            throw std::runtime_error("prefix witness mismatch");
        if(delta<minimum.slack)minimum=w;
        if(delta<0){
            ++negative_endpoints;
            if(first_negative.x==0)first_negative=w;
            if(w.B==0)throw std::runtime_error("negative slack with no source");
        }
    }
};

void print_window(const Window& w,const std::vector<std::uint8_t>& b) {
    if(w.x==0){std::cout<<"null";return;}
    u32 even=0,odd=0;
    for(u32 m=w.x-1;m<=w.y-34;++m)
        if(b[m])((m&1)?odd:even)++;
    if(even+odd!=w.B)throw std::runtime_error("source parity mismatch");
    std::cout<<"{\"slack\":"<<w.slack<<",\"x\":"<<w.x
             <<",\"y\":"<<w.y<<",\"H\":"<<w.y-w.x
             <<",\"Binner\":"<<w.B<<",\"Be\":"<<even<<",\"Bo\":"<<odd
             <<",\"U\":"<<w.U<<",\"E\":"<<w.y-w.x-w.U<<'}';
}

int main(int argc,char** argv) {
    const u64 requested=argc>1?std::stoull(argv[1]):10000000ULL;
    if(requested<67 || requested>10000000ULL || argc>2)
        throw std::runtime_error("expected 67<=N<=10000000");
    const u32 N=u32(requested);
    const auto begin=Clock::now();

    // Independent implementation 1: the sum-of-two-squares valuation criterion.
    // For each prime p=3 mod 4, odd exact valuations p^(2j+1)||m are forbidden.
    std::vector<std::uint8_t>b(N+1,1);
    {
        std::vector<std::uint8_t>composite(N+1,0);
        for(u32 p=2;p<=N;++p)if(!composite[p]){
            if(u64(p)*p<=N)
                for(u64 m=u64(p)*p;m<=N;m+=p)composite[std::size_t(m)]=1;
            if((p&3)!=3)continue;
            for(u64 power=p;power<=N;){
                for(u64 m=power;m<=N;m+=power)
                    if((m/power)%p!=0)b[std::size_t(m)]=0;
                const u64 square=u64(p)*p;
                if(power>N/square)break;
                power*=square;
            }
        }
    }
    const auto valuations_done=Clock::now();

    // Independent implementation 2: enumerate all a^2+b^2 with 0<=a<=b.
    // This checks every b(m), including b(0)=1, over the entire actual range.
    u64 coordinate_pairs=0;
    {
        std::vector<std::uint8_t>by_squares(N+1,0);
        for(u64 a=0;2*a*a<=N;++a)
            for(u64 z=a;a*a+z*z<=N;++z){
                by_squares[std::size_t(a*a+z*z)]=1;
                ++coordinate_pairs;
            }
        for(u32 m=0;m<=N;++m)
            if(b[m]!=by_squares[m])
                throw std::runtime_error("valuation / square disagreement at "+std::to_string(m));
    }
    const auto crosscheck_done=Clock::now();

    // Forward images implement the actual complete nine-shift union.
    std::vector<std::uint8_t>u(N+1,0);
    for(u32 m=0;m<=N;++m)if(b[m])
        for(u32 s:S)if(u64(m)+s<=N)u[m+s]=1;
    const auto union_done=Clock::now();

    std::vector<u32>C(N+1),P(N+1);
    C[0]=b[0];P[0]=u[0];
    for(u32 n=1;n<=N;++n){C[n]=C[n-1]+b[n];P[n]=P[n-1]+u[n];}
    const u64 length=u64(N)-66;
    const u64 total=length*(length+1)/2;
    u64 run=0,empty=0;
    for(u32 m=33;m<=N-34;++m){
        if(b[m]){empty+=run*(run+1)/2;run=0;}else ++run;
    }
    empty+=run*(run+1)/2;

    std::array<Gate,2>gates={Gate(3,1),Gate(405,134)};
    for(u32 y=67;y<=N;++y)for(auto& g:gates)g.step(y,C,P);
    const auto finished=Clock::now();
    if(N==10000){
        if(total!=49347145 || empty!=21829)
            throw std::runtime_error("N=10000 domain control failed");
        for(const auto& g:gates)
            if(g.minimum.x!=35 || g.minimum.y!=444 || g.minimum.U!=405
               || g.minimum.B!=134 || g.minimum.slack!=(g.p==3?3:0))
                throw std::runtime_error("N=10000 gate control failed");
    }

    std::cout<<"{\n  \"N\":"<<N<<",\n  \"domain\":\"integer x>=34, H>=33, x+H<=N\",\n"
             <<"  \"total_windows\":"<<total<<",\n  \"zero_inner_windows\":"<<empty
             <<",\n  \"positive_inner_windows\":"<<total-empty
             <<",\n  \"b_count_0_through_N\":"<<C[N]
             <<",\n  \"u_count_0_through_N\":"<<P[N]
             <<",\n  \"coordinate_pairs_enumerated\":"<<coordinate_pairs
             <<",\n  \"full_b_independent_crosscheck\":true,\n  \"gates\":[\n";
    for(std::size_t j=0;j<gates.size();++j){
        const auto& g=gates[j];
        std::cout<<"    {\"p\":"<<g.p<<",\"q\":"<<g.q
                 <<",\"status\":\""<<(g.minimum.slack>=0?"FINITE_PASS":"COUNTEREXAMPLE")
                 <<"\",\"negative_endpoints\":"<<g.negative_endpoints<<",\"minimum\":";
        print_window(g.minimum,b);
        std::cout<<",\"first_negative\":";print_window(g.first_negative,b);
        std::cout<<'}'<<(j+1==gates.size()?"\n":",\n");
    }
    std::cout<<"  ],\n  \"seconds\":{\"valuation_sieve\":"<<seconds(begin,valuations_done)
             <<",\"independent_square_crosscheck\":"<<seconds(valuations_done,crosscheck_done)
             <<",\"forward_union\":"<<seconds(crosscheck_done,union_done)
             <<",\"prefix_counts_and_two_oracles\":"<<seconds(union_done,finished)
             <<",\"total\":"<<seconds(begin,finished)<<"}\n}\n";
}
