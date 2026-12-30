// Replay: bash code/q31range.sh build && bash code/q31range.sh 18 24 7 11 24 1
// C <= 2^b, 2^lo <= M < 2^hi. Order D runs through odd 31-smooth integers.
#include <algorithm>
#include <array>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using U=std::uint64_t;
using B=__uint128_t;
static void check(bool ok){ if(!ok)throw std::logic_error("q31range"); }
static std::string decimal(B n){
    std::string s;
    do{s+=char('0'+n%10);n/=10;}while(n);
    std::reverse(s.begin(),s.end());
    return s;
}
static constexpr int ps[]={3,5,7,11,13,17,19,23,29,31};
static constexpr int S=76;
struct Mod {
    U m,a,one;
    explicit Mod(U n):m(n),a(1),one((U(0)-n)%n){
        for(int i=0;i<6;++i)a*=2-n*a;
        a=U(0)-a;
    }
    U mul(U x,U y)const{
        B t=B(x)*y;
        U r=(t+B(U(t)*a)*m)>>64;
        return r>=m?r-m:r;
    }
    template<int base> U power(U d)const{
        U b=U((B(base)*one)%m),y=b;
        for(int j=62-__builtin_clzll(d);j>=0;--j){
            y=mul(y,y);
            if((d>>j)&1){
                if constexpr(base==3){
                    y+=2*y;
                    if(y>=2*m)y-=2*m;
                    if(y>=m)y-=m;
                }else y=mul(y,b);
            }
        }
        return y;
    }
    template<int base> bool pass(U d)const{
        U r=power<base>(d);
        return r==one||r==m-one;
    }
    // Subtract R from a scaled residue with no unsigned underflow.
    template<int base> U diff(U d)const{
        U z=power<base>(d);
        return z>=one?z-one:one-z;
    }
    template<int base> U reduce(U n,int p)const{
        while(n%p==0&&diff<base>(n/p)==0)n/=p;
        return n;
    }
};
static U gamma16(U d,U h,U g){
    U n=std::gcd(h,g),k=d/n;
    if(B(16)*k<=n||std::max(h,g)==d)return 16;
    B t=(B(41*41*41)*k+n-1)/n;
    U l=0,r=U(1)<<26;
    check(B(r)*r*r>=t);
    while(r-l>1){
        U m=(l+r)>>1;
        if(B(m)*m*m<t)l=m;else r=m;
    }
    check(r>=16);
    return std::min(r,16*(d/std::max(h,g)));
}
struct Sieve {
    int p;
    std::vector<int> start;
    explicit Sieve(int n):p(n),start(n,-1){
        std::vector<int> inverse(n);
        inverse[1]=1;
        for(int t=2;t<n;++t)inverse[t]=n-(n/t)*inverse[n%t]%n;
        for(int d=1;d<n;++d){
            int z=(n-inverse[2*d%n]+n-1)%n;
            if(z&1)z+=n;
            start[d]=z/2;
            check((2*d*(2*start[d]+1)+1)%n==0);
        }
    }
};
struct Stats{
    U orders=0,raw=0,tested=0,base3=0,base5=0,distinct=0,hits=0,heavy=0,cap=0,top=0;
    B cost=0,plain=0,psum=0;
    void print(int j,int i) const{
        std::cout<<"row "<<j<<' '<<ps[i]<<' '<<orders<<' '<<raw<<' '<<tested<<' '
            <<base3<<' '<<base5<<' '<<distinct<<' '<<hits<<' '<<heavy<<' '<<cap<<' '<<top
            <<' '<<decimal(cost)<<' '<<decimal(plain)<<' '<<decimal(psum)<<'\n';
    }
};
struct Run {
    U R,T,X,Y;
    int b,dlo,dhi,output;
    int primes[10]{};
    std::vector<Sieve> sieve;
    std::array<std::uint8_t,32768> mark{};
    Stats rows[61][10]{};
    Run(int lo,int hi,int bc,int i,int k,int show):
        b(bc),dlo(i),dhi(k),output(show){
        check(18<=lo&&lo<hi&&hi<=60&&1<=b&&b<=16&&2*b+1<=lo);
        check(lo-b<=i&&i<k&&k<=hi&&0<=show&&show<=1);
        R=U(1)<<lo;T=U(1)<<hi;X=U(1)<<i;Y=U(1)<<k;
        for(int p=3;p<=2039;p+=2){
            bool ok=true;
            for(int q=3;q*q<=p;q+=2)if(p%q==0)ok=false;
            if(ok)sieve.emplace_back(p);
        }
        std::cout<<"bounds "<<lo<<' '<<hi<<' '<<b<<' '<<i<<' '<<k<<' '<<S<<'\n';
    }
    void range(U d,int num,int which){
        int l=(((R-1)/d)+1)/2;
        int h=(std::min((U(1)<<b)-1,(T-1)/d)+1)/2;
        if(l>=h)return;
        U den3=1;
        for(int a=0;a<num;++a)den3*=3;
        B top=(B(5)<<(S+2*num));
        B bot=B(d)*den3*16;
        Stats& r=rows[63-__builtin_clzll(d)][which];
        ++r.orders;r.raw+=h-l;
        std::fill(mark.begin()+l,mark.begin()+h,0);
        int bound=std::min(2039,(h-l)/3+13);
        for(const auto& col:sieve){
            int p=col.p;if(p>bound)break;
            int v=col.start[d%p];if(v<0)continue;
            if(v<l)v+=((l-v+p-1)/p)*p;
            for(;v<h;v+=p)mark[v]=1;
        }
        U count=0;
        for(int j=l;j<h;++j)if(!mark[j]){
            ++r.tested;
            U c=2*j+1,P=2*d*c+1;
            Mod m(P);
            if(!m.pass<3>(d))continue;
            ++r.base3;
            if(!m.pass<5>(d))continue;
            ++r.base5;
            bool ok=true;
            for(int a=0;a<num&&ok;++a){
                U e=d/primes[a];
                ok=std::gcd(P,std::gcd(m.diff<9>(e),m.diff<25>(e)))==1;
            }
            if(!ok)continue;
            // Every prime divisor has joint order d, so P < (2d+1)^2 is prime.
            check(d>c&&P>2*R&&P<2*T);
            U H=d,G=d;
            for(int a=0;a<num;++a){
                H=m.reduce<9>(H,primes[a]);
                G=m.reduce<25>(G,primes[a]);
            }
            check(std::lcm(H,G)==d);
            ++count;++r.hits;r.psum+=P;
            U w=gamma16(d,H,G);
            r.heavy+=w>16;
            r.cap=std::max(r.cap,c);r.top=std::max(r.top,w);
            check(w<=(U(1)<<26));
            r.cost+=(top*w+bot-1)/bot;
            r.plain+=(top*16+bot-1)/bot;
            if(output)std::cout<<"hit "<<P<<' '<<d<<' '<<c<<' '<<H<<' '<<G<<' '<<w<<'\n';
        }
        r.distinct+=count>0;
    }
    void walk(U d,int start,int s){
        for(int i=start;i<10;++i){
            U t=ps[i],n=d;
            primes[s]=t;
            while(n<=(Y-1)/t){
                n*=t;
                if(n>=X)range(n,s+1,i);
                if(i<9)walk(n,i+1,s+1);
            }
        }
    }
    void run(){
        walk(1,0,0);
        for(int i=dlo;i<dhi;++i)
            for(int j=0;j<10;++j)rows[i][j].print(i,j);
        std::cerr<<"q31range cpu "<<double(clock())/CLOCKS_PER_SEC<<'\n';
    }
};
#ifndef TEST_Q31
int main(int argc,char**argv){
    check(argc==7);
    Run(std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3]),
        std::stoi(argv[4]),std::stoi(argv[5]),std::stoi(argv[6])).run();
}
#endif
