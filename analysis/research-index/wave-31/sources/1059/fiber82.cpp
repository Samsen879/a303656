#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <vector>

using U=uint64_t;
using Z=mpz_class;
using Small=std::vector<uint32_t>;
using Mask=std::vector<U>;
using Clock=std::chrono::steady_clock;
static_assert(sizeof(unsigned long)>=8);

Z pw(unsigned a,unsigned e) {
    Z z; mpz_ui_pow_ui(z.get_mpz_t(),a,e); return z;
}
U mod(const Z& x,unsigned q) {
    return mpz_fdiv_ui(x.get_mpz_t(),q);
}
U inv(U a,U m) {
    Z x((unsigned long)a),y((unsigned long)m),z;
    int ok=mpz_invert(z.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());
    assert(ok); return z.get_ui();
}

struct Arc {
    Z A,L,M;
    U last;
    Arc(const Z& n,const Z& r,const Z& m): A(n-r*r),L(-2*r),M(m) {
        Z R=sqrt(n), bound=(R-r)/M;
        assert(r>0 && r<=R && A%M==0 && mpz_fits_ulong_p(bound.get_mpz_t()));
        last=bound.get_ui(); A/=M;
        assert(r+M*last<=R && r+M*(last+1)>R);
    }
    std::vector<bool> gate(unsigned q) const {
        std::vector<bool> sq(q),ok(q);
        for(U i=0;i<q;++i) sq[i*i%q]=true;
        U a=mod(A,q),b=mod(L,q),c=mod(-M,q);
        for(U i=0;i<q;++i) ok[i]=sq[(a+b*i+c*i*i)%q];
        return ok;
    }
    Z value(U t) const {return (L-M*(unsigned long)t)*(unsigned long)t+A;}
};

struct CRT { U mod=1; Small rs{0}; };
CRT crt(const Arc& a,const std::vector<unsigned>& qs) {
    CRT c;
    for(auto q:qs) {
        auto g=a.gate(q);
        Small roots,next;
        for(unsigned y=0;y<q;++y) if(g[y]) roots.push_back(y);
        U i=inv(c.mod%q,q);
        assert(c.mod*q<=UINT32_MAX);
        next.reserve(c.rs.size()*roots.size());
        for(U x:c.rs) for(U y:roots)
            next.push_back(x+c.mod*((y+q-x%q)*i%q));
        c.mod*=q; c.rs.swap(next);
    }
    return c;
}

Mask wheel(const Arc& a,U len,const std::vector<unsigned>& qs) {
    Mask out(len,~U(0));
    for(auto q:qs) {
        auto ok=a.gate(q);
        U p=q==256 ? 4:q;
        assert(len%p==0);
        Mask tile(p);
        for(U w=0;w<p;++w) for(U j=0;j<64;++j)
            if(ok[(64*w+j)%q]) tile[w]|=U(1)<<j;
        for(U w=0;w<len;w+=p) for(U j=0;j<p;++j) out[w+j]&=tile[j];
    }
    return out;
}

struct Result {U visits=0,tests=0; std::vector<U> hits;};

