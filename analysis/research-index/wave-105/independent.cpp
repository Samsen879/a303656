#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>

using U=uint64_t;
using Wide=__uint128_t;
using Signed=__int128_t;
constexpr U H=1000000000000ULL;
struct Term {U a,m; int c;};
struct Prime {int comp; U T; std::vector<uint8_t> root; std::vector<Term> rows;};
struct Root {int comp; U T,a;};
std::vector<Prime> primes;
std::vector<Root> roots;
std::vector<std::vector<Term>> groups;

U inverse(U a,U m){
    if(m==1) return 0;
    Signed x=0,y=1;
    U s=m,t=a%m;
    while(t){
        U q=s/t,r=s%t;
        Signed z=x-Signed(q)*y;
        s=t;t=r;x=y;y=z;
    }
    assert(s==1);
    x%=m;
    return U(x<0?x+m:x);
}
U modular_product(U a,U b,U m){return U(Wide(a)*b%m);}
U apply(U a,U m,U b,U n,U inv){
    U shift=(b+n-a%n)%n;
    Wide r=Wide(a)+Wide(m)*modular_product(shift,inv,n);
    return r>=H?H:U(r);
}
bool match(U x,const Term &t){return x%t.m==t.a;}
U cnt(U a,Wide m){return a>=H?0:1+U((H-1-a)/m);}
bool singleton(const Term &t){return Wide(t.a)+t.m>=H;}
bool per_prime(U x,const Prime &p){
    if(!p.root[x%p.T]) return false;
    int val=0;
    for(auto &t:p.rows) if(match(x,t)) val+=t.c;
    assert(val==0 || val==1);
    return val;
}
int tail_hit(U x,int c){
    int last=-1,n=0;
    for(auto &p:primes)
        if(p.comp>=c && p.comp!=last && per_prime(x,p)){last=p.comp;++n;}
    return n;
}

void cover(const char *path){
    size_t N=roots.size();
    std::vector<std::vector<U>> inv(N,std::vector<U>(N));
    for(size_t i=0;i<N;++i) for(size_t j=i+1;j<N;++j)
        if(roots[i].comp!=roots[j].comp) inv[i][j]=inverse(roots[i].T,roots[j].T);
    std::vector<U> values;
    values.reserve(7000000);
    U singleton_classes=0,multi_classes=0,maxmod=0;
    for(size_t i=0;i<N;++i) for(size_t j=i+1;j<N;++j){
        auto [c2,b,s]=roots[j];
        auto [c1,a,r]=roots[i];
        if(c1==c2) continue;
        U rr=apply(r,a,s,b,inv[i][j]),m=a*b;
        if(rr>=H) continue;
        for(size_t k=j+1;k<N;++k){
            auto [c3,p,t]=roots[k];
            if(c3==c2) continue;
            U r3=apply(rr,m,t,p,modular_product(inv[i][k],inv[j][k],p));
            U m3=m*p;
            if(r3>=H) continue;
            for(size_t l=k+1;l<N;++l){
                auto [c4,q,u]=roots[l];
                if(c4==c3) continue;
                U mi=modular_product(modular_product(inv[i][l],inv[j][l],q),inv[k][l],q);
                U x=apply(r3,m3,u,q,mi);
                Wide f=Wide(m3)*q;
                assert(f<(U(1)<<63));
                if(x>=H) continue;
                maxmod=std::max(maxmod,U(f));
                if(Wide(x)+f>=H) ++singleton_classes; else ++multi_classes;
                while(x<H){
                    values.push_back(x);
                    x+=U(f);
                }
            }
        }
    }
    assert(values.size()==6809847);
    std::cout<<"positive occurrences "<<values.size()<<" CRT singleton/multiple "<<
        singleton_classes<<" "<<multi_classes<<" max live modulus "<<maxmod<<"\n";
    std::sort(values.begin(),values.end());
    values.erase(std::unique(values.begin(),values.end()),values.end());
    assert(values.size()==6308807);
    std::ofstream f(path,std::ios::binary);
    std::map<int,U> hist;
    U witness=0;
    for(U x:values){
        unsigned char bytes[8];
        for(int b=0;b<8;++b) bytes[b]=(x>>(8*b))&255;
        f.write(reinterpret_cast<char*>(bytes),8);
        int t=tail_hit(x,0);
        ++hist[t];
        if(t==8) witness=x;
    }
    assert(f.good());
    std::map<int,U> expected={{2,3},{3,8636},{4,6180347},{5,118039},{6,1759},{7,22},{8,1}};
    assert(hist==expected && witness==648098657296ULL);
    std::cout<<"positive cover "<<values.size()<<" histogram";
    for(auto [t,n]:hist) std::cout<<" "<<t<<":"<<n;
    std::cout<<" witness "<<witness<<"\n";
}

