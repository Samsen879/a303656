// Run in the GRH directory: bash code/radialrows.sh 1024 1028 3
#define BRIDGE_DIRECTION_ONLY
#include "orient.cpp"
#include <map>
#include <fstream>
namespace rr {
constexpr int W=66,X=34;
constexpr U F=U(1)<<X;
string show(B x){
    string s;
    do{s+=char('0'+x%10);x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
struct Power{U full;unsigned l,ex;U dir;unsigned div;bool flip;};
struct Label{
    U p,q,h,g,D,r,mult,w;
    int num=0,sign;
    array<Power,10> f{};
    explicit Label(const Entry& e){
        p=e.p;q=e.q;U M=p/2;h=M/e.a;g=M/e.b;D=lcm(h,g);r=D;
        chk(q>97&&p>(1ull<<41)&&p<(1ull<<44)&&D%q==0&&M%e.a==0&&M%e.b==0);
        while(r%q==0)r/=q;
        sign=2*(p%3==1)+(p%5==2||p%5==3);
        B a=B(1)<<W,b=M;mult=gcd(e.a,e.b);
        U n=r;
        for(unsigned l=3;n>1&&l<q;l+=2)if(n%l==0){
            U u=1;unsigned j=0,t=0;
            do{n/=l;u*=l;++j;}while(n%l==0);
            bool flip=D/g%l==0;
            for(U v=flip?D/g:D/h;t<j&&v%l==0;v/=l)++t;
            chk(num<10);
            f[num++]={u,l,j,0,t,flip};
            if(l<=31){a*=4;b*=3;}
            else a*=2;
        }
        chk(n==1&&a/b>=(1ull<<23)&&a/b<=(1ull<<36));
        w=fit(a/b);
    }
    bool keep()const{
        U c=mult;
        for(U l=3;l<=q&&c>1;l+=2)while(c%l==0)c/=l;
        return c==1;
    }
};
struct Cost{
    U pairs=0,lower=0,strict=0,loose=0;
    // raw, orders, actual, mean, original L2 inflated, L3.
    array<B,6> sums{};
    void plus(const array<B,6>& a,U count){
        pairs+=count;
        if(a[1]<a[0])lower+=count;
        if(a[2]<a[1])strict+=count;
        if(a[4]<a[2])loose+=count;
        for(int j=0;j<6;j++)sums[j]=orient::sum(sums[j],a[j]*count);
    }
    void out()const{
        cout<<","<<pairs<<","<<lower<<","<<strict<<","<<loose;
        for(B t:sums)cout<<","<<show(t);
        cout<<'\n';
    }
};
struct Panel{
    U q=0,all=0,eligible=0,over=0,work=0,opcount=0;
    vector<Label> rows;
    Cost sum[3][2]{};
    array<U,3> counts{};
    void take(const Entry&e){
        Label z(e);
        if(q)chk(q==z.q);
        q=z.q;++all;
        if(!z.keep())return;
        ++eligible;over+=z.mult>1;
        if(z.sign==0)return;
        for(int s=1;s<4;s++)if(__builtin_parity(s&z.sign))counts[s-1]++;
        rows.push_back(z);
    }
    void codes(){
        // On distinct pairs the smaller depth cannot exceed the second largest.
        map<U,array<U,2>> maxima;
        for(auto& z:rows)for(int j=0;j<z.num;j++){
            auto& t=z.f[j];auto& h=maxima[t.l];
            U m=t.full;if(m>h[0])swap(m,h[0]);h[1]=max(h[1],m);
        }
        for(auto& z:rows)for(int j=0;j<z.num;j++){
            auto& t=z.f[j];U m=min(t.full,maxima[t.l][1]);
            if(m<2)continue;
            work+=m;chk(work<1000000000);
            orient::Codes c;c.init(z.p,z.D,z.h,z.g,t.l,m,m);
            chk(c.flip==t.flip&&c.m==m&&c.direction<m);
            t.dir=c.direction;
            U rem=m;
            for(unsigned h=0;h<t.div&&rem>1;h++)rem/=t.l;
            chk(gcd(t.dir,m)==m/rem);
        }
    }
    static inline U avg(U g,const Power& x){
        U l=x.l,j=x.ex;
        if(l<=31)return (g*(6*l+3*(j-1)*(l-1)))/(4*(l+1));
        return (g*(2*(l+1)+(j-1)*(l-1)))/(2*(l+1));
    }
    static inline U step(U x,U l){return l<=31?(3*x)>>2:x>>1;}
    static inline U mismatch(U x,U l){return l<=31?(3*x)>>2:(x*(l+2))/(2*l);}
    void calc(){
        chk(rows.size()<=100000);
        opcount=U(rows.size())*(rows.size()+1)/2;
        for(size_t i=0;i<rows.size();i++){
            const auto& a=rows[i];
            for(size_t j=0;j<=i;j++){
                const auto& b=rows[j];
                U m=1,g=F,ct=1,co=1,base=F,tru=F,ord=F,old=F;
                int u=0,v=0;
                while(u<a.num&&v<b.num){
                    const auto& x=a.f[u];const auto& y=b.f[v];
                    if(x.l<y.l){u++;continue;}
                    if(x.l>y.l){v++;continue;}
                    ++u;++v;
                    const auto& z=x.ex<y.ex?x:y;
                    U l=z.l,h=z.full,c=h,t=h;
                    if(i!=j){
                        if(x.flip!=y.flip)c=t=1;
                        else{
                            c=gcd(x.dir>y.dir?x.dir-y.dir:y.dir-x.dir,h);
                            if(min(x.div,z.ex)!=min(y.div,z.ex))t=c;
                        }
                    }
                    m*=h;ct*=c;co*=t;
                    base=step(base,l);g=avg(g,z);
                    tru=c==1?mismatch(tru,l):step(tru,l);
                    ord=t==1?mismatch(ord,l):step(ord,l);
                    if(c>1)old=step(old,l);
                }
                B A=B(a.w)*b.w;
                // Scale 2^(2W). Keep every approximation on the lower side.
                array<B,6> z{((A*base)>>X)*m,((A*ord)>>X)*co,((A*tru)>>X)*ct,
                             (A*g)>>X,((A*base)>>X)*ct,((A*old)>>X)*ct};
                chk(z[0]>=z[1]&&z[1]>=z[2]&&z[2]>=z[4]&&z[5]>=z[2]&&z[0]>=z[5]);
                for(int s=1;s<4;s++)if(__builtin_parity(s&a.sign)&&__builtin_parity(s&b.sign))
                    sum[s-1][i!=j].plus(z,i==j?1:2);
            }
        }
    }
    void out()const{
        cout<<"q,"<<q<<','<<all<<','<<eligible<<','<<over<<','<<rows.size()<<','<<work<<','<<opcount<<endl;
        for(int s=0;s<3;s++){
            chk(sum[s][0].pairs==counts[s]&&sum[s][1].pairs==counts[s]*(counts[s]-1));
            for(int t=0;t<2;t++){
                cout<<"s,"<<q<<','<<s+1<<','<<t;
                sum[s][t].out();
            }
        }
    }
};
}
int main(int argc,char**argv){
    chk(argc==5);
    int lo=stoi(argv[1]),hi=stoi(argv[2]),s=stoi(argv[3]),check=stoi(argv[4]);
    chk(lo>=1024&&lo<hi&&hi<=8192&&hi-lo<=512&&s>=3&&s<BRIDGE_LOW);
    Blocks input(hi,".work/lo",lo);
    rr::Panel a;
    auto start=chrono::steady_clock::now();
    cout<<"radial,"<<lo<<','<<hi<<','<<s<<','<<rr::W<<','<<rr::X<<endl;
    U n=0,ops=0,work=0;
    auto done=[&](){
        if(!a.q)return;
        n+=a.all;
        if(check==1){
            for(auto& r:a.rows)cout<<"label,"<<r.q<<','<<r.p<<','<<r.h<<','<<r.g<<','<<r.sign<<endl;
        }
        if(check==2){
            cout<<"count,"<<a.q<<','<<a.all<<','<<a.rows.size()<<endl;
            ops+=U(a.rows.size())*(a.rows.size()+1)/2;
        } else{
            a.codes();a.calc();a.out();ops+=a.opcount;work+=a.work;
        }
        a={};
    };
    auto take=[&](int slice,const Entry& e){
        chk(slice==s);
        if(a.q!=e.q)done();
        a.take(e);
    };
    U labels=input.range(s,s+1,take);done();
    chk(n==labels);cout<<"done,"<<n<<','<<ops<<','<<work<<endl;
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<ru.ru_maxrss<<endl;
}
