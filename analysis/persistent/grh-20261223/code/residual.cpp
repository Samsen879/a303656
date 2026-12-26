// Here: bash code/residual.sh. HEURISTIC only.
#define MODEL_LIBRARY
#include "model.cpp"
constexpr U LIMIT=U(1)<<38;
constexpr int MCOUNT=4, NREF=3, SLOTS=5;
constexpr double Z9=PI2-1.-1./9-1./25-1./49;
static U larger(){
    while(true){
        U m=U(4/uni())+1,c=m*2-1;
        if(uni()<=4.*m*(m-1.)/c/c)return c;
    }
}
static double gamma16(const Draw&x,int h,const vector<Loss>&L){
    double a=1,b=1;
    for(size_t i=0;i<x.loc.size();i++){
        a*=powi(x.loc[i].l,L[i].a);b*=powi(x.loc[i].l,L[i].b);
    }
    double k=a*b,r=k*k/x.n[h].get_d();
    return r<=.0625?1:min(min(a,b),ceil(41*cbrt(r))/16);
}
struct Side {
    // model 0 actual C<=7, 1 actual C=1, 2 C<=7 only, 3 double the residual
    double a[MCOUNT]{},diag[MCOUNT]{},b[NREF]{},w[SLOTS][MCOUNT]{};
    mpz_class values[SLOTS];
    bool use[SLOTS]{};
    void add(Draw&x,int h,const vector<I>&ps){
        const auto &D=x.n[h];
        if(D<=300001||mpz_sizeinbase(D.get_mpz_t(),2)>300)return;
        double G=1,J=1,L=1.320323631693739;
        U C[SLOTS]={1,3,5,7,larger()};
        for(auto&t:x.loc)if(t.e[h]){
            double l=t.l;
            G*=1-1/(l*l);J*=l/(l-1);L*=(l-1)/(l-2);
        }
        vector<Loss> fake,measured;
        for(int j=0;j<SLOTS;j++){
            U c=C[j];x.c[h]=c;
            auto&p=x.p[h];p=D*(2*c)+1;
            if(p<=LIMIT)continue;
            double f=J,l=L;
            auto append=[&](U v){
                if(mpz_divisible_ui_p(D.get_mpz_t(),v))return;
                f*=double(v)/(v-1);
                l*=double(v-1)/(v-2);
            };
            U rem=c;
            for(U d=3;d<=rem/d;d+=2)if(rem%d==0){
                append(d);
                do{rem/=d;}while(rem%d==0);
            }
            if(rem>1)append(rem);
            fake.clear();
            for(auto&t:x.loc)fake.push_back(simulated(t.l,t.e[h]));
            double gf=gamma16(x,h,fake);
            double z=G*(j==4?Z9:1./c/c);
            double y=z/log(p.get_d());
            b[0]+=f*y;b[1]+=l*y;b[2]+=l*y*gf;
            bool ok=true;
            for(unsigned d:ps){
                if(d>47)break;
                if(mpz_divisible_ui_p(p.get_mpz_t(),d)){ok=false;break;}
            }
            if(!ok||!mpz_probab_prime_p(p.get_mpz_t(),20))continue;
            values[j]=p;use[j]=true;
            bool good=j<4&&actual(x,h,measured);
            double g=good?gamma16(x,h,measured):1;
            for(int m=0;m<MCOUNT;m++){
                bool actual_slot=(m==1?j==0:j<4);
                double prob=actual_slot?double(good):(m==2?0:m==3?2*z:z);
                double price=actual_slot?g:gf;
                a[m]+=(w[j][m]=prob*price);diag[m]+=w[j][m]*price;
            }
        }
        insist(b[0]<=b[1]&&b[1]<=b[2]);
    }
};
struct Track {
    Stat A[MCOUNT],over[MCOUNT],mix[MCOUNT][NREF],B[NREF];
    void run(Dist&dist,U reps,const vector<I>&ps){
        Draw x;
        for(U i=0;i<reps;i++){
            x.sample(dist);
            if(x.n[0]<=300001||(dist.pair&&x.n[1]<=300001))continue;
            double base=dist.tops.back()*exp(-dist.power*x.logs);
            Side u,v;u.add(x,0,ps);
            if(!dist.pair){
                for(int m=0;m<MCOUNT;m++)A[m].add(base*u.diag[m]);
                continue;
            }
            v.add(x,1,ps);
            for(int t=0;t<NREF;t++)B[t].add(base*u.b[t]*v.b[t]);
            double same[MCOUNT]{};
            bool collision=false;
            for(int j=0;j<SLOTS;j++)if(u.use[j])for(int k=0;k<SLOTS;k++)
                if(v.use[k]&&u.values[j]==v.values[k]){
                    collision=true;
                    for(int m=0;m<MCOUNT;m++){
                        double z=u.w[j][m]*v.w[k][m];
                        if(x.n[0]!=x.n[1])over[m].add(base*z);
                        same[m]+=z;
                    }
                }
            for(int m=0;m<MCOUNT;m++){
                double raw=u.a[m]*v.a[m];
                if(collision)raw=max(0.,raw-same[m]);
                A[m].add(base*raw);
                for(int t=0;t<NREF;t++)
                    mix[m][t].add(base*.5*(u.b[t]*v.a[m]+v.b[t]*u.a[m]));
            }
        }
    }
    void print(int band,int off,int batch,U n){
        auto out=[&](int m,int t,const Stat& a){
            cout<<band<<","<<off<<","<<batch<<","<<n<<","<<m<<","<<t<<","
                <<a.hits<<","<<a.sum/n<<","<<a.sq/n/n<<","<<a.largest/n<<"\n";
        };
        for(int t=0;t<NREF;t++)out(-1,t,B[t]);
        for(int m=0;m<MCOUNT;m++){
            out(m,-1,A[m]);out(m,-2,over[m]);
            for(int t=0;t<NREF;t++)out(m,t,mix[m][t]);
        }
    }
};
int main(int argc,char**argv){
    if(argc!=5)throw invalid_argument("seed scale batches last");
    U seed=stoull(argv[1]),scale=stoull(argv[2]);int batches=stoi(argv[3]),last=stoi(argv[4]);
    insist(0<=last&&last<=8&&scale>=100&&batches>=1);
    I Q=last==8?100000000:last==7?10000000:1000000;
    vector<I> ps;vector<bool> composite(Q+1);
    for(I l=3;l<=Q;l+=2)if(!composite[l]){
        ps.push_back(l);
        if(l<=Q/l)for(I i=l*l;i<=Q;i+=2*l)composite[i]=true;
    }
    const int sizes[2][9]={{1,4,5,7,3,1,1,1,1},{1,4,7,25,33,20,9,4,2}};
    cout<<setprecision(17);
    for(int k=0;k<=last;k++)for(int off=0;off<=1;off++){
        Dist f(k,off,ps);
        U n=sizes[off][k]*scale;
        for(int i=0;i<batches;i++){
            gen.seed(seed+1000*i+2*k+off);
            Track a;a.run(f,n,ps);a.print(k,off,i,n);
        }
        cerr<<"band "<<k<<" pair "<<off<<" n "<<n*batches<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<"\n";
        cout.flush();
    }
}
