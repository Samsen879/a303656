// Here: bash code/capmoments.sh 105 137 4 40 7 2 18
// Directed binary64. Length and marking degree are distinct saturated axes.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cfenv>
#include <cmath>
#include <ctime>
#include <cstdlib>
#include <limits>
#include <vector>
#include <stdexcept>
#include <iostream>
#include <numeric>
#include <gmpxx.h>
#include <immintrin.h>
using namespace std;
using V=vector<double>;
using Z=mpz_class;
using Triple=array<V,3>;
void ck(bool x){if(!x)throw logic_error("capmoments check");}
double upper(const Z& x){
    ck(x>0);
    return nextafter(x.get_d(),INFINITY)*0x1p-150;
}
double positive(double x){ck(x>0&&isfinite(x));return x;}
double gap(double a){return positive(-(-1.+a));}
double rt(double x){
    return _mm_cvtsd_f64(_mm_sqrt_sd(_mm_setzero_pd(),_mm_set_sd(x)));
}
int bits(int p,int u){
    Z a;mpz_ui_pow_ui(a.get_mpz_t(),p,u);
    return int(mpz_sizeinbase(a.get_mpz_t(),2));
}
bool prime(int p){for(int i=2;i<=p/i;i++)if(!(p%i))return false;return p>1;}
// For the scaled auxiliary comparison only. Ordinary certificates use 2.
#ifndef AUX_NUM
#define AUX_NUM 8
#endif
constexpr int ai=AUX_NUM;
static_assert(ai>=4&&ai<=8);
double ap(int p){
    return p<=31?4./(3*p):double(ai)/(4*p);
}
void geom(V& v,int p){
    // Add one independent geometric variable with rational ratio a_p.
    int n=p<=31?4:ai,d=p<=31?3*p:4*p;
    int K=v.size()-1;
    double a=double(n)/d,b=double(d-n)/d;
    v[0]=b*v[0];
    for(int j=1;j<K;j++)v[j]=b*v[j]+a*v[j-1];
    v[K]+=double(n)/(d-n)*v[K-1];
}
V conv(const V& x,const V& y){
    int k=x.size()-1;ck(y.size()==x.size());
    V z(k+1);
    for(int i=0;i<=k;i++)for(int j=0;j<=k;j++)z[min(i+j,k)]+=x[i]*y[j];
    return z;
}
void add(V& out,const V& x,double w){
    for(size_t i=0;i<out.size();i++)out[i]+=x[i]*w;
}
struct Range{
    int tag,b;double s,r,w;
    V prior,after;
};
struct Costs{
    V A,B,C;
    Costs(int K):A(K+1),B(K+1),C(K+1){}
};
struct Moment{
    int R,P,u,J,p0,s,K,N,L,F;
    V W,T,H;vector<int> perm,marked;V seed;
    vector<Costs> fee;
    Moment(int r,int p,int b,int j,int y,int c,int k):R(r),P(p),u(b),J(j),p0(y),s(c),K(k),N(u*J),L(N+1),F(L*r),
        W((K+1)*F),T(W.size()),H(T.size()),perm(R),seed(K+1),fee(6,Costs(K)){
        ck(R%15==0&&15015%R==0&&P>=101&&P<=997&&J>=8&&J<=60&&u>=4&&u<=12&&p0>=3&&p0<=31&&s>=1&&s<=3&&K>=3&&K<=32);
        W[1]=1;
        for(int a=0;a<R;a++){
            int t=2*a+1,v=2*(a%3==0)+(a%5==1||a%5==3);
            if(gcd(t,R)==1&&__builtin_parity(unsigned(v&s)))T[a]=1;
        }
        seed[0]=1;
    }
    void stepT(int p,int b,bool split){
        // S pulls back by multiplication and sends the old row i to a
        // threshold query at max(i-b,0). Top powers have no marks.
        int D=split?int(p>=p0):0;
        int k=split&&!D?0:K;
        double m=0;
        for(int j=0;j<=k;j++)m+=*max_element(T.begin()+j*F,T.begin()+j*F+R);
        V y(R),z(R);
        for(int j=0;j<=k;j++){
            double* out=H.data()+j*F;
            bool cycle=!D||j==k;
            auto val=[&](int i,int a)->double{
                if(!D||j==0)return 0.;
                int l=(j-1)*F+i*R+a;
                return T[l]+H[l];
            };
            if(cycle){
                fill(y.begin(),y.end(),m/(p-1));
                for(int t=0;t<44;t++){
                    for(int a=0;a<R;a++){
                        int l=perm[a];
                        z[a]=(T[j*F+l]+y[l]+val(0,l))/p;
                    }
                    y.swap(z);
                }
                copy(y.begin(),y.end(),out);
            }
            for(int i=cycle?1:0;i<=N;i++){
                int row=max(i-b,0);
                for(int a=0;a<R;a++){
                    int l=perm[a],t=row*R+l;
                    double w=val(row,l);
                    if(cycle)w+=T[j*F+t]+out[t];
                    out[i*R+a]=w/p;
                }
            }
        }
        if(split){
            double v=p<=31?0x1.5555555555556p+0:ai/4.;
            int n=(k+1)*F;
            if(R%p)for(int i=0;i<n;i++)T[i]+=v*H[i];
            else for(int i=0;i<n;i++)T[i]+=(i%p?v:1.)*H[i];
        }
    }
    void stepW(int p,int b){
        int D=p>=p0,k=D?K:0,n=(k+1)*F;
        fill(H.begin(),H.begin()+n,0.);
        double tot=0.;
        int end=k*F+N*R;
        for(int j=0;j<=k;j++){
            for(int i=0;i<=N;i++){
                int off=j*F+i*R,dest=min(j+D,k)*F+min(i+b,N)*R;
                for(int a=0;a<R;a++){
                    int h=off+a;
                    tot+=W[h];
                    if(off==end)continue;
                    H[h]/=p;
                    H[dest+perm[a]]+=H[h]+W[h];
                }
            }
        }
        V y(R,tot/(p-1)),z(R);
        for(int t=0;t<44;t++){
            copy_n(H.data()+end,R,z.data());
            for(int a=0;a<R;a++)z[perm[a]]+=y[a]+W[end+a];
            for(int a=0;a<R;a++)y[a]=z[a]/p;
        }
        copy(y.begin(),y.end(),H.data()+end);
        int l=p<=31?4:ai,d=p<=31?3:4;
        double den=double(d*d*p*p);
        double u1=l*(d*p-l)/den,u2=l*d*(p-1)/den;
        V last(W.begin()+end,W.begin()+end+R);
        for(int j=k;j>=0;j--)for(int i=N;i>=0;i--){
            int off=j*F+i*R,dest=min(j+D,k)*F+min(i+b,N)*R;
            const double* row=off==end?last.data():W.data()+off;
            for(int a=0;a<R;a++)
                W[dest+perm[a]]+=u1*row[a]+u2*H[off+a];
        }
    }
    vector<V> residual(){
        vector<int> ps=marked;
        sort(ps.begin(),ps.end(),[](int p,int q){return ap(p)>ap(q);});
        vector<V> t(K+1,seed);
        for(int i=0;i<=K;i++)for(int j=i;j<int(ps.size());j++)geom(t[i],ps[j]);
        return t;
    }
    // z[m][j] contains the full label-pair mass with e of degree m
    // and total degree j, before the remaining independent shift P_e.
    void credit(int g,const vector<V>& z,const vector<V>& small,const V& left,double w){
        V d(K+1);
        for(int i=0;i<=K;i++){
            add(fee[g].B,z[i],w);
            add(d,conv(z[i],small[i]),1.);
        }
        add(fee[g].C,conv(d,left),w);
    }
    void small(){
        for(int p=3;p<=P;p+=2)if(prime(p)){
            int b=bits(p,u);
            for(int a=0;a<R;a++)perm[a]=a*p%R;
            if(p>97){
                stepT(p,b,false);
                auto t=residual();
                V x(K+1);
                for(int i=0;i<=K;i++)x[i]=H[i*F+N*R+1];
                add(fee[1].A,conv(x,t[0]),1.);
                vector<V> z(K+1,V(K+1));
                V v(K+1),w(K+1);
                for(int i=0;i<=N;i++)for(int a=0;a<R;a++){
                    int off=i*R+a,rev=(N-i)*R+a;
                    bool any=false;
                    for(int j=0;j<=K;j++){
                        v[j]=H[j*F+rev];
                        if(W[j*F+off])any=true;
                    }
                    if(!any)continue;
                    fill(w.begin(),w.end(),0.);
                    for(int j=0;j<=K;j++)if(v[j]){
                        w[min(K,2*j)]+=v[j]*v[j];
                        for(int h=0;h<j;h++)w[min(K,j+h)]+=2*v[h]*v[j];
                    }
                    for(int j=0;j<=K;j++){
                        double u=W[j*F+off];
                        if(u)for(int l=0;l<=K;l++)z[j][min(K,j+l)]+=u*w[l];
                    }
                }
                credit(1,z,t,seed,1.);
            }
            stepT(p,b,true);stepW(p,b);
            if(p>=p0)marked.push_back(p);
        }
        ck(int(marked.size())>=K);
        cerr<<"small CPU "<<double(clock())/CLOCKS_PER_SEC<<'\n';
    }

