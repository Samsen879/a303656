// Here: bash code/profile.sh 8
#include "stream.hpp"
#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using P=pair<Word,Word>;
struct Shape{
    Word a,b,n,d;
};
struct Stats{
    Word labels=0,groups=0,peak=0,ordered=0,dvs=0,dvs2=0,build2=0,large=0,probes=0,small=0;
    void tally(vector<Shape>& v){
        groups++;labels+=v.size();peak=max<Word>(peak,v.size());ordered+=v.size()*v.size();
        if(v.size()<16){small+=v.size()*(v.size()+1)/2;return;}
        sort(v.begin(),v.end(),[](const auto& x,const auto& y){return tie(x.a,x.b)<tie(y.a,y.b);});
        Word nd=0,nr=v.size();size_t k=0;
        for(const auto& x:v){
            nd+=x.d;
            if(k&&v[k-1].a==x.a&&v[k-1].b==x.b){v[k-1].n++;v[k-1].d+=x.d;}
            else v[k++]=x;
        }
        v.resize(k);
        sort(v.begin(),v.end(),[](const auto& x,const auto& y){return x.n!=y.n?x.n>y.n:tie(x.a,x.b)<tie(y.a,y.b);});
        for(auto x:v){
            if(x.n<16)break;
            large++;probes+=nd;nd-=x.d;nr-=x.n;
        }
        small+=nr*(nr+1)/2;
    }
};
vector<uint16_t> spf;
vector<Word> primes;
void prepare(){
    Word n=30000001;spf.resize(n/2+1);
    for(Word i=3;i*i<=n;i+=2)if(!spf[i/2])
        for(Word j=i*i;j<=n;j+=2*i)if(!spf[j/2])spf[j/2]=i;
    for(Word i=3;i<=530000;i+=2)if(!spf[i/2])primes.push_back(i);
}
Word tau(Word t){
    Word u=1;
    if(t/2>=spf.size()){
        for(Word l:primes){
            if(l*l>t||t/2<spf.size())break;
            if(t%l)continue;
            Word a=1;
            do{t/=l;a++;}while(t%l==0);
            u*=a;
        }
    }
    while(t>1){
        Word l=t/2<spf.size()?spf[t/2]:0;
        if(!l)return 2*u;
        Word a=1;
        do{t/=l;a++;}while(t%l==0);
        u*=a;
    }
    return u;
}
Word stripq(Word z,Word q){while(z%q==0)z/=q;return z;}
int main(int argc,char**argv){
    if(argc!=2)throw invalid_argument("number of consecutive blocks");
    int n=stoi(argv[1]);chk(n>=2&&n<=256);
    rlimit lim{1300ull<<20,1300ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    Blocks data(n);
    Stats st[packed::count];
    ifstream old(".work/full4.bin",ios::binary);chk(bool(old));
    #ifdef BRIDGE_FRAMES
    ofstream examples(".work/endpoints39.csv");
#else
    ofstream examples(".work/endpoints.csv");
#endif
    Word qold=0,nold=0,nfixed=0;int idx=-1;
    vector<Shape> v;
    prepare();
    auto flush=[&](){if(!v.empty())st[idx].tally(v);v.clear();};
    Word num=data.range(0,packed::count,[&](int s,const Entry& x){
        auto [q,p,a,b]=x;Word M=p/2;
        chk(M%a==0&&M%b==0);
        Word h=M/a,g=M/b,C=gcd(a,b),D=M/C;
        if(qold!=q){flush();idx=s;qold=q;}
        chk(D%q==0);
        if(p<=4000000000ull){
            uint32_t row[4];chk(bool(old.read(reinterpret_cast<char*>(row),sizeof row)));
            chk(row[0]==p&&row[1]==q&&row[2]==h&&row[3]==g);nold++;
        }else if(D<=300001){
            chk(p==5415470351ull||p==8705089891ull);nfixed++;
        }
        if((p&((1ull<<31)-1))<4000||p%2147483648ull>2147483648ull-4000||p<10004000)
            examples<<p<<","<<q<<","<<h<<","<<g<<"\n";
        Word w=tau(stripq(D,q));
        st[s].dvs+=w;st[s].dvs2+=w*w;
        st[s].build2+=tau(stripq(h,q))*tau(stripq(g,q));
        v.push_back({b/C,a/C,1,w});
    });
    flush();examples.close();
    chk(examples&&old.peek()==EOF&&nold==94650316);
    chk(nfixed==Word(data.limit>=5415470351ull)+Word(data.limit>=8705089891ull));
    cout<<"slice,q_min,q_end,labels,groups,peak,ordered,divs,divs2,build2,large,probes,direct\n";
    for(int i=0;i<packed::count;i++){
        auto z=st[i];
        cout<<i<<","<<cuts[i]<<","<<cuts[i+1]<<","<<z.labels<<","<<z.groups<<","<<z.peak<<","<<z.ordered
           <<","<<z.dvs<<","<<z.dvs2<<","<<z.build2<<","<<z.large<<","<<z.probes<<","<<z.small<<"\n";
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<num<<" total, "<<nold<<" matching P208, "<<nfixed<<" extras, "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" s, peak KiB "<<ru.ru_maxrss<<"\n";
}
