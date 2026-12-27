// Here (floating diagnostic only): g++ -O3 -std=c++17 code/first_moment_scan.cpp -o .work/first_moment_scan && timeout 300 .work/first_moment_scan .work/rays2b.bin 400000000
#define RAYDATA_LIBRARY
#include "raydata.cpp"
#include <iomanip>
#include <cmath>
#include <map>
int main(int argc,char**argv){
    if(argc!=3)return 1;
    rlimit lim{220ull<<20,220ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    ifstream f(argv[1],ios::binary);const u32 Y=stoul(argv[2]);
    vector<u32> primes;
    for(u32 i=3;i<=40000;i+=2){
        bool ok=true;for(u32 p:primes){if(p>i/p)break;if(i%p==0){ok=false;break;}}
        if(ok)primes.push_back(i);
    }
    double C=1.0,tot[6][14]{},trial[6][9][6]{};
    size_t a=0;
    const double b[]={128,16,3,1.75,1.25,1.0625};
    double peaks[6][14]{};
    u32 id[6][14]{};
    auto rate=[](u32 p){return p<=31?4./3:1.25;};
    Record v;
    while(f.read((char*)&v,sizeof v)){
        auto [p,q,h,g]=v;if(p<=Y)continue;
        // For q>40000 continue with a rough proxy in this diagnostic.
        while(a<primes.size()&&primes[a]<q){u32 l=primes[a++];C*=1+rate(l)/(l-1);}
        double cost=C*(q>40000?pow(log(q)/log(40000.),1.25):1.)*(q<=31?4./3:25./16)/(q-1);
        u32 H=max(h,g),D=lcm(h,g),r=strip(D,q),L=D/r,m=p/2/D,j=p/2/H;
        double J=1,I=1,IH=1;
        u32 z=r;
        for(u32 l:primes){
            if(l>z/l)break;
            if(z%l)continue;
            u32 e=0;do{z/=l;e++;}while(z%l==0);
            J*=rate(l)*((e+1.)*(l-1)+1)/(l-1+rate(l));I*=rate(l);
            if(H%l==0)IH*=rate(l);
        }
        if(z>1){J*=rate(z)*(2.*(z-1)+1)/(z-1+rate(z));I*=rate(z);if(H%z==0)IH*=rate(z);}
        u32 k=band(q);
        cost*=b[k]*J/D;
        double B=double(D)/H,hg=double(h)*g;
        double W=min(1./H,(floor(hg/p)+ceil(sqrt(p)))/hg);
        if(hg>=27000000.)W=min(W,2.05*pow(hg,-2./3)+4./p);
        double A=max(1.,D*sqrt(W/H));
        double U=m*A*A;
        u32 cut=Y/2/D,skip=(cut+1)/2,me=m-2*skip;
        double values[]={1.,double(m),m*B*B,U,m*B*B*(2.+log(j)),U*(2.+log(A*m)),
                         A>1?m*(A-1)*(A-1)*(2+log(max(1.,m*(A-1)))):0.,
                         double(H<D),me*A*A,me*B*B,m*A,B*B,A*A,m*B};
        double atm=sqrt(b[k]*(q<=31?4./3:25./16)*I*max(W,1./D)/L);
        double lambda=2*sqrt(.232)*atm/cost;
        u32 pc=1;
        for(u32 z=2*skip+1;z<m;z+=2){
            u32 t=2*D*z+1;
            if(t%3&&t%5&&t%7&&t%11&&t%13&&t%17&&t%19&&t%23&&t%29&&t%31&&t%37&&t%41&&t%43&&t%47)pc+=2;
        }
        u32 it=0;
        for(double cap:{1.,1.5,2.,3.,4.,6.,8.,16.,32.}){
            double a=min(cap,A),full=min(cap,B);
            int t=0;
            for(double w:{me*1.,pc*1.}){
                trial[k][it][t++]+=cost*min(lambda,a*(a+(w-1)*cap)+lambda*(1-a/A));
                trial[k][it][t++]+=cost*min(lambda,a*(a+(w-1)*cap)+lambda*sqrt(H*max(W,1./D))*(1-a/A));
                trial[k][it][t++]+=cost*min(lambda,full*(full+(w-1)*cap)+lambda*(1-full/B));
            }
            it++;
        }
        check(m>=me&&me>0&&m%2&&L%q==0&&I>=IH);
        for(u32 i=0;i<14;i++){
            double x=cost*values[i];
            tot[k][i]+=x;
            if(x>peaks[k][i])peaks[k][i]=x,id[k][i]=p;
        }
    }
    cout<<setprecision(7);
    for(u32 k=0;k<=6;k++){
        for(u32 it=0;it<9;it++){
            cout<<k<<" "<<it;
            for(int i=0;i<6;i++){double sum=0;
                if(k<6)sum=trial[k][it][i];else for(int h=0;h<6;h++)sum+=trial[h][it][i];
                cout<<" "<<sum;}
            cout<<endl;
        }
    }
    for(u32 i=0;i<14;i++){
        cout<<i;double s=0;
        for(u32 k=0;k<6;k++){s+=tot[k][i];cout<<" "<<tot[k][i];}
        cout<<" sum "<<s<<" peaks";
        for(u32 k=0;k<6;k++)cout<<" "<<peaks[k][i]<<"/"<<id[k][i];
        cout<<endl;
    }
}
