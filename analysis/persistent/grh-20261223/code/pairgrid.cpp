// HEURISTIC. Here: bash code/pairgrid.sh 3094132 200 2 0 8
// Reuse the exact draw, prime/order certificate and C-stratification of rangeprobe.
#define DIAGPROBE
#include "rangeprobe.cpp"
using R=long double;
R number(const Z&x){return x.get_d();}
Z gcdz(const Z&a,const Z&b){return gcd(a,b);}
struct Axis{
    Z p,D,ia,ib,h,g,n;
    U C;
    int flags;
    R gamma;
    bool zero(int c)const{return __builtin_parity(unsigned(flags&c));}
    void finish(){
        h=D/ia;g=D/ib;n=gcdz(h,g);
        insist(h*g==n*D&&p==2*C*D+1&&n*ia*ib==D);
        flags=2*(p%3==1)+(p%5==2||p%5==3);
    }
    void fill(const Draw&x,int i,const Hit&z){
        C=z.c;D=x.n[i];p=2*C*D+1;ia=1;ib=1;gamma=z.value;
        for(auto&t:x.loc)if(t.e[i]){
            int m=missing(p,D,9,t.l,t.e[i]),r=missing(p,D,25,t.l,t.e[i]);
            for(int l=0;l<m;++l)ia*=t.l;
            for(int l=0;l<r;++l)ib*=t.l;
        }
        finish();
        insist(number(grade(D,ia,ib))==16*gamma);
    }
};
struct Dir{
    bool flip;U code;
    Dir(const Axis&a,I l,U m){
        Z x=powmod(9,a.D/m,a.p),y=powmod(25,a.D/m,a.p);
        flip=a.ib%l==0;
        if(flip)swap(x,y);
        Z r=1;code=0;
        while(r!=x&&code<m){r*=y;r%=a.p;++code;}
        insist(r==x&&code<m);
    }
};
int ord(Z x,I l,int bound){
    int v=0;while(v<bound&&x%l==0){x/=l;++v;}return v;
}
struct Match{
    Z e=1,lo=1,hi=1,loclo=1,lochi=1;
    void push(const Axis&a,const Axis&b,I l,int j,bool self){
        int x=ord(a.ia,l,j),y=ord(a.ib,l,j),u=ord(b.ia,l,j),v=ord(b.ib,l,j);
        int r=j,s=j;
        if(!self){
            if(x==u&&y==v)r=x+y;
            else r=s=min(x==u?j:min(x,u),y==v?j:min(y,v));
        }
        Z power=1;
        U m=1;
        for(int i=0;i<j;i++){
            power*=l;
            if(i<r)lo*=l;
            if(i<s)hi*=l;
            if(m*l<=4096)m*=l;
        }
        e*=power;
        if(r==s||m==1){
            for(int i=0;i<s;i++)lochi*=l;
            for(int i=0;i<r;i++)loclo*=l;
        }else{
            Dir d(a,l,m),f(b,l,m);
            U w=d.flip!=f.flip?1:gcd(m,max(d.code,f.code)-min(d.code,f.code));
            if(w<m)lochi*=w;
            else lochi*=power;
            Z lower=1;
            for(int i=0;i<r;i++)lower*=l;
            loclo*=max(lower,Z(w));
        }
    }
    void fill(const Draw&x,const Axis&a,const Axis&b,bool self){
        for(auto&t:x.loc)if(!t.top){
            int v=self?t.e[0]:min(t.e[0],t.e[1]);
            if(v)push(a,b,t.l,v,self);
        }
        insist(e%hi==0&&hi%lochi==0&&lochi%loclo==0&&loclo%lo==0);
    }
};
struct Common{
    Z u,v,L;
    Common(const Axis&a,const Axis&b,const Match&z){
        u=gcdz(z.e,gcdz(a.h,b.h));v=gcdz(z.e,gcdz(a.g,b.g));L=u*v;
    }
};
struct End{
    Z w;
    R n,E,B,S,V,rho,lambda,m,res,top,z,sup,one,C;
    bool active;
    End(const Axis&a,const Common&r,const Match&d,int c){
        Z H=a.h/r.u,G=a.g/r.v,T=gcdz(H,G);
        Z e=d.e;
        active=a.zero(c);n=number(a.n);C=a.C;
        R p=number(a.p),L=number(r.L),g=a.gamma;
        lambda=sqrtl(p)/n;
        m=min(g,1/(2*C)+lambda);
        R ml=max(0.L,1/(2*C)-lambda);
        if(a.C==1&&a.n==a.D){
            m=(p+1-4*active)/(4*n);
            ml=(p-3)/(4*n);
        }
        E=n*m;
        Z Y=((H-1)*(G-1)-(T-1)*(T-1))/2+(T*T-1)/4-int(active)*(T-1);
        insist(Y>=0);
        Y-=Y%2;
        B=number(Y);
        S=L*(E+B)/(n*n);
        R a0=clamp(L/2,n*ml,E);
        R var=(L*B+a0*(L-a0))/(n*n);
        if(a.C==1&&a.n==a.D){
            // The second central moment is tiny compared to either square.
            // At the clamped vertex, 2E_0 is integral in this case.
            Z z1=(a.p-3)/2,z2=(a.p+1)/2-2*int(active);
            Z y=clamp(r.L,z1,z2);
            Z num=4*r.L*Y+y*(2*r.L-y);
            insist(num>=0);
            var=number(num)/(4*n*n);
        }
        insist(var>=0);
        V=min((L-1)*lambda*lambda,var);
        sup=number(a.D)/number(max(H,G));
        Z J=a.h/gcdz(a.h,e),K=a.g/gcdz(a.g,e);
        Z t=a.D/(e*max(J,K));
        z=min(1.L,number(t)/g);
        w=gcdz(r.u*a.ia,r.v*a.ib);
        insist(r.L%w==0&&e%w==0);
        one=number(a.D)/p;
        rho=sqrtl(S);
        res=max(0.L,sqrtl(p)-1)/(p-1);
        top=sqrtl(V);
    }
    R mixed(const End&zero,R lo)const{
        R h=number(zero.w);
        R jac=m+(h-1)*lambda-(lo-1)*res;
        return min({h*m,jac,one+h*lambda,m+sqrtl(h-1)*top,sup});
    }
};
constexpr int NORM=18;
using Fee=array<R,NORM>;
Fee bill(const Axis&a,const Axis&b,const Match&d,bool self){
    Common r(a,b,d);
    Fee out{};
    R e=number(d.e),L=number(r.L);
    out[0]=a.gamma*b.gamma;
    for(int c=0;c<4;c++){
        End x(a,r,d,c),y(b,r,d,c);
        out[1]=out[0]*min(x.z,y.z);
        R ww=min({x.rho*y.rho,x.m*y.m+x.top*y.top,x.m*y.sup,y.m*x.sup});
        R iww=min(ww,L*(min(x.E,y.E)+(x.B+y.B)/2)/(x.n*y.n));
        auto value=[&](R lo,R hi,R cover){
            R y0=self||!y.active?0.L:x.mixed(y,lo);
            R x0=self||!x.active?0.L:y.mixed(x,lo);
            R z0=x.active&&y.active?hi:0.L;
            return min(out[1],max({cover,y0,x0,z0})/e);
        };
        out[2+c]=value(1,e,iww);
        out[6+c]=value(number(d.lo),number(d.hi),iww);
        out[10+c]=value(number(d.loclo),number(d.lochi),iww);
        out[14+c]=value(number(d.loclo),number(d.lochi),ww);
        insist(0<out[10+c]&&out[10+c]<=out[6+c]&&out[6+c]<=out[2+c]
            &&out[10+c]<=out[14+c]&&out[2+c]<=out[1]&&out[1]<=out[0]);
    }
    return out;
}
struct Grid:Collect{
    // C<=1,31,511,4095. Left bounds 2^41,2^43,9*2^40. Upper bound 2^256.
    Fee sums[3][NCUT]{};
    U used[3][NCUT]{},profile=0,local=0,loose=0;
    void push(const Draw&x,const Hit&a,const Hit&b,bool pair,R w){
        add(a,b,pair,w);
        if(min(a.bin,b.bin)<2||max(a.bin,b.bin)>7)return;
        Axis A,B;A.fill(x,0,a);
        if(pair)B.fill(x,1,b);else B=A;
        Match d;d.fill(x,A,B,!pair);auto f=bill(A,B,d,!pair);
        profile+=d.hi!=d.e;local+=d.lochi!=d.hi;loose+=d.lochi!=d.loclo;
        Z p=min(A.p,B.p);
        int high=(p>(U(1)<<43))+(p>(U(9)<<40));
        for(int j=0;j<=high;++j)for(int k=max(a.step,b.step);k<NCUT;k++){
            used[j][k]++;
            for(int z=0;z<NORM;z++)
                sums[j][k][z]+=w*f[z]*a.m*(pair?b.m:1);
        }
    }
    void rungrid(const Dist&f,U n,ostream&proof){
        Draw x;Hit a[NSLOT],b[NSLOT];
        for(U i=0;i<n;i++){
            x.sample(f);
            if(x.n[0]<=300001||(f.pair&&x.n[1]<=300001))continue;
            int s=side(x,0,a,proof);
            if(!s)continue;
            R w=f.tops.back()*expl(-static_cast<R>(f.power)*x.logs);
            if(f.pair){
                int t=side(x,1,b,proof);bool same=x.n[0]==x.n[1];
                for(int l=0;l<s;l++)for(int m=0;m<t;m++){
                    if(same&&a[l].c==b[m].c)continue;
                    push(x,a[l],b[m],true,w);
                }
            }else for(int l=0;l<s;l++)push(x,a[l],a[l],false,w);
        }
    }
    void print(int k,int off,int i,U n)const{
        cout<<"count,"<<k<<','<<off<<','<<i<<','<<n<<','<<profile<<','<<local<<','<<loose<<"\n";
        for(int j=0;j<3;j++)for(int t=0;t<NCUT;t++){
            if(j<2){
                int l=j?10:7;
                insist(accepted[l][t]==used[j][t]);
                insist(fabsl(val[l][t]-sums[j][t][0])<=1.e-14L*val[l][t]);
            }
            cout<<"grid,"<<k<<','<<off<<','<<i<<','<<n<<','<<j<<','<<bound[t]<<','<<used[j][t];
            for(R z:sums[j][t])cout<<','<<z/n;
            cout<<"\n";
        }
    }
};
int main(int argc,char**argv){
    if(argc==2&&(string(argv[1])=="check"||string(argv[1])=="factors")){
        Z p,h,g,t,H,G;I r;
        cout<<setprecision(18);
        while(cin>>p>>h>>g>>t>>H>>G>>r){
            auto init=[](const Z&p,const Z&h,const Z&g){
                Axis a;
                a.p=p;a.D=lcm(h,g);a.C=Z((p-1)/(2*a.D)).get_ui();
                a.ia=a.D/h;a.ib=a.D/g;
                a.gamma=a.D<=300001?number(min(a.ia,a.ib)):grade(a.D,a.ia,a.ib).get_d()/16;
                a.finish();return a;
            };
            Axis a=init(p,h,g),b=init(t,H,G);
            Match d;
            if(string(argv[1])=="factors"){
                for(I i=0;i<r;i++){
                    I l;int j;cin>>l>>j;
                    insist(bool(cin)&&l>=3&&j>0);d.push(a,b,l,j,p==t);
                }
            }else{
                for(I l=3;l<=r/l;l+=2)if(r%l==0){
                    int j=0;do{r/=l;j++;}while(r%l==0);
                    d.push(a,b,l,j,p==t);
                }
                if(r>1)d.push(a,b,r,1,p==t);
            }
            auto f=bill(a,b,d,p==t);
            cout<<p<<" "<<t<<" "<<d.e<<" "<<d.lo<<" "<<d.hi<<" "<<d.loclo<<" "<<d.lochi;
            for(auto x:f)cout<<" "<<x;
            cout<<"\n";
        }
        return 0;
    }
    insist(argc==7);
    U seed=stoull(argv[1]),scale=stoull(argv[2]);
    int groups=stoi(argv[3]),first=stoi(argv[4]),last=stoi(argv[5]);
    insist(0<=first&&first<=last&&last<=8&&scale>=100&&scale<=1000000&&groups>=2&&groups<=64);
    ofstream proof(argv[6]);
    insist(proof.good());
    I Q=last==8?100000000:last==7?10000000:1000000;
    vector<I> ps;vector<bool> composite(Q+1);
    for(I l=3;l<=Q;l+=2)if(!composite[l]){
        ps.push_back(l);
        if(l<=Q/l)for(I i=l*l;i<=Q;i+=2*l)composite[i]=true;
        if(l<=47)sieveprod*=l;
    }
    insist(sieveprod==307444891294245705ull);
    const int sizes[2][9]={{1,4,5,7,3,1,1,1,1},{1,4,7,25,33,20,9,4,2}};
    cout<<setprecision(18);
    for(int k=first;k<=last;k++)for(int off=0;off<=1;off++){
        Dist f(k,off,ps);U n=sizes[off][k]*scale;
        for(int i=0;i<groups;i++){
            gen.seed(seed+1000*i+2*k+off);
            Grid b;b.rungrid(f,n,proof);b.print(k,off,i,n);
        }
        cerr<<"band "<<k<<" pair "<<off<<" n "<<n*groups<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<"\n";
        cout.flush();
    }
    proof.close();insist(proof.good());
}
