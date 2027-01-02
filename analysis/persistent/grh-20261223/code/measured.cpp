// Here: bash code/measured.sh 1227 200 2 0 6
// HEURISTIC moment estimates, but only unconditional order and primality tests.
#define MODEL_LIBRARY
#include "model.cpp"
using Z=mpz_class;
constexpr int MAXB=12,ND=24,NC=6,NJ=2;
constexpr int endk[NC]={1,3,5,7,9,12};
constexpr U cutoff=U(1)<<38;
static U sieveprod=1;
Z powmod(U a,const Z&e,const Z&n){
    Z y;
    mpz_set_ui(y.get_mpz_t(),a);
    mpz_powm(y.get_mpz_t(),y.get_mpz_t(),e.get_mpz_t(),n.get_mpz_t());
    return y;
}
// Return 16 Gamma. A positive return certifies p=2CD+1 prime.
static Z grade(const Z& D,const Z& ia,const Z&ib){
    if(ia==1||ib==1)return 16;
    Z k=ia*ib,z=k*k;
    if(16*z<=D)return 16;
    Z y=(41*41*41*z+D-1)/D,t;
    int exact=mpz_root(t.get_mpz_t(),y.get_mpz_t(),3);
    t+=!exact;
    Z upper=16*min(ia,ib);
    return min(t,upper);
}
static Z certify(const Draw&x,int h,const Z&p){
    const Z&D=x.n[h];
    if(mpz_gcd_ui(nullptr,p.get_mpz_t(),sieveprod)!=1)return 0;
    Z a=powmod(3,D,p);
    if(a!=1&&a!=p-1)return 0;
    a=powmod(5,D,p);
    if(a!=1&&a!=p-1)return 0;
    // Every prime divisor of p has joint order D, not just their lcm.
    for(auto&t:x.loc)if(t.e[h]){
        Z n=D/t.l,s=powmod(9,n,p)-1,u=powmod(25,n,p)-1;
        if(gcd(p,gcd(s,u))!=1)return 0;
    }
    insist(p<(D+1)*(D+1));
    Z ia=1,ib=1;
    for(auto&t:x.loc)if(t.e[h]){
        int e=t.e[h],u=missing(p,D,9,t.l,e),v=missing(p,D,25,t.l,e);
        insist(!min(u,v));
        for(int i=0;i<u;i++)ia*=t.l;
        for(int i=0;i<v;i++)ib*=t.l;
    }
    return grade(D,ia,ib);
}
#ifndef RANGE_PROBE
static Z reference(const Draw&x,int h){
    Z ia=1,ib=1;
    for(auto&t:x.loc)if(t.e[h]){
        Loss l=simulated(t.l,t.e[h]);
        for(int i=0;i<l.a;i++)ia*=t.l;
        for(int i=0;i<l.b;i++)ib*=t.l;
    }
    return grade(x.n[h],ia,ib);
}
struct Totals{
    U sampled[NC]{},actual[NC]{},big[NC]{},maxc[NC]{};
    void add(int i,U c,double gamma){
        sampled[i]++;
        if(gamma>0){actual[i]++;big[i]+=gamma>1;maxc[i]=max(maxc[i],c);}
    }
};
struct Side{
    struct Slot{U c;int k,lo;double mass;};
    Slot used[ND];
    int n=0;
    double val[NJ][NC]{},diag[NJ][NC]{},model[NJ][NC]{};
    void run(Draw&x,int h,Totals&out){
        const Z&D=x.n[h];if(D<=300001||mpz_sizeinbase(D.get_mpz_t(),2)>300)return;
        double f=1.320323631693739;
        for(auto&t:x.loc)if(t.e[h]){
            double p=t.l;f*=(1-1/(p*p))*(p-1)/(p-2);
        }
        auto one=[&](U c,U mult,int k){
            Z p=D*(2*c)+1;
            if(p<=cutoff)return;
            int lo=int(p<=2*cutoff);
            double price=certify(x,h,p).get_d()/16.;
            out.add(k,c,price);
            if(price>0){insist(n<ND);used[n++]={c,k,lo,mult*price};}
            U m=c;
            double w=f;
            auto append=[&](U t){
                if(!mpz_divisible_ui_p(D.get_mpz_t(),t))w*=double(t-1)/(t-2);
            };
            for(U t=3;t<=m/t;t+=2)if(m%t==0){
                append(t);do{m/=t;}while(m%t==0);
            }
            if(m>1)append(m);
            double gamma=reference(x,h).get_d()/16.;
            double center=gamma*(w*mult)/(c*c*log(p.get_d()));
            for(int j=0;j<NJ-lo;j++)for(int i=k;i<NC;i++){
                val[j][i]+=price*mult;diag[j][i]+=price*price*mult;model[j][i]+=center;
            }
        };
        one(1,1,0);
        for(int e=1,k=1;e<MAXB;e++){
            while(endk[k]<=e)k++;
            U count=U(1)<<(e-1);
            U nsel=min<U>(count,2);
            // No replacement. One uniform odd in each half of a dyadic stratum.
            U s=count/nsel;
            for(U i=0;i<nsel;i++)one((U(1)<<e)+2*(i*s+(gen()&(s-1)))+1,s,k);
        }
    }
};
struct Row{
    Stat ac,model,mix,remove;
    double z=0,sq=0,peak=0;
    void moment(double a,double b,double t,double r=0){
        ac.add(a);model.add(b);mix.add(t);remove.add(r);
        double y=a+b*.996*.996-2*.996*t;
        z+=y;sq+=y*y;peak=max(peak,abs(y));
    }
};
struct Experiment{
    Totals cnt;
    Row row[NJ][NC];
    void run(const Dist&f,U n){
        Draw x;
        for(U l=0;l<n;l++){
            x.sample(f);
            if(x.n[0]<=300001||(f.pair&&x.n[1]<=300001))continue;
            double weight=f.tops.back()*exp(-f.power*x.logs);
            Side a,b;a.run(x,0,cnt);
            if(!f.pair){
                for(int j=0;j<NJ;j++)for(int k=0;k<NC;k++)
                    row[j][k].moment(weight*a.diag[j][k],0,0);
                continue;
            }
            b.run(x,1,cnt);
            double del[NJ][NC]{};
            if(x.n[0]==x.n[1])
                for(int i=0;i<a.n;i++)for(int v=0;v<b.n;v++){
                    auto&u=a.used[i];auto&w=b.used[v];
                    if(u.c!=w.c)continue;
                    insist(u.k==w.k&&u.lo==w.lo);
                    for(int j=0;j<NJ-u.lo;j++)for(int k=u.k;k<NC;k++)
                        del[j][k]+=u.mass*w.mass;
                }
            for(int j=0;j<NJ;j++)for(int k=0;k<NC;k++){
                double t=a.val[j][k]*b.val[j][k]-del[j][k];
                insist(t>=-1e-20);
                row[j][k].moment(weight*max(0.,t),weight*a.model[j][k]*b.model[j][k],
                    .5*weight*(a.val[j][k]*b.model[j][k]+a.model[j][k]*b.val[j][k]),
                    weight*del[j][k]);
            }
        }
    }
    void print(int band,int off,int batch,U n){
        for(int j=0;j<NJ;j++)for(int k=0;k<NC;k++){
            auto&r=row[j][k];
            cout<<band<<','<<off<<','<<batch<<','<<n<<','<<38+j<<','<<endk[k]
                <<','<<cnt.sampled[k]<<','<<cnt.actual[k]<<','<<cnt.big[k]<<','<<cnt.maxc[k]
                <<','<<r.ac.hits<<','<<r.ac.sum/n<<','<<r.model.sum/n<<','<<r.mix.sum/n
                <<','<<r.remove.sum/n<<','<<r.z/n<<','<<r.sq/n/n<<','<<r.peak/n<<"\n";
        }
    }
};
int main(int argc,char**argv){
    if(argc==2&&string(argv[1])=="check"){
        for(U p:{3,5,7,11,13,17,19,23,29,31,37,41,43,47})sieveprod*=p;
        U n,c;
        while(cin>>n>>c){
            Draw x;x.n[0]=x.n[1]=1;
            for(U i=0;i<n;i++){
                I l;int e;cin>>l>>e;x.push(l,e,0,i==0,log(l));
            }
            Z D=x.n[0],p=2*c*D+1;insist(D>300001&&2*c<D);
            cout<<D<<","<<c<<","<<p<<","<<certify(x,0,p)<<"\n";
        }
        return 0;
    }
    if(argc!=6)throw invalid_argument("seed scale batches first last");
    U seed=stoull(argv[1]),scale=stoull(argv[2]);int batches=stoi(argv[3]),first=stoi(argv[4]),last=stoi(argv[5]);
    insist(0<=first&&first<=last&&last<=8&&scale>=100&&batches>=1);
    I Q=last==8?100000000:last==7?10000000:1000000;
    vector<I> ps;vector<bool> composite(Q+1);
    for(I l=3;l<=Q;l+=2)if(!composite[l]){
        ps.push_back(l);
        if(l<=Q/l)for(I i=l*l;i<=Q;i+=2*l)composite[i]=true;
        if(l<=47){
            insist(sieveprod<UINT64_MAX/l);sieveprod*=l;
        }
    }
    insist(sieveprod==307444891294245705ull);
    const int sizes[2][9]={{1,4,5,7,3,1,1,1,1},{1,4,7,25,33,20,9,4,2}};
    cout<<setprecision(17);
    for(int k=first;k<=last;k++)for(int off=0;off<=1;off++){
        Dist f(k,off,ps);
        U n=sizes[off][k]*scale;
        for(int i=0;i<batches;i++){
            gen.seed(seed+1000*i+2*k+off);
            Experiment a;a.run(f,n);a.print(k,off,i,n);
        }
        cerr<<"band "<<k<<" pair "<<off<<" n "<<n*batches<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<"\n";
        cout.flush();
    }
}
#endif
