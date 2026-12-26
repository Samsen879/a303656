// Here: bash code/repeated.sh 50 9
// Independent toy search for simultaneous projection of 9 and 25.
// A printed label requires a certified prime cofactor and a full-order certificate.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sys/resource.h>
#include <vector>
using namespace std;
using U=uint64_t;
using W=__uint128_t;
U mul(U a,U b,U p){return W(a)*b%p;}
U power(U a,U b,U p){
    U v=1;
    for(;b;b>>=1,a=mul(a,a,p))if(b&1)v=mul(a,v,p);
    return v;
}
int main(int argc,char**argv){
    if(argc!=3)return 2;
    int j=atoi(argv[1]),n=atoi(argv[2]);
    const int qtab[]={1,41,43,47,53,59,61,67,71,73};
    assert(0<=n&&n<=9&&40<=j&&j<=52);
    U X=1ull<<j;
    vector<U> primes;
    vector<bool> mark(2000001);
    for(U i=2;i<mark.size();i++)if(!mark[i]){
        primes.push_back(i);
        for(U l=i*i;l<mark.size();l+=i)mark[l]=true;
    }
    set<U> used;
    cout<<"p,D,k,t\n";
    U scans=0,tests=0,orders=0;
    for(int pos=0;pos<=n;pos++){
        U q=qtab[pos],D=45*37*q;
        map<U,pair<U,U>> want;
        U count=0;
        for(U t=1;t<D;t++)if(gcd(t,D)==1&&t%9<3&&((t%37<=18)==(!pos))){
            want[t]={0,0};count++;
        }
        assert(count==8*18*(q==1?1:q-1));
        vector<U> fs={3,5,37};
        vector<U> chunks={9,5,37};
        if(pos){fs.push_back(q);chunks.push_back(q);}
        U k0=X/(2*D)+1;k0|=1;
        U left=count;
        const U block=1<<20;
        vector<unsigned char> ok(block);
        vector<array<U,3>> factors;
        for(U l:primes){
            if(l==2)continue;
            if(l>32768)break;
            U fi=power(2,l-2,l);
            U alt=D%l?(l-power(2*D,l-2,l))%l:l;
            factors.push_back({l,fi,alt});
        }
        for(U base=k0;left;base+=2*block){
            assert(base<X/D);
            fill(ok.begin(),ok.end(),1);
            for(auto z:factors){
                auto [l,h,a]=z;
                U y=base%l;
                for(U x=(l-y)*h%l;x<block;x+=l)ok[x]=0;
                if(a<l)for(U x=(l+a-y)*h%l;x<block;x+=l)ok[x]=0;
            }
            for(U i=0;i<block&&left;i++){
                scans++;
                if(!ok[i])continue;
                tests++;
                U k=base+2*i,M=k*D,p=2*M+1;
                assert(X<p&&p<=2*X);
                if(power(2,p-1,p)!=1||power(2,k-1,k)!=1)continue;
                if(power(9,M,p)!=1||power(25,M,p)!=1)continue;
                U t=0;bool good=true;
                for(U z:chunks){
                    U a=power(9,M/z,p),b=power(25,M/z,p);
                    if(a==1||b==1){good=false;break;}
                    U c=a,h=1;
                    while(c!=b&&h<z){h++;c=mul(c,a,p);}
                    if(h==z||gcd(h,z)!=1){good=false;break;}
                    U y=1;while((D/z*y)%z!=1)y++;
                    t=(t+h*y*(D/z))%D;
                }
                if(!good)continue;
                orders++;
                auto it=want.find(t);
                if(it==want.end()||it->second.first||used.count(k))continue;
                // No primality theorem for a fixed base list is used.
                assert(k<primes.back()*primes.back());
                for(U r:primes){
                    if(r*r>k)break;
                    if(k%r==0){good=false;break;}
                }
                if(!good)continue;
                for(U r:fs)if(gcd(power(9,M/r,p)+p-1,p)!=1||power(25,M/r,p)==1)good=false;
                if(gcd(power(9,D,p)+p-1,p)!=1||power(25,D,p)==1)good=false;
                if(!good)continue;
                assert(k>D&&power(power(9,k,p),t,p)==power(25,k,p));
                it->second={p,k};used.insert(k);left--;
            }
        }
        for(auto [t,row]:want)cout<<row.first<<','<<D<<','<<row.second<<','<<t<<'\n';
        rusage use;getrusage(RUSAGE_SELF,&use);
        cerr<<"q "<<(pos?q:37)<<" rows "<<count<<" cumulative "<<used.size()
            <<" positions "<<scans<<" probes "<<tests<<" order tests "<<orders
            <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" peak KiB "<<use.ru_maxrss<<'\n';
    }
}
