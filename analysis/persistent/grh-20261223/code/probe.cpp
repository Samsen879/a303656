// Run here: bash code/probe.sh
// Evidence only. Reference distributions and threshold filters from P-GRH-02.
#define MODEL_LIBRARY
#include "model.cpp"
constexpr int MET=12,ZONE=5,TYPES=4;
constexpr U X1=U(1)<<38;
int which(const Draw& x,int s) {
    int j=win(x.p[s],x.n[s]);
    if(j<0)return -1;
    return j<9?0:x.p[s]<=X1?1:2;
}
// Same line modulo a small prime, by checking all points (1,v).
// Used only when the second coordinate element has full l-part.
bool same_line(const Draw &x,I l){
    mpz_class a[2],b[2],cur[2]={1,1};
    for(int u=0;u<2;u++){
        mpz_class e=x.n[u]/l,base=9;
        mpz_powm(a[u].get_mpz_t(),base.get_mpz_t(),e.get_mpz_t(),x.p[u].get_mpz_t());
        base=25;
        mpz_powm(b[u].get_mpz_t(),base.get_mpz_t(),e.get_mpz_t(),x.p[u].get_mpz_t());
    }
    bool ok=true;
    for(I v=0;v<l;v++){
        ok=ok&&((a[0]==cur[0])==(a[1]==cur[1]));
        for(int u=0;u<2;u++)cur[u]=(cur[u]*b[u])%x.p[u];
    }
    return ok;
}
struct Costs{
    double q[MET]{};
    Costs(const Draw&x,const vector<Loss>&A,const vector<Loss>&B,bool pair,bool checkdirs){
        bool shortaxis;
        double raw=ratio(x,A,B,pair,shortaxis);
        double d=1,i[2]={1,1},j[2]={1,1},v[2]={1,1},agree=1;
        for(size_t m=0;m<x.loc.size();m++){
            auto &f=x.loc[m];int e0=f.e[0],e1=pair?f.e[1]:f.e[0];
            int z=f.top?0:min(e0,e1);
            I l=f.l;d*=powi(l,z);
            Loss a=A[m],b=pair?B[m]:A[m];
            i[0]*=powi(l,a.a);j[0]*=powi(l,a.b);
            i[1]*=powi(l,b.a);j[1]*=powi(l,b.b);
            v[0]*=powi(l,min(z,e0-a.a-a.b));
            v[1]*=powi(l,min(z,e1-b.a-b.b));
            if(!z||!pair)continue;
            int h=z;
            if(a.a!=b.a)h=min(h,min(a.a,b.a));
            if(a.b!=b.b)h=min(h,min(a.b,b.b));
            if(checkdirs&&l<=31&&h>0&&!a.b&&!b.b&&!same_line(x,l))h=0;
            agree/=powi(l,z-h);
        }
        double b[2],var[2],mix[2],tiny[2];
        bool live[2][4];bool plain=true;
        for(int u=0;u<=int(pair);u++){
            double C=x.c[u],D=x.n[u].get_d(),p=x.p[u].get_d();
            double k=i[u]*j[u],m=min(i[u],j[u]),n=D/k,A=C*m,B=C*max(i[u],j[u]);
            double Z=min(A,2.+(D*n>=27000000?2.05:18.)*cbrt(C*C*C*k*k/D));
            double J=min(A,2.+18.*C*cbrt(k));
            b[u]=min(Z/C,.5/C+sqrt(p)/n);
            var[u]=min({b[u]*v[u]/n+k/d,p*v[u]/n/n,Z*J/C/C});
            mix[u]=min(b[u],D/p/d+sqrt(p)*k/D);
            tiny[u]=min(m,sqrt(Z*J)/C);
            if(A*B<=sqrt(C*D)/20)tiny[u]=min(tiny[u],1/sqrt(C));
            if(tiny[u]>1.00000000001)plain=false;
            int s=mpz_fdiv_ui(x.p[u].get_mpz_t(),3)==1;
            int f=mpz_fdiv_ui(x.p[u].get_mpz_t(),5);
            int t=(f==2||f==3);
            for(int e=0;e<4;e++)live[u][e]=((e&1)&&s)^((e&2)&&t);
        }
        int w=int(pair);
        double nn=min(tiny[0]*tiny[w],b[0]*b[w]/d+sqrt(var[0]*var[w]));
        q[0]=raw;q[1]=1;q[2]=plain?0:max(0.,raw-1.);
        q[3]=shortaxis?raw:0;
        q[4]=min(raw,max({agree,nn,pair?mix[0]:0.,pair?mix[w]:0.}));
        for(int e=0;e<4;e++){
            double y=nn;
            if(live[0][e]&&live[w][e])y=max(y,agree);
            if(pair&&live[0][e])y=max(y,mix[w]);
            if(pair&&live[w][e])y=max(y,mix[0]);
            q[5+e]=min(raw,y);
        }
        q[9]=agree;q[10]=plain?0:raw;q[11]=raw*(x.c[0]==1&&x.c[w]==1);
        for(auto z:q)insist(isfinite(z)&&z>=0);
    }
};
struct Observed{
    Stat cells[TYPES][ZONE][MET]{};
    void add(int t,int b,double base,const Costs& f){
        for(int h=0;h<MET;h++)cells[t][b][h].add(base*f.q[h]);
    }
    void run(const Dist& F,U reps,const vector<I>& ps){
        Draw x;
        vector<Loss> r[2],y[2];
        for(U rep=0;rep<reps;rep++){
            x.sample(F);
            int i=which(x,0),j=F.pair?which(x,1):i;
            if(i<0||j<0||(F.pair&&x.p[0]==x.p[1]))continue;
            int cat=(max(i,j)<2?i+j:3+(min(i,j)==2));
            double base=F.tops.back()*exp(-F.power*x.logs)*x.z*PI2*(F.pair?PI2:1.);
            bool prime=true;
            double prob=1;
            for(int u=0;u<=int(F.pair);u++){
                for(I l:ps){
                    if(l>211)break;
                    if(mpz_divisible_ui_p(x.p[u].get_mpz_t(),l)){prob=0;break;}
                    prob*=l/(l-1.);
                }
                if(prob==0)break;
                prob*=2./log(x.p[u].get_d());
                prime=prime&&mpz_probab_prime_p(x.p[u].get_mpz_t(),20)!=0;
            }
            if(prob==0)continue;
            for(int d=0;d<2;d++){
                r[d].clear();
                for(auto&t:x.loc)r[d].push_back(simulated(t.l,t.e[d]));
            }
            add(0,cat,base*prob,Costs(x,r[0],r[1],F.pair,false));
            if(!prime)continue;
            bool good[2]={};double mul[2]={1,1};
            for(int d=0;d<=int(F.pair);d++)if(x.c[d]<=7){
                good[d]=actual(x,d,y[d]);
                if(good[d]){
                    mul[d]=double(x.c[d])*x.c[d];
                    for(auto&t:x.loc)if(t.e[d])mul[d]/=1-1./t.l/t.l;
                }
            }
            for(int t=1;t<TYPES;t++){
                U bound=t==1?1:7;
                bool a=x.c[0]<=bound,o=F.pair&&x.c[1]<=bound;
                if((a&&!good[0])||(o&&!good[1]))continue;
                if(t==3&&(!a||(F.pair&&!o)))continue;
                double v=base*(a?mul[0]:1)*(o?mul[1]:1);
                add(t,cat,v,Costs(x,a?y[0]:r[0],o?y[1]:r[1],F.pair,a&&o));
            }
        }
    }
    void print(int id,int k,bool off,U reps){
        for(int t=0;t<TYPES;t++)for(int z=0;z<ZONE;z++)for(int m=0;m<MET;m++){
            auto &r=cells[t][z][m];
            if(r.hits)cout<<"row,"<<id<<","<<k<<","<<off<<","<<t<<","<<z<<","<<m<<","<<r.hits<<","<<r.sum/reps<<","<<r.sq/reps/reps<<","<<r.largest/reps<<"\n";
        }
    }
};
int main(int argc,char**argv){
    if(argc!=7)throw invalid_argument("seed batches scale k0 k1 batchoffset");
    U seed=stoull(argv[1]);int batches=stoi(argv[2]),scale=stoi(argv[3]),k0=stoi(argv[4]),k1=stoi(argv[5]),bo=stoi(argv[6]);
    insist(k0>=0&&k0<=k1&&k1<=8&&scale>0&&batches>0);
    I Q=k1>7?100000000:k1>6?10000000:k1>5?1000000:100000;
    vector<bool> comp(Q+1);vector<I> ps;
    for(I p=3;p<=Q;p+=2)if(!comp[p]){
        ps.push_back(p);
        if(p<=Q/p)for(I i=p*p;i<=Q;i+=2*p)comp[i]=true;
    }
    cout<<setprecision(17);
    // scale is number of samples per unit per batch
    const int sizes[2][9]={{1,6,8,12,6,2,1,1,1},{1,7,15,50,40,19,6,2,1}};
    for(int k=k0;k<=k1;k++)for(int off=0;off<2;off++){
        Dist dist(k,off,ps);
        for(int b=bo;b<bo+batches;b++){
            U n=U(scale)*sizes[off][k];
            U s=seed+U(b)*1000+2*k+off;
            gen.seed(s);
            cout<<"run,"<<b<<","<<k<<","<<off<<","<<n<<","<<s<<","<<dist.power<<","<<dist.tops.back()<<"\n";
            Observed B;B.run(dist,n,ps);B.print(b,k,off,n);
        }
        cerr<<"band "<<k<<" pair "<<off<<" N "<<U(scale)*sizes[off][k]*batches<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
        cout.flush();
    }
}
