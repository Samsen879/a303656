// Here: bash code/nonzerovar.sh 15015 251 12
// Positive residue table for the covariance term after the earlier q<=97 payments.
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
#include <type_traits>
#include <vector>
using namespace std;
using Z=mpz_class;
using U=uint64_t;
using B=__uint128_t;
using V=vector<U>;
using C=vector<Z>;
#ifdef WIDE_HALF
constexpr int K=97,H=44;
#else
constexpr int K=31,H=44;
#endif
constexpr U unit=U(1)<<H;
const Z S=Z(1)<<150;
int N,R,u,P;
bool testonly;
void check(bool b){if(!b)throw logic_error("nonzero variance");}
U fit(B n){check(n<=UINT64_MAX);return U(n);}
U add(U a,U b){U r;check(!__builtin_add_overflow(a,b,&r));return r;}
U upper(U n,U d){return n/d+bool(n%d);}
U scale(U n,U t){return fit((B(n)*t+unit-1)>>H);}
U narrow(const Z& z){check(z>=0&&mpz_fits_ulong_p(z.get_mpz_t()));return z.get_ui();}
Z wide(B n){return (Z(U(n>>64))<<64)+U(n);}
Z up(const Z& n,const Z& d){
    check(n>=0&&d>0);Z z;mpz_cdiv_q(z.get_mpz_t(),n.get_mpz_t(),d.get_mpz_t());return z;
}
Z rt(const Z& n,int k=2){
    check(n>=0);Z z;if(!mpz_root(z.get_mpz_t(),n.get_mpz_t(),k))++z;
    return z;
}
Z power(const Z& x,int n){Z z;mpz_pow_ui(z.get_mpz_t(),x.get_mpz_t(),n);return z;}
Z coeff(const Z& top,const Z& bottom,int k,const Z& unit){return rt(up(top*power(unit,k),bottom),k);}
// Returned times the chosen unit: 1/sqrt(q) and 1/d formed from upper reciprocals.
template<class Out>Out convert(const Z& z);
template<>U convert<U>(const Z& z){return narrow(z);}
template<>Z convert<Z>(const Z& z){return z;}
template<class Num> Num ce(Num a,Num b);
template<>U ce<U>(U a,U b){return scale(a,b);}
template<>Z ce<Z>(Z a,Z b){return up(a*b,S);}
C Dplus;// 1/d times S
template<class Num>struct Fees{
    Num s,r,t,p,a;
    Fees(int i,const Z& iq,const Z& unit){
        auto one=[&](Z x,Z y,int z=2){return convert<Num>(coeff(x,y,z,unit));};
        // s=sqrt(b/q), r=sqrt(P K/q), t=sqrt(K/d),
        // p=(P K^3/(dq))^1/4, a=sqrt(K).
        s=one(5001*iq,10000*S);
#ifdef WIDE_HALF
        r=one(176*iq,S);
        t=one(455*K*Dplus[i],1000*S);
        p=one(455*176*K*K*iq*Dplus[i],1000*S*S,4);
#elif defined(SIGNVAR)
        r=one(52*iq,S);
        t=one(42*K*Dplus[i],100*S);
        p=one(42*52*K*K*iq*Dplus[i],100*S*S,4);
#else
        r=one(2001*K*iq,1000*S);
        t=one(K*Dplus[i],S);
        p=one(2001*K*K*K*iq*Dplus[i],1000*S*S,4);
#endif
        a=one(K,1);
    }
    Num apply(Num A,Num L,Num V,Num Z4)const{
#ifdef HALF_INDEX
        (void)L;
        Num U1=ce(a,V);
#else
        Num U1=min(L,ce(a,V));
#endif
        Num other=min({ce(t,A),ce(r,U1),ce(p,Z4)});
        if constexpr(is_same_v<Num,U>)return add(ce(s,U1),other);
        else return ce(s,U1)+other;
    }
};
#ifdef BYSLICE
#include "nonzeroparts.hpp"
array<Z,31> total;
#else
array<Z,11> total;
#endif
struct Small{
    V w,z;
    array<V,4> x;
    vector<int> go;
    Small():w((N+1)*R),z(w.size()),go(R){
        w[1]=unit;
        for(auto& a:x){
            a.resize(w.size());
            for(int j=0;j<R;j++)if(gcd(2*j+1,R)==1)a[j]=unit;
        }
    }
    void mass(int l,int b){
        fill(z.begin(),z.end(),0);
        U value=0;for(U a:w)value=add(a,value);
        for(int i=0;i<N;i++){
            int ix=i*R,nx=min(i+b,N)*R;
            for(int j=0;j<R;j++){
                U a=z[ix+j]=upper(z[ix+j],l);
                z[nx+go[j]]=add(z[nx+go[j]],add(a,w[ix+j]));
            }
        }
        V a(R,upper(value,l-1)),v(R);
        int offset=N*R;
        for(int i=0;i<52;i++){
            copy(z.begin()+offset,z.end(),v.begin());
            for(int j=0;j<R;j++)v[go[j]]=add(v[go[j]],add(a[j],w[offset+j]));
            for(int j=0;j<R;j++)a[j]=upper(v[j],l);
        }
        copy(a.begin(),a.end(),z.begin()+offset);
        for(size_t i=0;i<w.size();i++)w[i]=add(w[i],l>31?add(z[i],z[i]):upper(fit(B(z[i])*4),3));
    }
    void tail(V& X,int l,int b,U prob){
        U mx=*max_element(X.begin(),X.begin()+R);
        V a(R,narrow(up(Z(mx)*prob,unit-prob))),v(R);
        for(int i=0;i<52;i++){
            for(int j=0;j<R;j++)v[j]=scale(prob,add(a[go[j]],X[go[j]]));
            swap(a,v);
        }
        copy(a.begin(),a.end(),z.begin());
        for(int i=1;i<=N;i++){
            int ix=i*R,nx=max(0,i-b)*R;
            for(int j=0;j<R;j++)z[ix+j]=scale(prob,add(z[nx+go[j]],X[nx+go[j]]));
        }
        bool divides=R%l==0;
        for(int h=0;h<=N;h++){
            for(int j=0;j<R;j++){
                int i=h*R+j;
                bool used=divides&&j%l==0;
                U y=z[i];
                if(!used)y=l<=31?upper(fit(B(y)*4),3):add(y,y);
                X[i]=add(X[i],y);
            }
        }
    }
#ifdef SIGNVAR
#include "signvar.hpp"
#endif
    void update(int l){
        for(int a=0;a<R;a++)go[a]=U(a)*l%R;
        Z lw=power(l,u);
        int b=mpz_sizeinbase(lw.get_mpz_t(),2);
        mass(l,b);
        U p0=upper(unit,l),p2=narrow(coeff(1,power(l,3),2,unit)),p4=narrow(coeff(1,power(l,5),4,unit));
        U rate[]={p0,l<=K?p0:p2,p2,p4};
        for(int j=0;j<4;j++)tail(x[j],l,b,rate[j]);
        if(testonly){
            cout<<"rates,"<<l<<','<<b;for(auto a:rate)cout<<','<<a;cout<<'\n';
            for(int i=0;i<=N;i++)for(int a=0;a<R;a++){
                int k=i*R+a;
                cout<<"step,"<<l<<','<<i<<','<<a<<','<<w[k];for(auto &row:x)cout<<','<<row[k];cout<<'\n';
            }
        }
#ifdef SIGNVAR
        if(l==K)correct();
#endif
        if(l<=97)return;
        B value=0;
        Z iq=up(S,l);
        for(int i=0;i<=N;i++){
            Fees<U> f(i,iq,unit);
            int id=max(0,N-b-i)*R;
            for(int j=0;j<R;j++){
                int t=id+go[j];
                U y=f.apply(x[0][t],x[1][t],x[2][t],x[3][t]);
                U cost=scale(y,y);
                check(!__builtin_add_overflow(value,B(w[i*R+j])*cost,&value));
            }
        }
        Z fee=up(wide(value)*S,Z(l)*l*unit*unit);
#ifdef BYSLICE
        total[part(l)]+=fee;
#else
        total[(l>97)+(l>997)]+=fee;
#endif
        if(testonly)cout<<"cost,"<<l<<','<<fee<<'\n';
    }
    void build(){
        vector<bool> co(P+1);
        for(int l=3;l<=P;l+=2)if(!co[l]){
            if(l<=P/l)for(int i=l*l;i<=P;i+=2*l)co[i]=true;
            update(l);
            if(l>=31&&l%10==1)cerr<<"prime "<<l<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
    }
};

struct Group{
    int g,b;
    Z s,y,iq,w;
    vector<Fees<Z>> price;
    array<Z,4> m;
    Group(int g,int b,Z s,Z z,Z w):g(g),b(b),s(s),y(up(s+z,2)),iq(z),w(w){
        check(g>=1&&size_t(g)<total.size()&&b>0&&s>=z&&z>0&&s+z<S&&w>0);
        m={S,rt(S*z),rt(S*z),rt(S*S*S*z,4)};
        for(int i=0;i<=N;i++)price.emplace_back(i,z,S);
    }
};
struct Large{
    array<C,3> M;
    array<array<C,4>,3> T;
    Large(Small& t,const vector<int>& idx){
        for(auto& v:M)v.resize(N+1);
        for(auto& A:T)for(auto&v:A)v.resize(N+1);
        for(int i=0;i<=N;i++){
            Z a=0,b=0,c=0,v;
            for(int j:idx){
                U r=t.w[i*R+j];
                a+=r;v=r;b+=v*v;if(c<r)c=r;
            }
            M[0][i]=a<<106;M[1][i]=rt(b<<212);M[2][i]=c<<106;
            for(int k=0;k<4;k++){
                a=b=c=0;
                for(int j:idx){
                    U r=t.x[k][i*R+j];v=r;
                    if(a<r)a=r;
                    Z sq=v*v;c+=sq;b+=sq*sq;
                }
                T[0][k][i]=a<<106;T[1][k][i]=rt(b<<424,4);T[2][k][i]=rt(c<<212);
            }
        }
    }
    void update(const Group& h){
        int b=h.b;
        C v(N+1);
        for(auto &x:M){
            for(int i=0;i<min(b,N);i++)v[i]=0;
            for(int i=b;i<N;i++)v[i]=up(h.s*x[i-b]+h.y*v[i-b],S);
            Z r=x[N],z=0;
            for(int i=max(0,N-b);i<N;i++){r+=x[i];z+=v[i];}
            v[N]=up(h.s*r+h.y*z,S-h.y);
            for(int i=0;i<=N;i++)x[i]+=v[i];
        }
        for(int k=0;k<4;k++){
            Z s=ce(h.s,h.m[k]),y=ce(h.y,h.m[k]);
            for(int j=0;j<3;j++){
                C& x=T[j][k];
                v[0]=up(s*x[0],S-y);
                for(int i=1;i<=N;i++){
                    int a=max(0,i-b);v[i]=up(s*x[a]+y*v[a],S);
                }
                for(int i=0;i<=N;i++)x[i]+=v[i];
            }
        }
        Z score=0;
        for(int i=0;i<=N;i++){
            int k=max(0,N-i-h.b);
            Z best;
            for(int j=0;j<3;j++){
                auto& x=T[j];
                Z pay=h.price[i].apply(x[0][k],x[1][k],x[2][k],x[3][k]);
                Z cur=M[j][i]*pay*pay;
                if(!j||cur<best)best=cur;
            }
            score+=best;
        }
        total[h.g]+=up(score*h.w,Z(1)<<450);
    }
};
int main(int argc,char**argv){
    check(argc==4||argc==5);
    R=stoi(argv[1]);P=stoi(argv[2]);u=stoi(argv[3]);testonly=argc==5;
    check(15<=R&&R<=15015&&15015%R==0&&101<=P&&P<=4000&&u>=1&&u<=16);
    int J=testonly?10:38;
    N=u*J;
    for(int i=0;i<=N;i++)Dplus.push_back(coeff(1,Z(1)<<i,u+1,S));
    Small t; t.build();
    cerr<<"small total cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    cout<<"small,"<<J<<','<<R<<','<<P<<','<<u<<','<<unit<<','<<S;
    for(auto& z:total)cout<<','<<z;
    cout<<endl;
    if(testonly&&string(argv[4])!="deep")return 0;
    int a,b,n;Z z;
    check(bool(cin>>a>>b>>n>>z)&&a==P&&b==u&&n>0&&S==z);
    vector<Group> h;
    for(int k=0;k<n;k++){
        int g,step;Z s,m,w;
        check(bool(cin>>g>>step>>s>>m>>w));
        h.emplace_back(g,step,s,m,w);
    }
    vector<vector<int>> idx(R+1);
    for(int i=0;i<R;i++)idx[gcd(i,R)].push_back(i);
    for(int i=1;i<=R;i++)if(!idx[i].empty()){
        Large v(t,idx[i]);
        for(auto&g:h)v.update(g);
        cerr<<"gcd "<<i<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    Z all=0;
    cout<<"total";for(auto& z:total){cout<<','<<z;all+=z;}cout<<','<<all<<endl;
}
