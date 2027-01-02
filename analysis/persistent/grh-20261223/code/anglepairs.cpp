// Replay from here, after FOLD: bash code/anglepairs.sh 2048 4 11
#define BRIDGE_LOW 11
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#include "stream.hpp"
#include <array>
#include <ctime>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using U=Word;
using B=__uint128_t;
using P=pair<U,U>;
static U pw(U a,U n,U p){
    U v=1;
    for(;n;n>>=1,a=B(a)*a%p)if(n&1)v=B(v)*a%p;
    return v;
}
// Index the line by (1,i), or the remaining direction (0,1).
static U line(U p,U D,U l){
    U a=pw(9,D/l,p),b=pw(25,D/l,p);
    chk(pw(a,l,p)==1 && pw(b,l,p)==1 && (a!=1 || b!=1));
    if(b==1)return l;
    U t=1;
    for(U i=0;i<l;i++){
        if(a==t)return i;
        t=B(t)*b%p;
    }
    throw logic_error("no projective direction");
}
#ifndef BRIDGE_LINE_ONLY
static void add(U& x,U y){chk(!__builtin_add_overflow(x,y,&x));}
static U pairs(U n){return n*(n-1)/2;}
struct Stat{
    U all=0,agree=0,firstp=0,firstt=0;
};
struct Work{
    vector<U> primes;
    array<Stat,3001> stats{};
    U labels=0,groups=0,orders=0,repeated=0,allpairs=0,probed=0,hit=0,hitorders=0;
    U most=0,best=0,bestD=0,bestl=0,bestN=1;
    bool dump;
    bool select;
    Work(bool test,bool target):dump(test),select(target){
        for(U l=3;l<3001;l+=2){
            bool ok=true;
            for(U d=3;d*d<=l;d+=2)if(l%d==0){ok=false;break;}
            if(ok)primes.push_back(l);
        }
    }
    void group(U q,vector<P>& row){
        chk(binary_search(primes.begin(),primes.end(),q) && row.size()<16000000);
        sort(row.begin(),row.end());
        ++groups;add(labels,row.size());
        for(size_t i=0,h;i<row.size();i=h){
            auto [D,p]=row[i];
            chk(D>=q && D%q==0);
            h=i+1;
            while(h<row.size()&&row[h].first==D){chk(row[h-1]<row[h]);++h;}
            U n=h-i;
            ++orders;most=max(most,n);
            if(n<2)continue;
            chk(n<=128);
            ++repeated;add(allpairs,pairs(n));
            U r=D;
            while(r%q==0)r/=q;
            bool test=false,tied=false;
            array<U,128> v;
            for(U l:primes){
                if(l>=q||l>r)break;
                if(r%l)continue;
                do{r/=l;}while(r%l==0);
                if(l<=251)continue;
                test=true;
                Stat& s=stats[l];
                add(s.all,pairs(n));U yes=0;
                for(U a=0;a<n;a++){
                    v[a]=line(row[i+a].second,D,l);
                    for(U b=0;b<a;b++){
                        if(v[b]!=v[a])continue;
                        ++yes;
                        if(!s.firstp){s.firstp=row[i+b].second;s.firstt=row[i+a].second;}
                    }
                }
                add(s.agree,yes);
                if(dump || (select && yes)){
                    cout<<"detail,"<<q<<','<<D<<','<<l<<','<<n<<','<<yes;
                    for(U a=0;a<n;a++)cout<<','<<row[i+a].second<<','<<v[a];
                    cout<<'\n';
                }
                if(yes){
                    tied=true;
                    if(yes*bestN>best*n){best=yes;bestD=D;bestl=l;bestN=n;}
                }
            }
            chk(r==1);
            if(test)++probed;
            if(tied)++hitorders;
        }
        row.clear();
    }
    void show(int s){
        U both=0;
        for(U l=0;l<stats.size();l++){
            auto [n,y,p,t]=stats[l];
            if(!n)continue;
            cout<<"test,"<<s<<','<<l<<','<<n<<','<<y<<','<<p<<','<<t<<'\n';
            add(both,n);add(hit,y);
        }
        cout<<"slice,"<<s<<','<<labels<<','<<groups<<','<<orders<<','<<repeated<<','<<allpairs<<','
            <<probed<<','<<both<<','<<hitorders<<','<<hit<<','<<most<<','<<best<<','<<bestN<<','<<bestD<<','<<bestl<<endl;
    }
};
int main(int argc,char**argv){
    chk(argc==4||argc==5);
    int n=stoi(argv[1]),i=stoi(argv[2]),j=stoi(argv[3]);
    bool test=argc==5;
    chk(1<=n&&n<=2048&&4<=i&&i<j&&j<=11);
    if(test)chk(string(argv[4])=="test");
    Blocks b(n,".work/lo");
    vector<P> row;
    cout<<"pairs,"<<n<<','<<i<<','<<j<<','<<test<<endl;
    for(int s=i;s<j;s++){
        U old=0;
        Work w(test&&n==1,test&&n>1);
        U size=b.range(s,s+1,[&](int k,const Entry&e){
            chk(k==s&&e.p>10000000&&e.p<=b.limit&&e.a&&e.b&&e.p/2%e.a==0&&e.p/2%e.b==0);
            if(e.q!=old&&!row.empty())w.group(old,row);
            old=e.q;
            row.emplace_back((e.p/2)/gcd(e.a,e.b),e.p);
        });
        if(!row.empty())w.group(old,row);
        chk(size==w.labels);
        w.show(s);
        rusage ru{};chk(getrusage(RUSAGE_SELF,&ru)==0);
        cerr<<"slice "<<s<<" cpu "<<clock()/1.e6<<" KiB "<<ru.ru_maxrss<<endl;
    }
}
#endif
