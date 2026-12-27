// Here: bash code/toploss.sh 15015 16
// Compare with a small exact replay: bash code/toploss.sh 15 4 test
#define SIFT_LIBRARY
#define GCD_GRID 68
#include "pairedsift.cpp"
namespace toploss {
#ifdef TOPFACTOR
constexpr int radii[]={1};
#else
constexpr int radii[]={1,3,5,7,9,11,13,15,17,21,25,31,65,101};
#endif
constexpr int count0=sizeof(radii)/sizeof(int);
using Out=array<Z,count0>;
constexpr U grid=U(1)<<32;
#ifdef TRACK_EXTRA
#ifndef JGRID_END
#define JGRID_END 38
#endif
constexpr int bands=2*JGRID_END+2;
using Histogram=array<Z,bands>;
int bucket(int i){return i>=JGRID_END*16?bands-1:(i+7)/8;}
Histogram* hist=nullptr;
#endif
Z power(Z a,int n){Z y;mpz_pow_ui(y.get_mpz_t(),a.get_mpz_t(),n);return y;}
Z floorroot(const Z& a){Z y;mpz_sqrt(y.get_mpz_t(),a.get_mpz_t());return y;}
int digits(const Z& z){check(z>0);return int(mpz_sizeinbase(z.get_mpz_t(),2));}
U small(const Z& z){check(mpz_fits_ulong_p(z.get_mpz_t()));return z.get_ui();}
int step(int p,int u){return digits(power(p,u));}
int threshold_index(int b,int u,int r){
    // b=ceil(u log_2 q). Round the second summand down.
    return b+digits(power(Z(2)*r*r*1000000000000ul,u)/power(84*84,u))-1;
}
U coeff(int p){
    const Z n=p<=31?4:2,d=p<=31?3:1;
    Z a=floorroot(Z(grid)*grid/p);
    Z t=d*p*grid-n*a;
    return small(ceilz(n*t*t,d*d*p*(d*p-n)*grid));
}
#ifdef TOPFACTOR
// Multiplying f by a marked divisor r changes the length and the residue.
struct Marked{
    static_assert(TOPFACTOR>=1&&TOPFACTOR<=31&&TOPFACTOR%2);
    int R,N;
    struct data{int shift;V fac;vector<int> col;};
    vector<data> rows;
    explicit Marked(int r0,int n):R(r0),N(n){
        for(int r=1;r<=TOPFACTOR;r+=2){
            int d=threshold_index(0,16,r),k=r;
            Z num=1,den=r;vector<int> primes;
            for(int p=3;k>1;p+=2)if(k%p==0){
                primes.push_back(p);
                num*=grid-floorroot(Z(grid)*grid/p);
                den*=grid;
                do{k/=p;d-=step(p,16);}while(k%p==0);
            }
            rows.push_back(data{d,V(R),vector<int>(R)});
            auto& z=rows.back();
            for(int a=0;a<R;a++){
                Z t=num,y=den;
                for(int p:primes)if(R%p||a%p){t*=4;y*=3;}
                z.fac[a]=small(ceilz(t*grid,y));
                check(z.fac[a]<=grid);
                z.col[a]=(a*r)%R;
            }
        }
        check(rows.at(0).fac.at(0)==grid);
    }
    void evaluate(int delta,const V& table,V& out)const{
        fill(out.begin(),out.end(),0);
        for(auto& z:rows){
            int i=max(0,z.shift+delta);
            check(i<=N);
            auto p=table.data()+i*R;
            for(int a=0;a<R;a++){
                B t=B(p[z.col[a]])*z.fac[a];
                out[a]=add(out[a],fit((t+grid-1)>>32));
            }
        }
    }
};
#endif
struct Small:Table{
#ifdef TOPFACTOR
    Marked mark;
    Small(int r,int u0,bool test):Table(r,251,u0,4,false),mark(r,N){detail=test;check(u==16);}
#else
    Small(int r,int u0,bool test):Table(r,251,u0,4,false){detail=test;}
#endif
    void addfactor(int p,int b){
        const U m=small(floorroot(Z(grid)*grid/p));
        check(m<=grid);
        const U lo=U(p)*grid,hi=U(p)*(m+1);
        // h_v corresponds to a strictly positive exponent of p in f.
        V z(R,upw(B(*max_element(T.begin(),T.begin()+R))*(m+1),lo-(m+1))),v(R);
        auto shift=[&](U a){return upw(B(a)*(m+1),lo);};
        check(hi>=m+1&&m+1<lo);
        for(int k=0;k<52;k++){
            for(int a=0;a<R;a++){
                int t=next[a];
                v[a]=shift(add(z[t],T[t]));
            }
            v.swap(z);
        }
        copy(z.begin(),z.end(),H.begin());
        for(int i=1;i<=N;i++){
            int j=max(i-b,0);U* h=at(H,i),*w=at(H,j),*f=at(T,j);
            for(int a=0;a<R;a++){
                int t=next[a];h[a]=shift(add(w[t],f[t]));
            }
        }
        for(int i=0;i<=N;i++){
            U* h=at(H,i),*f=at(T,i);
            for(int a=0;a<R;a++){
                U x=(R%p==0&&a%p==0)?h[a]:upw(B(p<=31?4:2)*h[a],p<=31?3:1);
                f[a]=add(f[a],x);
            }
        }
    }
    void mass(int p,int b){
        fill(H.begin(),H.end(),0);
        U tot=0;for(U x:W)tot=add(tot,x);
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
        copy(w,w+R,v.begin());
        U c=coeff(p);
        check(c<=4*grid);
        for(int i=N;i>=0;i--){
            U* out=at(W,min(N,i+b)),*in=i==N?v.data():at(W,i),*u0=at(H,i);
            for(int a=0;a<R;a++){
                int j=next[a];
                out[j]=add(out[j],upw(B(c)*add(in[a],u0[a]),U(p)*grid));
            }
        }
    }
    void advance(int p){
        int b=step(p,u);
        for(int a=0;a<R;a++)next[a]=int(U(a)*p%R);
        addfactor(p,b);mass(p,b);
        if(detail){
            if(p==3||p==5||p==13||p==43||p==101)
                for(int i=0;i<=N;i++)for(int a=0;a<R;a++)
                    cout<<"step,"<<p<<','<<i<<','<<a<<','<<W[R*i+a]<<','<<T[R*i+a]<<'\n';
            return;
        }
        if(p<=97)return;
        V f2(T.size());
#ifdef TOPFACTOR
        V adjusted(R);
        for(int i=0;i<=N;i++){
            mark.evaluate(b-i,T,adjusted);
            for(int a=0;a<R;a++){
                U t=adjusted[next[a]];
                f2[R*i+a]=upw(B(t)*t,unit);
            }
        }
#else
        for(int i=0;i<=N;i++)for(int a=0;a<R;a++){
            U t=T[R*i+next[a]];
            f2[R*i+a]=fit((B(t)*t>>44)+bool(B(t)*t%(U(1)<<44)));
        }
#endif
        cout<<"prime,"<<p;
        for(int r:radii){
            int m=threshold_index(b,u,r);check(0<m&&m<=N);
            B z=0;
            for(int i=0;i<=N;i++){
#ifdef TRACK_EXTRA
                B saved=z;
#endif
#ifdef TOPFACTOR
                U* w=at(W,i),*t=at(f2,i);
#else
                U* w=at(W,i),*t=at(f2,max(0,m-i));
#endif
                for(int a=0;a<R;a++)check(!__builtin_add_overflow(z,B(w[a])*t[a],&z));
#ifdef TRACK_EXTRA
                if(r==TRACK_EXTRA&&hist)(*hist)[bucket(i)]+=ceilz(wide(z-saved)*S,Z(p)*p*unit*unit);
#endif
            }
            cout<<','<<ceilz(wide(z)*S,Z(p)*p*unit*unit);
        }
        cout<<endl;
    }
};

struct ClassGrid:Norms{
    explicit ClassGrid(Table& t,const vector<int>& idx):Norms(t,idx){}
    void charge(Out& pay,int b,const Z& s,const Z& rho,const Z& w){
        // b is common for every prime in this group. The last small prime is 251.
        U base=max(U(252),U(1)<<((b-1)/u));
        Z s0=ceilz(s*base,base-2), y0=ceilz(s0+rho,2);
        Z rt=floorroot(Z(base)*grid*grid);
        Z s1=ceilz(s*grid,rt), y1=ceilz(s1+ceilz(rho*grid,rt),2);
        check(b<=24*u&&s0<S&&s1<S&&y0<S&&y1<S);
        Col v(N+1);
        for(int j=0;j<6;j++){
            auto& x=M[j];
            if(j<3){
                for(int i=0;i<b;i++)v[i]=0;
                for(int i=b;i<N;i++)v[i]=ceilz(s0*x[i-b]+y0*v[i-b],S);
                Z a=x[N],d=0;
                for(int i=N-b;i<N;i++){a+=x[i];d+=v[i];}
                v[N]=ceilz(s0*a+y0*d,S-y0);
            }else{
                v[0]=ceilz(s1*x[0],S-y1);
                for(int i=1;i<=N;i++){
                    int k=max(0,i-b);
                    v[i]=ceilz(s1*x[k]+y1*v[k],S);
                }
            }
            for(int i=0;i<=N;i++)x[i]+=v[i];
        }
        array<Col,3> square;
        for(int j=0;j<3;j++){
            auto& z=square[j];z.resize(N+1);
            for(int i=0;i<=N;i++)z[i]=M[3+j][i]*M[3+j][i];
        }
        for(int l=0;l<count0;l++){
            int m=threshold_index(b,u,radii[l]);check(0<m&&m<=N);
            Z z=0,t,a;
            for(int i=0;i<=N;i++){
                int k=max(0,m-i);
                t=M[0][i]*square[0][k];
                a=M[1][i]*square[1][k];if(t>a)t=a;
                a=M[2][i]*square[2][k];if(t>a)t=a;
                z+=t;
            }
            pay[l]+=ceilz(w*z,Z(1)<<450);
        }
    }
};
}
#ifndef TOPLOSS_LIBRARY
int main(int argc,char**argv){
    using namespace toploss;
    check(argc==3||argc==4);
    int R=stoi(argv[1]),u=stoi(argv[2]);
    bool test=argc>3;
    check(R>=15&&15015%R==0&&R%15==0&&(u==4||u==16));
    cout<<"loss,"<<R<<','<<251<<','<<u<<','<<S;
    for(int r:radii)cout<<','<<r;
    cout<<endl;
    Small t(R,u,test);
    vector<bool> composite(252);
    for(int p=3;p<=251;p+=2)if(!composite[p]){
        if(p<=251/p)for(int j=p*p;j<=251;j+=2*p)composite[j]=true;
        t.advance(p);
        if(test&&p==101)return 0;
    }
    cerr<<"small cpu "<<clock()/1e6<<endl;
    int a,b,k;Z z;
    check(bool(cin>>a>>b>>k>>z)&&a==251&&b==u&&k>0&&S==z);
    struct Level{int g,b;Z s,r,w;};
    vector<Level> h;
    for(int j=0;j<k;j++){
        int g,b;Z s,r,w;
        check(bool(cin>>g>>b>>s>>r>>w));
        check(g>=4&&g<=30&&b>0&&s>=r&&r>0&&s+r<S&&w>0);
        if(g<30)h.push_back({g,b,s,r,w});
        else check(b>24*u);
    }
    vector<Out> amount(h.size());
    vector<vector<int>> groups(R+1);
    for(int i=0;i<R;i++)groups[gcd(i,R)].push_back(i);
    for(int i=1;i<=R;i++)if(!groups[i].empty()){
        ClassGrid m(t,groups[i]);
        for(size_t j=0;j<h.size();j++){
            const auto& y=h[j];
            m.charge(amount[j],y.b,y.s,y.r,y.w);
        }
        cerr<<"gcd "<<i<<" cpu "<<clock()/1e6<<endl;
    }
    for(size_t j=0;j<h.size();j++){
        cout<<"band,"<<h[j].g<<','<<h[j].b;
        for(auto&v:amount[j])cout<<','<<v;
        cout<<'\n';
    }
}
#endif
