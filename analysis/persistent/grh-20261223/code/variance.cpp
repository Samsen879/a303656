// Replay here: bash code/variance.sh
// Heuristic only, for the second moment of smooth-divisor discrepancies.
#define MODEL_LIBRARY
#include "model.cpp"
constexpr int NC=5, NT=5;
constexpr double rem=PI2-1.-1./9-1./25-1./49;
constexpr U edge=U(1)<<38;
constexpr U threshold=U(1)<<37;
constexpr int cap=300;
static U extra(){
    for(;;){
        U m=U(4/uni())+1,c=2*m-1;
        if(uni()<=4.*m*(m-1.)/c/c)return c;
    }
}
double factor(const Draw &x,int side,const vector<Loss>& losses){
    double i=1,j=1;
    for(size_t a=0;a<x.loc.size();a++){
        auto t=x.loc[a];
        i*=powi(t.l,losses[a].a);j*=powi(t.l,losses[a].b);
    }
    double K=i*j,C=x.c[side],D=x.n[side].get_d(),A=C*min(i,j),n=D/K;
    double y=K/sqrt(D);
    if(A==C||y<=.25)return 1;
    double Z=min(A,2.+(D*n>=27000000?2.05:18.)*C*cbrt(y*y));
    double J=min(A,2.+18.*C*cbrt(K));
    double b=min({Z/C,.5/C+sqrt(2*C*D+1)/n,1/n+max(2.08*cbrt(y*y),2./C)});
    double v=max({b*b,b+y*y,4.327*y*sqrt(b),.327*y*sqrt(b)+8*b/(9*C)});
    double a=max(1.,sqrt(min(v,Z*J/(C*C))));
    insist(isfinite(a)&&a<=min(i,j)*1.000001);
    return a;
}
struct Panel {
    // 0: price one, 1: actual C=1, 2: actual C<=7, 3: just C<=7, 4: doubled residual density
    double w[NT][NC]{},sum[NT]{},diag[NT]{};
    U c[NC]={1,3,5,7,0};
    bool ref=false;
    void build(Draw &x,int side,const vector<I>&ps){
        auto &n=x.n[side],&p=x.p[side];
        if(n<=300001||mpz_sizeinbase(n.get_mpz_t(),2)>cap)return;
        ref=n>=threshold;
        double z=1;
        for(auto&t:x.loc)if(t.e[side])z*=1-1./t.l/t.l;
        c[4]=extra();
        vector<Loss> actuals,fakes;
        for(int j=0;j<NC;j++){
            x.c[side]=c[j];p=n*(2*c[j])+1;
            if(p<=edge)continue;
            bool prime=true;
            for(auto v:ps){
                if(v>47)break;
                if(mpz_divisible_ui_p(p.get_mpz_t(),v)){prime=false;break;}
            }
            if(!prime||mpz_probab_prime_p(p.get_mpz_t(),20)==0)continue;
            bool good=(j<4&&actual(x,side,actuals));
            double g=good?factor(x,side,actuals):1;
            double em=(j==4?rem:1./c[j]/c[j])*z,gf=1;
            if(j>0){
                fakes.clear();
                for(auto&t:x.loc)fakes.push_back(simulated(t.l,t.e[side]));
                gf=factor(x,side,fakes);
            }
            for(int m=0;m<NT;m++){
                bool real=(m==1?j==0:j<4);
                double prob=real?double(good):(m==3?0:m==4?2*em:em);
                double price=m==0?1:(real?g:gf);
                w[m][j]=prob*price;
                sum[m]+=w[m][j];diag[m]+=w[m][j]*price;
            }
        }
    }
};
struct Estimate{
    Stat cells[NT][3]{};
    void run(const Dist&f,U reps,const vector<I>&ps){
        Draw x;
        for(U i=0;i<reps;i++){
            x.sample(f);
            if(x.n[0]<=300001||(f.pair&&x.n[1]<=300001))continue;
            double base=f.tops.back()*exp(-f.power*x.logs);
            Panel a,b;a.build(x,0,ps);
            if(f.pair)b.build(x,1,ps);
            for(int m=0;m<NT;m++){
                if(!f.pair){
                    cells[m][2].add(base*a.diag[m]);
                    continue;
                }
                double raw=a.sum[m]*b.sum[m];
                if(x.n[0]==x.n[1]){
                    raw=0;
                    for(int z=0;z<NC;z++)for(int u=0;u<NC;u++)if(a.c[z]!=b.c[u])
                        raw+=a.w[m][z]*b.w[m][u];
                }
                cells[m][0].add(base*a.ref*b.ref);
                cells[m][1].add(.5*base*(a.ref*b.sum[m]+b.ref*a.sum[m]));
                cells[m][2].add(base*raw);
            }
        }
    }
    void print(int id,int k,int o,U n){
        for(int m=0;m<NT;m++)for(int j=0;j<3;j++){
            auto &a=cells[m][j];
            cout<<id<<","<<k<<","<<o<<","<<n<<","<<m<<","<<j<<","<<a.hits<<","<<a.sum/n<<","<<a.sq/n/n<<","<<a.largest/n<<"\n";
        }
    }
};
int main(int argc,char**argv){
    if(argc!=7)throw invalid_argument("seed batches scale first_k last_k batchoffset");
    U seed=stoull(argv[1]);int batches=stoi(argv[2]),scale=stoi(argv[3]),k0=stoi(argv[4]),k1=stoi(argv[5]),bo=stoi(argv[6]);
    insist(k0>=0&&k0<=k1&&k1<=8&&scale>0&&batches>0);
    I Q=k1>7?100000000:k1>6?10000000:k1>5?1000000:100000;
    vector<bool> comp(Q+1);vector<I> ps;
    for(I p=3;p<=Q;p+=2)if(!comp[p]){
        ps.push_back(p);
        if(p<=Q/p)for(I i=p*p;i<=Q;i+=2*p)comp[i]=true;
    }
    cout<<setprecision(17);
    const int sizes[2][9]={{1,4,5,7,3,1,1,1,1},{1,4,7,25,33,20,9,4,2}};
    for(int k=k0;k<=k1;k++)for(int off=0;off<2;off++){
        Dist dist(k,off,ps);
        for(int b=bo;b<bo+batches;b++){
            U n=U(scale)*sizes[off][k];
            gen.seed(seed+U(b)*1000+2*k+off);
            Estimate B;B.run(dist,n,ps);B.print(b,k,off,n);
        }
        cerr<<"band "<<k<<" pair "<<off<<" N "<<U(scale)*sizes[off][k]*batches<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
        cout.flush();
    }
}
