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
struct Factorization{
    I f[11],k=0;
    void append(I l){chk(k<11&&(!k||l>f[k-1]));f[k++]=l;}
    Entry compute(Word p)const {
        Word M=p/2,h=M,g=M,t=M,q=0;
        Arithmetic z(p);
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
};
static vector<Entry> generate_rows(Word lo,Word hi){
    chk(lo>=10000000&&lo<hi&&hi<=(1ull<<42)&&hi-lo<=(1ull<<31)&&lo%4==0&&hi%4==0);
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
