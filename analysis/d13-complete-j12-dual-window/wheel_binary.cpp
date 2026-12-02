#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
#include <gmpxx.h>

using U=std::uint64_t;
constexpr U STEP=323323,SLOTS=64;
struct Gate{ U p,d; std::vector<unsigned char> ok; };
struct Wheel{ U q=1,di=0; std::vector<U> v{0}; };
U inv(U a,U m){
    long x=0,y=1; U r=m,s=a%m;
    while(s){const U q=r/s,t=r%s;const long z=x-static_cast<long>(q)*y;x=y;y=z;r=s;s=t;}
    if(r!=1)throw 1;
    return (x%static_cast<long>(m)+static_cast<long>(m))%static_cast<long>(m);
}
Wheel extend(const Wheel& old,const Gate& g,const mpz_class& d){
    const U p=g.p,iv=inv(old.q,p);
    Wheel w; w.q=old.q*p; w.v.clear();
    for(U y=0;y<p;++y) if(g.ok[g.d*y%p])
        for(U x:old.v)w.v.push_back(x+old.q*(((y+p-x%p)%p)*iv%p));
    std::sort(w.v.begin(),w.v.end());
    if(std::adjacent_find(w.v.begin(),w.v.end())!=w.v.end())throw 1;
    w.di=inv(mpz_fdiv_ui(d.get_mpz_t(),w.q),w.q);
    return w;
}
U rank(const Wheel& w,U r,U len){
    U ans=(len/w.q)*w.v.size(), upper=r+len%w.q;
    auto it=std::lower_bound(w.v.begin(),w.v.end(),r);
    if(upper<=w.q)return ans+(std::lower_bound(w.v.begin(),w.v.end(),upper)-it);
    return ans+(w.v.end()-it)+(std::lower_bound(w.v.begin(),w.v.end(),upper-w.q)-w.v.begin());
}
struct Line{ U x,t,n; mpz_class u; };
struct Prod{
    U count=0,pending_count=0; mpz_class value=1,pending=1;
    void flush(const mpz_class& mod){
        if(!pending_count)return;
        value*=pending;value%=mod;pending=1;pending_count=0;
    }
    void add(const mpz_class& u,U batch,const mpz_class& mod){
        ++count;pending*=u;if(++pending_count==batch)flush(mod);
    }
};
static void point(U x,U tag){
    char raw[9];
    for(unsigned i=0;i<8;++i)raw[i]=static_cast<char>((x>>(8*i))&255);
    raw[8]=static_cast<char>(tag);
    std::cout.write(raw,9);
}
void scan(U mode,const Wheel& w,U skip,U batch,const std::vector<Gate>& gates,
          const std::vector<Line>& lines,const mpz_class& d,const mpz_class& mod,U predicted,bool emit){
    std::array<Prod,SLOTS> atoms{};
    U visits=0,hits=0;
    const auto begin=std::chrono::steady_clock::now();
    if(!w.v.empty())for(const auto& line:lines){
        const U root=mpz_fdiv_ui(line.u.get_mpz_t(),w.q)*w.di%w.q;
        auto pos=std::lower_bound(w.v.begin(),w.v.end(),root);
        U j;
        if(pos==w.v.end()){pos=w.v.begin();j=w.q+*pos-root;}else j=*pos-root;
        std::array<U,8> r{};
        for(U h=skip;h<8;++h)r[h]=mpz_fdiv_ui(line.u.get_mpz_t(),gates[h].p);
        while(j<line.n){
            ++visits;bool passes=true;
            for(U h=skip;h<8;++h){
                const auto& g=gates[h];
                if(!g.ok[(r[h]+g.d*(j%g.p))%g.p]){passes=false;break;}
            }
            if(passes){
                mpz_class u;
                mpz_mul_ui(u.get_mpz_t(),d.get_mpz_t(),j);u+=line.u;
                atoms[line.t].add(u,batch,mod);
                ++hits;
                if(emit)point(line.x+STEP*j,line.t);
            }
            const U previous=*pos;U gap;
            if(++pos==w.v.end()){pos=w.v.begin();gap=w.q+*pos-previous;}
            else gap=*pos-previous;
            if(gap>=line.n-j)break;
            j+=gap;
        }
    }
    if(visits!=predicted)throw 1;
    point(~U{0},0);
    for(auto& a:atoms)a.flush(mod);
    const auto micros=std::chrono::duration_cast<std::chrono::microseconds>(
        std::chrono::steady_clock::now()-begin).count();
    std::cout<<"R "<<mode<<' '<<visits<<' '<<hits<<' '<<micros<<'\n';
    for(U i=1;i<SLOTS;++i)if(atoms[i].count)
        std::cout<<"A "<<i<<' '<<atoms[i].count<<' '<<atoms[i].value.get_str(16)<<'\n';
}
int main(){
    std::ios::sync_with_stdio(false);std::cin.tie(nullptr);
    static_assert(sizeof(unsigned long)==8);
    mpz_class d,mod;U jobs;
    if(!(std::cin>>d>>mod>>jobs)||d<=0||mod<2||jobs<1||jobs>4)return 2;
    std::vector<Gate> gates;std::array<bool,128> seen{};
    for(U i=0;i<8;++i){
        U p,n;
        if(!(std::cin>>p>>n)||p<2||p>=128||n>p||seen[p])return 2;
        seen[p]=true;
        Gate g{p,mpz_fdiv_ui(d.get_mpz_t(),p),std::vector<unsigned char>(p,0)};
        if(std::gcd(g.d,p)!=1)return 2;
        for(U j=0;j<n;++j){U r;if(!(std::cin>>r)||r>=p||g.ok[r])return 2;g.ok[r]=1;}
        gates.push_back(std::move(g));
    }
    try{
        Wheel w3;
        for(U i=0;i<3;++i)w3=extend(w3,gates[i],d);
        Wheel w4=extend(w3,gates[3],d);
        if(w4.q>100000000||w4.v.size()>1000000)return 2;
        std::cout<<"W "<<w3.q<<' '<<w3.v.size()<<' '<<w4.q<<' '<<w4.v.size()<<'\n';
        for(U id=0;id<jobs;++id){
            U lo,hi,len,go,repeats;mpz_class a,b;
            if(!(std::cin>>a>>b>>lo>>hi>>len>>go>>repeats)||a<=0||b<=0||d!=b*STEP||
                 lo>hi||len>STEP||go>1||repeats>3||(go&&(!repeats||hi-lo>=(U{1}<<39))))return 2;
            std::vector<Line> lines;
            std::vector<unsigned char> marked(STEP,0);
            std::array<U,SLOTS> pre{},c3{},c4{};
            U total=0,total3=0,total4=0;
            for(U i=0;i<len;++i){
                U x,t;
                if(!(std::cin>>x>>t)||x<lo||x>hi||t<1||t>=SLOTS||marked[x%STEP])return 2;
                marked[x%STEP]=1;
                Line z{x,t,1+(hi-x)/STEP,a+b*x};
                const U n3=rank(w3,mpz_fdiv_ui(z.u.get_mpz_t(),w3.q)*w3.di%w3.q,z.n);
                const U n4=rank(w4,mpz_fdiv_ui(z.u.get_mpz_t(),w4.q)*w4.di%w4.q,z.n);
                if(n4>n3||n3>z.n)return 3;
                pre[t]+=z.n;c3[t]+=n3;c4[t]+=n4;total+=z.n;total3+=n3;total4+=n4;
                lines.push_back(std::move(z));
            }
            std::cout<<"J "<<id<<' '<<total<<' '<<total3<<' '<<total4<<'\n';
            for(U i=1;i<SLOTS;++i)if(pre[i])std::cout<<"M "<<i<<' '<<pre[i]<<' '<<c3[i]<<' '<<c4[i]<<'\n';
            if(go){
                if(total>(U{1}<<32)||repeats!=1)return 2;
                std::cout<<"BIN\n";
                scan(2,w4,4,64,gates,lines,d,mod,total4,true);
            }
        }
    }catch(int){return 2;}
}

