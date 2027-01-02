// From the GRH directory: bash code/lowdirect.sh build && .work/lowdirect 101 40 46
// LOWDIRECT. Search M=q^a n, use necessary tests, and sum the order majorant.
// Single-threaded. No primality claim is made for a row passing the tests.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <iostream>
#include <memory>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using U = std::uint64_t;
using B = __uint128_t;
constexpr unsigned unit_bits = 54, j_bits = 16;
constexpr U S = U(1) << unit_bits;
constexpr U unit=U(1)<<44;
constexpr int u = 32, maxq = 251, maxk = 60, maxd = 52*u, maxdepth = 40;
constexpr int R=1155, mstep=u/2;
inline void ensure(bool condition) {
    if (!condition) throw std::logic_error("lowdirect bound");
}
U plus(U a, U b) {
    U c;
    ensure(!__builtin_add_overflow(a,b,&c));
    return c;
}
U fit(B n) {
    ensure(n == U(n));
    return U(n);
}
std::string str(B n) {
    std::string s;
    do { s += char('0' + n%10); n /= 10; } while (n);
    std::reverse(s.begin(),s.end());
    return s;
}
bool prime(int x) {
    for (int t=2;t*t<=x;++t) if (x%t==0) return false;
    return x>=2;
}
// floor(32 log_2(x)) for 3<=x<=251, without floating point.
int step(int x) {
    U a[4]={1,0,0,0};
    for (int j=0;j<u;++j) {
        B h=0;
        for (U& v:a) { h+=B(v)*x; v=U(h); h>>=64; }
        ensure(!h);
    }
    int t=3;
    while (t>0 && !a[t]) --t;
    ensure(a[t]!=0);
    return 64*t+63-__builtin_clzll(a[t]);
}

struct Montgomery {
    U p,inv,one;
    explicit Montgomery(U n):p(n),one((U(0)-p)%p) {
        U x=1;
        for (int t=0;t<6;++t) x*=2-p*x;
        inv=U(0)-x;
    }
    U mul(U x,U y) const {
        B w=B(x)*y;
        U z=U((w+B(U(w)*inv)*p)>>64);
        return z<p ? z : z-p;
    }
    template<int base> U power(U n) const {
        ensure(n);
        U a=(base*one)%p, y=a;
        for (int j=62-__builtin_clzll(n);j>=0;--j) {
            y=mul(y,y);
            if ((n>>j)&1) {
                if constexpr (base==2) {
                    y+=y; if (y>=p) y-=p;
                } else y=mul(y,a);
            }
        }
        return y;
    }
    template<int base> U strip(U d, int t) const {
        do {
            U v=d/t;
            if (power<base>(v)!=one) return d;
            d=v;
        } while (d%t==0);
        return d;
    }
};
U gamma16(U h,U g,U D,U common) {
    U k=D/common;
    if (B(16)*k*k<=D) return 16;
    U cap=16*(D/std::max(h,g));
    if (cap==16) return 16;
    B num=B(41*41*41)*k*k;
    U lo=0, hi=U(1)<<24;
    while (lo+1<hi) {
        U w=(lo+hi)/2;
        if (B(w)*w*w*D>=num) hi=w; else lo=w;
    }
    return std::min(cap,hi);
}

struct Search {
    int q,lower,upper,k=0,limit=0;
    U lo,hi;
    int p[maxk+1]{}, b[maxk+1]{}, last[maxd+1]{};
    U c[maxk+1][maxd+1]{};
    std::vector<int> nz[maxk+1];
    U* addr[maxdepth][maxd+1]{};
    std::vector<U> data;
    int depth=0, active[maxdepth]{}, exponent[maxk+1]{};
    U pow3[maxdepth]{};
    U leaves=0,candidates=0,tests=0,passes=0,labels=0,readdress=0;
    U common_index=0,large_gamma=0,adds=0,omega=0,nonzero=0,maxweight=0;
    B price=0, mixed=0;
    std::vector<U> histogram;

