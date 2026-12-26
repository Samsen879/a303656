// Here: bash code/sift_mean.sh
#include <algorithm>
#include <array>
#include <ctime>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
using D=unsigned __int128;
constexpr U unit=U(1)<<52;
static string show(D n){
    string s;do{s+=char('0'+(n%10));n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
static void check(bool x){if(!x)throw logic_error("sieve range");}
struct Block{
    int W,cells,n;
    // compression remembers which discarded 5,7 divide the multiplier
    vector<int> cls;
    vector<U> t,g;
    vector<int> perm;
    Block(int W,int n,int prev):W(W),n(n){
        for(int x=1;x<=9;x+=2){
            int c=gcd(prev,x);
            if(find(cls.begin(),cls.end(),c)==cls.end())cls.push_back(c);
        }
        cells=W*int(cls.size());
        t.resize((n+1)*cells);g.resize(t.size());perm.resize(cells);
    }
    int id(int x,int c){
        int m=gcd(c,15015/W);
        auto q=find(cls.begin(),cls.end(),m);
        if(q==cls.end())return -1;
        return W*int(q-cls.begin())+x%W;
    }
    void project(Block& old,int ell){
        check(W*ell==old.W);
        for(int j=0;j<old.cells;j++){
            int x=j%old.W;
            int h=id(x,old.cls[j/old.W]*(x%ell==0?ell:1));
            if(h<0)continue;
            for(int i=0;i<=n;i++)t[i*cells+h]=max(t[i*cells+h],old.t[i*old.cells+j]);
        }
    }
    void update(int p,int b){
        U hi=*max_element(t.begin(),t.begin()+cells);
        check(hi<(U(1)<<61));
        for(int j=0;j<cells;j++){
            perm[j]=(j/W)*W+U(p)*(j%W)%W;
            g[j]=(hi+p-2)/(p-1);
        }
        vector<U> y(cells);
        for(D c=1;c<(D(1)<<54);c*=p){
            for(int j=0;j<cells;j++){
                int h=perm[j];
                y[j]=(t[h]+g[h]+p-1)/p;
            }
            copy(y.begin(),y.end(),g.begin());
        }
        // for 1 <= i <= b, g_0 is also an upper bound
        for(int i=1;i<=min(n,b);i++)copy_n(g.begin(),cells,g.begin()+i*cells);
        for(int i=b+1;i<=n;i++){
            int I=i*cells,J=(i-b)*cells;
            for(int j=0;j<cells;j++){
                int h=J+perm[j];
                g[I+j]=(t[h]+g[h]+p-1)/p;
            }
        }
        if(p<=31){
            for(size_t j=0;j<t.size();j++)t[j]+=(4*g[j]+2)/3;
        }else for(size_t j=0;j<t.size();j++)t[j]+=2*g[j];
    }
};
int main(int argc,char**argv){
    check(argc==7);
    int Q=stoi(argv[1]),u=stoi(argv[2]),L=60;
    vector<int> cuts;
    for(int i=3;i<7;i++)cuts.push_back(stoi(argv[i]));
    check(is_sorted(cuts.begin(),cuts.end())&&cuts[0]>=13&&Q<=30000000&&Q>=cuts.back());
    check(1<=u&&u<=32);
    int n=L*u;
    Block a(15015,n,1);
    for(int x=0;x<15015;x++)a.t[x]=(gcd(2*x+1,15015)==1?unit:0);
    vector<array<D,5>> sum(L+1);
#ifdef ANGLE_TERMS
    vector<array<D,5>> equal(L+1);
#endif
    vector<bool> comp(Q+1);
    int stage=0,count=0;
    U ops=0;
    mpz_class v;
    for(int p=3;p<=Q;p+=2)if(!comp[p]){
        if(p<=Q/p)for(int f=p*p;f<=Q;f+=2*p)comp[f]=true;
        while(stage<int(cuts.size())&&p>cuts[stage]){
            cerr<<count<<" primes to "<<cuts[stage]<<" cells "<<a.cells<<" ops "<<ops
                      <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
            int ell=13-2*stage;if(stage>=2)ell-=2;
            check(a.W%ell==0);
            Block next(a.W/ell,n,15015/(a.W/ell));
            next.project(a,ell);a=move(next);
            stage++;
        }
        count++;ops+=a.t.size();
        mpz_ui_pow_ui(v.get_mpz_t(),p,u);
        int b=mpz_sizeinbase(v.get_mpz_t(),2);
        a.update(p,b);
        for(int i=0;i<5;i++){
            int c=2*i+1;
            int j=a.id(c,c);check(j>=0);
            for(int l=0;l<=L;l++){
                D x=a.g[l*u*a.cells+j];
                D w=x*x*(p<=31?4:3);
                check(sum[l][i]+w>=sum[l][i]);sum[l][i]+=w;
#ifdef ANGLE_TERMS
                // Full r=s upper bound, for the other primary power use
                // the unrestricted sum 1/(p-1). The first D remains sifted.
                equal[l][i]+=((p<=31?4:3)*x+(p-2))/(p-1);
#endif
            }
        }
    }
    cerr<<"end "<<Q<<" cells "<<a.cells<<" ops "<<ops<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
    cout<<"# "<<Q<<" "<<u<<" "<<L<<" "<<count<<" "<<unit;
    for(int z:cuts)cout<<" "<<z;
    for(int c=1;c<=9;c+=2){
        U worst=0;
        for(int j=0;j<a.W;j++)if(gcd(j,a.W)==gcd(c,a.W)){
            int h=a.id(j,c);check(h>=0);worst=max(worst,a.t[h]);
        }
        cout<<" "<<worst;
    }
    cout<<"\nlog2D,C1,C3,C5,C7,C9\n";
    for(int l=0;l<=L;l++){
        cout<<l;
#ifdef ANGLE_TERMS
        for(auto w:equal[l])cout<<","<<show(w);
#else
        for(auto w:sum[l])cout<<","<<show(w);
#endif
        cout<<"\n";
    }
}