void signed_moments(){
    std::map<U,size_t> moduli;
    for(auto &C:groups) for(auto &t:C)
        if(!singleton(t) && !moduli.count(t.m)){size_t n=moduli.size();moduli[t.m]=n;}
    std::vector<std::vector<U>> inv(moduli.size(),std::vector<U>(moduli.size()));
    for(auto [a,i]:moduli) for(auto [b,j]:moduli) {
        U x=a,y=b;
        while(y){U r=x%y;x=y;y=r;}
        if(x==1) inv[i][j]=inverse(a,b);
    }
    Signed s1=0,s2=0,s3=0,s4=0;
    U pair_support=0,single2=0,single3=0,multi3=0;
    const size_t N=groups.size();
    for(auto &C:groups) for(auto &a:C) s1+=Signed(a.c)*cnt(a.a,a.m);
    for(size_t i=0;i<N;++i) for(size_t j=i+1;j<N;++j)
        for(auto &a:groups[i]) for(auto &b:groups[j]){
            U z=H;
            Wide m=H;
            size_t ia=0,ib=0;
            if(singleton(a)){if(match(a.a,b)) z=a.a;}
            else if(singleton(b)){if(match(b.a,a)) z=b.a;}
            else{
                ia=moduli.at(a.m);ib=moduli.at(b.m);
                z=apply(a.a,a.m,b.a,b.m,inv[ia][ib]);
                m=Wide(a.m)*b.m;
            }
            if(z>=H) continue;
            int coeff=a.c*b.c;
            U v=cnt(z,m);
            ++pair_support;
            s2+=Signed(coeff)*v;
            if(v==1){
                int hit=j+1<N?tail_hit(z,j+1):0;
                s3+=Signed(coeff)*hit;
                if(j+2<N){++single2;s4+=Signed(coeff)*hit*(hit-1)/2;}
                continue;
            }
            for(size_t k=j+1;k<N;++k) for(auto &c:groups[k]){
                U y=H;
                Wide q=H;
                size_t ic=0;
                if(singleton(c)){if(c.a%U(m)==z)y=c.a;}
                else{
                    ic=moduli.at(c.m);
                    U ainv=modular_product(inv[ia][ic],inv[ib][ic],c.m);
                    y=apply(z,U(m),c.a,c.m,ainv);
                    q=m*c.m;
                }
                if(y>=H) continue;
                Signed sig=Signed(coeff)*c.c;
                U occurrences=cnt(y,q);
                s3+=sig*occurrences;
                if(k+1>=N) continue;
                if(occurrences==1){++single3;s4+=sig*tail_hit(y,k+1);continue;}
                ++multi3;
                for(size_t l=k+1;l<N;++l) for(auto &d:groups[l]){
                    if(singleton(d)){if(d.a%U(q)==y)s4+=sig*d.c;continue;}
                    auto id=moduli.at(d.m);
                    U zinv=modular_product(modular_product(inv[ia][id],inv[ib][id],d.m),inv[ic][id],d.m);
                    U read=apply(y,U(q),d.a,d.m,zinv);
                    s4+=sig*d.c*cnt(read,q*d.m);
                }
            }
        }
    assert(s1==126540713949LL && s2==7408503009LL && s3==268463815 && s4==6797767);
    assert(pair_support==59156 && single2==10975 && single3==377551 && multi3==1184337);
    std::cout<<"signed moments "<<(U)s1<<" "<<(U)s2<<" "<<(U)s3<<" "<<(U)s4
             <<" pairs "<<pair_support<<" singleton stages "<<single2<<" "<<single3<<" "<<multi3<<"\n";
}

int main(int argc,char **argv){
    assert(argc==3);
    std::ifstream in(argv[1]);
    size_t n;
    in>>n;
    for(size_t i=0;i<n;++i){
        Prime p;
        size_t R,S;
        in>>p.comp>>p.T>>R>>S;
        p.root.resize(p.T);
        for(size_t j=0;j<R;++j){
            U a;in>>a;p.root[a]=1;roots.push_back({p.comp,p.T,a});
        }
        p.rows.resize(S);
        for(auto &t:p.rows)in>>t.a>>t.m>>t.c;
        primes.push_back(std::move(p));
    }
    assert(primes.size()==103 && roots.size()==221);
    in>>n;
    groups.resize(n);
    for(auto &G:groups){
        size_t t;in>>t;
        G.resize(t);
        for(auto &a:G) in>>a.a>>a.m>>a.c;
    }
    assert(in && groups.size()==92);
    cover(argv[2]);
    signed_moments();
}
