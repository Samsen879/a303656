// From here: bash code/pairedsift.sh 15015 251 8 2
// Positive common-divisor expansion for active C=1, q>=37. No simulated ranks.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
using Z=mpz_class;
using V=vector<U>;
constexpr U unit=1ull<<44;
const Z S=Z(1)<<150;
#ifdef GCD_GRID
constexpr int J[]={GCD_GRID};
using Pieces=vector<Z>;
static Pieces *pieces=nullptr;
void charge(int i,int n,int u,const Z& z,const Z& den){
    if(!pieces)return;
#if defined(JGRID) && !defined(JGRID_END)
    n=min(n,GCD_GRID*u);
#endif
    int k=i>=n?int(pieces->size())-1:(2*i+u-1)/u;
    if(k<0||k>=int(pieces->size()))throw logic_error("piece");
    (*pieces)[k]+=(z+den-1)/den;
}
#elif defined(CLOSE_STEPS)
constexpr int J[]={38,39,40,41,42,43,44,45,46,47,48,49,50,51,52};
#else
constexpr int J[]={38,40,44,48,52,56,60,64,68,70,72,74,76,78,80,84,88,92,96,100,104,112,120};
#endif
constexpr int steps=sizeof(J)/sizeof(int);
void check(bool x){if(!x)throw logic_error("paired sieve");}
inline U add(U x,U y){U t;check(!__builtin_add_overflow(x,y,&t));return t;}
inline U fit(B x){U y=x;check(x==y);return y;}
inline U up(U x,U d){return x/d+bool(x%d);}
inline U upw(B x,U d){return fit(x/d+bool(x%d));}
Z wide(B x){return (Z(U(x>>64))<<64)+U(x);}
Z ceilz(const Z& x,const Z& d){
    check(x>=0&&d>0);Z z;mpz_cdiv_q(z.get_mpz_t(),x.get_mpz_t(),d.get_mpz_t());return z;
}
Z root(const Z& x,int k){
    Z z;check(x>=0);
    if(!mpz_root(z.get_mpz_t(),x.get_mpz_t(),k))++z;
    return z;
}
using Upper=array<array<Z,steps>,11>;
struct Table{
    int R,P,u,parity,N,len;bool detail;
    V W,T,H;
    vector<int> next;
    Table(int r,int x,int b,int c,bool test):R(r),P(x),u(b),parity(c),
#ifdef JGRID
        N(b*(test?12:52)),len(N+1),detail(test),W(R*len),T(R*len),H(R*len),next(R){
#else
        N(b*(test?12:J[steps-1])),len(N+1),detail(test),W(R*len),T(R*len),H(R*len),next(R){
#endif
        W[1]=unit;
        for(int a=0;a<R;a++){
            int t=2*a+1,s=2*(t%3==1)+(t%5==2||t%5==3);
            if(gcd(t,R)==1&&(parity==4||__builtin_parity(unsigned(s&parity))))T[a]=unit;
        }
    }
    U* at(V& x,int i){return &x[R*i];}
    // Shifted positive geometric series on the threshold vector.
    void threshold(int p,int b){
        V z(R,*max_element(T.begin(),T.begin()+R));
        for(auto& a:z)a=up(a,p-1);
        V v(R);
        for(int k=0;k<52;k++){
            for(int a=0;a<R;a++){
                int t=next[a];v[a]=up(add(z[t],T[t]),p);
            }
            v.swap(z);
        }
        copy(z.begin(),z.end(),H.begin());
        for(int i=1;i<=N;i++){
            int j=max(i-b,0);U* h=at(H,i),*w=at(H,j),*f=at(T,j);
            for(int a=0;a<R;a++){
                int t=next[a];h[a]=up(add(w[t],f[t]),p);
            }
        }
        U num=p<=31?4:2,den=p<=31?3:1;
        for(int i=0;i<=N;i++){
            U* h=at(H,i),*f=at(T,i);
            for(int a=0;a<R;a++){
                U q=(R%p==0&&a%p==0)?h[a]:upw(B(num)*h[a],den);
                f[a]=add(f[a],q);
            }
        }
    }
    // Pushing mass forward is many-to-one at primes dividing the sieve modulus.
    void masses(int p,int b){
        fill(H.begin(),H.end(),0);
        U tot=0;
        for(U x:W)tot=add(tot,x);
        for(int i=0;i<N;i++){
            U* d=at(H,min(i+b,N)),*h=at(H,i),*w=at(W,i);
            for(int a=0;a<R;a++){
                h[a]=up(h[a],p);
                int t=next[a];d[t]=add(d[t],add(h[a],w[a]));
            }
        }
        V z(R,up(tot,p-1)),v(R);
        U* h=at(H,N),*w=at(W,N);
        for(int k=0;k<52;k++){
            copy(h,h+R,v.begin());
            for(int a=0;a<R;a++){
                int t=next[a];v[t]=add(v[t],add(z[a],w[a]));
            }
            for(int a=0;a<R;a++)z[a]=up(v[a],p);
        }
        copy(z.begin(),z.end(),h);
        U num=p<=31?4:2,den=p<=31?3:1;
        U d=den*den*p*p,l=num*(p*den-num),r=num*den*(p-1);
#if defined(GCD_GRID) && !defined(JGRID)
        l=r=num*den*p; // exact-gcd upper weight I(d)/d
#endif
        // Descend so W[i] stays unchanged until it has been used as a source.
        // At N the source and destination coincide, so copy its original values.
        copy(w,w+R,v.begin());
        for(int i=N;i>=0;i--){
            U* out=at(W,min(N,i+b)),*in=i==N?v.data():at(W,i),*u=at(H,i);
            for(int a=0;a<R;a++){
                int t=next[a];out[t]=add(out[t],upw(B(l)*in[a]+B(r)*u[a],d));
            }
        }
    }
    void update(int p,Upper& paid){
        Z pow;mpz_ui_pow_ui(pow.get_mpz_t(),p,u);
        int b=mpz_sizeinbase(pow.get_mpz_t(),2);
        for(int a=0;a<R;a++)next[a]=int(U(a)*p%R);
        threshold(p,b);masses(p,b);
        if(detail){
            for(int i=0;i<=N;i++)for(int a=0;a<R;a++)
                cout<<"step,"<<p<<','<<i<<','<<a<<','<<W[R*i+a]<<','<<T[R*i+a]<<'\n';
            return;
        }
        if(p<=31)return;
        int g=(p>97)+(p>997);
        V f2(T.size());
        for(int i=0;i<=N;i++)for(int a=0;a<R;a++){
            U t=T[R*i+next[a]];
            f2[R*i+a]=fit((B(t)*t+unit-1)>>44);
        }
        for(int j=0;j<steps;j++){
            int m=J[j]*u-b;
            B z=0;
            for(int i=0;i<=N;i++){
                U* w=at(W,i),*t=at(f2,max(0,m-i));
#ifdef GCD_GRID
                B prev=z;
#endif
                for(int a=0;a<R;a++)check(!__builtin_add_overflow(z,B(w[a])*t[a],&z));
#ifdef GCD_GRID
                charge(i,N,u,wide(z-prev)*S,Z(p)*p*unit*unit);
#endif
            }
            paid[g][j]+=ceilz(wide(z)*S,Z(p)*p*unit*unit);
        }
    }
    void init(Upper& paid){
        vector<bool> composite(P+1);
        for(int p=3;p<=P;p+=2)if(!composite[p]){
            if(p<=P/p)for(int j=p*p;j<=P;j+=2*p)composite[j]=true;
            update(p,paid);
        }
    }
};

struct Range {int g,b;Z s,y,w;};
using Col=vector<Z>;
struct Norms{
    int N,u;
    array<Col,6> M;
    Norms(Table& t,const vector<int>& idx):N(t.N),u(t.u){
        for(auto& x:M)x.resize(N+1);
        for(int i=0;i<=N;i++){
            Z a=0,b=0,c=0,d=0,e=0,f=0;
            U* w=t.at(t.W,i),*z=t.at(t.T,i);
            Z v,p;
            for(int j:idx){
                a+=w[j];v=w[j];b+=v*v;if(c<w[j])c=w[j];
                if(d<z[j])d=z[j];
                v=z[j];p=v*v;e+=p*p;f+=p;
            }
            M[0][i]=a<<106;M[1][i]=root(b<<212,2);M[2][i]=c<<106;
            M[3][i]=d<<106;M[4][i]=root(e<<424,4);M[5][i]=root(f<<212,2);
        }
    }
    void update(Upper& paid,const Range& h){
        const auto& [g,b,s,y,w]=h;
        Col v(N+1);int first=max(0,N-b);
        for(int j=0;j<6;j++){
            auto& x=M[j];
            if(j<3){
                for(int i=0;i<min(b,N);i++)v[i]=0;
                for(int i=b;i<N;i++)v[i]=ceilz(s*x[i-b]+y*v[i-b],S);
                Z a=x[N],d=0;
                for(int i=first;i<N;i++){a+=x[i];d+=v[i];}
                v[N]=ceilz(s*a+y*d,S-y);
            }else{
                v[0]=ceilz(s*x[0],S-y);
                for(int i=1;i<=N;i++){
                    int k=max(i-b,0);v[i]=ceilz(s*x[k]+y*v[k],S);
                }
            }
            for(int i=0;i<=N;i++)x[i]+=v[i];
        }
        array<Col,3> square;
        for(int j=0;j<3;j++){
            auto& v=square[j];v.resize(N+1);
            for(int i=0;i<=N;i++)v[i]=M[3+j][i]*M[3+j][i];
        }
        for(int j=0;j<steps;j++){
            int r=J[j]*u-b;
            Z z=0,t,a;
            for(int i=0;i<=N;i++){
                int k=max(0,r-i);
                t=M[0][i]*square[0][k];
                a=M[1][i]*square[1][k];if(t>a)t=a;
                a=M[2][i]*square[2][k];if(t>a)t=a;
                z+=t;
#ifdef GCD_GRID
                charge(i,N,u,w*t,Z(1)<<450);
#endif
            }
            paid[g][j]+=ceilz(w*z,Z(1)<<450);
        }
    }
};
#ifndef SIFT_LIBRARY
int main(int argc,char** argv){
    check(argc==5||argc==6);
    int r=stoi(argv[1]),p=stoi(argv[2]),u=stoi(argv[3]),c=stoi(argv[4]);bool test=argc==6;
    check(15<=r&&r<=15015&&15015%r==0&&r%15==0&&31<=p&&p<=4000);
    check(0<u&&u<=16&&c>=1&&c<=4);
    Table t(r,p,u,c,test);
    Upper paid{};t.init(paid);
    cerr<<"sieve "<<r<<" parity "<<c<<" small cpu "<<clock()/1e6<<endl;
    if(test)return 0;
    int a,b,k;Z z;
    check(bool(cin>>a>>b>>k>>z)&&a==p&&b==u&&k>0&&S==z);
    vector<Range> ranges;
    for(int j=0;j<k;j++){
        int g,b;Z s,r,w;
        check(bool(cin>>g>>b>>s>>r>>w));
        check(g>=0&&g<11&&b>0&&s>=r&&r>0&&s+r<S&&w>0);
        ranges.push_back({g,b,s,ceilz(s+r,2),w});
    }
    vector<vector<int>> groups(r+1);
    for(int a=0;a<r;a++)groups[gcd(a,r)].push_back(a);
    for(int g=1;g<=r;g++)if(!groups[g].empty()){
        Norms m(t,groups[g]);
        for(auto& h:ranges)m.update(paid,h);
        cerr<<"gcd "<<g<<" cpu "<<clock()/1e6<<endl;
    }
    cout<<"sieve,"<<r<<','<<p<<','<<u<<','<<c<<','<<S<<endl;
    for(int j=0;j<steps;j++){
        cout<<J[j];for(auto& row:paid)cout<<','<<row[j];cout<<endl;
    }
}
#endif