template<bool more>
Result run(const Arc& a,U lo,U hi,const char* label,bool count=false,
           U shard=0,U shards=1) {
    auto begin=Clock::now();
    assert(lo<=hi && hi<=a.last && shard<shards);
    auto left=crt(a,{64,27,5,7,11});
    auto right=crt(a,more ? std::vector<unsigned>{13,17,19,23,29,31}
                         : std::vector<unsigned>{13,17,19,23,29});
    constexpr U P=665280,Q=more?86822723:2800733,clen=more?1517:47027;
    assert(left.mod==P && right.mod==Q);
    U i=inv(P,Q);
    for(auto& z:right.rs) z=U(z)*i%Q;
    std::sort(right.rs.begin(),right.rs.end());
    assert(std::adjacent_find(right.rs.begin(),right.rs.end())==right.rs.end());
    auto A=wheel(a,40500,{256,81,125}),
         C=wheel(a,clen,more ? std::vector<unsigned>{37,41}
                             : std::vector<unsigned>{31,37,41}),
         D=wheel(a,107113,{43,47,53}), E=wheel(a,3599,{59,61});
    auto ready=Clock::now();

    auto upto=[&](U u) {
        return U(u/Q*right.rs.size()
            +(std::upper_bound(right.rs.begin(),right.rs.end(),u%Q)-right.rs.begin()));
    };
    Result out;
    for(U index=shard;index<left.rs.size();index+=shards) {
        U r=left.rs[index];
        if(r>hi) continue;
        U k0=lo>r ? (lo-r+P-1)/P:0, k1=(hi-r)/P;
        if(k0>k1) continue;
        U s=r*i%Q,L=k0+s,H=k1+s;
        U size=upto(H)-(L?upto(L-1):0);
        out.visits+=size;
        if(count || !size) continue;

        U listed=0;
        for(U b=L/Q*Q;b<=H;b+=Q) {
            auto p=std::lower_bound(right.rs.begin(),right.rs.end(),L>b?L-b:0);
            auto q=std::upper_bound(right.rs.begin(),right.rs.end(),H-b);
            listed+=q-p;
            for(;p!=q;++p) {
                U t=r+P*(b+U(*p)-s),w=t/64,mask=U(1)<<(t%64);
                if(!(C[w%clen]&mask) || !(D[w%107113]&mask)
                   || !(A[w%40500]&mask) || !(E[w%3599]&mask)) continue;
                ++out.tests;
                Z z=a.value(t);
                if(mpz_perfect_square_p(z.get_mpz_t())) out.hits.push_back(t);
            }
        }
        assert(listed==size);
    }
    std::sort(out.hits.begin(),out.hits.end());
    auto end=Clock::now();
    std::cout<<label<<" "<<lo<<" "<<hi<<" "<<out.visits<<" "<<out.tests
             <<" "<<out.hits.size()<<" "
             <<std::chrono::duration<double>(ready-begin).count()<<" "
             <<std::chrono::duration<double>(end-ready).count()<<std::endl;
    return out;
}

int main(int argc,char** argv) {
    Z N=pw(3,540)+pw(5,270)+7986363-pw(3,113)-pw(5,200);
    assert(N%(441UL*39929)==0);
    Z C=N/(441UL*39929);
    assert(mpz_sizeinbase(C.get_mpz_t(),2)==832);
    Z n=39929*C,M=pw(5,164),r=1,m=5;
    assert(mod(n,5)==1);
    while(m<M) {
        Z z=n-r*r;
        assert(z%m==0);
        r+=m*(3*mod(z/m,5)%5); m*=5;
    }
    Arc a(n,r,M),b(n,M-r,M);
    assert(a.last==7403528771378ULL && b.last==7403528771377ULL);

    if(argc>1) {
        assert(argc==2 && (argv[1][0]=='0'||argv[1][0]=='1') && !argv[1][1]);
        bool second=argv[1][0]=='1';
        const Arc& c=second?b:a;
        auto got=run<true>(c,0,c.last,argv[1]);
        assert(got.visits==(second?7087089813ULL:7087091532ULL));
        for(U t:got.hits) std::cout<<"square "<<t<<"\n";
        assert(got.hits.empty());
        return 0;
    }

    auto base=run<false>(a,0,(1ULL<<33)-1,"fiber");
    auto f31=run<true>(a,0,(1ULL<<33)-1,"fiber31");
    assert(base.visits==14994961 && f31.visits==8224211);
    assert(base.tests==41393 && f31.tests==41393);
    assert(base.hits.empty() && f31.hits.empty());
    assert(run<true>(a,0,a.last,"count0",true).visits==7087091532ULL);
    assert(run<true>(b,0,b.last,"count1",true).visits==7087089813ULL);

    U start=b.last-4096;
    auto p=run<false>(b,start,b.last,"tail");
    auto p0=run<false>(b,start,b.last,"tail0",false,0,2);
    auto p1=run<false>(b,start,b.last,"tail1",false,1,2);
    assert(p.visits==3 && p0.visits==1 && p1.visits==2);
    assert(p.tests==p0.tests+p1.tests);
    std::vector<U> direct,merged=p0.hits;
    merged.insert(merged.end(),p1.hits.begin(),p1.hits.end());
    std::sort(merged.begin(),merged.end());
    for(U t=start;t<=b.last;++t) {
        Z z=b.value(t);
        if(mpz_perfect_square_p(z.get_mpz_t())) direct.push_back(t);
    }
    assert(p.hits==direct && merged==direct && direct.empty());

    // 改变 n 构造同尺度正控，以及 A(t)=0 的精确端点。
    Z x=r+110*M,y=sqrt(a.value(110));
    if(mod(y,5)==0) ++y;
    Arc positive(x*x+M*y*y,r,M),zero(x*x,r,M);
    assert(y!=0 && mod(y,5) && positive.value(110)==y*y && zero.last==110);
    assert(run<false>(positive,109,111,"positive").hits==std::vector<U>{110});
    assert(run<false>(zero,110,110,"zero").hits==std::vector<U>{110});
}
