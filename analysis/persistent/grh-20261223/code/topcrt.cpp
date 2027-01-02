// Here: bash code/topcrt.sh 105
#define TOPLOSS_LIBRARY
#include "toploss.cpp"
#include <cmath>
#include <map>
namespace tcrt{
using namespace toploss;
constexpr U K=U(1)<<60;
U sum(const V& v){U s=0;for(auto i:v)s=add(s,i);return s;}
struct Bucket{
    V w,t,v;
    explicit Bucket(int R):w(R),t(R),v(R){}
    void addprime(U p){
        int i=int(p%w.size());
        w[i]=add(w[i],up(2*K,p-2));
        U z=U(sqrt(double(p<<32)));
        while(z*z>(p<<32))z--;
        while((z+1)*(z+1)<=(p<<32))z++;
        check(z&&z<=(U(1)<<28));
        t[i]=add(t[i],upw(B(2*K)<<16,p*z));
        v[i]=add(v[i],up(K,p*p));
    }
};
struct Product{
    int R;
    V a;
    vector<vector<int>> ix;
    vector<int> nz;
    U weight;
    explicit Product(const V& x,bool transpose):R(int(x.size())),ix(R),weight(sum(x)){
        check(0<weight&&weight<K/16);
        for(int i=1;i<R;i++)if(x[i]){
            check(gcd(i,R)==1);a.push_back(x[i]);
            nz.push_back(i);
        }
        for(auto& v:ix)v.resize(a.size());
        for(int j=0;j<R;j++){
            for(size_t k=0;k<a.size();k++){
                int b=j*nz[k]%R;
                if(transpose)ix[b][k]=j;else ix[j][k]=b;
            }
        }
        check(sum(a)==weight);
    }
    // Every inner product is at most weight * (2^64-1).
    void muladd(U* dst,const U* src,int shift=60)const{
        for(int j=0;j<R;j++){
            const int *v=ix[j].data();B z=0;
            for(size_t k=0;k<a.size();k++)z+=B(a[k])*src[v[k]];
            dst[j]=add(dst[j],fit((z+((U(1)<<shift)-1))>>shift));
        }
    }
    void fixed(U* col)const{
        U x=*max_element(col,col+R);
        V z(R,upw(B(x)*K,K-weight)),v(R);
        for(int i=0;i<16;i++){
            copy(col,col+R,v.begin());muladd(v.data(),z.data());z.swap(v);
        }
        copy(z.begin(),z.end(),col);
    }
};
struct Exact:Small{
    explicit Exact(int R):Small(R,16,false){}
    void paint(const Bucket& h,int b,Out& ans){
        Product ww(h.w,true),tt(h.t,false),vv(h.v,false);
        check(b<N);
        for(int i=b;i<N;i++)ww.muladd(at(W,i),at(W,i-b));
        U* w=at(W,N);
        for(int i=N-b;i<N;i++)ww.muladd(w,at(W,i));
        ww.fixed(w);
        tt.fixed(T.data());
        for(int i=1;i<=N;i++)tt.muladd(at(T,i),at(T,max(0,i-b)));
        V y(T.size()),v(R);
        for(int i=0;i<=N;i++){
#ifdef TOPFACTOR
            mark.evaluate(b-i,T,v);
            for(U& z:v)z=upw(B(z)*z,unit);
#else
            auto t=at(T,i);
            for(int j=0;j<R;j++)v[j]=upw(B(t[j])*t[j],unit);
#endif
            vv.muladd(at(y,i),v.data(),44); // scale 2^60
        }
        for(int j=0;j<count0;j++){
            int m=threshold_index(b,u,radii[j]);check(0<m&&m<=N);
            B z=0;
            for(int i=0;i<=N;i++){
#ifdef TRACK_EXTRA
                B saved=z;
#endif
#ifdef TOPFACTOR
                auto x=at(W,i),a=at(y,i);
#else
                auto x=at(W,i),a=at(y,max(0,m-i));
#endif
                for(int t=0;t<R;t++)check(!__builtin_add_overflow(z,B(x[t])*a[t],&z));
#ifdef TRACK_EXTRA
                if(radii[j]==TRACK_EXTRA&&hist)(*hist)[bucket(i)]+=ceilz(wide(z-saved)*S,Z(K)*unit);
#endif
            }
            ans[j]=ceilz(wide(z)*S,Z(K)*unit);
        }
    }
};
}
int main(int argc,char**argv){
    using namespace tcrt;
    check(argc==2||argc==3);
    int R=stoi(argv[1]);check(R>=15&&R<=15015&&R%15==0&&15015%R==0);
    Exact grid0(R);
    bool tiny=argc==3&&string(argv[2])=="test";
    int logmax=(argc==3&&!tiny)?stoi(argv[2]):24;
    check(10<=logmax&&logmax<=24&&(R<=1155||logmax<=17));
    vector<int> cuts;int x;
    while(cin>>x)cuts.push_back(x);
    check(cuts.size()==31&&cuts.front()==3&&cuts.back()==(1<<24)&&is_sorted(cuts.begin(),cuts.end()));
    int end=tiny?521:(1<<logmax);
    vector<bool> composite(end+1);
    map<pair<int,int>,Bucket> groups;
    if(!tiny){
#ifdef TOPFACTOR
        cout<<"factor,"<<TOPFACTOR<<','<<R<<','<<251<<','<<16<<','<<S;
#else
        cout<<"loss,"<<R<<','<<251<<','<<16<<','<<S;
#endif
        for(int r:radii)cout<<','<<r;
        cout<<endl;
    }
#ifdef TRACK_EXTRA
    Histogram zhist{};
    hist=&zhist;
    auto write_hist=[&](){
        cout<<"hist";
        for(auto& y:zhist){cout<<','<<y;y=0;}
        cout<<endl;
    };
#endif
    int num=0;
    for(int p=3;p<=end;p+=2)if(!composite[p]){
        if(p<=end/p)for(int k=p*p;k<=end;k+=2*p)composite[k]=true;
        if(p<=251){
            if(tiny&&p>7)continue;
            grid0.advance(p);
#ifdef TRACK_EXTRA
            if(p>97)write_hist();
#endif
            continue;
        }
        int s=int(upper_bound(cuts.begin(),cuts.end(),p)-cuts.begin())-1;
        int b=step(p,16);
        groups.try_emplace({s,b},R).first->second.addprime(p);num++;
    }
    cerr<<"small cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    if(!tiny&&logmax==24)check(groups.size()==281&&num==1077846-29);
    if(!tiny&&logmax<24)check(groups.rbegin()->first.second==16*logmax);
    int cnt=0;
    for(auto& [k,y]:groups){
        auto [s,b]=k;
        Out ans{};
        grid0.paint(y,b,ans);
        cout<<"band,"<<s<<','<<b;
        for(auto&v:ans)cout<<','<<v;
        cout<<endl;
#ifdef TRACK_EXTRA
        write_hist();
#endif
        cnt++;
        if(tiny&&cnt==2){
            for(int j=0;j<=grid0.N;j++)for(int i=0;i<R;i++){
                cout<<"check,"<<j<<','<<i<<','<<grid0.at(grid0.W,j)[i]<<','<<grid0.at(grid0.T,j)[i]<<'\n';
            }
            break;
        }
        if(cnt%50==0)cerr<<cnt<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cerr<<"groups "<<cnt<<" primes "<<num<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
