// From here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/compress.cpp -o .work/compress && .work/compress 10000000 400000000 > .work/comp400.txt
#define ORDERS_LIBRARY
#include "exterior.cpp"

struct Order{
    u32 q,h,g;
    bool operator<(const Order& b)const{return q<b.q;}
};
constexpr int W=52,F=22,G=72;
constexpr u64 S=u64(1)<<W;
vector<u32> primes;
vector<uint16_t> table;
vector<Order> panel;
u64 roots[65536];
struct Bucket{
    u64 n=0;
    u128 bottom=0,top=0;
};
struct Result{
    u64 count=0,layers=0,mixed=0,peak=0;
    Bucket part[21][21][2][2];
};
Result results[6];

void sieve(u32 lo,u32 hi){
    composite.assign(hi/2+1,false);
    for(u32 p=3;p<=hi/p;p+=2)if(!composite[p/2]){
        primes.push_back(p);
        for(u32 i=p*p;i<=hi;i+=2*p)composite[i/2]=true;
    }
    panel.reserve(hi>50000000?11000000:hi/5+10);
    for(u32 p=7;p<=hi;p+=4)if(p>lo&&!composite[p/2]){
        u32 h=(p-1)/2,g=h,t=h,top=0;
        auto remove=[&](u32 q){
            do{t/=q;}while(t%q==0);
            while(h%q==0&&power(9,h/q,p)==1)h/=q;
            while(g%q==0&&power(25,g/q,p)==1)g/=q;
            if(h%q==0||g%q==0)top=q;
        };
        for(u32 q:primes){
            if(q>t/q)break;
            if(t%q==0)remove(q);
        }
        if(t>1)remove(t);
        check(top>=3&&panel.size()<panel.capacity()&&power(9,h,p)==1&&power(25,g,p)==1);
        panel.push_back({top,h,g});
    }
    sort(panel.begin(),panel.end());
    vector<bool>().swap(composite);
    // q=3 implies r=1 and otherwise r<=hi/10.
    table.assign(hi/20+1,0);
    for(u32 q:primes){
        if(q>hi/10/q)break;
        for(u32 j=q*q;j<=hi/10;j+=2*q)if(!table[j/2])table[j/2]=uint16_t(q);
    }
}
pair<int,int> omega2(u32 x){
    int a=0,b=0;
    while(x>1){
        check(x/2<table.size());
        u32 q=table[x/2];
        if(!q)q=x;
        (q<=31?a:b)++;
        do{x/=q;}while(x%q==0);
    }
    return {a,b};
}
vector<u32> divisors_small(u32 x){
    vector<u32> v{1};
    while(x>1){
        u32 q=table.at(x/2);
        if(!q)q=x;
        size_t n=v.size();
        u32 d=1;
        do{
            d*=q;x/=q;
            for(size_t i=0;i<n;i++)v.push_back(v[i]*d);
        }while(x%q==0);
    }
    return v;
}
struct Data{
    u32 m,n,r;
    int a,b,sign;
    bool crossed;
    u64 R,C;
    explicit Data(Order z){
        u32 q=z.q,h=z.h,g=z.g,H=max(h,g);
        sign=(h>g)-(h<g);
        m=strip(h,q);n=strip(g,q);
        r=lcm(m,n);auto w=omega2(r);
        a=w.first;b=w.second;
        crossed=r%3==0;
        u64 Z=u64(h)*g;
        if(h/m!=g/n){
            Z=u64(H)*H;
            auto dx=divisors_small(m),dy=divisors_small(n);
            for(auto d:dx)for(auto e:dy){
                u32 k=max(h/d,g/e);
                u128 term=u128(k)*k*d*e;
                if(term<Z)Z=u64(term);
            }
            check(Z>u64(h)*g);
        }
        R=(S+H-1)/H;
        C=root_ceil(((u128(S)*S-1)/Z)+1);
        check(R<=C&&C<=S);
    }
};
void add(const Data& x,const Data& y,Result& part,bool pair){
    const u32 u=gcd(x.m,y.m),v=gcd(x.n,y.n),d=gcd(x.r,y.r);
    auto [a,b]=omega2(d);
    int i=x.a+y.a-a,j=x.b+y.b-b;
    check(i>=0&&j>=0&&i+j<=20);
    const bool cross=x.crossed&&y.crossed&&u%3&&v%3;
    Bucket& p=part.part[i][j][pair][cross];
    const bool like=x.sign==y.sign;
    u128 hi=like?min(u128(x.C)*y.R,u128(x.R)*y.C):u128(x.R)*y.R;
    u128 lo=like?min(u128(x.C-1)*(y.R-1),u128(x.R-1)*(y.C-1)):u128(x.R-1)*(y.R-1);
    u64 uv=u64(u)*v;
    u64 f=uv<65536 ? roots[uv] : root_ceil(u128(uv)<<(2*F));
    check(hi&&f&&hi<=~u128(0)/f);
    p.top+=((hi*f-1)>>(2*W+F-G))+1;
    p.bottom+=(lo*(f-1))>>(2*W+F-G);
    p.n++;
}
#ifndef COMPRESS_LIBRARY
int main(int argc,char**argv){
    if(argc!=3)throw invalid_argument("lo hi");
    u32 lo=stoul(argv[1]),hi=stoul(argv[2]);
    check(hi<=400000000&&lo>=3&&lo<hi);
    rlimit lim{304UL<<20,304UL<<20};
    check(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    auto time=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    sieve(lo,hi);
    cerr<<"sieved "<<panel.size()<<" in "<<time()<<"\n";
    for(u64 m=0;m<65536;m++)roots[m]=root_ceil(u128(m)<<(2*F));
    cout<<"panel "<<lo<<" "<<hi<<" "<<panel.size()<<" "<<W<<" "<<F<<" "<<G<<"\n";
    vector<Data> v;
    u64 total=0;
    int prev=-1;
    for(size_t i=0,k;i<panel.size();i=k){
        const u32 q=panel[i].q;
        int id=band(q);
        if(prev!=id){
            cerr<<"begin "<<id<<" after "<<time()<<" pairs "<<total<<"\n";prev=id;
        }
        k=i+1;
        while(k<panel.size()&&panel[k].q==q)k++;
        auto& part=results[id];
        part.count+=k-i;part.layers++;part.peak=max<u64>(part.peak,k-i);
        check(k-i<1000000);
        v.clear();
        for(size_t j=i;j<k;j++){
            auto p=panel[j];
            v.emplace_back(p);
            auto &t=v.back();
            part.mixed+=p.h/t.m!=p.g/t.n;
        }
        for(size_t j=0;j<v.size();j++){
            add(v[j],v[j],part,false);
            for(size_t t=0;t<j;t++)add(v[j],v[t],part,true);
        }
        total+=(k-i)*(k-i-1)/2;
    }
    for(int k=0;k<6;k++){
        auto& part=results[k];
        cout<<"band "<<k<<" "<<part.count<<" "<<part.layers<<" "<<part.mixed<<" "<<part.peak<<"\n";
        for(int i=0;i<=20;i++)for(int j=0;j+i<=20;j++)
        for(int z=0;z<=1;z++)for(int c=0;c<=1;c++){
            auto& p=part.part[i][j][z][c];if(!p.n)continue;
            cout<<"bucket "<<k<<" "<<i<<" "<<j<<" "<<z<<" "<<c<<" "<<p.n<<" "<<decimal(p.bottom)<<" "<<decimal(p.top)<<"\n";
        }
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"seconds "<<time()<<" pairs "<<total<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
#endif
