// Here: bash code/polar.sh 2812 1000 2 0 5 3 4096
// Angular and variance prices on true joint orders. HEURISTIC sampling.
#define MODEL_LIBRARY
#include "model.cpp"
using Z=mpz_class;
constexpr int NC=4,NP=4,NMOM=6+NP*4;
constexpr I caps[NC]={1,7,127,4095};
constexpr U initial=1ull<<39;
constexpr U small_product=307444891294245705ull;
static Z mod(U a,const Z&e,const Z&p){
    Z x=a;mpz_powm(x.get_mpz_t(),x.get_mpz_t(),e.get_mpz_t(),p.get_mpz_t());return x;
}
struct Prime{
    Z p,D;
    U C,wt;
    double a,b,k,g;
    int flags;
    bool certify(const Draw& x,int h,U c,U mult){
        D=x.n[h];C=c;wt=mult;p=2*c*D+1;
        if(p<=initial||mpz_gcd_ui(nullptr,p.get_mpz_t(),small_product)!=1)return false;
        Z t=mod(3,D,p),v=mod(5,D,p);
        if((t!=1&&t!=p-1)||(v!=1&&v!=p-1))return false;
        flags=(t!=1)*2+(v!=1);
        // Full joint order at every prime factor, followed by p<(D+1)^2.
        for(auto&y:x.loc)if(y.e[h]){
            Z n=D/y.l,u=mod(9,n,p)-1,w=mod(25,n,p)-1;
            if(gcd(p,gcd(u,w))!=1)return false;
        }
        insist(p<(D+1)*(D+1));
        insist(flags==2*(p%3==1)+(p%5==2||p%5==3));
        Z ia=1,ib=1;
        for(auto&y:x.loc)if(y.e[h]){
            int m=missing(p,D,9,y.l,y.e[h]),n=missing(p,D,25,y.l,y.e[h]);
            insist(!min(n,m));
            for(int i=0;i<m;i++)ia*=y.l;
            for(int i=0;i<n;i++)ib*=y.l;
        }
        Z K=ia*ib;
        k=K.get_d();a=D.get_d();g=1;
        if(16*K*K>D){
            Z l=(41*41*41*K*K+D-1)/D,r;
            int exact=mpz_root(r.get_mpz_t(),l.get_mpz_t(),3);
            r+=!exact;g=min(min(ia,ib).get_d(),r.get_d()/16);
        }
        b=min(g,1./(2*c)+sqrt(p.get_d())*(k/a));
        return true;
    }
    double V(double d)const{
        if(d==1)return 0;
        return min({g*g,b*k*d/a+sqrt(p.get_d()*k)*(k/a),p.get_d()*(k/a)*(k/a)*d});
    }
    bool active(int z)const{return __builtin_parity(unsigned(z&flags));}
    double rem()const{return C==1&&k<=31?0:g;}
};
struct Side{
    vector<Prime> list;
    U sample=0,big=0,maxC=0;
    void run(const Draw&x,int h,int cap){
        if(x.n[h]<=300001||mpz_sizeinbase(x.n[h].get_mpz_t(),2)>300)return;
        Prime p;
        auto push=[&](U c,U w){
            sample++;
            if(p.certify(x,h,c,w)){
                list.push_back(p);maxC=max(maxC,c);big+=c>511;
            }
        };
        push(1,1);
        for(int f=1;(1u<<f)<caps[cap];f++){
            U n=U(1)<<(f-1),s=n/min(U(2),n);
            for(U i=0;i<n;i+=s)push((U(1)<<f)+2*(i+(gen()&(s-1)))+1,s);
        }
    }
};
// Enumerate a small projected line modulo m, where m is a prime power <=4096.
struct Residue{
    U code;bool flip;
    Residue(const Prime&z,I l,U m){
        Z a=mod(9,z.D/m,z.p),b=mod(25,z.D/m,z.p);
        flip=mod(25,z.D/l,z.p)==1;
        if(flip)swap(a,b);
        Z t=1;code=0;
        while(code<m&&t!=a){t*=b;t%=z.p;code++;}
        insist(code<m&&t==a);
    }
};
struct PairPrice{
    double d=1,r=1,A=1,lo=1,hi=1;
    int trunc=0;
    void update(const Prime&x,const Prime&y,I l,int j,bool equal,U limit){
        double s=l<=31?4./3.:2.,H=(l-1)/(s*(l-s));
        double full=1;
        U m=1;
        for(int i=0;i<j;i++){full*=l;if(m*l<=limit)m*=l;}
        d*=full;r*=s;
        A*=1+H*j*(l-1.)/(l+1.);
        double known=full,possible=full;
        if(!equal){
            if(m==1){
                known=1;
                if((mod(9,x.D/l,x.p)==1)!=(mod(9,y.D/l,y.p)==1)
                   ||(mod(25,x.D/l,x.p)==1)!=(mod(25,y.D/l,y.p)==1))possible=1;
            }else{
                Residue t(x,l,m),u(y,l,m);
                U g=t.flip!=u.flip?1:gcd(m,max(t.code,u.code)-min(t.code,u.code));
                known=g;if(g<m)possible=g;
            }
            if(known<possible)trunc++;
        }
        lo*=1+H*(known-1);hi*=1+H*(possible-1);
    }
    void fill(const Draw &x,const Prime&u,const Prime&v,bool self,U lim){
        for(auto&t:x.loc)if(!t.top){
            int z=self?t.e[0]:min(t.e[0],t.e[1]);
            if(z)update(u,v,t.l,z,self,lim);
        }
        r/=d;
        A=(A-1)*r;lo=(lo-1)*r;hi=(hi-1)*r;
    }
};
struct Block{
    double sum[NC][NMOM]{};
    double peak[NC]{};
    U samples=0,actual=0,high=0,maxC=0,pairs=0,miss=0;
    void prices(int cap,const Prime&u,const Prime&v,const PairPrice&h,double x){
        double w[NMOM]={};
        w[0]=u.g*v.g;
        w[1]=u.rem()*v.rem();
        w[2]=sqrt(u.V(h.d)*v.V(h.d));
        w[3]=h.r*u.b*v.b;
        w[4]=1;
        w[5]=h.trunc?h.hi-h.lo:0;
        for(int z=0;z<NP;z++){
            int j=6+4*z;
            bool a=u.active(z),b=v.active(z);
            w[j]=h.r*max(double(a),u.b)*max(double(b),v.b);
            if(a&&b){
                w[j+1]=h.A;w[j+2]=h.lo;w[j+3]=h.hi;
            }
        }
        U c=max(u.C,v.C);
        for(int a=0;a<=cap;a++)if(c<=caps[a]){
            for(int j=0;j<NMOM;j++)sum[a][j]+=w[j]*x;
            peak[a]=max(peak[a],w[0]*x);
        }
    }
    void run(const Dist &F,U n,int cap,U limit){
        Draw x;
        for(U i=0;i<n;i++){
            x.sample(F);
            if(x.n[0]<=300001||(F.pair&&x.n[1]<=300001))continue;
            double z=F.tops.back()*exp(-F.power*x.logs);
            Side a,b;
            auto run=[&](Side&s,int j){
                s.run(x,j,cap);samples+=s.sample;actual+=s.list.size();high+=s.big;maxC=max(maxC,s.maxC);
            };
            run(a,0);
            if(a.list.empty())continue;
            if(F.pair)run(b,1);
            for(auto&u:a.list){
                if(!F.pair){
                    PairPrice h;h.fill(x,u,u,true,limit);
                    prices(cap,u,u,h,z*u.wt);pairs++;continue;
                }
                for(auto&v:b.list){
                    if(u.p==v.p)continue;
                    PairPrice h;h.fill(x,u,v,false,limit);
                    prices(cap,u,v,h,z*u.wt*v.wt);pairs++;miss+=h.trunc>0;
                }
            }
        }
    }
    void print(int k,int off,int i,U n,int cap){
        for(int j=0;j<=cap;j++){
            cout<<k<<','<<off<<','<<i<<','<<n<<','<<caps[j]<<','<<samples<<','<<actual
                <<','<<high<<','<<maxC<<','<<pairs<<','<<miss<<','<<peak[j]/n;
            for(double y:sum[j])cout<<','<<y/n;
            cout<<"\n";
        }
    }
};
int main(int argc,char**argv){
    cout<<setprecision(17);
    if(argc==2&&string(argv[1])=="cert"){
        U c;int f;
        while(cin>>c>>f){
            Draw x;x.n[0]=x.n[1]=1;
            for(int t=0;t<f;t++){
                I l;int e;cin>>l>>e;x.push(l,e,0,t==0,log(l));
            }
            Prime u;bool good=u.certify(x,0,c,1);
            if(good)cout<<u.p<<" "<<u.k<<" "<<u.g<<" "<<u.flags<<" "<<u.b<<" "<<u.V(15)<<'\n';
            else cout<<"0\n";
        }
        return 0;
    }
    if(argc==2&&string(argv[1])=="check"){
        Prime x,y;I l,j;U limit;
        while(cin>>x.D>>x.C>>y.D>>y.C>>l>>j>>limit){
            x.p=2*x.D*x.C+1;y.p=2*y.D*y.C+1;
            PairPrice h;
            h.update(x,y,l,j,x.p==y.p,limit);
            cout<<h.d<<' '<<h.r<<' '<<h.A<<' '<<h.lo<<' '<<h.hi<<'\n';
        }
        return 0;
    }
    insist(argc==8);
    U seed=stoull(argv[1]),scale=stoull(argv[2]);
    int batches=stoi(argv[3]),first=stoi(argv[4]),last=stoi(argv[5]),cap=stoi(argv[6]);
    U limit=stoull(argv[7]);
    insist(first>=0&&last<=8&&last>=first&&cap>=0&&cap<NC&&limit<=4096&&limit>=1&&batches>0&&scale>=10);
    I Q=last==8?100000000:last==7?10000000:last==6?1000000:100000;
    vector<I> ps;vector<bool> composite(Q+1);
    for(I l=3;l<=Q;l+=2)if(!composite[l]){
        ps.push_back(l);
        if(l<=Q/l)for(I i=l*l;i<=Q;i+=2*l)composite[i]=true;
    }
    const int sizes[2][9]={{1,4,5,7,3,1,1,1,1},{1,4,7,25,33,20,9,4,2}};
    for(int k=first;k<=last;k++)for(int off=0;off<2;off++){
        Dist f(k,off,ps);
        for(int i=0;i<batches;i++){
            gen.seed(seed+1000*i+2*k+off);
            Block b;U n=scale*sizes[off][k];b.run(f,n,cap,limit);b.print(k,off,i,n,cap);
        }
        cerr<<"band "<<k<<" pair "<<off<<" n "<<scale*sizes[off][k]*batches<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<"\n";
        cout.flush();
    }
}
