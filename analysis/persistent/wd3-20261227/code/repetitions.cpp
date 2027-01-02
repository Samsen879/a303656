// From wd3-20261227 after inert.cpp: TMPDIR="$PWD/.work" g++ -O3 -Wall -Wextra -std=c++17 code/repetitions.cpp -o .work/repetitions && timeout 1800 .work/repetitions .work/inert.bin .work/double.csv >.work/repetitions.csv
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdio>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
#include <vector>
using namespace std;
using u32=uint32_t;
using u64=uint64_t;
struct Row { u32 p,h,g; };
static_assert(sizeof(Row)==12);
struct Pair {
    u32 d,p;
    bool operator<(const Pair& y) const {return d==y.d ? p<y.p : d<y.d;}
};
struct Group {
    u64 n=0,d=0,multi=0,pairs=0,peak=0,tail=0; // n counts distinct primes
    // Only computed for squarefree d>1 all of whose primes are <=251.
    u64 tests=0,match=0,low=0,high=0;
    array<u64,5> kept{},orders{};
    void put(u64 w) {
        n+=w; d++; multi+=w>=2; pairs+=w*(w-1)/2; peak=max(peak,w); tail+=w>=3;
    }
    void print(const char* name) const {
        cout<<name<<','<<n<<','<<d<<','<<multi<<','<<pairs<<','<<peak<<','<<tail;
        if(tests) {
            cout<<','<<tests<<','<<match<<','<<low<<','<<high;
            for(int i=0;i<5;++i) cout<<','<<kept[i]<<','<<orders[i];
        } else for(int i=0;i<14;++i) cout<<',';
        cout<<'\n';
    }
};
u32 power(u64 a, u32 e, u32 p) {
    u64 b=1;
    while(e) { if(e&1) b=b*a%p; e>>=1; a=a*a%p; }
    return b;
}
using Matrix=vector<vector<u32>>;
// Find the single admissible t in {1,...,q-1} by direct enumeration.
u32 direction(u32 d,u32 q,u32 p) {
    u64 y=power(9,d/q,p), b=power(25,d/q,p), c=1;
    u32 t=0;
    assert(y!=1 && b!=1);
    for(u32 i=1;i<q;++i) {
        c=c*b%p;
        if(c==y) {assert(!t);t=i;}
    }
    assert(t && c*b%p==1);
    return t;
}
u64 peel(const vector<u32>& qs,const Matrix& s,u32 A,u32 R) {
    size_t w=s.front().size();
    vector<bool> alive(w,true);
    bool changed=true;
    while(changed) {
        changed=false;
        for(size_t a=0;a<qs.size();++a) {
            u32 q=qs[a],U=(q-2)/A+1;
            for(size_t i=0;i<w;++i) if(alive[i]) {
                bool keep=false;
                for(u32 x=1;x<=U && !keep;++x) {
                    u32 t=s[a][i]*x%q;
                    unsigned degree=0;
                    for(size_t j=0;j<w && degree<R;++j) if(j!=i && alive[j])
                        for(u32 y=1;y<=U;++y) if(s[a][j]*y%q==t) {++degree;break;}
                    keep=degree>=R;
                }
                if(!keep) {changed=true;alive[i]=false;}
            }
        }
    }
    u64 k=count(alive.begin(),alive.end(),true);
    u64 bound=0;
    for(auto q:qs) bound+=u64(q-1)*R/((q-2)/A+1);
    assert(w-k<=bound);
    return k;
}
void local(const vector<u32>& qs,const vector<Pair>& z,size_t i,size_t j,Group& g,Group* b) {
    if(i+1==j)return;
    Matrix s(qs.size(),vector<u32>(j-i));
    u64 total=0,low=0,high=0;
    for(size_t a=0;a<qs.size();++a) {
        u32 q=qs[a];
        for(size_t h=i;h<j;++h) s[a][h-i]=direction(z[h].d,q,z[h].p);
        for(size_t k=0;k<j-i;++k) for(size_t h=0;h<k;++h) {
            if(s[a][h]!=s[a][k]) continue;
            ++total;
            low+=a==0; high+=a+1==qs.size();
        }
    }
    array<u64,5> K={peel(qs,s,251,1),peel(qs,s,31,1),peel(qs,s,7,1),
                     peel(qs,s,3,1),peel(qs,s,3,2)};
    assert(K[0]<=K[1] && K[1]<=K[2] && K[2]<=K[3] && K[4]<=K[3]);
    for(auto r:{&g,b}) if(r) {
        r->tests+=qs.size()*(j-i)*(j-i-1)/2;
        r->match+=total;r->low+=low;r->high+=high;
        for(int k=0;k<5;++k) {r->kept[k]+=K[k];r->orders[k]+=K[k]!=0;}
    }
}
int main(int argc,char **argv) {
    assert(argc==3);
    ofstream raw(argv[2]); assert(raw);
    raw<<"d,p\n";
    rlimit lim{1ull<<30,1ull<<30};
    if(setrlimit(RLIMIT_AS,&lim)) return 2;
    auto start=chrono::steady_clock::now();
    ifstream in(argv[1],ios::binary);assert(in);
    vector<Pair> z; z.reserve(33000000);
    Row row{}; u32 last=0;
    while(in.read(reinterpret_cast<char*>(&row),sizeof(row))) {
        assert(last<row.p && row.p%4==3 && row.p>5);
        last=row.p;
        if(row.h==row.g && (row.p%5==2 || row.p%5==3)) {
            assert(row.h>1 && (row.p-1)%(2*row.h)==0);
            z.push_back({row.h,row.p});
        }
    }
    assert(in.eof() && !in.bad() && !in.gcount());
    sort(z.begin(),z.end());
    cerr<<"signed "<<z.size()<<'\n';
    vector<u32> primes;
    for(u32 i=3;i<=251;i+=2) {
        bool prime=true;
        for(auto p:primes) if(i%p==0) {prime=false;break;}
        if(prime) primes.push_back(i);
    }
    Group g,small,sf,sf7;
    vector<u32> qs; qs.reserve(10);
    for(size_t i=0,end;i<z.size();i=end) {
        u32 d=z[i].d;
        end=i+1;
        while(end<z.size() && z[end].d==d) ++end;
        size_t w=end-i;
        g.put(w);
        if(d<=100000) small.put(w);
        qs.clear();
        u32 a=d;
        for(auto p:primes) {
            if(a%p==0) {qs.push_back(p);a/=p;if(a%p==0) break;}
            if(a==1) break;
        }
        if(a!=1) continue;
        assert(!qs.empty());
        sf.put(w);
        if(w>1) for(size_t h=i;h<end;++h) raw<<d<<','<<z[h].p<<'\n';
        bool proxy=qs[0]>7 && d>qs.back()*qs.back();
        if(proxy) sf7.put(w);
        local(qs,z,i,end,sf,proxy?&sf7:nullptr);
    }
    cout<<"group,primes,orders,multi,pairs,peak,threeplus,qpairs,match,low,high,e1,e1d,a31,a31d,a7,a7d,a3,a3d,a3r2,a3r2d\n";
    g.print("all"); small.print("d<=1e5"); sf.print("sf251"); sf7.print("sf7-251-cap");
    raw.close(); assert(raw);
    cout.flush(); assert(cout);
    rusage u{};getrusage(RUSAGE_SELF,&u);
    cerr<<"seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" maxRSS_KiB "<<u.ru_maxrss<<'\n';
}
