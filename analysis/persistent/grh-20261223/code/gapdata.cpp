// Here: bash code/gapdata.sh 0 32
#include "packed.hpp"
#include <chrono>
#include <cmath>
#include <ctime>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
using namespace std;
using namespace packed;
#define chk(test) do{if(!(test))throw logic_error(to_string(__LINE__)+" " #test);}while(false)
using L=__uint128_t;
constexpr Word den=59049, unit=1ull<<52;
static string digs(L x){return x<10?to_string((unsigned)x):digs(x/10)+char('0'+x%10);}
struct Range {
    L lo,hi;
    void add(Range v,Word w){lo+=v.lo*w;hi+=v.hi*w;chk(hi>=lo&&hi<(L(1)<<116));}
};
static Range both(Range a,Range b){return {max(a.lo,b.lo),max(a.hi,b.hi)};}
static Word cube(L y){
    Word x=cbrt((double)y);
    while(L(x)*x*x>y)--x;
    while(L(x+1)*(x+1)*(x+1)<=y)++x;
    return x;
}
constexpr int maxp=8192;
static vector<Word> pp;
static bool prime[maxp+1];
static Word inflate(Word d,Word q) {
    chk(q>=3&&d%q==0);
    while(d%q==0)d/=q;
    Word k=(q<=31?den/3*4:den);
    for(auto l:pp) {
        if(l*l>d)break;
        if(d%l==0){
            do d/=l;while(d%l==0);
            if(l<=31){chk(k%3==0);k=k/3*4;}else k*=2;
        }
    }
    // if q>=8192 then d<2^25 initially, otherwise q bounds all factors
    if(d>1){
        chk(d<q);
        if(d<=31){chk(k%3==0);k=k/3*4;}else k*=2;
    }
    return 5*k;
}
struct Shape{Word u,t,v,a,limit;};
static Shape shape[39];
struct Row {
    Word n=0,old=0,c=0,m=0,p=0,b=0,small=0,div=0,top=0;
    Range sum[5]{};
    void visit(Entry e,int j){
        ++n;
        Word P=e.a*e.b,M=e.p/2;
        // M<=2^38, and P fits Word by the independent ordbins check
        bool before=P>=7000 || P*P*P>M;
        if(before)++old;
#ifdef OLD_ONLY
        if(!before)return;
#else
        if(!before && 10000*P*P<=M)return;
#endif
        Word C=gcd(e.a,e.b),D=M/C;
        bool zero=C>=128 || C*C*C*C*C*C>(1ull<<j);
        bool high=P>=1000000 || 10000*P*P>M;
        if(zero)++c;
        if(high)++m;
        chk((!zero||before)&&high);
        Shape h=shape[j];
        Word A=min(e.a,e.b),B=max(e.a,e.b);
        bool zhigh= P>(1ull<<21);
        if(!zhigh){
            L value=L(P)*P<<60;
            zhigh=value>L(h.limit)*M;
            chk(!zhigh||value>L(h.limit+1)*M);
        }
        bool rem=zhigh&&A>h.a;
        if(rem){++p;chk(before);}
        if(rem&&zero)++b;
        if(high&&!rem) {
            chk(A<=h.v);
            if(B<=h.u)++small;
            else{
                bool hit=(A>h.u||B<=h.v);
                if(!hit){
                    for(Word d=(h.u+1)|1;d<=h.t;d+=2)
                        if(B%d==0){hit=true;break;}
                    if(!hit)for(Word l=h.t+1;l<=h.v;l++)
                        if(prime[l]&&B%l==0){hit=true;break;}
                }
                if(hit)++div;
                else{++top;chk(e.q>h.v&&A<=h.u);}
            }
        }
        Word w=inflate(D,e.q);
        L hg=L(M/e.a)*(M/e.b);
        L y=(L(1)<<78)/hg;
        chk(y>=1&&y<(L(1)<<60));
        Range z{10*unit/D,(10*unit+D-1)/D};
        Range a{21*cube(y*y),21*(cube((y+1)*(y+1))+1)};
        if(before)sum[0].add(both(z,a),w);
        if(zero)sum[1].add(z,w);
        if(rem)sum[2].add(a,w);
        sum[3].add(both(zero?z:Range{},rem?a:Range{}),w);
        sum[4].add(both(zero?z:Range{},high?a:Range{}),w);
    }
    void output(int j){
        cout<<j;
        for(Word a:{n,old,c,m,p,b,small,div,top})cout<<","<<a;
        for(auto x:sum)cout<<","<<digs(x.lo)<<","<<digs(x.hi);
        cout<<"\n";
    }
};
static Row rows[39];
int main(int argc,char**argv){
    chk(argc==3);
    for(Word l=3;l<=maxp;l+=2){
        bool ok=true;
        for(Word p:pp){if(p*p>l)break;if(l%p==0){ok=false;break;}}
        if(ok){pp.push_back(l);prime[l]=true;}
    }
    for(int j=23;j<39;j++){
        auto& h=shape[j];
        chk(bool(cin>>h.u>>h.t>>h.v>>h.a>>h.limit));
        chk(h.v<=maxp && h.t<=h.v && h.a<=h.u);
    }
    int lo=stoi(argv[1]),hi=stoi(argv[2]);chk(0<=lo&&lo<hi&&hi<=256);
    auto start=chrono::steady_clock::now();
    Word ctr[packed::count]{};
    for(int i=lo;i<hi;i++){
        Reader F(path(".work/p",i));
        chk(F.head.lo==border(i)&&F.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            F.start(s);
            while(F.left){
                const Entry e=F.next();
                int j=63-__builtin_clzll(e.p);chk(j>=23&&j<39);
                L P=L(e.a)*e.b;chk(P>0&&P<=UINT64_MAX);
                rows[j].visit(e,j);++ctr[s];
            }
        }
        if((i+1)%8==0||i+1==hi)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<39;j++)if(rows[j].n)rows[j].output(j);
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
