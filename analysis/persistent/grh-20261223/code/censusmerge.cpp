// Here: bash code/censusmerge.sh 128 256
#define BRIDGE_44
#include "packed.hpp"
#include <numeric>
#include <queue>
using namespace packed;
#include "critical.hpp"
#define CENSUS_VIEW
#define ROWCLIP
#include "splitvariance.cpp"
struct Source {
    critical::Stream in;
    U first=0,last=0,labels=0,n=0,terms=0,small=0,high=0,xtra=0,left=0;
    U x=0,y=0,cnt=0,w=0;
    void open(const string& file,int j,vector<Entry>& notes,bool sample,ostream& log){
        in.read(file);
        auto get=[&](){return in.get();};
        chk(get()==critical::format);first=get();last=get();
        chk(first>=128&&last<=8192&&first<last&&get()==U(j));
        chk((border(first)>>j)==1&&((border(last)-1)>>j)==1);
        labels=get();chk(get()==U(sample));n=get();left=terms=get();
        small=get();high=get();xtra=get();
        chk(labels>=n&&terms>=n&&xtra<=n&&n<(1ull<<31)&&terms<(1ull<<31));
        U p=0,s=0,h=0;
        for(U i=0;i<xtra;i++){
            U prev=p;
            p=(((p>>2)+get())<<2)+3;
            U c=2*get()+1,a=2*get()+1,b=2*get()+1,q=2*get()+1,m=p/2;
            chk(p>prev&&p>border(first)&&p<=border(last)&&p>>j==1&&m%c==0&&q>1&&(m/c)%q==0);
            chk(gcd(a,b)==1&&(m/c)%a==0&&(m/c)%b==0);
            Entry e{q,p,c*a,c*b};
            chk(critical::trace(e,j)&&critical::rare(B(e.a)*e.b,m));
            s+=critical::big(c,j);h+=B(e.a)*e.b>critical::floors[j-38];
            notes.push_back(e);
        }
        chk(s==small&&h==high);
        log<<"part "<<first<<" "<<last<<" "<<labels<<" "<<n<<" "<<terms<<" "<<small<<" "<<high<<" "<<xtra<<"\n";
    }
    bool next(){
        if(!left){chk(in.i==in.b.size());return false;}
        U a=x,b=y;
        x=2*((x>>1)+in.get())+1;
        y=2*((x==a?y>>1:0)+in.get())+1;
        chk(x>a||(x==a&&y>b));
        cnt=in.get();w=in.get();chk(cnt&&cnt<=left&&w>=cnt*Z&&w<=cnt*2048*Z);
        left-=cnt;return true;
    }
};
static U D(const Entry&e){return (e.p>>1)/gcd(e.a,e.b);}
static U maxfactor(U n){
    chk(n>1);U q=1;
    for(U s=3;s*s<=n;s+=2)if(n%s==0){q=s;do{n/=s;}while(n%s==0);}
    return max(n,q);
}
static U compact(U m){
    U w=Z;
    for(U p=3;p*p<=m;p+=2)if(m%p==0){
        if(p<=31){chk(w%3==0);w=w/3*4;}else w*=2;
        do{m/=p;}while(m%p==0);
    }
    if(m>1){if(m<=31){chk(w%3==0);w=w/3*4;}else w*=2;}
    return w;
}
struct Hist {
    U n=0,groups=0,singles=0,pairs=0,peak=0,shared=0,large=0,dual=0,same=0;
    void add(const vector<Entry>& v,int j){
        if(v.empty())return;
        U k=v.size();
        n+=k;groups++;singles+=k==1;pairs+=k*(k-1)/2;peak=max(peak,k);
        vector<U> f;
        for(auto& e:v){
            U c=gcd(e.a,e.b),d=D(e);
            shared+=gcd(c,d)>1;
            if(critical::big(c,j)){
                U q=maxfactor(c);
                if(critical::big(q,j))f.push_back(q);
            }
        }
        large+=f.size();dual+=f.size()*(f.size()-1)/2;
        sort(f.begin(),f.end());same+=f.end()-unique(f.begin(),f.end());
    }
    void save(ostream& out,int j,const string& label){
        out<<"hist "<<j<<" "<<label<<" "<<n<<" "<<groups<<" "<<singles<<" "<<pairs
            <<" "<<peak<<" "<<shared<<" "<<large<<" "<<dual<<" "<<same<<endl;
    }
};
#ifndef TRIM_VIEW
int main(int argc,char**argv){
    chk(argc>=5);
    int j=stoi(argv[1]);chk(j>=38&&j<=43);
    U X=1ull<<j,Y=critical::floors[j-38];
    string mode=argv[2],root=argv[3];
    bool sample=mode=="sample";chk(sample||mode=="run");
    ofstream log(root+".stat"),detail(root+".pairs");
    clips.open(root+".clip");chk(clips.good()&&log.good()&&detail.good());
    auto start=chrono::steady_clock::now();
    vector<Source> src(argc-4);vector<Entry> notes;
    using Item=tuple<U,U,size_t>;
    priority_queue<Item,vector<Item>,greater<Item>> todo;
    U n=0,labels=0,terms=0,small=0,high=0;
    auto next=[&](size_t i){auto& s=src[i];if(s.next())todo.emplace(s.x,s.y,i);};
    for(size_t i=0;i<src.size();i++){
        auto& s=src[i];s.open(argv[i+4],j,notes,sample,log);
        if(i)chk(s.first==src[i-1].last);
        n+=s.n;labels+=s.labels;terms+=s.terms;small+=s.small;high+=s.high;
        next(i);
    }
    log<<"total "<<j<<" "<<src.front().first<<" "<<src.back().last<<" "<<labels<<" "<<n<<" "<<terms
       <<" "<<small<<" "<<high<<" "<<notes.size()<<endl;
    sort(notes.begin(),notes.end(),[](auto& a,auto& b){return make_pair(D(a),a.p)<make_pair(D(b),b.p);});
    Hist hs,hh,hu;
    map<Key,pair<U,U>> exact;
    for(size_t i=0,t=0;i<notes.size();i=t){
        U d=D(notes[i]),p=0;
        vector<Entry> all,ss,pp;
        while(t<notes.size()&&D(notes[t])==d){
            auto e=notes[t++];chk(e.p>p&&e.q==notes[i].q);p=e.p;all.push_back(e);
            if(critical::big(gcd(e.a,e.b),j))ss.push_back(e);
            if(B(e.a)*e.b>Y)pp.push_back(e);
        }
        hs.add(ss,j);hh.add(pp,j);hu.add(all,j);
        for(auto& e:pp){
            auto& r=exact[{e.a,e.b}];
            r.first++;r.second+=pp.size()>1;
        }
        if(all.size()>1)for(auto& e:all)
            detail<<d<<" "<<e.p<<" "<<e.q<<" "<<e.a<<" "<<e.b<<"\n";
    }
    hs.save(log,j,"C6");hh.save(log,j,"high");hu.save(log,j,"union");
    chk(hs.n==small&&hh.n==high&&hu.n==notes.size());
    Summary sum[3];rc::Group clip[6];
    U count=0,active=0,expensive=0,covered=0;
    while(!todo.empty()){
        U a=get<0>(todo.top()),b=get<1>(todo.top());
        Row r{};
        do{
            auto i=get<2>(todo.top());todo.pop();auto& s=src[i];
            chk(a==s.x&&b==s.y&&r.n+s.cnt>r.n&&r.w+s.w>r.w);
            r.n+=s.cnt;r.w+=s.w;next(i);
        }while(!todo.empty()&&get<0>(todo.top())==a&&get<1>(todo.top())==b);
        chk(a<X&&b<X&&critical::rare(B(a)*b,X/2)&&B(a/gcd(a,b))*b<X);
        U m=a/gcd(a,b)*b;
        r.ik=compact(m/gcd(a,b));
        sum[0].add(a,b,r,j);sum[m<=(U(1)<<(2*j/5))?1:2].add(a,b,r,j);
        clip[r.n>1].add(a,b,r.n,j);
        if(B(a)*b>Y){
            clip[2].add(a,b,r.n,j);expensive+=r.n;
            auto it=exact.find({a,b});
            if(it!=exact.end()){
                auto [z,h]=it->second;chk(z<=r.n&&h<=z);
                clip[3].add(a,b,z,j);covered+=z;
                if(h)clip[4].add(a,b,h,j);
                if(z>h)clip[5].add(a,b,z-h,j);
                exact.erase(it);
            }
        }
        count++;active+=r.n;
    }
    chk(active==terms&&sum[0].terms==terms&&exact.empty()&&covered==high&&expensive>=high);
    log<<"rows "<<j<<" "<<count<<" "<<active<<" "<<expensive<<" "<<covered<<endl;
    for(int k=0;k<3;k++)sum[k].save(j,k,labels,n);
    for(int k=0;k<6;k++)clip[k].save(j,k);
    log.close();clips.close();detail.close();chk(log.good()&&clips.good()&&detail.good());
    rusage m{};getrusage(RUSAGE_SELF,&m);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<m.ru_maxrss<<endl;
}
#endif
