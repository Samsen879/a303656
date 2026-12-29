// Here: bash code/holdout.sh 256 257 sample
// Hold out p > 2^39. A complete scalar path is kept as a verifier.
#define BRIDGE_43
#define BRIDGE_OFFSET
#define BRIDGE_LADDER
#define BRIDGE_GENERATOR_ONLY
#include "extend.cpp"
#include <array>
#include <map>
#ifdef __AVX512IFMA__
#include <immintrin.h>
#endif
using U=Word;
using B=GenWide;
using Clock=chrono::steady_clock;
inline int lg(U n){chk(n);return 63-__builtin_clzll(n);}
struct Sums{
    U box=0,rare=0,active=0,small=0,big=0,second=0,n=0;
    B c2=0,p6=0,joint=0;
};
using Key=pair<int,int>;
#ifdef RECORD_CHARGE
#include <fstream>
static string wide(B);
#include "holdcharge.hpp"
#ifdef ROW_SPLIT
#include "splitrows.hpp"
#include "paircash.hpp"
#ifndef ROW_GAMMA
#define ROW_GAMMA
#endif
#ifdef ROW_GAMMA
#include "rowextra.hpp"
#endif
#endif
#endif
#ifdef COLLECT_CRITICAL
#include "critical.hpp"
#endif
#ifdef COLLECT_CROSS
#include "crossdata.hpp"
#endif
struct Batch{
#ifdef COLLECT_CROSS
    crossdata::Group crosses;
#endif
#ifdef COLLECT_CRITICAL
    critical::Census census;
#endif
    int j;
    U n=0,admit=0;
    U steps[12]{};
    map<Key,Sums> cells;
#ifdef RECORD_CHARGE
    Account acct;
#ifdef ROW_SPLIT
    SplitRows rows;
    PairCash cash;
#ifdef ROW_GAMMA
    RowExtra extra;
#endif
#endif
#endif
    explicit Batch(int window):j(window){chk(j>=38&&j<=42);}
    void record(const Entry& e){
        U M=e.p>>1,c=gcd(e.a,e.b),D=M/c,k=(e.a/c)*(e.b/c),h=D/k;
        B big=B(e.a)*e.b;
        chk(h*k==D&&M==c*D&&big==B(c)*c*k);
        int d=lg(D),w=lg(h);
        bool box=3*(d+w)<5*j;
        bool rare=big>=100000 || big*big*big>M;
        bool active=big>=100000 || big*big*big>(1ull<<j);
        bool hi=c>=256 || c*c*c*c*c*c>(1ull<<j);
        bool high=big>=1000000 || 10000*big*big>M;
        chk((!rare||box)&&(!active||rare)&&(!hi||active)&&j==lg(e.p));
#ifdef ROW_GAMMA
        extra.see(e,c,D,k,high);
#endif
#ifdef COLLECT_CROSS
        if(hi||high)crosses.collect(e);
#endif
        if(!box&&!high)return;
#ifdef COLLECT_CRITICAL
        if(rare)census.add(e,j);
#endif
#ifdef RECORD_CHARGE
        acct.pay(D,h,e.q,box,rare,active,hi||high);
#ifdef ROW_SPLIT
        if(rare)rows.pay(e,j);
        if(hi||high)cash.pay(j,M,c,D,big,h,hi,high);
#endif
#endif
        Sums& t=cells[{d,w}];t.n++;
        t.box+=box;t.rare+=rare;t.active+=active;
        t.small+=hi;t.big+=high;t.second+=(hi||high);
        if(active){
            // P^(3/5) upward, rounded to the next integer. Use a bin when P is large.
            unsigned r=0;
            while((big>>r)>=(1u<<20))r+=5;
            B p=((big-1)>>r)+1,u=p*p*p;
            U a=0;
            for(U m=1<<12;m;m/=2){
                B x=a+m;
                if(x*x*x*x*x<u)a+=m;
            }
            U val=a+1;
            chk(B(val)*val*val*val*val>=u);
            B b=B(val)<<(3*(r/5));
            B z=B(c)*c;
            t.c2+=z;t.p6+=b;t.joint+=max(z,b);
        }
    }
};
static string wide(B x){
    string s;do{s+=char('0'+x%10);x/=10;}while(x);reverse(s.begin(),s.end());return s;
}
struct Ticket{
    U p,inv,one,factor;
    B known;
    unsigned row,k;
};
constexpr U mask=(1ull<<52)-1;
#ifdef __AVX512IFMA__
using Vec=__m512i;
inline Vec square52(Vec a,Vec mod,Vec inv){
    // Montgomery reduction (R=2^52). Low digits of a^2 and k*p agree exactly.
    Vec zero=_mm512_setzero_si512();
    Vec k=_mm512_madd52lo_epu64(zero,_mm512_madd52lo_epu64(zero,a,a),inv);
    return _mm512_sub_epi64(_mm512_madd52hi_epu64(mod,a,a),
                            _mm512_madd52hi_epu64(zero,k,mod));
}
inline void trial(const U* p,const U* inv,const U* one,const U* exp,int width,U* nine,U* tf){
    Vec a=_mm512_loadu_si512(one),b=a,mod=_mm512_loadu_si512(p),iv=_mm512_loadu_si512(inv);
    Vec ex=_mm512_sllv_epi64(_mm512_loadu_si512(exp),_mm512_set1_epi64(64-width));
    for(int i=0;i<width;i++){
        Vec x=square52(a,mod,iv),y=square52(b,mod,iv);
        __mmask8 enabled=_mm512_movepi64_mask(ex);
        ex=_mm512_add_epi64(ex,ex);
        a=_mm512_mask_add_epi64(x,enabled,x,_mm512_slli_epi64(x,1));
        b=_mm512_mask_add_epi64(y,enabled,y,_mm512_slli_epi64(y,2));
    }
    _mm512_storeu_si512(nine,square52(a,mod,iv));
    _mm512_storeu_si512(tf,square52(b,mod,iv));
}
#else
inline void trial(const U* p,const U*,const U* one,const U* exp,int,U* nine,U* tf){
    for(int i=0;i<8;i++)if(p[i]){
        Arithmetic z(p[i]);
        nine[i]=z.one(9,exp[i])?one[i]:0;
        tf[i]=z.one(25,exp[i])?one[i]:0;
    }
}
#endif
struct Segment{
    struct Step{I l,at;};
    vector<Step> ps,fs;
    vector<I> index,live;
    vector<Factorization> fac;
    vector<Ticket> work;
    U left=0,right=0;
    Segment(U lo,U hi):left(lo/4),right(hi/4){
        chk(1ull<<38<=lo&&lo<hi&&hi<=1ull<<43&&lo%4==0&&hi%4==0);
        vector<unsigned char> comp(1ull<<22);
        for(I l=3;U(l)*l<hi;l+=2)if(!comp[l]){
            I r=I(left%l),t=(l%4==1?(3*l-3)/4:(l-3)/4);
            ps.push_back({l,(t+l-r)%l});
            if(U(l)*l<hi/2)fs.push_back({l,((l-1)/2+l-r)%l});
            for(U i=U(l)*l;i<comp.size();i+=2*l)comp[i]=1;
        }
    }
    void next(Batch& out,bool verify){
        I len=I(min<U>(right-left,1u<<18));
        index.assign(len,0);
        for(auto& a:ps){
            I i=a.at;
            for(;i<len;i+=a.l)index[i]=~I(0);
            a.at=i-len;
        }
        live.clear();
        for(I i=0;i<len;i++)if(!index[i]){
            index[i]=I(live.size());live.push_back(i);
        }
        fac.resize(live.size());
        for(auto& a:fac)a.k=0;
        for(auto& a:fs){
            I i=a.at;
            for(;i<len;i+=a.l)if(index[i]!=~I(0))fac[index[i]].append(a.l);
            a.at=i-len;
        }
        work.clear();out.n+=live.size();
        for(unsigned i=0;i<live.size();i++){
            U p=(left+live[i])*4+3,m=p/2;
            auto& s=fac[i];
            U q=m;
            for(unsigned r=0;r<s.k;r++){
                U l=s.f[r];chk(q%l==0);
                do{q/=l;}while(q%l==0);
            }
            chk(q>1||s.k);
            U inv=1;
            for(unsigned r=0;r<6;r++)inv*=2-inv*p;
            chk(inv*p==1);
            work.push_back({p,inv&mask,(1ull<<52)%p,q,1,i,s.k});
        }
        int cut=(5*out.j+2)/3+1;
        // Test each distinct factor in decreasing order, compact surviving rows.
        for(unsigned step=0;!work.empty();step++){
            chk(step<11);
            unsigned keep=0;
            for(unsigned base=0;base<work.size();base+=8){
                U mod[8]{},iv[8]{},one[8]{},ex[8]{},a[8],b[8],factor[8]{};
                unsigned end=min<unsigned>(8,work.size()-base);
                U bits=0;
                for(unsigned i=0;i<end;i++){
                    auto& t=work[base+i];
                    U u=t.factor;
                    if(u==1){chk(t.k>0);u=fac[t.row].f[--t.k];}
                    else t.factor=1;
                    mod[i]=t.p;iv[i]=t.inv;one[i]=t.one;
                    U v=(t.p/2)/u;
                    chk(v&&u*v==t.p/2);
                    factor[i]=u;
                    if(u<=v)while(v%u==0){v/=u;factor[i]*=u;}
                    ex[i]=(t.p/2)/u;
                    bits|=ex[i];
                }
                trial(mod,iv,one,ex,lg(bits)+1,a,b);
                for(unsigned i=0;i<end;i++){
                    auto t=work[base+i];
                    chk(a[i]<2*t.p&&b[i]<2*t.p);
                    const bool s=a[i]==t.one||a[i]==t.one+t.p;
                    const bool u=b[i]==t.one||b[i]==t.one+t.p;
                    if(verify){
                        Arithmetic z(t.p);
                        chk(s==z.one(9,ex[i])&&u==z.one(25,ex[i]));
                    }
                    if(!s)t.known*=factor[i];
                    if(!u)t.known*=factor[i];
                    if((t.known>>cut)!=0){
                        out.steps[step]++;
                        if(verify){
                            Entry e=fac[t.row].compute(t.p);
                            U D=(t.p/2)/gcd(e.a,e.b),n=gcd((t.p/2)/e.a,(t.p/2)/e.b);
                            chk(B(n)*D%t.known==0&&3*(lg(D)+lg(n))>=5*out.j);
                            B p=B(e.a)*e.b;chk(p<1000000&&p*p*10000<=(t.p/2));
                        }
                    }else if(t.k)work[keep++]=t;
                    else{
                        Entry e=fac[t.row].compute(t.p);out.admit++;
                        chk((B((t.p/2)/e.a)*((t.p/2)/e.b))%t.known==0);
                        out.record(e);out.steps[11]++;
                    }
                }
            }
            work.resize(keep);
        }
        left+=len;
    }
};
void print(const Batch& t,int lo,int hi){
    cout<<"summary "<<lo<<" "<<hi<<" "<<t.n<<" "<<t.admit;
    for(auto v:t.steps)cout<<" "<<v;
    cout<<"\n";
    for(auto& line:t.cells){
        auto& v=line.second;
        cout<<"cell "<<line.first.first<<" "<<line.first.second<<" "<<v.n<<" "
            <<v.box<<" "<<v.rare<<" "<<v.active<<" "<<v.small<<" "<<v.big<<" "
            <<v.second<<" "<<wide(v.c2)<<" "<<wide(v.p6)<<" "<<wide(v.joint)<<"\n";
    }
}
int main(int argc,char**argv){
#ifdef RECORD_CHARGE
    chk(argc==5);
#else
    chk(argc==4);
#endif
    int lo=stoi(argv[1]),hi=stoi(argv[2]);
    string mode=argv[3];bool ref=mode=="sample";
    chk(lo>=128&&lo<hi&&hi<=4096&&hi-lo<=96&&lg(lo)==lg(hi-1)&&((ref&&hi==lo+1)||mode=="run"));
    const auto start=Clock::now();
    Batch sum(lg(lo)+31);
    for(int t=lo;t<hi;t++){
        U end=ref?border(t)+(1ull<<22):border(t+1);
        Segment seg(border(t),end);U n0=sum.n;
        while(seg.left<seg.right)seg.next(sum,ref);
        if(ref){
            auto v=generate_rows(border(t),end);
            Batch r(sum.j);
            for(auto& e:v)r.record(e);
            chk(sum.n==v.size());
#ifdef COLLECT_CRITICAL
            chk(sum.census.encode(lo,hi,sum.j,sum.n,true).b==r.census.encode(lo,hi,sum.j,sum.n,true).b);
#endif
#ifdef COLLECT_CROSS
            chk(sum.crosses.encode(lo,hi,sum.n,true).b==r.crosses.encode(lo,hi,sum.n,true).b);
#endif
#ifdef ROW_GAMMA
            chk(sum.extra.report()==r.extra.report());
#endif
            chk(r.cells.size()==sum.cells.size());
            for(auto& kv:r.cells){
                auto& x=kv.second;auto& y=sum.cells.at(kv.first);
                chk(x.n==y.n&&x.box==y.box&&x.rare==y.rare&&x.active==y.active&&
                    x.small==y.small&&x.big==y.big&&x.second==y.second&&
                    x.c2==y.c2&&x.p6==y.p6&&x.joint==y.joint);
            }
        }
        cout<<"block "<<t<<" "<<sum.n-n0<<"\n"<<flush;
        rusage mem{};getrusage(RUSAGE_SELF,&mem);
        cerr<<t<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" wall "
            <<chrono::duration<double>(Clock::now()-start).count()<<" rss "<<mem.ru_maxrss<<endl;
    }
    print(sum,lo,hi);
#ifdef COLLECT_CROSS
    sum.crosses.encode(lo,hi,sum.n,ref).write(string(argv[4])+".x");
#endif
#ifdef COLLECT_CRITICAL
    chk(sum.census.n==sum.rows.n&&sum.census.hits.size()==sum.rows.terms);
    sum.census.save(string(argv[4])+".bin",lo,hi,sum.j,sum.n,ref);
#endif
#ifdef RECORD_CHARGE
    ofstream out(argv[4]);
    export_fee(out,sum.acct,sum.j);out.close();chk(out.good());
#ifdef ROW_SPLIT
    ofstream x(string(argv[4])+".rows");
    sum.rows.save(x,sum.j);x.close();chk(x.good());
    ofstream w(string(argv[4])+".cash");
    sum.cash.save(w,sum.j);w.close();chk(w.good());
#ifdef ROW_GAMMA
    ofstream u(string(argv[4])+".extra");
    u<<sum.extra.report();u.close();chk(u.good());
#endif
#endif
#endif
}
