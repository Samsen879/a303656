// Here: bash code/extend.sh 0 2
#include "packed.hpp"
#include <chrono>
#include <numeric>
#include <iostream>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using GenWide=__uint128_t;
using I=uint32_t;

#ifdef BRIDGE_44
constexpr unsigned expbits=43;
#elif defined(BRIDGE_43)
constexpr unsigned expbits=42;
#else
constexpr unsigned expbits=41;
#endif
struct Arithmetic{
    Word p,r,neg;
    explicit Arithmetic(Word p0):p(p0),r((GenWide(1)<<64)%p),neg(1){
        for(int j=0;j<6;j++)neg*=2-p*neg;
        neg=0-neg;chk(neg*p==~Word(0));
    }
    inline Word mul(Word a,Word b)const {
        GenWide z=GenWide(a)*b;
        Word t=(z+GenWide(Word(z)*neg)*p)>>64;
        return t>=p?t-p:t;
    }
    bool one(Word base,Word n)const{
        Word x=base*r%p,y=r;
        while(n>1){if(n&1)y=mul(y,x);n>>=1;x=mul(x,x);}
        return mul(y,x)==r;
    }
};
#if defined(BRIDGE_LADDER) || defined(BRIDGE_COMPARE)
struct PairPowers{
    const Arithmetic& z;
    Word nine[expbits],twentyfive[expbits];
    explicit PairPowers(const Arithmetic& a):z(a){
        chk(z.p<(1ull<<(expbits+1)));
        nine[0]=9*z.r%z.p;twentyfive[0]=25*z.r%z.p;
        for(unsigned i=1;i<expbits;++i){
            nine[i]=z.mul(nine[i-1],nine[i-1]);
            twentyfive[i]=z.mul(twentyfive[i-1],twentyfive[i-1]);
        }
    }
    inline bool one(Word base,Word n)const{
        chk(n&&n<=(z.p>>1)&&(base==9||base==25));
        const Word* powers=base==9?nine:twentyfive;
        Word y=powers[__builtin_ctzll(n)];
        while((n&=n-1))y=z.mul(y,powers[__builtin_ctzll(n)]);
        return y==z.r;
    }
};
#endif
struct Factorization{
    I f[11],k=0;
    void append(I l){chk(k<11&&(!k||l>f[k-1]));f[k++]=l;}
    template<class Pow>
    Entry order_row(Word p,const Pow& z)const {
        Word M=p/2,h=M,g=M,t=M,q=0;
        auto use=[&](Word l){
            chk(t%l==0);
            do{t/=l;}while(!(t%l));
            while(h%l==0&&z.one(9,h/l))h/=l;
            while(g%l==0&&z.one(25,g/l))g/=l;
            if(h%l==0||g%l==0)q=l;
        };
        for(I i=0;i<k;i++)use(f[i]);
        if(t>1){chk(!k||t>f[k-1]);use(t);}
        chk(t==1&&q>=3&&M%(h/gcd(h,g)*g)==0);
        chk(z.one(9,h)&&z.one(25,g));
        return {q,p,M/h,M/g};
    }
    Entry compute(Word p)const{
        Arithmetic z(p);
#if defined(BRIDGE_LADDER) || defined(BRIDGE_COMPARE)
        PairPowers w(z);
        Entry out=order_row(p,w);
#ifdef BRIDGE_COMPARE
        Entry ref=order_row(p,z);
        chk(ref.q==out.q&&ref.p==out.p&&ref.a==out.a&&ref.b==out.b);
#endif
        return out;
#else
        return order_row(p,z);
#endif
    }
};
#if !defined(BRIDGE_OFFSET) || defined(BRIDGE_COMPARE)
static vector<Entry> generate_reference(Word lo,Word hi){
    chk(lo>=10000000&&lo<hi&&hi<=(1ull<<(expbits+1))&&hi-lo<=(1ull<<31)&&lo%4==0&&hi%4==0);
    vector<I> primes;
    for(Word i=3;i*i<hi;i+=2){
        bool yes=true;
        for(Word l:primes){if(l*l>i)break;if(!(i%l)){yes=false;break;}}
        if(yes)primes.push_back(i);
    }
    vector<Entry> rows;
    rows.reserve(min<Word>(57000000,(hi-lo)/4));
    for(Word u=lo/4;u<hi/4;){
        Word v=min(u+(1u<<17),hi/4);
        vector<uint8_t> comp(v-u);
        vector<Factorization> fac(v-u);
        for(Word l:primes){
            if(l*l>=4*v)break;
            Word d=l%4==1?(3*l-3)/4:(l-3)/4;
            for(Word t=u+(d+l-u%l)%l;t<v;t+=l)comp[t-u]=1;
            for(Word t=u+((l-1)/2+l-u%l)%l;t<v;t+=l)if(!comp[t-u])fac[t-u].append(l);
        }
        for(Word t=u;t<v;t++)if(!comp[t-u]){
            chk(rows.size()<rows.capacity());rows.push_back(fac[t-u].compute(4*t+3));
        }
        u=v;
    }
    return rows;
}
#endif
#ifdef BRIDGE_OFFSET
static vector<Entry> generate_offset(Word lo,Word hi){
    chk(lo>=10000000&&lo<hi&&hi<=(1ull<<(expbits+1))&&hi-lo<=(1ull<<31)&&lo%4==0&&hi%4==0);
    struct Step{I prime,first;};
    vector<Step> ps,fs;
    vector<uint8_t> composite(1u<<(expbits/2+1));
    for(I l=3;Word(l)*l<hi;l+=2)if(!composite[l]){
        Word d=l%4==1?(3*l-3)/4:(l-3)/4;
        I pos=I((lo/4)%l);
        ps.push_back({l,I((d+l-pos)%l)});
        if(Word(l)*l<hi/2)fs.push_back({l,((l-1)/2+l-pos)%l});
        for(Word i=Word(l)*l;i<composite.size();i+=2*l)composite[i]=1;
    }
    vector<Entry> rows;
    rows.reserve(min<Word>(57000000,(hi-lo)/4));
    vector<I> idx,candidates;
    vector<Factorization> fac;
    for(Word u=lo/4;u<hi/4;){
        const I n=I(min<Word>(1u<<18,hi/4-u));
        idx.assign(n,0);
        for(auto& s:ps){
            I i=s.first;
            for(;i<n;i+=s.prime)idx[i]=~I(0);
            s.first=i-n;
        }
        candidates.clear();
        for(I i=0;i<n;++i)if(!idx[i]){
            idx[i]=I(candidates.size());
            candidates.push_back(i);
        }
        fac.resize(candidates.size());
        for(auto& r:fac)r.k=0;
        for(auto& s:fs){
            I i=s.first;
            for(;i<n;i+=s.prime){
                I a=idx[i];
                if(a!=~I(0))fac[a].append(s.prime);
            }
            s.first=i-n;
        }
        for(I a=0;a<candidates.size();++a){
            chk(rows.size()<rows.capacity());
            rows.push_back(fac[a].compute(4*(u+candidates[a])+3));
        }
        u+=n;
    }
    return rows;
}
#endif
static vector<Entry> generate_rows(Word lo,Word hi){
#ifdef BRIDGE_OFFSET
    auto rows=generate_offset(lo,hi);
#ifdef BRIDGE_COMPARE
    auto ref=generate_reference(lo,hi);
    chk(rows.size()==ref.size());
    for(size_t i=0;i<rows.size();++i){
        auto& a=rows[i];auto& b=ref[i];
        chk(a.p==b.p&&a.q==b.q&&a.a==b.a&&a.b==b.b);
    }
#endif
    return rows;
#else
    return generate_reference(lo,hi);
#endif
}
#ifndef BRIDGE_GENERATOR_ONLY
int main(int argc,char **argv){
    if(argc!=4)throw invalid_argument("lo hi path");
    Word lo=stoull(argv[1]),hi=stoull(argv[2]);
    chk(lo>=10000000&&lo<hi&&hi<=(1ull<<39)&&hi-lo<=(1ull<<31)&&lo%4==0&&hi%4==0);
    rlimit lim{2016ull<<20,2016ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    auto rows=generate_rows(lo,hi);
    double sieve=elapsed();
    sort(rows.begin(),rows.end());
    Writer out(argv[3],lo,hi,rows);
    Reader in(argv[3]);chk(in.head.lo==lo&&in.head.hi==hi&&in.head.rows[packed::count]==rows.size());
    size_t j=0;
    for(int s=0;s<packed::count;s++){
        in.start(s);
        while(in.left){
            auto d=in.next(),e=rows.at(j++);
            chk(d.p==e.p&&d.q==e.q&&d.a==e.a&&d.b==e.b);
        }
    }
    chk(j==rows.size());
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<lo<<" "<<hi<<" rows "<<j<<" bytes "<<out.head.pos[packed::count]<<" sieve "<<sieve
        <<" wall "<<elapsed()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
#endif
