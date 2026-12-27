// Replay: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/ordinary.cpp -lgmpxx -lgmp -o .work/ordinary && .work/ordinary 15 6 40000 200000000 > .work/ordinary15.txt
// Product distribution of two odd smooth integers, with saturated upward-rounded logs.
// Index i means min(N,sum ceil(f*log2(prime)) per prime factor, with multiplicities).
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using u32=uint32_t;
using u64=uint64_t;
using u128=__uint128_t;
constexpr u64 grid=1ull<<44;
constexpr u32 bound=10000000;
constexpr u64 high=1ull<<59;
void check(bool t){if(!t)throw logic_error("ordinary DP");}
u64 cap(u128 n,u128 d){
    if(!n)return 0;
    check(d>0);
    u128 r=(n-1)/d+1;
    check(r<high);
    return (u64)r;
}
u32 bits(u32 n,u32 k){
    mpz_class a; mpz_ui_pow_ui(a.get_mpz_t(),n,k);
    return mpz_sizeinbase(a.get_mpz_t(),2);
}
struct Rates {
    // Return denominator z of delta=1/z. For the ordinary diagnostic.
    int operator()(int q)const{return q<=31?4:5;}
} rates;
int band(u32 q){return q==3?0:q<=31?1:q<=97?2:q<=997?3:q<=9973?4:5;}
struct Bucket {
    u64 processed=0,dp=0,untested=0;
    void add(u64 x,bool rough){++processed;(rough?untested:dp)+=x;}
    void show(int i)const{cout<<"band "<<i<<" "<<processed<<" "<<dp<<" "<<untested<<"\n";}
};

template<unsigned W,unsigned cyc>
class Distribution {
    using Table=vector<u64>;
    const u32 N,L;
    const size_t S;
    Table A,H,C;
    vector<u32> go;
    u32 q=0,d=0;
    u64 pp=0;
    u32 ix(u32 i,u32 x)const{return i*W+x;}
    size_t idx(u32 a,u32 b)const{return (size_t)a*S+b;}
    u32 move(u32 x)const{return ((u64)q*x)%W;}
    void terminal(u32 a,u32 b,u64 x,bool both){
        for(u32 j=0;j<cyc;j++){
            a=go[a];
            if(both)b=go[b];
            // q^{-1-j} /(1-q^-cyc)
            H[idx(a,b)]+=cap((u128)x*(pp/q),pp-1);
            x=cap(x,q);
        }
    }
    // H = (1 - shift/q)^(-1) V. shift increments the first scale/residue, or both.
    void grow(const Table& V,bool both){
        H=V;
        for(u32 i=0;i<=N;i++)for(u32 j=0;j<=N;j++){
            if(i==N && (!both || j==N))continue;
            for(u32 r=0;r<W;r++){
                u32 a=ix(i,r);
                for(u32 s=0;s<W;s++){
                    u32 b=ix(j,s);
                    u64 x=H[idx(a,b)];
                    if(x)H[idx(go[a],both?go[b]:b)]+=(x-1)/q+1;
                }
            }
        }
        // Copy just the terminal strip before any cyclic image is added.
        size_t first=idx(ix(N,0),0);
        Table rim(H.begin()+first,H.end());
        for(u32 a=N*W;a<S;a++)for(u32 b=(both?N*W:0);b<S;b++){
            u64 x=rim[idx(a,b)-first];
            if(x)terminal(a,b,x,both);
        }
    }
    u64 top(){
        Table T(S,0);
        for(u32 i=0;i<=N;i++){
            u32 k=max(1u,(N-i+d-1)/d);
            for(u32 r=0;r<W;r++){
                u32 x=r;
                for(u32 j=1;j<k;j++)x=move(x);
                u64 s=0;
                for(u32 j=0;j<cyc;j++){
                    x=move(x);
                    s=s*q+(gcd(2*x+1,W)==1);
                }
                // s/(q^cyc-1) times q^(1-k).
                u64 c=cap((u128)grid*s,pp-1);
                for(u32 j=1;j<k;j++)c=cap(c,q);
                T[ix(i,r)]=c;
            }
        }
        u128 total=0;
        for(u32 a=0;a<S;a++){
            u128 t=0;
            for(u32 b=0;b<S;b++)t+=(u128)A[idx(a,b)]*T[b];
            total+=(u128)T[a]*cap(t,grid);
        }
        return cap(total,grid);
    }
    void insert(){
        grow(A,false);
        // Sum the two off-diagonal geometric tails, then the common diagonal.
        for(u32 a=0;a<S;a++)for(u32 b=0;b<S;b++){
            u64 x=H[idx(a,b)],y=H[idx(b,a)];
            check(x<high && y<high && A[idx(a,b)]==A[idx(b,a)] && x>=A[idx(a,b)]);
            C[idx(a,b)]=x+y-A[idx(a,b)];
        }
        grow(C,true);
        u32 z=rates(q);
        u128 mass=0;
        for(size_t i=0;i<A.size();i++){
            check(A[i]<=H[i] && H[i]<high);
            A[i]=H[i]+(H[i]-A[i]+z-2)/(z-1);
            mass+=A[i];
        }
        check(mass<high);
    }
public:
    Distribution(u32 f,u32 limit):N(bits(limit,f)),L(f),S((N+1)*W),A(S*S),H(S*S),C(S*S),go(S) {
        A[idx(1%W,1%W)]=grid;
    }
    u64 step(u32 prime){
        q=prime;
        d=bits(q,L);
        pp=1;
        for(u32 i=0;i<cyc;i++)pp*=q;
        check(pp>q || cyc==1);
        for(u32 i=0;i<W;i++)check(move(i)==(u128)move(i)*pp%W);
        for(u32 a=0;a<S;a++) go[a]=ix(min(N,a/W+d),move(a%W));
        u64 b=top();
        insert();
        return b;
    }
    u64 mass()const{
        return accumulate(A.begin(),A.end(),0ull);
    }
};

