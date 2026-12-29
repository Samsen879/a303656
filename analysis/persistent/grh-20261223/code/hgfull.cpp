// Here: bash code/hgfull.sh 17 1 362 0
// Independent replay of ALL allowed companion exponents for HGFLOOR, including empty rows.
#include <algorithm>
#include <chrono>
#include <ctime>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <sys/resource.h>
#include <tuple>
#include <vector>
using namespace std;
using Z=mpz_class;
using I=unsigned long;
using Key=tuple<I,I,long>;
using Clock=chrono::steady_clock;
void require(bool ok){if(!ok)throw logic_error("hgfull");}
static_assert(sizeof(I)>=8);
map<Key,Z> cache;
const Z &component(I x,I n,long s){
    Key k{x,n,s};
    auto f=cache.find(k);
    if(f!=cache.end())return f->second;
    Z z,div=1;
    mpz_ui_pow_ui(z.get_mpz_t(),x,n);
    z-=s;
    for(I d=1;d*d<=n;d+=2)if(n%d==0){
        if(d<n)div*=component(x,d,s);
        if(d>1&&d*d!=n)div*=component(x,n/d,s);
    }
    require(z>0&&div>0&&z%div==0);
    z/=div;
    return cache.emplace(k,z).first->second;
}
map<Key,Z> parse(string file,I k,I a,I b,I j){
    ifstream in(file);
    string line;
    require(bool(getline(in,line)));
    require(line=="range,"+to_string(k)+","+to_string(a)+","+to_string(b)+","+to_string(j));
    map<Key,Z> hits;
    while(getline(in,line)){
        if(line.rfind("totals,",0)==0){
            require(!getline(in,line));return hits;
        }
        replace(line.begin(),line.end(),',',' ');
        string tag,extra; I u,x;long s;Z v;istringstream r(line);
        require(bool(r>>tag>>u>>x>>s>>v)&&!(r>>extra)&&tag=="hit"&&v>1);
        require(hits.emplace(Key{u,x,s},v).second);
    }
    throw logic_error("no footer");
}
Z full(I lo,I hi,I base,const Z &m,I &count){
    // Split into the two odd residue classes modulo four. Never terminate on zero.
    Z product=1;
    I step=base*base*base*base;
    for(I start:{lo,lo+2}){
        if(start>hi)continue;
        Z y=base,c=1;
        mpz_powm_ui(y.get_mpz_t(),y.get_mpz_t(),start,m.get_mpz_t());
        for(I v=start;v<=hi;v+=4){
            c=(c*(1-y))%m;
            y=(y*step)%m;
            ++count;
        }
        product*=c;
    }
    return gcd(product,m);
}
int main(int argc,char**argv){
    require(argc==6);
    I k=stoul(argv[1]),a=stoul(argv[2]),b=stoul(argv[3]),j=stoul(argv[4]);
    require((k==17&&j==0)||(k==27&&j==39));
    require(a>0&&a%2&&a<b&&b<=11586&&b-a<=1000);
    auto hits=parse(argv[5],k,a,b,j);
    auto start=Clock::now();
    I rows=0,scans=0,terms=0,nonempty=0,wider=0,bits=0;
    for(I u=a;u<b&&u*u<(1ul<<k);u+=2){
        I hi=((1ul<<k)-1)/u;
        for(I x:{5ul,3ul}){
            I lo=x==3?u:u+2;
            if(hi<lo)continue;
            for(long s:{1,-1}){
                if(u%x==0&&s==(x==3?1:-1))continue;
                ++rows;
                const Z &m=component(x,u,s);
                if(m<=(1ul<<j))continue;
                ++scans;
                I prev=terms;
                Z w=full(lo,hi,x==3?25:9,m,terms);
                require(terms-prev==1+(hi-lo)/2);
                auto it=hits.find(Key{u,x,s});
                if(w==1){require(it==hits.end());continue;}
                require(it!=hits.end());
                const Z &r=it->second;
                require(w%r==0&&m%w==0);
                I l=mpz_sizeinbase(w.get_mpz_t(),2);
                Z t;
                mpz_powm_ui(t.get_mpz_t(),r.get_mpz_t(),l,w.get_mpz_t());
                require(t==0);
                bits=max(bits,l);wider+=r!=w;nonempty++;
                hits.erase(it);
            }
        }
        if((u-a)%100==0)
            cerr<<"u "<<u<<" terms "<<terms<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<"\n";
    }
    require(hits.empty());
    cout<<a<<" "<<b<<" rows "<<rows<<" scans "<<scans<<" terms "<<terms
        <<" nonempty "<<nonempty<<" changed "<<wider<<" maxbits "<<bits<<"\n";
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "
        <<chrono::duration<double>(Clock::now()-start).count()<<" RSS "<<ru.ru_maxrss<<"\n";
}
