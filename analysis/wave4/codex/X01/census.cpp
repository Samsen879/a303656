#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <string>
#include <tuple>
#include <unordered_map>
#include <vector>
using namespace std;

int mod(int x, int m) { x %= m; return x < 0 ? x + m : x; }
int power(int b, int e, int p) {
    int64_t a = 1, x = b;
    for (; e; e /= 2, x = x*x%p) if (e%2) a = a*x%p;
    return a;
}
vector<int> factors(int n) {
    vector<int> out;
    for (int q=2; q*q<=n; ++q) if (n%q==0) {
        out.push_back(q);
        do n/=q; while(n%q==0);
    }
    if(n>1) out.push_back(n);
    return out;
}
int part(int n, int q) {
    int v=1;
    while(n%q==0) { v*=q; n/=q; }
    return v;
}
struct Field {
    int p, g, h3, h5, a, b, ix, iy;
    vector<int> ex, lg;
    vector<int> qs;
    explicit Field(int prime):p(prime) {
        auto divisors=factors(p-1);
        auto order=[&](int x) {
            int h=p-1;
            for(int q:divisors) while(h%q==0 && power(x,h/q,p)==1) h/=q;
            return h;
        };
        h3=order(9); h5=order(25); ix=(p-1)/h3; iy=(p-1)/h5;
        for(int q:divisors) if(h3%q==0 || h5%q==0) qs.push_back(q);
        for(g=2;g<p;++g) if(all_of(divisors.begin(),divisors.end(),
            [&](int q){return power(g,(p-1)/q,p)!=1;})) break;
        ex.resize(p-1); lg.resize(p);
        for(int k=0,x=1;k<p-1;++k,x=int64_t(x)*g%p) { ex[k]=x; lg[x]=k; }
        a=lg[3]; b=lg[5];
    }
};
using Hist=map<tuple<int,int,int>,int64_t>; // target nonzero, same wide coset, trace
int64_t count_residue(int start,int stride,int limit,int residue,int modulus) {
    int d=gcd(stride,modulus);
    if(mod(start-residue,d)!=0) return 0;
    return limit/lcm(stride,modulus);
}

// At target 1, count x and 1-x by their coset indices.
// Every other nonzero target translates both indices by log_g(z).
template<class Consume>
void normalized(const Field& f,int m,int n,Consume consume) {
    if(int64_t(m)*n <= 4LL*f.p) {
        vector<int> counts(m*n);
        for(int x=2;x<f.p;++x) ++counts[(f.lg[x]%m)*n+f.lg[f.p+1-x]%n];
        for(int i=0;i<m;++i) for(int j=0;j<n;++j)
            if (int k=counts[i*n+j]) consume(i,j,k);
    } else {
        unordered_map<int64_t,int> counts;
        counts.reserve(f.p);
        for(int x=2;x<f.p;++x) ++counts[int64_t(f.lg[x]%m)*n+f.lg[f.p+1-x]%n];
        for(auto [key,k]:counts) consume(key/n,key%n,k);
    }
}

