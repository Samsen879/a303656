// Here: bash code/radialcount.sh 2, also 1 and 3.
#define SIFT_LIBRARY
#include "pairedsift.cpp"
#ifdef EXPANDED_FILTER
#include "radialfilter.hpp"
constexpr int cap=16;
#else
constexpr int cap=11;
#endif
#ifdef POWERSIFT
#include "radialpowersift.hpp"
#endif
using Trip=array<Col,3>;
struct Marked{
    int N,R;
    array<V,cap+1> w;
    array<array<Z,11>,cap+1> fee{};
    Marked(Table& t):N(t.N),R(t.R){
        w[0]=t.W;
        for(int j=1;j<=cap;j++)w[j].resize(t.W.size());
    }
    void small(Table& t,int p,int last){
        Z power;mpz_ui_pow_ui(power.get_mpz_t(),p,t.u);
        int b=mpz_sizeinbase(power.get_mpz_t(),2);
        for(int a=0;a<R;a++)t.next[a]=U(a)*p%R;
        t.threshold(p,b);
#ifdef POWERSIFT
        PowerSift pass(t);
        for(int j=min(last,cap);j>=0;j--)
            pass.step(w[j],w[min(j+1,cap)],b,p);
#else
        for(int j=min(last,cap);j>=0;j--){
            t.W=w[j];
            t.masses(p,b);
#ifndef EXPANDED_FILTER
            if(j==cap){w[j]=t.W;continue;}
#endif
            for(size_t a=0;a<t.W.size();a++){
                U x=t.W[a];check(x>=w[j][a]);
                U y=x-w[j][a];
#ifdef EXPANDED_FILTER
                if(extra_prime(p,R))y=upw(B(y)*(p-1)*(p-1),(p-2)*(p-2));
                if(j==cap){w[j][a]=add(w[j][a],y);continue;}
#endif
                w[j][a]=add(w[j][a],up(y,p+1));
                w[j+1][a]=add(w[j+1][a],y-y/(p+1));
            }
        }
#endif
        if(p<=97)return;
        array<B,cap+1> z{};
        for(int i=1;i<=N;i++){
            auto u=t.at(t.T,max(0,N-b-i));
            for(int a=0;a<R;a++){
                U x=u[t.next[a]],v=fit((B(x)*x+unit-1)>>44);
                for(int j=0;j<=cap;j++)
                    check(!__builtin_add_overflow(z[j],B(w[j][i*R+a])*v,&z[j]));
            }
        }
        for(int j=0;j<=cap;j++)fee[j][1+(p>997)]+=ceilz(wide(z[j])*S,Z(p)*p*unit*unit);
    }
    Trip norms(const V& w,const vector<int>& idx){
        Trip out;for(auto& x:out)x.resize(N+1);
        for(int i=0;i<=N;i++){
            Z a=0,b=0,c=0,v;
            for(int j:idx){
                U y=w[i*R+j];
                a+=y;v=y;b+=v*v;if(c<y)c=y;
            }
            out[0][i]=a<<106;out[1][i]=root(b<<212,2);out[2][i]=c<<106;
        }
        return out;
    }
    void big(Table& t,const vector<int>& idx,const vector<Range>& ranges){
        Trip tail;
        Norms init(t,idx);
        for(int j=0;j<3;j++)tail[j]=move(init.M[j+3]);
        array<Trip,cap+1> a;
        for(int r=0;r<=cap;r++)a[r]=norms(w[r],idx);
        vector<Col> v(cap+1,Col(N+1));Col d(N+1);
        for(const auto& h:ranges){
            int b=h.b;check(b>0&&b<=64*t.u);
            Z L=Z(1)<<((b-1)/t.u);++L;
#ifdef POWERSIFT
            L*=L-1;
#endif
            Z den=2*L*S,rho=2*h.y-h.s,active=h.s*L;
            check(rho>0&&rho<=h.s+1);
            for(int j=0;j<3;j++){
                for(int r=0;r<=cap;r++){
                    Z own=h.s+(r==cap?active:Z(0)),ratio=2*L*rho+own;
                    check(ratio<den);
                    auto& x=v[r];
                    auto term=[&](int i){
                        Z g=2*own*a[r][j][i];
                        if(r)g+=active*(2*a[r-1][j][i]+v[r-1][i]);
                        return g;
                    };
                    for(int i=0;i<min(N,b);i++)x[i]=0;
                    for(int i=b;i<N;i++)x[i]=ceilz(term(i-b)+ratio*x[i-b],den);
                    Z g=term(N);
                    for(int i=max(0,N-b);i<N;i++)g+=term(i)+ratio*x[i];
                    x[N]=ceilz(g,den-ratio);
                }
                for(int r=0;r<=cap;r++)for(int i=0;i<=N;i++)a[r][j][i]+=v[r][i];
                auto& x=tail[j];
                d[0]=ceilz(h.s*x[0],S-h.y);
                for(int i=1;i<=N;i++){
                    int k=max(0,i-b);
                    d[i]=ceilz(h.s*x[k]+h.y*d[k],S);
                }
                for(int i=0;i<=N;i++)x[i]+=d[i];
            }
            array<Z,cap+1> sums{};
            for(int i=1;i<=N;i++){
                int k=max(0,N-b-i);
                array<Z,3> y;
                for(int j=0;j<3;j++)y[j]=tail[j][k]*tail[j][k];
                for(int r=0;r<=cap;r++){
                    Z m=a[r][0][i]*y[0],p;
                    for(int j=1;j<3;j++){p=a[r][j][i]*y[j];if(m>p)m=p;}
                    sums[r]+=m;
                }
            }
            for(int r=0;r<=cap;r++)fee[r][h.g]+=ceilz(h.w*sums[r],Z(1)<<450);
        }
    }
};
int main(int argc,char **argv){
#ifdef EXPANDED_FILTER
    check(argc==4);
#else
    check(argc==3);
#endif
    int c=stoi(argv[1]),test=stoi(argv[2]);
    check(c>=1&&c<=3&&(test==0||test==1));
    int R=test?105:15015,u=test?4:8,P=test?137:251;
    Table t(R,P,u,c,true);t.N=u*(test?12:40);t.len=t.N+1;
    for(V* a:{&t.W,&t.T,&t.H})a->resize(R*t.len);
    Marked acc(t);vector<bool> comp(P+1);int last=0;
    for(int p=3;p<=P;p+=2)if(!comp[p]){
        if(p<=P/p)for(int f=p*p;f<=P;f+=2*p)comp[f]=true;
        acc.small(t,p,last++);
#ifdef EXPANDED_FILTER
        if(p==(test?23:97))filter_short(t,argv[3]);
#endif
        if(last%10==0)cerr<<"p "<<p<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    int r,b,k;Z z;check(bool(cin>>r>>b>>k>>z)&&r==P&&b==u&&k>0&&z==S);
    vector<Range> ranges;
    for(int j=0;j<k;j++){
        int g,step;Z s,rho,w;
        check(bool(cin>>g>>step>>s>>rho>>w)&&g>=1&&g<=10&&step>0&&s>=rho&&rho>0&&s+rho<S&&w>0);
        ranges.push_back({g,step,s,ceilz(s+rho,2),w});
    }
    vector<vector<int>> idx(R+1);
    for(int j=0;j<R;j++)idx[gcd(R,j)].push_back(j);
    for(int g=1;g<=R;g++)if(!idx[g].empty()){
        acc.big(t,idx[g],ranges);
        cerr<<"gcd "<<g<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
#ifdef POWERSIFT
    cout<<"powers,";
#elif defined(EXPANDED_FILTER)
    cout<<"filtered,";
#else
    cout<<"count,";
#endif
    cout<<R<<','<<P<<','<<u<<','<<c<<','<<S<<','<<cap<<endl;
    for(int r=0;r<=cap;r++){
        cout<<r;for(auto& x:acc.fee[r])cout<<','<<x;
        cout<<'\n';
    }
}
