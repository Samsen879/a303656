// Here: bash code/diagcheck.sh 1024 3072 0 8
// Direct verification with 2^64 weights, no shared divisor cells or local coefficients.
#include <cmath>
#define BRIDGE_44
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#define BRIDGE_LOW 8
#define BRIDGE_SHARED_ONLY
#include "cost39.cpp"

struct Sum {
    U count=0,extra=0,up=0,unit=0,big=0;
    U best=0,who=0,top=0,u=0,v=0,gamma=0;
    void apply(const Entry& e,U C,U D,U Q,U I,U R,U G){
        // The output unit is 1/2^64. Factor kappa is applied by the decoder.
        B den=B(R)*Q*D;
        chk(den<(B(1)<<105));
        chk(G<(1u<<20)&&I<=(1u<<20));
        B base=(B(1)<<56)*I;
        U value=fit(base*G*G/den+1);
        U low=fit((base<<8)/den+1);
        chk(C&&value>=low);
        count++;extra+=(G>16);add(up,value);add(unit,low);
        if(G>16)add(big,value);
        if(value>best){best=value;who=e.p;top=e.q;u=e.a;v=e.b;gamma=G;}
    }
    void show(int s,int l,int c)const{
        cout<<s<<' '<<l<<' '<<c<<' '<<count<<' '<<extra<<' '<<up<<' '<<unit<<' '<<big
            <<' '<<best<<' '<<who<<' '<<top<<' '<<u<<' '<<v<<' '<<gamma<<'\n';
    }
};
U grade(U D,U h,U g){
    U K=D/gcd(h,g),m=16*min(D/h,D/g);
    if(16*B(K)*K<=D)return 16;
    B y=B(41*41*41)*K*K;
    auto cmp=[&](U v){return B(v)*v*v*D>=y;};
    U b=(U)cbrtl((long double)y/D);
    while(!cmp(b))b++;
    while(b&&cmp(b-1))b--;
    chk(b>=16&&cmp(b)&&!cmp(b-1));
    return min(b,m);
}
int main(int argc,char**argv){
    chk(argc==5);
    int a=stoi(argv[1]),b=stoi(argv[2]),i=stoi(argv[3]),z=stoi(argv[4]);
    chk(1024<=a&&a<b&&b<=4608&&a%512==0&&b%512==0&&0<=i&&i<z&&z<=8);
    const auto start=chrono::steady_clock::now();
    vector<U> primes;
    for(U q=3;q<=997;q+=2){
        bool ok=true;for(auto t:primes)if(q%t==0){ok=false;break;}
        if(ok)primes.push_back(q);
    }
    Sum sums[8][7][5]{};
    for(int block=a;block<b;block++){
        Reader f(path(".work/lo",block));
        chk(f.head.lo==border(block)&&f.head.hi==border(block+1));
        for(int s=i;s<z;s++){
            f.start(s);
            while(f.left){
                auto e=f.next();
                U M=e.p/2,C=gcd(e.a,e.b),D=M/C;
                chk(e.q<=997&&e.q>=3&&D>300001&&D%e.q==0&&M%e.a==0&&M%e.b==0);
                U h=M/e.a,g=M/e.b;
                chk(D==h/gcd(h,g)*g);
                U G=grade(D,h,g);
                U r=D;
                do{r/=e.q;}while(r%e.q==0);
                U Q=D/r,I=1,R=1;
                for(auto t:primes){
                    if(t*t>r)break;
                    if(r%t==0){
                        I*=t<=31?4:2;R*=t<=31?3:1;
                        do{r/=t;}while(r%t==0);
                    }
                }
                chk(r<e.q);
                if(r>1){I*=r<=31?4:2;R*=r<=31?3:1;}
                int c=(C>1)+(C>31)+(C>511)+(C>4095);
                sums[s][block/512-2][c].apply(e,C,D,Q,I,R,G);
            }
        }
        if(block%128==127)cerr<<block+1<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<'\n';
    }
    for(int s=i;s<z;s++)for(int l=a/512-2;l<b/512-2;l++)for(int c=0;c<5;c++)
        sums[s][l][c].show(s,l,c);
    rusage r{};chk(!getrusage(RUSAGE_SELF,&r));
    cerr<<"CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" RSS "<<r.ru_maxrss<<'\n';
    return 0;
}