    Search(int Q,int L,int H):q(Q),lower(L),upper(H) {
        ensure(31<q && q<=maxq && prime(q));
        ensure(8<=L && L<H && H<=52);
        lo=U(1)<<L; hi=U(1)<<H;
        limit=u*H-1-step(q);
        ensure(limit>=0 && limit<=maxd);
        for (int t=3;t<q;t+=2) if (prime(t)) {
            ensure(++k<=maxk);
            p[k]=t; b[k]=step(t);
        }
        ensure(limit/b[1]+2<maxdepth);
        c[0][0]=1; nz[0].push_back(0);
        for (int i=1;i<=k;++i) for (int d=0;d<=limit;++d) {
            c[i][d]=plus(c[i-1][d],d<b[i]?0:c[i][d-b[i]]);
            if (c[i][d]) nz[i].push_back(d);
            if (b[i]<=d) last[d]=i;
        }
        U size=0;
        for (int d=0;d<=limit;++d) size=plus(size,c[k][d]);
        ensure(size<=110000000);
        data.resize(size);
        histogram.resize(R*(mstep*H+1));
        U* a=data.data();
        for (int d=0;d<=limit;++d) { addr[0][d]=a; a+=c[k][d]; }
        pow3[0]=1;
        for (int j=1;j<=11;++j) pow3[j]=pow3[j-1]*3;
    }
    // Each true prime passes. For other rows the simulated orders may be spurious.
    void hit(U m,U n,U* dst,int s,int l) {
        ++candidates;
        U P=2*m+1;
        if (!(P%3 && P%5 && P%7 && P%11 && P%13 && P%17 && P%19 &&
              P%23 && P%29 && P%31 && P%37 && P%41 && P%43 && P%47 &&
              P%53 && P%59 && P%61 && P%67 && P%71 && P%73 &&
              P%79 && P%83 && P%89 && P%97)) return;
        ++tests;
        Montgomery mod(P);
        if (mod.power<2>(m)!=((P&7)==3 ? P-mod.one : mod.one)) return;
        ++passes;
        U h=mod.strip<9>(m,q), g=mod.strip<25>(m,q);
        if (h%q && g%q) return;
        for (int a=0;a<depth;++a) {
            int t=p[active[a]];
            h=mod.strip<9>(h,t); g=mod.strip<25>(g,t);
        }
        U z=std::gcd(h,g), D=h/z*g, r=D;
        do { r/=q; } while (r%q==0);
        ensure(D<=m && m%D==0 && n%r==0);
        ++labels;
        common_index+=D!=m;
        U G=gamma16(h,g,D,z);
        large_gamma+=G>16;
        if (n!=r) {
            ++readdress;
            int deg=0, kept[maxdepth];
            U x=n/r;
            s=l=0;
            for (int a=0;a<depth;++a) {
                int i=active[a],v=exponent[i];
                while (x%p[i]==0) { x/=p[i]; --v; }
                ensure(v>=0);
                kept[a]=v;
                deg+=v*b[i];
                if (v) { if (p[i]<=31) ++s; else ++l; }
            }
            ensure(x==1 && deg<=limit);
            dst=addr[0][deg];
            for (int a=0;a<depth;++a) {
                int i=active[a],d=deg-kept[a]*b[i];
                dst+=c[i][deg]-c[i][d]; deg=d;
            }
            ensure(deg==0 && dst>=data.data() && dst<data.data()+data.size());
        }
        ensure(s<=10 && 2*s+l<64);
        B num=(B(S)*G)<<(2*s+l),den=B(D)*16*pow3[s];
        *dst=plus(*dst,fit((num+den-1)/den));
    }
    void charge(U x,U e) {
        if (!x) return;
        ++nonzero;
        maxweight=std::max(maxweight,x);
        B numerator=B(1)<<j_bits;
        B pr=1,den=1;
        int bits=0,len=0;
        for (int a=0;a<depth;++a) {
            int i=active[a],t=p[i],v=exponent[i],d=t<=31?4:2,c0=t<=31?3:1;
            bits+=d==4?2:1;
            len+=v*(b[i]/2+1);
            den*=v==1?c0*t:t;
            pr*=v==1?c0*t-d:t-1;
            if (v==1) numerator*=c0*t-d;
            else {
                numerator*=c0*(t-1);
                for (int j=1;j<v;++j) numerator*=t;
            }
        }
        U& bucket=histogram[std::min(mstep*upper,len)*R+e%R];
        bucket=plus(bucket,fit((pr*x+den-1)/den));
        U J=fit((numerator+(B(1)<<bits)-1)>>bits);
        B term;
        ensure(!__builtin_mul_overflow(B(x)*x,B(J),&term));
        ensure(!__builtin_add_overflow(price,term,&price));
    }
    // Positive child first. A destination r|n distinct from n lies in a later leaf.
    // The zero child may reuse addr[level+1], so reconstruct source addresses on return.
    template<bool emit> void visit(int i,int lim,int level,U n,int s,int l) {
        i=std::min(i,last[lim]);
        U** here=addr[level];
        if (!i) {
            if constexpr (emit) {
                ++leaves; omega+=depth;
                for (U m=n*q;m<=hi;) {
                    if (m>=lo) hit(m,n,here[0],s,l);
                    if (m>hi/q) break;
                    m*=q;
                }
            } else charge(*here[0],n);
            return;
        }
        U** child=addr[level+1];
        int dmax=lim-b[i];
        for (int d:nz[i]) {
            if (d>dmax) break;
            child[d]=here[d+b[i]]+c[i-1][d+b[i]];
        }
        bool initial=exponent[i]++==0;
        if (initial) active[depth++]=i;
        visit<emit>(i,dmax,level+1,n*p[i],s+(initial&&p[i]<=31),l+(initial&&p[i]>31));
        if (initial) --depth;
        --exponent[i];
        visit<emit>(i-1,lim,level,n,s,l);
        if constexpr (emit) {
            for (int d:nz[i-1]) {
                if (d>dmax) break;
                U* dest=here[d];
                U* src=here[d+b[i]]+c[i-1][d+b[i]];
                U count=c[i-1][d];
                adds+=count;
                for (U a=0;a<count;++a) dest[a]=plus(dest[a],src[a]);
            }
        }
    }
    // PAIREDSIFT threshold for f in M=e q f. The last prime q has no I factor.
    void cross() {
        int N=mstep*upper;
        std::vector<U> T(histogram.size()),H(T.size()),row(R);
        int next[R];
        for (int a=0;a<R;++a) T[a]=std::gcd(2*a+1,R)==1?unit:0;
        for (int j=1;j<=k+1;++j) {
            int t=j<=k?p[j]:q, step_t=step(t)/2+1;
            for (int a=0;a<R;++a) next[a]=a*t%R;
            U init=(*std::max_element(T.begin(),T.begin()+R)+t-2)/(t-1);
            std::fill(H.begin(),H.begin()+R,init);
            for (int it=0;it<52;++it) {
                for (int a=0;a<R;++a) {
                    int z=next[a];
                    row[a]=(plus(plus(T[z],H[z]),t-1))/t;
                }
                std::copy(row.begin(),row.end(),H.begin());
            }
            for (int d=1;d<=N;++d) {
                int w=std::max(0,d-step_t)*R;
                for (int a=0;a<R;++a) {
                    int z=next[a]+w;
                    H[d*R+a]=plus(plus(T[z],H[z]),t-1)/t;
                }
            }
            for (int d=0;d<=N;++d) for (int a=0;a<R;++a) {
                int z=d*R+a;
                U h=H[z];
                if (t!=q && (R%t || a%t)) {
                    if (t<=31) h=plus(h,plus(h,2)/3);
                    else h=plus(h,h);
                }
                T[z]=plus(T[z],h);
            }
        }
        for (int d=0;d<=N;++d) {
            int z=std::max(0,N-step(q)/2-1-d)*R;
            for (int a=0;a<R;++a)
                ensure(!__builtin_add_overflow(mixed,B(histogram[d*R+a])*T[z+next[a]],&mixed));
        }
    }
    void run() {
        visit<true>(k,limit,0,1,0,0);
        ensure(leaves==data.size() && adds==omega && depth==0);
        visit<false>(k,limit,0,1,0,0);
        ensure(depth==0 && maxweight==data[0]);
        std::vector<U>().swap(data);
        cross();
        std::cout<<"low "<<q<<' '<<lower<<' '<<upper<<' '<<leaves<<' '<<adds<<' '
                 <<candidates<<' '<<tests<<' '<<passes<<' '<<labels<<' '<<common_index<<' '
                 <<large_gamma<<' '<<readdress<<' '<<nonzero<<' '<<maxweight<<' '
                 <<str(price)<<' '<<str(mixed)<<'\n';
    }
};
}
int main(int argc,char** argv) {
    ensure(argc==4);
    auto job=std::make_unique<Search>(std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3]));
    job->run();
    std::cerr<<"lowdirect q "<<job->q<<" CPU "<<double(std::clock())/CLOCKS_PER_SEC<<" s\n";
}
