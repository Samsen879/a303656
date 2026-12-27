// Here, diagnostic only: g++ -O3 -std=c++17 code/projection_scan.cpp -o .work/projection_scan && timeout 400 .work/projection_scan .work/rays2b.bin 400000000
#define RAYDATA_LIBRARY
#include "raydata.cpp"
#include <iomanip>
#include <cmath>
#include <map>
const double b[]={128,16,3,1.75,1.25,1.0625};
double kk(u32 q){return q<=31?4./3:25./16;}
double rate(u32 q){return q<=31?4./3:1.25;}
u32 bound(u32 h,u32 g,u32 p){
    u64 hg=u64(h)*g;
    u32 n=min(h,g);
    n=min(n,u32(hg/p)+u32(ceil(sqrt(p))));
    if(hg>=27000000)n=min(n,u32(floor(2.05*ceil(cbrt(hg))+4.*hg/p)));
    return n;
}
struct Factor{
    u32 l,e;
};
struct State{
    u32 h,g,D,H,r,q,p,u;
    Factor fac[10];u32 cnt=0;
    double J=1,I=1,mean=0,base=1,old=0,total=0;
    u32 K;
    void use(u32 l,u32 e){
        fac[cnt++]={l,e};check(cnt<=10);
        J*=rate(l)*((e+1.)*(l-1)+1)/(l-1+rate(l));
        I*=rate(l);
    }
    void walk(u32 i,u32 d,double prob){
        if(i<cnt){
            auto [l,e]=fac[i];
            prob/=((e+1.)*(l-1)+1);
            for(u32 j=0;j<e;j++){
                walk(i+1,d,prob*(l-1));d*=l;
            }
            walk(i+1,d,prob*l);
            return;
        }
        u32 x=h/gcd(d,h),y=g/gcd(d,g),v=gcd(u,d);
        double s=min(double(K)*bound(x,y,p),double(K)*K);
        s=min(s,double(K)+double(x-1)*(y-1)-(u/v-1));
        s=min(s,p+double(K)*K/(double(d)*v));
        mean+=prob*v*s/u/u;
        total+=prob;
    }
    void init(){
        u=gcd(h,g);
        K=bound(h,g,p);old=double(D)*K/u/H;
        if(old<=1){mean=1;return;}
        walk(0,1,1.);
        check(mean<=old*(1+1.e-10)&&abs(total-1)<1.e-10);
    }
};
double price(double A,double ratio,double n,double cap){
    double x=max(0.,min(min(cap,A),ratio/(2*A)-n*cap));
    return x*(x+2*n*cap)+ratio*(1-x/A);
}
int main(int argc,char**argv){
    if(argc!=3)return 1;
    rlimit lim{220ull<<20,220ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    ifstream f(argv[1],ios::binary);const u32 Y=stoul(argv[2]),hi=2000000000;
    vector<u32> primes;
    for(u32 i=3;i<=50000;i+=2){
        bool ok=true;for(u32 p:primes){if(p>i/p)break;if(i%p==0){ok=false;break;}}
        if(ok)primes.push_back(i);
    }
    vector<bool> comp(hi/4);
    for(u32 l:primes)if(l<=hi/l){
        u32 first=l%4==1?(3*l-3)/4:(l-3)/4;
        while(4*first+3<l*l)first+=l;
        for(u32 j=first;j<hi/4;j+=l)comp[j]=true;
    }
    double moments[7][6][6][3]{};
    double C=1,tot[6][10]{},trial[7][10][4]{};
    const double caps[]={1,1.125,1.25,1.5,1.75,2,2.5,3,4,8};
    size_t a=0;
    u32 counts[6][6]{};
    Record v;
    while(f.read((char*)&v,sizeof v)){
        auto [p,q,h,g]=v;if(p<=Y)continue;
        while(a<primes.size()&&primes[a]<q){u32 l=primes[a++];C*=1+rate(l)/(l-1);}
        double cost=C*(q>50000?pow(log(q)/log(50000.),1.25):1.)*kk(q)/(q-1);
        u32 H=max(h,g),D=lcm(h,g),r=strip(D,q),L=D/r,m=p/2/D;
        State st{h,g,D,H,r,q,p,0,{},0,1,1,0,1,0,0,0};
        u32 z=r;
        for(u32 l:primes){
            if(l>z/l)break;
            if(z%l)continue;
            u32 e=0;do{z/=l;e++;}while(z%l==0);
            st.use(l,e);
        }
        if(z>1)st.use(z,1);
        st.init();
        double A=sqrt(max(1.,st.mean));
        u32 k=band(q);
        cost*=b[k]*st.J/D;
        double t=2*sqrt(.232*b[k]*kk(q)*st.I/D/L)/cost,tn=t*sqrt(double(st.K)/st.u);
        double ct=0,col=0;
        for(u32 z=(Y/2/D+1)|1;z<m;z+=2){
            u32 cand=2*D*z+1;
            check(cand>Y&&cand<p&&cand%4==3);
            if(!comp[cand/4])ct++;
            col++;
        }
        double omega=double(st.K)/st.u;
        double mr=(st.mean>1||omega>1)?sqrt(st.mean):1.;
        if(st.mean<=1&&omega<=1){
            int tindex=0;
            for(double wt:{double(m),1+2*col,1+2*ct}){
                int hindex=0;
                for(double e:{2.125,2.25,2.5,3.,4.,5.}){
                    double c=1+1/(e*(e-2));
                    double top=cost*c*wt,cut=cost*min(c*wt,t);
                    for(int k2:{int(k),6}){
                        moments[k2][hindex][0][tindex]+=top;
                        moments[k2][hindex][1][tindex]+=cut;
                        moments[k2][hindex][2][tindex]+=cut;
                    }
                    hindex++;
                }
                tindex++;
            }
        }else{
        int tindex=0;
        for(double wt:{double(m),1+2*col,1+2*ct}){
            int hindex=0;
            for(double e:{2.125,2.25,2.5,3.,4.,5.}){
                double c=1+1/(e*(e-2));
                double top=c*wt;
                double exact=cost*top*pow(A,e);
                auto helper=[&](double a,double lim){
                    if(a<=0)return 0.;
                    double opt=min(a,max(1.,pow(lim/(top*e*a),1/(e-1))));
                    double y=top*(opt<=1?opt:pow(opt,e))+lim*(1-opt/a);
                    return min(lim,y);
                };
                double trunc=cost*max(helper(1,t),helper(mr,tn));
                double trunc2=cost*min(top*pow(A,e),max(t,tn));
                for(int k2:{int(k),6}){
                    moments[k2][hindex][0][tindex]+=exact;
                    moments[k2][hindex][1][tindex]+=trunc;
                    moments[k2][hindex][2][tindex]+=trunc2;
                }
                hindex++;
            }
            tindex++;
        }
        }
        counts[k][0]++;
        counts[k][1]+=H<D;
        counts[k][2]+=st.old>1;
        counts[k][3]+=st.mean>1;
        counts[k][4]+=st.mean>4;
        counts[k][5]+=ct!=0;
        double vals[]={1,2*ct+1,(2*ct+1)*A*A,st.mean>1?tn:0.,A*A,max(1.,st.old),min(t,1+2*ct),
                       max(min(t,1+2*ct),st.mean>1?tn:0.),min(t,1+2*col),max(min(t,1+2*col),st.mean>1?tn:0.)};
        for(u32 i=0;i<10;i++)tot[k][i]+=cost*vals[i];
        for(int i=0;i<10;i++){
            double cap=caps[i],d=price(1,t,ct,cap),d2=price(1,t,col,cap);
            double w=st.mean>1||tn>t?price(A,tn,ct,cap):0.,w2=st.mean>1||tn>t?price(A,tn,col,cap):0.;
            double bw=st.old>1||tn>t?price(sqrt(st.old),tn,ct,cap):0.;
            double bw2=st.old>1||tn>t?price(sqrt(st.old),tn,col,cap):0.;
            trial[k][i][0]+=cost*max(d,w);
            trial[k][i][1]+=cost*max(d2,w2);
            trial[k][i][2]+=cost*max(d,bw);
            trial[k][i][3]+=cost*max(d2,bw2);
        }
    }
    cout<<setprecision(7);
    for(int k=0;k<6;k++){
        cout<<k<<" counts";
        for(auto x:counts[k])cout<<" "<<x;
        cout<<"\n"<<k<<" fees";
        for(auto x:tot[k])cout<<" "<<x;
        cout<<"\n";
        for(int i=0;i<10;i++)for(int h=0;h<4;h++)trial[6][i][h]+=trial[k][i][h];
    }
    for(int k=0;k<=6;k++)for(int i=0;i<6;i++){
        cout<<"mom "<<k<<" "<<i;
        for(int j=0;j<3;j++)for(double w:moments[k][i][j])cout<<" "<<w;
        cout<<endl;
    }
    for(int k=0;k<=6;k++)for(int i=0;i<10;i++){
        cout<<k<<" "<<caps[i];
        for(auto w:trial[k][i])cout<<" "<<w;
        cout<<endl;
    }
}
