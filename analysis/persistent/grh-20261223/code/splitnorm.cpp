// Here: bash code/splitnorm.sh 15015 251 16
// Save each unmarked q or (slice, step) separately, using pairedsift's original arithmetic.
#define SIFT_LIBRARY
#ifndef GCD_GRID
#define CLOSE_STEPS
#endif
#include "pairedsift.cpp"

#ifdef DIVWEIGHT
#include "divweight.hpp"
#endif
int main(int argc,char** argv){
#ifdef DIVWEIGHT
    check(argc==6);
    int bound=stoi(argv[4]),lim=stoi(argv[5]);bool done=false;
#else
    check(argc==4);
#endif
    int R=stoi(argv[1]),P=stoi(argv[2]),u=stoi(argv[3]);
    check(15<=R&&R<=15015&&15015%R==0&&R%15==0&&P==251&&(u==4||u==16));
    Table t(R,P,u,4,false);
    cout<<"norm,"<<R<<','<<P<<','<<u<<','<<4<<','<<S<<endl;
#ifdef GCD_GRID
#ifdef JGRID_END
    constexpr int N=2*JGRID_END+2;
#else
    constexpr int N=2*GCD_GRID+2;
#endif
    static_assert(steps==1&&GCD_GRID>=38);
    auto dump=[](const Pieces& a,const Z& bound,const Z& err){
        Z tot=0;for(auto&x:a){tot+=x;cout<<','<<x;}
        check(tot>=bound&&tot-bound<=err);
        cout<<'\n';
    };
#endif
    vector<bool> composite(P+1);
    for(int p=3;p<=P;p+=2)if(!composite[p]){
        if(p<=P/p)for(int j=p*p;j<=P;j+=2*p)composite[j]=true;
#ifdef DIVWEIGHT
        if(p>bound&&!done){
            done=true;
            cout<<"cap,"<<bound<<','<<lim<<endl;
            reduce_col(t,bound,lim,u==4);
            if(u==4)return 0;
        }
#endif
        Upper v{};
#ifdef GCD_GRID
        Pieces arr(N);
        pieces=p<=97?nullptr:&arr;
#endif
        t.update(p,v);
        if(p<=97)continue;
        cout<<"prime,"<<p;
#ifdef GCD_GRID
        dump(arr,v[1][0],t.N+1);
        pieces=nullptr;
#else
        for(auto&z:v[1])cout<<','<<z;
        cout<<'\n';
#endif
    }
    cerr<<"small cpu "<<clock()/1e6<<endl;
    int a,b,k;Z z;
    check(bool(cin>>a>>b>>k>>z)&&a==P&&b==u&&k>0&&S==z);
    vector<Range> h;
    vector<int> idx;
    for(int j=0;j<k;j++){
        int g,b;Z s,r,w;
        check(bool(cin>>g>>b>>s>>r>>w));
        check(g>=4&&g<=30&&b>0&&s>=r&&r>0&&s+r<S&&w>0);
        idx.push_back(g);
        h.push_back({0,b,s,ceilz(s+r,2),w});
    }
    vector<Upper> amount(k);
#ifdef GCD_GRID
    vector<Pieces> grid(k,Pieces(N));
    int count=0;
#endif
    vector<vector<int>> groups(R+1);
    for(int i=0;i<R;i++)groups[gcd(i,R)].push_back(i);
    for(int i=1;i<=R;i++)if(!groups[i].empty()){
        Norms m(t,groups[i]);
#ifdef GCD_GRID
        count++;
#endif
        for(int j=0;j<k;j++){
#ifdef GCD_GRID
            pieces=&grid[j];
#endif
            m.update(amount[j],h[j]);
        }
        cerr<<"gcd "<<i<<" cpu "<<clock()/1e6<<endl;
    }
    for(int j=0;j<k;j++){
        cout<<"band,"<<idx[j]<<','<<h[j].b;
#ifdef GCD_GRID
        dump(grid[j],amount[j][0][0],count*(t.N+1));
#else
        for(auto&v:amount[j][0])cout<<','<<v;
        cout<<'\n';
#endif
    }
}
