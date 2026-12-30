// Replay from here: TMPDIR="$PWD/.work" bash code/siftreal.sh 241 503
#define BRIDGESIFT_LIBRARY
#include "bridgesift.cpp"
#include <limits>
#ifndef SIFTREAL_PORTABLE
#include <immintrin.h>
#endif
namespace siftreal {
constexpr int F=1155, units=30, ticks=427, maxlen=480, oldstop=9973;
constexpr int cut(int q){return q<=503?468:q<=4001?460:452;}
#ifdef SIFTREAL_AUDIT
constexpr U lowM=U(1)<<17;
constexpr int beginN=(17*ticks+39)/40;
#else
constexpr U lowM=U(1)<<40;
constexpr int beginN=ticks;
#endif
struct Sieve {
    U ell,recip;
    V mask;
};
struct Stats {
    U factors=0,labels=0,tests=0,kept=0;
    B cost=0;
    void append(const Stats &s){
        factors=add(factors,s.factors);labels=add(labels,s.labels);
        tests=add(tests,s.tests);kept=add(kept,s.kept);
        check(!__builtin_add_overflow(cost,s.cost,&cost));
    }
    void output(){
        cout<<','<<factors<<','<<labels<<','<<tests<<','<<kept<<','<<wide(cost)<<endl;
    }
};
vector<int> ps,bs;
struct Factor{
    int p,h,f,g;
    Factor(int j):p(ps[j]),h(bs[j]),f(p<=31?4:2),g(p<=31?3:1){}
    U join(int k,const U* x,const U* y)const{
        // j(e)*I(e)/e at p^a is 1, 1-I(p)/p or 1-1/p.
        if(!k)return *x;
        B a=B(p*g)*x[0]+B(p*g-f)*y[h];
        for(int j=2;j<=k;j++)a+=B(g*(p-1))*y[j*h];
        return divround<true>(a*f,g*g*p);
    }
};
constexpr int vectors=3, block=vectors*8;
#ifdef SIFTREAL_PORTABLE
static constexpr bool packed=false;
#else
const bool packed=__builtin_cpu_supports("avx512ifma")&&
                  __builtin_cpu_supports("avx512f")&&__builtin_cpu_supports("avx512dq");
__attribute__((target("avx512ifma,avx512f,avx512dq")))
static void packed_power(const U* m,const U* p,const U* u,const U* r,U *z){
    __m512i modulus[vectors],inv[vectors],positions[vectors],x[vectors];
    const __m512i zero=_mm512_setzero_si512(),one=_mm512_set1_epi64(1);
    for(int k=0;k<vectors;k++){
        modulus[k]=_mm512_loadu_si512(p+8*k);
        inv[k]=_mm512_loadu_si512(u+8*k);
        x[k]=_mm512_loadu_si512(r+8*k);
        positions[k]=_mm512_maskz_slli_epi64(255,_mm512_loadu_si512(m+8*k),20);
    }
    for(int k=43;k>=0;k--){
        #pragma GCC unroll 3
        for(int i=0;i<vectors;i++){
            __mmask8 shift=_mm512_movepi64_mask(positions[i]);
            positions[i]=_mm512_add_epi64(positions[i],positions[i]);
            __m512i lo=_mm512_madd52lo_epu64(zero,x[i],x[i]);
            __m512i hi=_mm512_madd52hi_epu64(zero,x[i],x[i]);
            __m512i v=_mm512_madd52lo_epu64(zero,lo,inv[i]);
            __m512i y=_mm512_madd52hi_epu64(hi,v,modulus[i]);
            __mmask8 carry=_mm512_cmpneq_epi64_mask(lo,zero);
            y=_mm512_mask_add_epi64(y,carry,y,one);
            x[i]=_mm512_mask_add_epi64(y,shift,y,y);
        }
    }
    for(int k=0;k<vectors;k++)_mm512_storeu_si512(z+8*k,x[k]);
}
#endif
static void plain_power(const U* m,const U* p,const U* u,const U* r,U *z){
    for(int j=0;j<block;j++)z[j]=r[j];
    for(int k=43;k>=0;--k)for(int j=0;j<block;j++){
        B a=(B(z[j])*z[j])<<((m[j]>>k)&1);
        z[j]=U((a+B(U(a)*u[j])*p[j])>>64);
    }
}
struct Batch{
    U m[block],q[block],c[block];
    int used=0;
    void finish(Stats &s){
        if(!used)return;
        for(int j=used;j<block;j++){m[j]=m[0];q[j]=q[0];c[j]=0;}
        U p[block],u[block],r[block],z[block];
        for(int j=0;j<block;j++){
            p[j]=2*m[j]+1;
            u[j]=(3*p[j])^U(2);
            for(int k=0;k<4;k++)u[j]*=2-p[j]*u[j];
            check(p[j]*u[j]==1&&m[j]<(U(1)<<44));
            u[j]=-u[j];
            r[j]=(packed?(U(1)<<52):-p[j])%p[j];
        }
#ifndef SIFTREAL_PORTABLE
        if(packed)packed_power(m,p,u,r,z);
        else
#endif
        plain_power(m,p,u,r,z);
        for(int j=0;j<used;j++){
            if(z[j]>=p[j])z[j]-=p[j];
            if(z[j]>=p[j])z[j]-=p[j];
            check(z[j]<p[j]);
#ifdef SIFTREAL_AUDIT
            Z x=2,mod=p[j],exponent=m[j];
            mpz_powm(x.get_mpz_t(),x.get_mpz_t(),exponent.get_mpz_t(),mod.get_mpz_t());
            check((x*r[j])%mod==z[j]);
            U radix=(-p[j])%p[j];
            Z out=(x*radix)%mod;
            cout<<"probe,"<<q[j]<<','<<m[j]<<','<<c[j]<<','<<out<<','<<radix<<'\n';
#endif
            if(z[j]!=r[j]&&z[j]+r[j]!=p[j])continue;
            s.kept++;
            U den=m[j]*q[j]; B a=B(c[j])<<(90-units);
            B value=a/den+bool(a%den);
            check(!__builtin_add_overflow(s.cost,value,&s.cost));
        }
        used=0;
    }
    inline void push(U M,U Q,U C,Stats &s){
        m[used]=M;q[used]=Q;c[used]=C;
        if(++used==block)finish(s);
    }
};
using Volume=array<U,maxlen+1>;
struct Group{
    int first,last,n,N,end;
    U low,high;
    vector<Sieve> filters;
    Volume mask{};
    array<Volume,16> base{};
    Stats stats;
    Batch batch;
    Group(int i,int j,int stop,Table<true>& A):first(i),last(j),n(j-i+1),N(stop),end(N-1-bs[i]),
        low((lowM-1)/ps[j]+1),high((lowM-1)/ps[i]+1){
        check(n>0&&n<=64&&0<=end&&end<maxlen&&A.N>=N-bs[last]);
        for(int h=0;h<=end;h++)for(int t=0;t<n;t++)
            if(h+bs[first+t]<N)mask[h]|=U(1)<<t;
        int testlimit=min(503,max(43,6*n+11));
        for(int p:ps)if(p>=5&&p<=testlimit){
            Sieve f{U(p),U((B(1)<<64)/p),V(p)};
            for(int a=0;a<p;a++)for(int t=0;t<n;t++)
                if((2*U(a)*ps[first+t]+1)%p)f.mask[a]|=U(1)<<t;
            filters.push_back(move(f));
        }
        for(int h=0;h<=end;h++){
            auto *x=A.ptr(A.T,max(0,beginN-bs[last]-h));
            auto *y=A.ptr(A.T,max(0,N-bs[last]-h));
            for(int a=0;a<F;a++){
                int key=0;
                for(int k=0;k<4;k++)if(a%ps[k]==0)key|=1<<k;
                U t=divround<true>(B(x[a])+y[a],U(1)<<(K-units));
                base[key][h]=max(base[key][h],t);
            }
#ifdef SIFTREAL_AUDIT
            for(int key=0;key<16;key++)cout<<"profile,"<<key<<','<<h<<','<<base[key][h]<<'\n';
#endif
        }
    }
    U select(U m,int h,int idx){
        if(m<low)return 0;
        int a=max(0,idx-first);
        if(m<high){
            U minq=(lowM-1)/m+1;
            a=max(a,int(lower_bound(ps.begin()+first,ps.begin()+last+1,minq)-ps.begin())-first);
        }
        if(a>=n)return 0;
        U ok=mask[h]&(U(-1)<<a);
        if(!ok)return 0;
        stats.factors++;
        stats.labels+=__builtin_popcountll(ok);
        for(const auto& f:filters){
            U t=B(m)*f.recip>>64;
            U r=m-t*f.ell;
            ok&=f.mask[r==f.ell?0:r];
        }
        stats.tests+=__builtin_popcountll(ok);
        return ok;
    }
    void process(U m,U ok,U c){
        while(ok){
            int j=__builtin_ctzll(ok);ok&=ok-1;
            U q=ps[first+j];
            batch.push(m*q,q,c,stats);
        }
    }
    void extend(U m,int h,int idx,const U* x){
        int room=end-h;
        for(int r=idx+1;r<=last&&bs[r]<=room;r++){
            Factor p(r);
            U v=m;
            for(int k=1;k*p.h<=room;k++){
                v*=p.p;
                int t=h+k*p.h;
                U ok=select(v,t,r);
                if(r<last&&bs[r+1]<=end-t){
                    Volume y;
                    for(int u=0;u<=end-t;u++)y[u]=p.join(k,x+u,x+u);
                    if(ok)process(v,ok,y[0]);
                    extend(v,t,r,y.data());
                }else if(ok)process(v,ok,p.join(k,x,x));
            }
        }
    }
    // The low four prime powers account for all gcd classes of the wheel.
    void small(int j,U m,int h,const Volume* x){
        if(j==4){
            U ok=select(m,h,3);if(ok)process(m,ok,x[0][0]);
            extend(m,h,3,x[0].data());
            return;
        }
        Factor p(j);
        array<Volume,8> y;
        for(int k=0;k*p.h+h<=end;k++){
            if(k)m*=p.p;
            if(j==0&&!k)continue;
            int t=h+k*p.h;
            for(int i=0;i<(8>>j);i++)for(int a=0;a<=end-t;a++)
                y[i][a]=p.join(k,x[2*i].data()+a,x[2*i+1].data()+a);
            small(j+1,m,t,y.data());
        }
    }
    Stats run(){
        small(0,1,0,base.data());
        batch.finish(stats);
        return stats;
    }
};
int work(int lo,int hi){
    check(lo>=241&&hi<=oldstop&&lo<hi);
    for(int p=3;p<=max(hi,503);p+=2){
        bool ok=true;
        for(int l=3;l*l<=p;l+=2)if(p%l==0){ok=false;break;}
        if(ok){ps.push_back(p);bs.push_back(length(p,ticks));}
    }
    int i=int(upper_bound(ps.begin(),ps.end(),lo)-ps.begin());
    int jmax=int(upper_bound(ps.begin(),ps.end(),hi)-ps.begin());
    check(i<jmax&&ps[jmax-1]==hi);
    int cutoff=cut(ps[i]);
#ifdef SIFTREAL_AUDIT
    cutoff=beginN+24;
#endif
    Table<true> A(F,1,cutoff-bs[i]);
    int processed=0;
    cout<<"unit,2^-90,lo,"<<lo<<",hi,"<<hi<<endl;
    while(i<jmax){
        int y=min(hi,*lower_bound(begin(bands),end(bands),ps[i]));
        int j=int(upper_bound(ps.begin(),ps.end(),y)-ps.begin());
        while(i<j){
            int last=min(i+63,j-1);
            int stop=cut(ps[i]);
#ifdef SIFTREAL_AUDIT
            stop=cutoff;
#endif
            for(;processed<=last;processed++){
                int p=ps[processed],b=bs[processed];
                if(p<=C)A.small(p,b);else A.big(p,b,stop-bs[last],false);
            }
            Group g(i,last,stop,A);
            Stats s=g.run();
            cout<<"group,"<<(i?ps[i-1]:0)<<','<<ps[last]<<','<<stop;
            s.output();
            cerr<<ps[last]<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
            i=last+1;
        }
    }
    return 0;
}
}
#ifndef SIFTREAL_LIBRARY
int main(int argc,char **argv){
    check(argc==3);
    return siftreal::work(stoi(argv[1]),stoi(argv[2]));
}

#endif