    Triple norms(const V& v,const vector<int>& idx,bool push){
        Triple out;for(auto& x:out)x.resize((K+1)*L);
        for(int m=0;m<=K;m++)for(int i=0;i<=N;i++){
            double a=0,h=0,c=0;
            for(int j:idx){
                double w=v[m*F+i*R+j];
                if(push){a+=w;h+=w*w;c=max(c,w);}
                else{a=max(a,w);h+=w*w*w*w;c+=w*w;}
            }
            int t=m*L+i;
            out[0][t]=a;out[1][t]=push?rt(h):rt(rt(h));out[2][t]=push?c:rt(c);
        }
        return out;
    }
    void augment(V& a,V& z,int b,double s,double y,bool push){
        // New mass z=S(s a+y z); S adds one mark and b length units.
        fill(z.begin(),z.end(),0.);
        if(push){
            int end=int(a.size())-1;
            for(int m=0;m<=K;m++)for(int i=0;i<=N;i++){
                int j=m*L+i;
                int h=min(m+1,K)*L+min(i+b,N);
                if(j==end)z[j]=(z[j]+s*a[j])/gap(y);
                else z[h]+=s*a[j]+y*z[j];
            }
        }else{
            for(int m=1;m<=K;m++)for(int i=0;i<=N;i++){
                int j=m*L+i,k=m*L+max(0,i-b);
                z[j]=s*a[k-L]+y*z[k-L];
                if(m==K){
                    z[j]+=s*a[k];
                    if(i)z[j]+=y*z[k];
                    else z[j]/=gap(y);
                }
            }
        }
        for(size_t i=0;i<a.size();i++)a[i]+=z[i];
    }
    void large(const vector<Range>& ranges){
        vector<vector<int>> classes(R+1);
        for(int a=0;a<R;a++)classes[gcd(R,a)].push_back(a);
        auto first=residual();
        for(int g=1;g<=R;g++)if(!classes[g].empty()){
            auto w=norms(W,classes[g],true),t=norms(T,classes[g],false);
            Triple top;for(auto& x:top)x.resize((K+1)*L);
            V y((K+1)*L);
            vector<V> z(K+1,V(K+1));
            for(const auto& r:ranges){
                int b=r.b;
                double ratio=(r.s+r.r)/2;
                for(int f=0;f<3;f++){
                    augment(w[f],y,b,r.s,ratio,true);
                    augment(t[f],y,b,r.s,ratio,false);
                    // Powers of the top prime get no additional mark.
                    for(int m=0;m<=K;m++){
                        int j=m*L;
                        top[f][j]=t[f][j]/gap(r.r);
                        for(int i=1;i<=N;i++)
                            top[f][j+i]=t[f][j+i]+r.r*top[f][j+max(0,i-b)];
                    }
                }
                if(g==1){
                    V h(K+1);
                    for(int m=0;m<=K;m++)h[m]=top[0][m*L+max(N-b,0)];
                    add(fee[r.tag].A,conv(h,r.after),r.s*4/ai);
                }
                for(auto& p:z)fill(p.begin(),p.end(),0.);
                V v[3]={V(K+1),V(K+1),V(K+1)};
                for(int i=0;i<=N;i++){
                    int k=max(N-i-b,0);
                    // All three products are upper bounds separately at each
                    // TOTAL private degree. Take their minimum only afterwards.
                    for(int f=0;f<3;f++){
                        fill(v[f].begin(),v[f].end(),0.);
                        for(int j=0;j<=K;j++){
                            double a=top[f][j*L+k];
                            if(!a)continue;
                            v[f][min(K,2*j)]+=a*a;
                            for(int h=0;h<j;h++)
                                v[f][min(K,h+j)]+=2*a*top[f][h*L+k];
                        }
                    }
                    for(int m=0;m<=K;m++){
                        int l=m*L+i;
                        double a=w[0][l],c=w[1][l],d=w[2][l];
                        if(!a)continue;
                        for(int j=0;j<=K;j++)
                            z[m][min(K,j+m)]+=min({a*v[0][j],c*v[1][j],d*v[2][j]});
                    }
                }
                credit(r.tag,z,first,r.prior,r.w);
            }
            cerr<<"gcd "<<g<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<'\n';
        }
    }
    void run(){
        small();
        int p,b,n;Z base;
        ck(bool(cin>>p>>b>>n>>base)&&p==P&&b==u&&base==(Z(1)<<150));
        const int top=1<<24;
        vector<bool> comp(top+1);
        vector<int> primes;
        for(int j=3;j<=top;j+=2)if(!comp[j]){
            if(j<=top/j)for(int k=j*j;k<=top;k+=2*j)comp[k]=true;
            if(j>P)primes.push_back(j);
        }
        auto size=primes.size();size_t j=0;
        V all=residual()[0],beyond=seed;
        vector<Range> ranges;
        for(int st=0;st<n;st++){
            int g,l;Z s0,r0,w0;
            ck(bool(cin>>g>>l>>s0>>r0>>w0));
            if(g>5)continue;
            Range r{g,l,upper(s0)*(ai/8.),upper(r0),upper(w0),beyond,{}};
            ck(g>=1&&r.s+r.r<1.&&l>0);
            size_t old=j;
            while(j<size){
                int q=primes[j];
                int tag=1+(q>997)+(q>9973)+(q>(1<<18))+(q>(1<<21));
                int b0=bits(q,u);
                if(tag!=g||b0!=l)break;
                geom(beyond,q);geom(all,q);j++;
            }
            ck(j>old);
            r.after=all;
            ranges.push_back(move(r));
        }
        ck(j==size);
        large(ranges);
        if(ai!=8)cout<<"scaled_"<<ai<<",";
        cout<<"cap,"<<R<<','<<P<<','<<u<<','<<J<<','<<p0<<','<<s<<','<<K<<','<<size<<','<<ranges.size()<<'\n';
        cout<<hexfloat;
        for(int g=1;g<=5;g++){
            for(int h=0;h<=K;h++){
                cout<<g<<','<<h;
                for(double x:{fee[g].A[h],fee[g].B[h],fee[g].C[h]}){
                    ck(isfinite(x)&&x>=0);cout<<','<<x;
                }
                cout<<'\n';
            }
        }
    }
};
int main(int argc,char** argv){
    static_assert(numeric_limits<double>::is_iec559);
    ck(argc==8&&fesetround(FE_UPWARD)==0);
    ck((_mm_getcsr()&0xe040)==0x4000);
    volatile double d=1.,x=0x1p-100,h=3.;
    ck(d+x>d&&-(-d+x)<d&&d/h>0x1.5555555555555p-2);
    ck(rt(2.)==0x1.6a09e667f3bcdp+0);
    Moment m(atoi(argv[1]),atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]),atoi(argv[6]),atoi(argv[7]));
    m.run();
    ck(fegetround()==FE_UPWARD&&fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO)==0);
}