void full(const Field& f,ostream& out,ostream& eq,ostream& violations) {
    int p=f.p, P=p-1, d=gcd(f.ix,f.iy);
    int shifts=P/lcm(f.ix,f.iy);
    for(int q:f.qs) {
        int A=part(f.h3,q),B=part(f.h5,q),m=P/A,n=P/B,w=min(m,n);
        array<Hist,4> hist;
        for(int c=0;c<4;++c) {
            int u=(c/2)*f.a,v=(c%2)*f.b;
            int64_t total=int64_t(m/f.ix)*(n/f.iy);
            int64_t same=0,opposite=0;
            for(int i=u%f.ix;i<m;i+=f.ix) {
                same+=count_residue(v,f.iy,n,i,w);
                opposite+=count_residue(v,f.iy,n,i+P/2,w);
            }
            hist[c][{0,1,0}]=same;
            hist[c][{0,0,0}]=total-same-opposite;
            hist[c][{0,0,min(A,B)}]=opposite;
            hist[c][{1,1,0}]=same*P;
            hist[c][{1,0,0}]=(total-same)*P;
        }
        // Equality and violation records use normalized indices and one
        // congruence on log_g(z); each represents exactly 'shifts' cases.
        vector<tuple<int,int,int>> cases;
        normalized(f,m,n,[&](int i,int j,int k){ cases.emplace_back(i,j,k); });
        sort(cases.begin(),cases.end());
        for (auto [i,j,k]:cases) for(int c=0;c<4;++c) {
            int u=(c/2)*f.a,v=(c%2)*f.b;
            if(mod(u-v-i+j,d)!=0) continue;
            bool same=mod(i-j,w)==0;
            hist[c][{1,same,k}]+=shifts;
            hist[c][{1,same,0}]-=shifts;
            auto check=[&](const char* name,int lhs,int rhs) {
                if(lhs<rhs) return;
                auto& dst=lhs==rhs?eq:violations;
                dst<<name<<','<<p<<','<<c<<','<<q<<','<<i<<','<<j<<','<<shifts<<','<<k<<','<<lhs<<','<<rhs<<endl;
            };
            if(A==q && B==q) {
                check("L4",k,q-1);
                if(!same) check("L4-different",2*k,q-1);
                if(same && q>=5) check("L4-same",k,q-2);
            }
            if(same && A==B && A>1 && p>=2*A+1) check("SC",2*k,A+1);
            if(same && A==q && B==q && p>4*q)
                check("Wronskian",5*k,2*q+4-4*(i==0));
        }
        for(int c=0;c<4;++c) for(auto [key,count]:hist[c]) if(count) {
            auto [z,same,k]=key;
            if(count<0) throw logic_error("negative histogram");
            out<<p<<','<<c<<','<<q<<','<<A<<','<<B<<','<<z<<','<<same<<','<<k<<','<<count<<'\n';
        }
    }
}

uint64_t draw(mt19937_64& r,uint64_t n) {
    uint64_t cutoff=-n%n, k;
    do k=r(); while(k<cutoff);
    return k%n;
}

void sample(const Field& f,ostream& out,ostream& violations,mt19937_64& rng) {
    int P=f.p-1;
    for(int q:f.qs) {
        int A=part(f.h3,q),B=part(f.h5,q),m=P/A,n=P/B,w=min(m,n);
        int states3=m/f.ix, states5=n/f.iy;
        array<vector<int>,4> draws;
        unordered_map<int,int> worst;
        for(int c=0;c<4;++c) for(int k=0;k<2000;++k) {
            int i=((c/2)*f.a+draw(rng,states3)*f.ix)%m;
            int j=((c%2)*f.b+draw(rng,states5)*f.iy)%n;
            int delta=mod(j-i,w);
            draws[c].push_back(delta);
            worst.try_emplace(delta,0);
        }
        auto check=[&](int delta,int k,bool in_coset) {
            auto bound=[&](const char* name,int lhs,int rhs) {
                if(lhs>rhs) violations<<name<<','<<f.p<<','<<q<<','<<delta<<','<<k<<','<<lhs<<','<<rhs<<endl;
            };
            if(A==q && B==q) {
                bound("L4",k,q-1);
                if(delta) bound("L4-different",2*k,q-1);
                if(!delta && q>=5) bound("L4-same",k,q-2);
            }
            if(!delta && A==B && A>1 && f.p>=2*A+1) bound("SC",2*k,A+1);
            if(!delta && A==q && B==q && f.p>4*q)
                bound("Wronskian",5*k,2*q+4-4*in_coset);
        };
        // Fix the ratio y/x modulo the product subgroup. For each actual
        // ratio r, at target 1 there is exactly one solution:
        // x = 1/(1+r), y = r/(1+r). The narrow coset index and delta then
        // determine both normalized cosets.
        bool left_narrow = m >= n;
        int narrow = max(m,n);
        vector<int> counts(narrow), touched;
        for(auto& [delta,best]:worst) {
            touched.clear();
            for(int d=delta;d<P;d+=w) {
                int r=f.ex[d];
                if(r==P) continue; // r=-1 gives target zero.
                int inv=P-f.lg[1+r];
                int key=(left_narrow ? inv : d+inv)%narrow;
                if(counts[key]++==0) touched.push_back(key);
            }
            for(int key:touched) {
                int k=counts[key];
                counts[key]=0;
                best=max(best,k);
                bool target_in_left = left_narrow ? key==0 : (key-delta)%w==0;
                check(delta,k,target_in_left);
            }
        }
        for(int c=0;c<4;++c) {
            map<pair<int,int>,int> counts;
            for(int delta:draws[c]) {
                int zero=delta==w/2 ? min(A,B):0;
                // w is even and P/2 maps to w/2 because both sizes are odd.
                ++counts[{zero,worst.at(delta)}];
            }
            for(auto [key,count]:counts)
                out<<f.p<<','<<c<<','<<q<<','<<A<<','<<B<<','<<key.first<<','<<key.second<<','<<count<<'\n';
        }
    }
}

