// Replay here: python3 -I -B -S code/live_zero.py
#define ORDERS_LIBRARY
#include "../../n-tail-20261213/code/exterior.cpp"
#include <fstream>
#include <map>
using namespace std;

constexpr u64 scale=1ull<<40;
struct Event{
    u32 x,r,p,a,J,F;
    bool operator<(const Event& y)const{
        return x<y.x || (x==y.x && p<y.p);
    }
};
struct Peak{
    u128 value=0;
    u32 q=0,x=0,n=0;
    u64 bad=0;
    void update(u128 a,u32 t,u32 y,u32 count){
        if(a>value){value=a;q=t;x=y;n=count;}
        if(a>u128(scale)*scale)++bad;
    }
    void print()const{
        cout<<" "<<decimal(value)<<" "<<q<<" "<<x<<" "<<n<<" "<<bad;
    }
};

int main(int argc,char** argv){
    check(argc==5);
    ifstream peaks(argv[4]);
    map<u32,array<u32,3>> exact;
    u32 prime,H,G,J,D,A,B,n,m;
    while(peaks>>prime>>H>>G>>J>>D>>A>>n>>B>>m){
        check(gcd(H,G)==J && D==u64(H/J)*G);
        exact[prime]={H,G,max({J,A,B})};
    }
    check(exact.size()==15);
    const u32 cap=stoul(argv[1]);
    check(cap>=100 && cap<=500000000);
    rlimit lim={4300ul<<20,4300ul<<20};
    check(!setrlimit(RLIMIT_AS,&lim));
    spf.assign(cap/2+1,0);
    for(u64 i=3;i<=cap/i;i+=2)if(!spf[i/2])
        for(u64 j=i*i;j<=cap;j+=2*i)if(!spf[j/2])spf[j/2]=i;
    ifstream ranges(argv[2]);
    vector<u32> base;
    for(u32 v;ranges>>v;)base.push_back(v);
    check(base.size()>3 && base[2]<=cap && base.back()<=cap);
    ifstream ranks(argv[3],ios::binary);
    check(ranks.good());
    vector<vector<Event>> groups(base.size());
    u32 d,p,prior=0,big=0;
    u64 count=0,used=0,three=0;
    while(ranks.read((char*)&d,4)){
        check((bool)ranks.read((char*)&p,4));
        if(p>2*cap)break;
        check(p>prior && p%4==3 && d>1 && (p-1)%(2*d)==0);
        prior=p;
        ++count;
        u32 n=(p-1)/2,y=2;
        while(n>1){
            u32 q=first(n),m=strip(n,q);
            y=max(y,n/m);
            n=m;
        }
        if(y>=base.size())continue;
        u32 x=max((p+1)/2,base[y]);
        if(x>cap || x>=p)continue;
        ++used;
        three+=p%3==1;
        u32 z=d,q=0;
        while(z>1){q=first(z);z=strip(z,q);}
        check(3<=q && q<=y);
        u32 r=strip(d,q);
        check(r<100000000 && r%2==1);
        big=max(big,r);
        const u32 h=order(9,p),g=order(25,p),J=gcd(h,g),a=d/max(h,g);
        check(u64(h/J)*g==d && u64(a)*a<=d);
        u32 peak=0;
        auto it=exact.find(p);
        if(it!=exact.end()){
            const auto z=it->second;
            check(z[0]==h && z[1]==g && z[2]>=J);
            peak=z[2];
        }
        groups[q].push_back({x,r,p,a,J,peak});
        groups[q].push_back({min(p,cap+1),r,p,a,J,peak});
    }
    vector<u64> sums(big/2+1,0);
    vector<pair<u32,u32>> divs;
    cout<<"head "<<count<<" "<<used<<" "<<three<<" "<<big<<" "<<base.size()-1<<"\n";
    for(int mode=0;mode<6;mode++){
        Peak total,large,tail;
        u64 events=0,updates=0,steps=0;
        for(u32 q=3;q<groups.size();q+=2){
            auto &lines=groups[q];
            if(!mode)sort(lines.begin(),lines.end());
            u128 g=0;
            u32 n=0;
            Peak peak;
            for(size_t idx=0;idx<lines.size();){
                const u32 x=lines[idx].x;
                bool changed=false;
                while(idx<lines.size() && lines[idx].x==x){
                    auto row=lines[idx++];
                    if(mode%2 && row.p%3!=1)continue;
                    bool add=x<row.p && x<=cap;
                    if(add){++n;}else{check(n);--n;}
                    ++events;
                    changed=true;
                    divs.clear();
                    divs.emplace_back(1,1);
                    u32 r=row.r;
                    u64 w=ceil_div(scale,r);
                    if(mode>=2){
                        u64 A=ceil_div(u128(scale)*row.a,r);
                        if(mode>=4){
                            u64 B=ceil_div(u128(scale)*(row.J+2*root_ceil(row.p)),2ull*r*row.J);
                            A=min(A,max(w,B));
                            if(row.F)A=ceil_div(u128(scale)*row.F,u64(r)*row.J);
                        }
                        w=A;
                    }
                    while(r>1){
                        u32 f=first(r),a=1,k=divs.size();
                        while(r%f==0){
                            r/=f;
                            a*=f;
                            for(u32 j=0;j<k;++j){
                                auto [d0,phi]=divs[j];
                                divs.emplace_back(d0*a,phi*(a-a/f));
                            }
                        }
                    }
                    for(auto [v,phi]:divs){
                        ++updates;
                        u64 &s=sums[v/2];
                        if(!add){check(s>=w);s-=w;}
                        check(s<10000*scale && w<=25000*scale && phi<=500000000);
                        // (s+w)^2 - s^2, with s the smaller of the two.
                        u128 inc=u128(w)*(s+s+w);
                        check(inc<=~u128(0)/phi);
                        u128 change=inc*phi;
                        if(add){
                            s+=w;
                            check(g<=~u128(0)-change);
                            g+=change;
                        }else{
                            check(g>=change);
                            g-=change;
                        }
                    }
                }
                if(n){
                    steps+=changed;
                    peak.update(g,q,x,n);
                    total.update(g,q,x,n);
                    u32 end=(idx<lines.size()?lines[idx].x:cap+1);
                    if(end>10000)large.update(g,q,max(x,10000u),n);
                    if(end>10000000)tail.update(g,q,max(x,10000000u),n);
                }else check(g==0);
            }
            check(g==0 && n==0);
            if(peak.value && cap<=5000){
                cout<<"bucket "<<mode;peak.print();cout<<"\n";
            }
        }
        check(events==2*(mode%2?three:used));
        cout<<"summary "<<mode<<" "<<events<<" "<<updates<<" "<<steps;
        total.print();large.print();tail.print();cout<<"\n";
    }
}
