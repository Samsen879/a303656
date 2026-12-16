// Replay: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/pinned.cpp -o .work/pinned && .work/pinned .work/pin_panel.csv 1 > .work/pinned1.txt
// (9) after fixing the 3-primary coordinate. Pure residual rounds are split from the second moment.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <cmath>
#include <unordered_map>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using u32=uint32_t;
using u64=uint64_t;
using u128=__uint128_t;
constexpr u64 grid=1000000000000000000ull;
constexpr u32 head[]={5,7,11,13,17,19,23,29,31,37,41,43};
constexpr int H=sizeof(head)/sizeof(head[0]);
constexpr int width=1<<H;
void check(bool ok){if(!ok) throw logic_error("invalid fee");}
string show(u128 x) {
    string s;
    do{s+='0'+x%10;x/=10;}while(x);
    reverse(s.begin(),s.end());
    return s;
}
u32 strip(u32 a,u32 q=3){while(a%q==0)a/=q;return a;}
struct Row {
    u32 p,a,b,m,n,L,cap,r,headmask;
    u64 den;
    u32 tail,prime[4],r0,signs,flags,depth,root,h,g;
};
struct Cell {
    u64 size=0;
    u128 charge=0;
    void add(u128 v) {
        check(v<=grid);
        size++;
        charge+=v;
    }
};
struct Acc {
    u64 count=0,total=0;
    u128 pure=0;
    Cell bins[2][7][width]{};
    void print(u32 q){
        cout<<"group "<<q<<" "<<count<<" "<<total<<" "<<show(pure)<<"\n";
        for(u32 pair=0;pair<2;pair++)for(u32 n=0;n<=6;n++)for(u32 z=0;z<width;z++){
            auto v=bins[pair][n][z];
            if(v.size)cout<<"bin "<<q<<" "<<pair<<" "<<n<<" "<<z<<" "<<v.size<<" "<<show(v.charge)<<"\n";
        }
    }
};
Acc table[H+1];
inline u128 up(u128 u,u128 d){check(u>0 && d>0);return ((u-1)/d)+1;}
u32 power(u32 a,u32 k,u32 p){
    u64 b=a,x=1;
    for(;k;k>>=1){
        if(k&1) x=x*b%p;
        b=b*b%p;
    }
    return x;
}
u32 selected;
bool dump=false;
u64 tried=0,ntables=0;
vector<u32> freq(10000001),touched;
unordered_map<u64,u32> cachetab;
void phase(Row&x,u32 h,u32 g){
    x.h=h;x.g=g;
    x.r0=lcm(x.a,x.b);
    x.flags=0;
    x.root=(u32)sqrt(x.p)+1;
    u32 i=0,j=0;
    for(u32 s=h/x.a;s>1;s/=3)++i;
    for(u32 s=g/x.b;s>1;s/=3)++j;
    check(max(i,j)<16 && (u64)x.root*x.root>=x.p);
    x.depth=max(i,j);
    u32 ex=power(3,h,x.p),ey=power(5,g,x.p);
    check((ex==1 || ex==x.p-1) && (ey==1 || ey==x.p-1));
    u32 w=j>selected?j-selected:0,t=max(i,w);
    x.flags=i==w ? (1u<<(i+1))-1 : 1u<<t;
    if(ex!=1 || ey!=1)x.flags|=(x.flags<<16);
    x.signs=(x.flags>>16)&1u;
    // The chosen head avoids every possible zero projection at these primes.
    if(x.p==21871 || x.p==2971 || x.p==36451 || x.p==132679 ||
       x.p==240571 || x.p==3346111)x.signs=0;
}
u32 collisions(const Row& x,u32 a,u32 b){
    u32 p=x.p;
    const u64 key=((u64)p<<36)+((u64)a<<18)+b;
    auto it=cachetab.find(key);
    if(it!=cachetab.end())return it->second;
    check(a>1 && b>1 && a<(1u<<18) && b<(1u<<18));
    check(x.h%a==0 && x.g%b==0);
    u32 r=power(9,x.h/a,p),s=power(25,x.g/b,p);
    vector<u32> V;
    for(u32 i=1,y=s;i<b;i++,y=(u64)y*s%p)V.push_back(p+1-y);
    for(u32 j=1,y=r;j<a;j++,y=(u64)y*r%p){
        u32 inv=power(y-1,p-2,p);
        check((u64)inv*(y-1)%p==1);
        for(u32 t:V){
            u32 z=(u64)inv*t%p;
            if(!freq[z]++)touched.push_back(z);
        }
    }
    u32 best=1;
    for(u32 z:touched){
        u32 w=freq[z]+1;
        freq[z]=0;
        if(w<=best || z==p-1)continue;
        u32 v=power(z,x.r0,p),t=0;
        while(t<x.depth && v!=1 && v!=p-1){v=((u64)v*v%p)*v%p;++t;}
        if((v==1 || v==p-1) && ((x.flags>>(t+(v==p-1?16:0)))&1u))best=w;
    }
    touched.clear();
    ++ntables;
    tried+=(u64)(a-1)*(b-1);
    check(best<=min(a,b));
    if(dump)cout<<"ratio "<<p<<" "<<a<<" "<<b<<" "<<best<<"\n";
    cachetab[key]=best;
    return best;
}
u32 bound(const Row& x,u32 a,u32 b,bool full=false){
    if(!full && a==x.a && b==x.b)return x.cap;
    u32 t=min(a,b),z=x.signs?gcd(a,b):0;
    if(t==1 || z==t)return t;
    u64 ab=(u64)a*b;
    t=min(t,(u32)(ab/x.p)+x.root);
    if(ab<=(full?1048576u:16384u))t=min(t,collisions(x,a,b));
    return max(t,z);
}
int main(int argc,char**argv){
    if(argc!=3 && argc!=4)throw invalid_argument("panel m [dump]");
    rlimit cap{1000ul<<20,1000ul<<20};
    check(!setrlimit(RLIMIT_AS,&cap));
    auto start=chrono::steady_clock::now();
    selected=stoul(argv[2]);
    check(selected>0 && selected<=4);
    dump=(argc==4 && string(argv[3])=="dump");
    ifstream f(argv[1]);
    string line;
    check(bool(getline(f,line)));
    map<u32,vector<Row>> rounds;
    u64 rows=0,filtered=0,pairs=0;
    while(getline(f,line)){
        replace(line.begin(),line.end(),',',' ');
        istringstream t(line);
        u32 p,h,k,q;
        check(bool(t>>p>>h>>k>>q));
        ++rows;
        check(p>3 && p%4==3 && p<=10000000 && h>1 && k>1 && h<p && k<p);
        if(q==3 || p==196831 || p==5314411 || p==459271 || p==2558791){ ++filtered;continue; }
        u32 a=strip(h),b=strip(k),m=strip(a,q),n=strip(b,q);
        u32 r=lcm(m,n),L=max(a/m,b/n),z=0,rem=r;
        check(L>=q && lcm(a,b)==L*r && (p-1)%(2*L*r)==0);
        for(int j=0;j<H;++j) if(rem%head[j]==0){
            z|=1u<<j;
            rem=strip(rem,head[j]);
        }
        Row u{};
        u.p=p;u.a=a;u.b=b;u.m=m;u.n=n;u.L=L;u.r=r;u.headmask=z;u.den=(u64)a*b;
        phase(u,h,k);u.cap=bound(u,a,b,true);
        for(u32 d=47;d<=rem/d;d+=2)if(rem%d==0){
            check(u.tail<3);
            u.prime[u.tail++]=d;
            rem=strip(rem,d);
        }
        if(rem>1){check(u.tail<3);u.prime[u.tail++]=rem;}
        if(dump)cout<<"row "<<p<<" "<<a<<" "<<b<<" "<<m<<" "<<n<<" "<<u.cap<<" "<<u.flags<<" "<<u.signs<<"\n";
        rounds[q].push_back(u);
    }
    check(rows>0 && (dump || (rows==332397 && filtered==10)));
    cout<<"info "<<rows<<" "<<filtered<<" "<<rounds.size()<<" "<<selected<<"\n";
    for(auto &kv:rounds){
        u32 q=kv.first;
        Acc& out=table[lower_bound(head,head+H,q)-head];
        out.total+=kv.second.size();
        vector<Row> v;
        for(const auto& x:kv.second){
            if(q<=43 && x.r==1){
                out.count++;
                out.pure+=up((u128)grid*x.cap,x.den);
                continue;
            }
            u32 slice=bound(x,x.a/x.m,x.b/x.n);
            u128 diag=up((u128)grid*x.cap*min(x.cap,slice),(u128)x.den*(x.a/x.m)*(x.b/x.n));
            out.bins[0][x.tail][x.headmask].add(diag);
            for(const auto& y:v){
                u32 u=gcd(x.m,y.m),t=gcd(x.n,y.n);
                u32 tx=bound(x,x.a/u,x.b/t),ty=bound(y,y.a/u,y.b/t);
                u128 num=min({(u128)u*t*x.cap*y.cap,(u128)u*t*x.cap*ty,(u128)u*t*y.cap*tx});
                check(num<=(~u128(0))/grid);
                u128 price=up((u128)grid*num,(u128)x.den*y.den);
                u32 s=x.tail+y.tail;
                for(u32 i=0;i<x.tail;i++)for(u32 j=0;j<y.tail;j++)s-=x.prime[i]==y.prime[j];
                out.bins[1][s][x.headmask|y.headmask].add(price);
                ++pairs;
            }
            v.push_back(x);
        }
    }
    cout<<"pairs "<<pairs<<"\n";
    for(int j=0;j<=H;++j)table[j].print(j==H?0:head[j]);
    rusage u{};getrusage(RUSAGE_SELF,&u);
    cerr<<"tables "<<ntables<<" computations "<<tried<<" ";cerr<<"mixed unordered pairs "<<pairs<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" peak_KiB "<<u.ru_maxrss<<endl;
}
