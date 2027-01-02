// From here: bash code/sign10.sh 6
// Prefix/suffix transform for parity 10 on the CRT residue coordinates
// 5,7,11,13 and (optionally) 17,19,23. Only d with 3|d can contribute.
#include <array>
#include <algorithm>
#include <ctime>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <limits>
#include <vector>
using namespace std;
using U=uint64_t;using B=__uint128_t;
constexpr int primes[]={5,7,11,13,17,19,23};
#ifdef SLOPE
constexpr int cuts[]={401,601,1009,2003,3001,4001,10007,30011,100003};
#else
constexpr int cuts[]={401,601,1009,2003,4001,10007,30011,100003};
#endif
constexpr int Q=1<<24;
struct Batch{int lo,hi;U mass;vector<pair<int,U>> atoms;};
#define check(t) do { if(!(t))throw logic_error(string("sign10 ")+to_string(__LINE__)); } while(0)
B up(B a,B b){return a/b+(a%b!=0);}
template<int p,int stride=1> void axis(U* a,int n){
    for(int v=0;v<n;v+=p*stride){
        for(int b=0;b<stride;b+=256){
            U sums[256]={};int k=min(256,stride-b);
            for(int j=1;j<p;j++){
                U* left=a+v+j*stride+b;
                for(int i=0;i<k;i++)sums[i]+=left[i];
            }
            for(int j=0;j<p;j++){
                U* left=a+v+j*stride+b;
                for(int i=0;i<k;i++)left[i]=sums[i]-left[i];
            }
        }
    }
}
#ifndef AXES_ONLY
int main(int argc,char**argv){
    check(argc==2);int s=stoi(argv[1]);check(4<=s&&s<=7);
    int n=1;for(int i=0;i<s;i++)n*=primes[i];
    vector<uint8_t> flags(n);
    for(int i=0;i<n;i++){
        int v=i;
        for(int j=0;j<s;j++){
            if(v%primes[j]==0)flags[i]|=1<<j;
            v/=primes[j];
        }
    }
    vector<bool> comp(Q);
    vector<Batch> g;
    B a=B(1)<<84,b=a,total=0;int count=0;
    for(int p=3;p<Q;p+=2)if(!comp[p]){
        if(p<Q/p)for(int i=p*p;i<Q;i+=p+p)comp[i]=true;
        if(p<=97)continue;
        count++;
        if(g.empty()||p<=2048||U(p)*128>U(g.back().lo)*129||binary_search(begin(cuts),end(cuts),p))
            g.push_back({p,p,0,{}});
#ifdef SLOPE
        U x=p<401?48:p<1001?30:p<3001?80:p<9974?24:1;
        U y=p>=9974?1:p>=1001&&p<3001?69:23;
#else
        U x=p<401?8:1,y=p<401?5:1;
#endif
        U div=(U(p)*p*y)<<14;
        check((div>>14)==U(p)*p*y);
        U l=a*x/div,h=up(b*x,div);
        total+=h;
        check(l>0&&h>=l&&total<(B(1)<<64));
        int pos=0;
        for(int j=s-1;j>=0;j--)pos=pos*primes[j]+p%primes[j];
        check(!flags[pos]);
        g.back().hi=p;g.back().mass+=h;g.back().atoms.emplace_back(pos,l);
        a=a*(p-2)/p;b=up(b*(p-2),p);
    }
    U credit=a>>49;
    cerr<<"header "<<g.size()<<" "<<count<<" "<<credit<<" "<<U(total)<<endl;
#ifdef SLOPE
    check(g.size()>=1398&&g.size()<1500&&count==1077846&&credit==2698664226);
#else
    check(g.size()==1398&&count==1077846&&credit==2698664226&&total==U(2499021635201097851));
#endif
    cout<<"Q "<<Q<<" groups "<<g.size()<<" price "<<U(total)<<" credit "<<credit<<" mod "<<n<<'\n';
    vector<U> mass(n),row(n);U low=0;
    int cnt=0;
    for(auto it=g.rbegin();it!=g.rend();it++){
        auto put=[&](){for(auto [pos,v]:it->atoms)mass[pos]+=v,low+=v;};
        bool one=it->atoms.size()==1;
        if(one)put();
        row=mass;
        U* p=row.data();
        axis<5>(p,n);axis<7,5>(p,n);axis<11,35>(p,n);axis<13,385>(p,n);
        if(s>=5)axis<17,5005>(p,n);
        if(s>=6)axis<19,85085>(p,n);
        if(s>=7)axis<23,1616615>(p,n);
        check(row[0]==low);
        array<U,128> best={};array<int,128> index={};index.fill(-1);
        for(int j=0;j<n;j++){
            int k=flags[j];
            if(row[j]>best[k]||index[k]<0)best[k]=row[j],index[k]=j;
        }
        cout<<it->lo<<" "<<it->hi<<" "<<it->mass;
        for(int j=0;j<(1<<s);j++){
            check(index[j]>=0&&best[j]<=low);
            cout<<" "<<low-best[j]+credit<<" "<<index[j];
        }
        cout<<'\n';
        if(!one)put();
        if(++cnt%100==0||cnt==int(g.size()))
            cerr<<cnt<<" low "<<low<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
}
#endif
