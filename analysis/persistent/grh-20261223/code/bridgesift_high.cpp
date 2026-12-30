// Replay from here: TMPDIR="$PWD/.work" bash code/bridgesift_high.sh 427 9973
#define BRIDGESIFT_LIBRARY
#include "bridgesift.cpp"
#include <map>
using L=int64_t;
using J=__int128_t;
constexpr int Hbits=60,Mbits=40,Dbits=40;
constexpr U Hs=U(1)<<Hbits,Ms=U(1)<<Mbits,Ds=U(1)<<Dbits;
constexpr int Pmax=1<<24;
U rootceil(B n){
    if(!n)return 0;
    int k=(n>>64)?128-__builtin_clzll(U(n>>64)):64-__builtin_clzll(U(n));
    check(k<=126);
    U a=U(1)<<((k+1)/2);
    for(;;){
        U b=fit((B(a)+n/a)/2);
        if(b>=a)return a+bool(B(a)*a<n);
        a=b;
    }
}
void inc(B &x,B y){check(!__builtin_add_overflow(x,y,&x));}
U nonneg(U a,U b){return a>b?a-b:0;}
U up2(U a,U b){return fit((B(a)*b+Ms-1)>>Mbits);}
U down2(U a,U b){return fit((B(a)*b)>>Mbits);}
using Q=mpq_class;
Q atans(int p,int n){
    Q x(1,p),y=x,z=0;
    for(int j=0;j<n;j++){z+=y/(2*j+1);y*=-x*x;}
    return z;
}
struct Complex{L a=0,b=0;};
using Cv=vector<Complex>;
map<int,Cv> roots;
void prepare_roots(int n){
    if(roots.count(n))return;
    Q pi(Z("3141592653589793"),Z("1000000000000000"));
    Q eps(1,Z("1000000000000000"));
    check(16*atans(5,16)-4*atans(239,17)>pi-eps);
    check(16*atans(5,17)-4*atans(239,16)<pi+eps);
    Q rem=1;
    for(int i=1;i<=61;i++){rem*=7;rem/=i;}
    check(rem<eps);
    Cv v(n);
    for(int a=0;a<n;a++){
        Q x=2*pi*a/n,y=1,r=0,t=0;
        for(int j=0;j<=60;j++){
            if(j%4==0)r+=y;
            if(j%4==1)t+=y;
            if(j%4==2)r-=y;
            if(j%4==3)t-=y;
            y*=x/(j+1);
        }
        r*=Ds;t*=Ds;
        v[a]={Z(r).get_si(),Z(t).get_si()};
        check(abs(v[a].a)<=L(Ds+1)&&abs(v[a].b)<=L(Ds+1));
    }
    roots.emplace(n,v);
}
struct Band {
    int b,h;
    vector<int> ps;
};
struct Coef {U s,c,w,k;int b,h;};
// Enumerating the unit group by primitive roots makes the finite
// multiplicative Fourier transform a product of small cyclic DFTs.
struct Transform{
    int H,n=1;
    vector<int> index,dims;
    Transform(int h):H(h),index(H){
        int left=H;
        for(int p=3;p<=H;p+=2)if(left%p==0){
            left/=p;check(left%p!=0);
            vector<int> logp;
            for(int g=2;g<p;g++){
                logp.assign(p,-1);
                int x=1;
                for(int j=0;j<p-1;j++){logp[x]=j;x=x*g%p;}
                if(*min_element(logp.begin()+1,logp.end())>=0)break;
            }
            check(*min_element(logp.begin()+1,logp.end())>=0);
            for(int i=0;i<H;i++)if(index[i]>=0)index[i]=i%p?index[i]+n*logp[i%p]:-1;
            dims.push_back(p-1);n*=p-1;prepare_roots(p-1);
        }
        check(left==1);vector<int> seen(n);
        for(int x:index)if(x>=0){check(x<n);seen[x]++;}
        for(int x:seen)check(x==1);
    }
    U bound(Cv x,U total)const{
        check(total>0&&total<Hs);
        Cv y(n);
        int stride=1;
        U err=0;
        for(int m:dims){
            const Cv& unit=roots.at(m);
            for(int j=0;j<n;j+=m*stride)for(int t=j;t<j+stride;t++)for(int k=0;k<m;k++){
                J a=0,b=0;
                for(int i=0;i<m;i++){
                    auto [r,s]=unit[i*k%m];auto [v,w]=x[t+i*stride];
                    a+=J(r)*v-J(s)*w;b+=J(r)*w+J(s)*v;
                }
                a/=J(Ds);b/=J(Ds);
                check(a>=-J(2*Hs)&&a<=J(2*Hs)&&b>=-J(2*Hs)&&b<=J(2*Hs));
                y[t+k*stride]={L(a),L(b)};
            }
            err=add(divround<true>(B(m)*err*(Ds+3)+3*B(total),Ds),2);
            stride*=m;x.swap(y);
        }
        B mx=0;
        for(int i=1;i<n;i++){auto [a,b]=x[i];mx=max(mx,B(J(a)*a+J(b)*b));}
        return min(total,add(rootceil(mx),err));
    }
    Coef coeff(const Band& g)const{
        Cv x(n),y(n);U s=0,w=0;
        for(int p:g.ps){
            int j=index[p%H];check(j>=0);
            U a=divround<true>(2*Hs,p),b=divround<true>(Hs,U(p)*p);
            s=add(s,a);w=add(w,b);check(s<Hs&&w<Hs);
            x[j].a+=a;y[j].a+=b;
        }
        return {s,bound(x,s),w,bound(y,w),g.b,g.h};
    }
};
struct Cell{
    U l=0,m=0,d=0,x=0,t=0;
    // mean lower, mean upper, centered L2 upper, maximum upper, minimum lower.
    void append(const Cell& b){
        l=add(l,b.l);m=add(m,b.m);d=add(d,b.d);x=add(x,b.x);t=add(t,b.t);
    }
    Cell times(const Coef& f,bool tail=false)const{
        U u=tail?Hs-f.s:Hs,v=tail?Hs-f.c:Hs;
        return {divround<false>(B(l)*f.s,u),divround<true>(B(m)*f.s,u),
                divround<true>(B(d)*f.c,v),divround<true>(B(x)*f.s,u),
                divround<false>(B(t)*f.s,u)};
    }
};
struct Rows:vector<Cell>{
    Rows()=default;
    Rows(const V& a,const vector<int>& idx,int N,int H,bool hist){
        static_assert(K>Mbits);
        const U delta=S/Ms,n=idx.size();check(n>0);
        resize(N+1);
        for(int j=0;j<=N;j++){
            B sum=0,sq=0;U hi=0,lo=~U(0);
            for(int r:idx){
                U z=a[j*H+r];
                if(hist&&j<N){U y=a[(j+1)*H+r];check(z>=y);z-=y;}
                inc(sum,z);inc(sq,B(z)*z);
                hi=max(hi,z);lo=min(lo,z);
            }
            U center=fit(sum/n);B aux=B(n)*center*center;
            check(sq>=aux);B var=sq-aux-2*B(center)*(sum%n);
            check(var<=sq);
            U sd=rootceil(var/n+bool(var%n));
            at(j)={divround<false>(sum,delta*n),divround<true>(sum,delta*n),
                   divround<true>(sd,delta),divround<true>(hi,delta),lo/delta};
        }
    }
    void step(const Coef& f,bool hist){
        int n=int(size())-1,b=f.b;
        Rows a;a.resize(n+1);
        if(hist){
            for(int j=b;j<n;j++){
                Cell z=at(j-b);z.append(a[j-b]);a[j]=z.times(f);
            }
            Cell z=at(n);
            for(int j=max(0,n-b);j<n;j++){z.append(at(j));z.append(a[j]);}
            a[n]=z.times(f,true);
        }else{
            a[0]=at(0).times(f,true);
            for(int i=1;i<=n;i++){
                int j=max(0,i-b);Cell z=at(j);z.append(a[j]);a[i]=z.times(f);
            }
        }
        for(int j=0;j<=n;j++)at(j).append(a[j]);
    }
};
U price(const Cell& e,const Cell& f,const Cell& t,U rho,int code){
    U z=up2(rho,e.d),zd=up2(z,f.d);
    if(code<0){
        U m=nonneg(down2(t.l,f.l),up2(t.d,f.d));
        U u=add(up2(t.x,f.d),up2(f.m,t.d));
        U v=add(up2(f.x,t.d),up2(t.m,f.d));
        U one=nonneg(down2(e.l,m),up2(z,min(u,v)));
        U two=down2(t.t,nonneg(down2(e.l,f.l),zd));
        U three=down2(f.t,nonneg(down2(e.l,t.l),up2(z,t.d)));
        return max({one,two,three});
    }
    U d1=min(up2(e.m,f.x),add(up2(e.m,f.m),zd));
    if(code>=100)return up2(t.x,d1);
    U m2=add(up2(f.m,f.m),up2(f.d,f.d));
    return min(up2(f.x,d1),add(up2(e.m,m2),up2(zd,add(f.x,f.m))));
}
#ifndef BRIDGESIFT_HIGH_LIBRARY
map<int,vector<Coef>> cache;
template<bool up> void charge(int code,int u,int P,const vector<int>& small,const vector<Band>& bands2){
    int h=code?abs(code):1,r=h>=100?3:R,H=r*h,N=u-length(P,u);
    bool use=(code<0||code>=100);
    Table<up> X(r,h,N),A(R,1,N);
    for(int p:small){
        int b=length(p,u);
        if(p<=C){
            X.small(p,b);if(use)A.small(p,b);
            if(p==C)X.cumulative();
        }else{
            X.big(p,b,N,true);if(use)A.big(p,b,N,false);
        }
    }
    vector<Coef> &fs=cache[H];
    if(fs.empty()){
        Transform tr(H);
        for(const auto& band:bands2)fs.push_back(tr.coeff(band));
        U maxp=0,maxq=0;
        for(auto f:fs){
            maxp=max(maxp,divround<true>(B(f.c)*1000000,f.s));
            maxq=max(maxq,divround<true>(B(f.k)*1000000,f.w));
        }
        cerr<<"mod "<<H<<" norm_times_1e6 "<<maxp<<' '<<maxq<<endl;
    }
    array<B,25> totals{};
    vector<vector<int>> classes(H+1);
    for(int a=0;a<H;a++)classes[gcd(a,H)].push_back(a);
    for(int g=1;g<=H;g++)if(!classes[g].empty()&&gcd(g,h)==1){
        const auto& ids=classes[g];U n=ids.size();
        Rows E(X.W,ids,N,H,true),D(X.T,ids,N,H,false),T;
        if(use){
            vector<int> v;
            for(int a=0;a<R;a++)if(gcd(a,r)==g)v.push_back(a);
            T=Rows(A.T,v,N,R,false);
        }
        for(auto f:fs){
            E.step(f,true);D.step(f,false);
            if(use){
                Coef ft=f;
                if(code>=100)ft.c=ft.s; // T lives modulo 105, only its maximum is used.
                T.step(ft,false);
            }
            U rho=divround<true>(B(Ms)*f.k,f.w);
            B sum=0;
            for(int j=0;j<=N;j++){
                int i=max(0,u-f.b-j);check(i<=N);
                U x=price(E[j],D[i],use?T[i]:D[i],rho,code);
                inc(sum,x);
            }
            B z;check(!__builtin_mul_overflow(sum,B(n)*f.w,&z));inc(totals[f.h],z);
        }
    }
    cout<<code;B sum=0;
    for(int j=14;j<=24;j++){cout<<','<<wide(totals[j]);inc(sum,totals[j]);}
    cout<<','<<wide(sum)<<endl;
}
int main(int argc,char**argv){
    check(argc>=4);
    int u=stoi(argv[1]),P=stoi(argv[2]);check(300<=u&&u<=600&&P==9973);
    vector<bool> composite(Pmax);vector<int> small;vector<Band> group;
    int b=length(P,u),k=14;
    auto endpoint=[u](int j)->int{
        Z z=Z(1)<<(40*j);mpz_root(z.get_mpz_t(),z.get_mpz_t(),u);return z.get_si();
    };
    int top=endpoint(b);
    for(int p=3;p<Pmax;p+=2)if(!composite[p]){
        for(int x=p*3;x<Pmax;x+=2*p)composite[x]=true;
        if(p<=P)small.push_back(p);
        else{
            while(p>top)top=endpoint(++b);
            if(p>(1<<k))k++;
            if(group.empty()||group.back().b!=b||group.back().h!=k)group.push_back({b,k,{}});
            group.back().ps.push_back(p);
        }
    }
    check(small.back()==P&&k==24);
    for(auto& a:group)check(length(a.ps.front(),u)==a.b&&length(a.ps.back(),u)==a.b);
    cout<<"bits,"<<Mbits+Hbits<<",ticks,"<<u<<",start,40,cut,"<<P<<",groups,"<<group.size();
    for(int j=14;j<=24;j++)cout<<','<<(1<<j);
    cout<<",sum"<<endl;
    for(int i=3;i<argc;i++){
        int j=stoi(argv[i]),h=abs(j);bool ok=!j;
        for(int a:{11,13,17,19,23,29,31}){
            ok|=h==a;
            for(int b:{11,13,17,19,23,29,31})ok|=j==a*b&&a<b;
        }
        check(ok);
        if(j>=0)charge<true>(j,u,P,small,group);
        else charge<false>(j,u,P,small,group);
        cerr<<"code "<<j<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
}
#endif