void equidist(const Field& f,ostream& out) {
    int P=f.p-1, reps=lcm(f.ix,f.iy);
    vector<pair<int,int>> subsets;
    for(int q:f.qs) {
        subsets.emplace_back(q,1);
        for(int r:f.qs) if(r>q) subsets.emplace_back(q,r);
    }
    vector<int> pos(f.p,-1);
    for(int c=0;c<4;++c) {
        fill(pos.begin(),pos.end(),-1);
        int xbase=c/2*f.a, ybase=c%2*f.b;
        for(int b=0,l=ybase;b<f.h5;++b,l=(l+f.lg[25%f.p])%P) pos[f.ex[l]]=b;
        for(auto [q,r]:subsets) {
            int U=part(f.h3,q)*part(f.h3,r==1?P+1:r);
            int V=part(f.h5,q)*part(f.h5,r==1?P+1:r);
            unordered_map<int,int> counts;
            int64_t num=0, den=1;
            int at=-1;
            for(int s=-1;s<reps;++s) {
                int z=s<0?0:f.ex[s], total=0, max_count=0;
                counts.clear();
                for(int a=0,l=xbase;a<f.h3;++a,l=(l+f.lg[9%f.p])%P) {
                    int b=pos[mod(z-f.ex[l],f.p)];
                    if(b<0) continue;
                    ++total;
                    max_count=max(max_count,++counts[(a%U)*V+b%V]);
                }
                int64_t value=int64_t(U)*V*max_count;
                if(total && value*den>num*total) {
                    num=value; den=total; at=z;
                }
            }
            int64_t common=gcd(num,den);
            out<<f.p<<','<<c<<','<<q<<','<<(r==1?0:r)<<','<<num/common<<','<<den/common<<','<<at<<'\n';
        }
    }
}

int main(int argc,char** argv) {
    if(argc!=5) { cerr<<"usage: census full|sample|equidist LOW HIGH OUTPUT_PREFIX\n"; return 2; }
    string mode=argv[1], path=argv[4];
    int lo=stoi(argv[2]), hi=stoi(argv[3]);
    if(lo<7 || hi>1000000 || lo>hi) return 2;
    vector<bool> prime(hi+1,true);
    for(int i=2;i*i<=hi;++i) if(prime[i])
        for(int j=i*i;j<=hi;j+=i) prime[j]=false;
    ofstream out(path+".csv"), eq, v;
    if(mode=="full") {
        out<<"p,class,ell,A_order,B_order,z_nonzero,same_wide_coset,N,count\n";
        eq.open(path+"_equalities.csv"); v.open(path+"_violations.csv");
        eq<<"bound,p,class,ell,i,j,orbitsize,N,lhs,rhs\n";
        v<<"bound,p,class,ell,i,j,orbitsize,N,lhs,rhs\n";
    } else if(mode=="sample") {
        v.open(path+"_violations.csv");
        v<<unitbuf;
        v<<"bound,p,ell,delta,N,lhs,rhs\n";
        out<<"p,class,ell,A_order,B_order,N_zero,max_N_nonzero,draws\n";
    } else if(mode=="equidist") {
        out<<"p,class,ell,second_ell,numerator,denominator,witness_z\n";
    } else return 2;
    for(int p=lo;p<=hi;++p) if(p%4==3 && prime[p]) {
        Field f(p);
        mt19937_64 rng(0x583031000000ULL+p);
        if(mode=="full") full(f,out,eq,v);
        if(mode=="sample") sample(f,out,v,rng);
        if(mode=="equidist") equidist(f,out);
    }
    return (!out || (mode=="full" && (!eq || !v)) || (mode=="sample" && !v)) ? 1 : 0;
}
