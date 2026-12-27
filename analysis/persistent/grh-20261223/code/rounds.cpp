// From here: bash code/rounds.sh 42 2 36
// Diagnostic only. Discards high powers, multiple jumps in one prime group and rounding.
// Backward approximate Bellman policies, then forward expected weights. Not used for proof.
#define MARK_TABLES
#define PAIRWEIGHT
#define SHARE_CROSS
#define SIGN10 7
#define BETAMAX 550
#define SLOPE
#define TANGENT 0
#ifdef SHAPED
#define REPRICE
#endif
#include "twomarks.cpp"
#include <cmath>
#include <iomanip>
#ifdef PATHCOST
#include "pathcost.hpp"
#endif
namespace diagnostic{
using D=double;
using Arr=vector<D>;
using Three=array<Arr,3>;
constexpr int bins=32;
constexpr int selected[]={3,5,7,11,13,17,19,23};
struct Decision{int8_t k;uint8_t r[3];};
struct Row{
    D bill=0,gross=0,cut=0,penalty=0,both=0,one0=0,one1=0,zero=0,line=0,dc=0,dw=0,ds=0,dv=0;
#ifdef SHIFTPRICE
    D derivative=0;
#endif
    void print(int p,int q)const{
        cout<<p<<" "<<q;
        for(auto v:{bill,gross,cut,penalty,both,one0,one1,zero,line,dc,dw,ds,dv})cout<<" "<<v;
#ifdef SHIFTPRICE
        cout<<" "<<derivative;
#endif
        cout<<"\n";
    }
};
int size0,bits,co[128];
Three V0,V1;
vector<Decision> actions;
D cost0=0,totalpaid=0;
void addone(int l,int z,int m,int h,D mass){
    int pos=m*A+l*L+z;
    V0[h][pos]+=mass;
}
struct Elem{U n;int mask;bool operator<(Elem e)const{return n<e.n;}};
void seed(int j,U x,D prob){
    if(j<8){
        U p=selected[j];D a=4./(3*p);
        seed(j+1,x,prob*(1-a));
        for(U q=x*p;q<=(U(1)<<bits);q*=p,a/=p)seed(j+1,q,prob*a*(p-1)/p);
        return;
    }
    if(x%3)return;
    vector<Elem> d{{3,0}};
    U f=x/3;
    for(int i=0;i<8;i++){
        int n=int(d.size());
        U p=selected[i];
        for(U e=p;f%p==0;e*=p){
            f/=p;
            for(int l=0;l<n;l++)d.push_back({d[l].n*e,d[l].mask|(i?1<<(i-1):0)});
        }
    }
    sort(d.begin(),d.end());
    int n=int(d.size()),m=floorlog(n);
    for(int i=0;i<n;i++){
        Elem u=d[i],v=d[n-1-i];
        if(co[u.mask]>co[v.mask])swap(u,v);
        int l=length(u.n),r=length(v.n);
        int h=co[u.mask],k=co[v.mask];
        D a=2.*(1<<m)/n-1;
        for(int t=0;t<3;t++){
            D mass=prob*(t==0?cap-k:t==1?k-h:h)/cap;
            addone(l,r,m,t,mass*a);
            addone(l,r,m+1,t,mass*(1-a));
        }
    }
}
D sq(D x){return x*x;}
template<bool back>
void stage(const Group&g,Decision* act){
    int p=g.lo,b=g.b;
    D s=1.*g.sum/T,w=wgt(p).get_d(),sig=sigma(p).get_d(),v=slope(p).get_d();
    D limit=v/2,B0=limit*limit-w*sq(1-limit),lam=sig/(1+w*sig);
    D coeff=rate(p)*cap/1000000.;
    D r0[17];for(int j=0;j<=16;j++)r0[j]=p<=31?4./3:1./(1-j/32.);
    int E=1+N/b;Arr yy(E);
    if(p>97){
        yy[0]=D(p)/(p-1);
        for(int i=1;i<E;i++)yy[i]=yy[i-1]/p;
    }
    vector<int> slot(L);
    for(int i=0;i<L;i++)slot[i]=max(0,(N-i+b-1)/b-1);
    Row row;
    for(auto&x:V1)fill(x.begin(),x.end(),0.);
    for(int m=0;m<=M;m++){
        D tau=1<<m,a=w*tau/p;
        auto K=[&](D t){return (sq(a*t)-sq(max(0.,a*t-limit)))/a;};
        auto KA=[&](D t){return min(a*t*t,sq(limit)/a);};
        auto KV=[&](D t){return max(0.,t-limit/a);};
        D val[3]={0,K(.5),K(1)},va[3]={0,KA(.5),KA(1)},vv[3]={0,KV(.5),KV(1)};
        for(int i=0;i<L;i++)for(int j=0;j<L;j++){
            int pos=m*A+i*L+j;
            auto&ac=act[pos];
            if(!back&&V0[0][pos]+V0[1][pos]+V0[2][pos]==0)continue;
            int from=i*L+min(N,j+b),to=min(N,i+b)*L+j,up=min(M,m+1)*A;
            auto alt=[&](int f,int e,int h){
                D c=ldexp(1,1-h);
                return (1-c)*V0[0][f+m*A]+c*V0[0][f+up]+V0[0][e+min(M,m+h)*A];
            };
            if(back){
                ac.k=1;
                D low=V0[0][from+up]+V0[0][to+up];
                if(m<M&&i!=j)for(int k=2;k<=4;k++){
                    D x=alt(from,to,k),y=alt(to,from,k);
                    if(x<low)low=x,ac.k=k;
                    if(y<low)low=y,ac.k=-k;
                }
            }
            int l=slot[i],d=slot[j],cnt=p<=97?0:(l==0)+(d==0);
            D y=(yy[l]+yy[d])/2;
            for(int h=0;h<3;h++){
                D now=V0[h][pos];
                if(!back&&now==0)continue;
                D fut=0;
                auto each=[&](int ix,D c){
                    if(back)fut+=c*V0[h][ix];
                    else V1[h][ix]+=c*now*s*r0[ac.r[h]];
                };
                D cp=1.-1./p;
                int u=from,t=to,k=abs(ac.k);
                if(ac.k<0)swap(u,t);
                D c=ldexp(1,1-k);
                each(u+m*A,(1-c)*cp);each(u+up,c*cp);each(t+min(M,m+k)*A,cp);
                for(int t=0;t<=2;t++){
                    int z=L*min(N,i+t*b)+min(N,j+(2-t)*b);
                    each(z+up,cp/(3*p));each(z+min(M,m+2)*A,2*cp/(3*p));
                }
                int marked=p<=97?0:(h>0&&d==0)+(h==2&&l==0);
                D cut=(val[cnt]-val[cnt-marked])*coeff;
                D g0=K(y),g1=v*y-B0/a;
                if(back){
                    D gain=fut-now;int best=0;
                    D score=max(g0,g1)+gain*r0[0];
                    if(gain>0)for(int k=1;k<=16;k++){
                        D cur=max(g1,g0-w*lam*sq(max(0.,D(k)/bins-a*y))/a)+r0[k]*gain;
                        if(cur>score)score=cur,best=k;
                    }
                    score=max(score,g1+gain*r0[best]);ac.r[h]=best;
                    V1[h][pos]=now+s*(score-cut);
                }else{
                    D gain=s*now,rr=r0[ac.r[h]];
                    V1[h][pos]+=now*(1-s*rr);
                    D e=max(0.,D(ac.r[h])/bins-a*y);
                    D pen=w*lam*e*e/a;
                    bool top=g1>g0-pen;
                    D gross=top?g1:g0;
                    if(top)pen=0;
#ifdef SHIFTPRICE
                    // y=eta/q: derivative of the payment with respect to eta.
                    if(!top)row.derivative+=gain*2*lam*e/tau;
#endif
#ifdef PATHCOST
                    pathcost::data.add(gain,i,j,cnt,p,gross-pen,cut,y,a,w,w*lam,D(ac.r[h])/bins,coeff,marked,J);
#endif
                    D pay=gain*(gross-pen-cut);
                    row.bill+=pay;row.cut+=gain*cut;row.penalty+=gain*pen;row.gross+=gain*gross;
                    if(cnt==2)row.both+=pay;
                    else if(!cnt)row.zero+=pay;
                    else if(marked)row.one1+=pay;
                    else row.one0+=pay;
                    if(top)row.line+=pay;
                    row.dc-=gain*(val[cnt]-val[cnt-marked])*cap/1000;
                    row.ds-=gain*pen/(1+w*sig);
                    row.dw+=gain*((top?sq(limit)/a:KA(y)+w*lam*pen+2*w*lam*e*y)
                                  -(va[cnt]-va[cnt-marked])*coeff);
                    row.dv+=gain*((top?y-(limit+w*(1-limit))/a:KV(y))
                                  -(vv[cnt]-vv[cnt-marked])*coeff);
                }
            }
        }
    }
    swap(V0,V1);
    if(!back)row.print(p,g.hi),totalpaid+=row.bill;
}
void solve(){
    thresholds();load();
#ifdef PATHCOST
    pathcost::setup();
#endif
    ifstream in("code/receipts/slopebeta.txt");string line;getline(in,line);
    for(int i=0;i<128;i++){int index;in>>index>>co[i];check(bool(in)&&index==i);}
    auto ps=primes();ps.erase(ps.begin(),ps.begin()+3);
    size0=(M+1)*A;
    actions.resize(ps.size()*size0);
    for(auto&x:V0)x.resize(size0);
    for(auto&x:V1)x.resize(size0);
    auto last=[&](int t){return ldexp(1.,-35)*min(2.*Q,1.25*(1<<t));};
    for(int h=0;h<3;h++)for(int k=0;k<size0;k++)V0[h][k]=last(k/A);
    for(int i=int(ps.size())-1;i>=0;i--)stage<true>(ps[i],actions.data()+i*size0);
    for(auto&x:V1)fill(x.begin(),x.end(),0.);
    swap(V0,V1);seed(0,1,1.);
    for(int h=0;h<3;h++)cost0+=inner_product(V0[h].begin(),V0[h].end(),V1[h].begin(),0.);
    cout<<setprecision(14)<<"p q bill gross cut penalty both one0 one1 none line dc dw ds dv";
#ifdef SHIFTPRICE
    cout<<" shift";
#endif
    cout<<"\n";
    for(int i=0;i<int(ps.size());i++)stage<false>(ps[i],actions.data()+i*size0);
    D end=0;
    for(int h=0;h<3;h++)for(int k=0;k<size0;k++)end+=V0[h][k]*last(k/A);
    cerr<<setprecision(14)<<cost0<<" "<<totalpaid<<" "<<end<<" "<<clock()/1e6<<" CPU\n";
    check(abs(cost0-totalpaid-end)<1e-9);
#ifdef PATHCOST
    pathcost::data.print();
#endif
}
}
int main(int argc,char**argv){
    check(argc==4);J=stoi(argv[1]);u=stoi(argv[2]);diagnostic::bits=stoi(argv[3]);
    check(J>=38&&J<=52&&u>0&&u*J<=140&&diagnostic::bits<=40);
    start=101;tiny=false;N=u*J;L=N+1;A=L*L;diagnostic::solve();
}