template<unsigned W,unsigned cyc>
void run(u32 f,u32 last,u32 limit){
    const auto start=chrono::steady_clock::now();
    Distribution<W,cyc> x(f,limit);
    vector<bool> composite(bound+1,false);
    for(u32 p=3;p<=bound/p;p+=2)if(!composite[p]){
        for(u32 j=p*p;j<=bound;j+=2*p)composite[j]=true;
    }
    Bucket B[6];
    u64 g=grid;
    cout<<"input "<<W<<" "<<cyc<<" "<<f<<" "<<last<<" "<<limit<<" "<<bound<<" "<<grid<<endl;
    for(u32 q=3;q<=bound;q+=2)if(!composite[q]){
        u32 z=rates(q);
        u64 term=0;
        if(q<=last)term=x.step(q);
        else term=cap(g,(u64)(q-1)*(q-1));
        term=cap((u128)term*z*z,4*(z-1));
        B[band(q)].add(term,q>last);
        if(q<=997)cout<<"q "<<q<<" "<<term<<"\n";
        g+=cap((u128)g*(3*q-1)*z,(u128)(q-1)*(q-1)*(z-1));
        check(g<high);
        if(q%1000==1 && q<=last)cerr<<q<<" "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"s\n";
    }
    for(int i=0;i<6;i++)B[i].show(i);
    cout<<"end "<<x.mass()<<" "<<g<<"\n";
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"time "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" peak KiB "<<ru.ru_maxrss<<endl;
}
int main(int argc,char**argv){
    if(argc!=5)throw invalid_argument("residue modulus grid-resolution last-DP-prime lower-bound-D");
    u32 W=stoul(argv[1]),f=stoul(argv[2]),q=stoul(argv[3]),n=stoul(argv[4]);
    check(1<=f && f<=16 && 3<=q && q<=60000 && 1<=n && n<=1000000000);
    rlimit lim{2200ul<<20,2200ul<<20};
    check(!setrlimit(RLIMIT_AS,&lim));
    switch(W){
        case 1:run<1,1>(f,q,n);break;
        case 3:run<3,2>(f,q,n);break;
        case 5:run<5,4>(f,q,n);break;
        case 15:run<15,4>(f,q,n);break;
        default:throw invalid_argument("bad residue modulus");
    }
}
