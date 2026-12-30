// From here: bash code/orient.sh 256 2 3 127
// 2^64 times I(r)/D, 2^20 times j(e).  Read exactly the rows used by cost39.
#define BRIDGE_SHARED_ONLY
#include "cost39.cpp"
#include <cmath>
#include <memory>
#include <limits>
namespace orient{
constexpr U FIX=1ull<<30,MOD=1u<<23;
B mul(B x,B y){B z;chk(!__builtin_mul_overflow(x,y,&z));return z;}
B sum(B x,B y){B z;chk(!__builtin_add_overflow(x,y,&z));return z;}
inline B up(B x,B y){return x?1+(x-1)/y:0;}
inline U root(B x){
    chk(x<(B(1)<<126));U t=sqrtl((long double)x);
    while(t&&B(t-1)*(t-1)>=x)--t;
    while(B(t)*t<x)++t;
    chk(B(t)*t>=x&&(!t||B(t-1)*(t-1)<x));return t;
}
#ifdef BRIDGE_POLAR
#include "polar.hpp"
#endif
inline U powm(U a,U e,U p){
    U x=1;
    while(e){if(e&1)x=B(x)*a%p;a=B(a)*a%p;e>>=1;}
    return x;
}
I scramble(U a){
    // Equal inputs give equal buckets; different inputs need not separate.
    a^=a>>30;a*=0xbf58476d1ce4e5b9ULL;
    a^=a>>27;a*=0x94d049bb133111ebULL;
    return I((a^(a>>31))&(MOD-1));
}
struct Node{U d,v,j,scale;I sig;
#ifdef BRIDGE_SIGN
    I density=FIX,omega=0;
    B retain(B value)const{
        return (value>>30)*density+(((value&(FIX-1))*density+FIX-1)>>30);
    }
#endif
};
struct Cell{U d,j,R,G;
#ifdef BRIDGE_POLAR
    U single=0;
#endif
};
struct Item{U key,x;};
struct Codes{
    U l,m,direction;
    bool flip;
    void init(U p,U D,U h,U g,U prime,U full,U lim){
        l=prime;m=1;flip=D/g%l==0;
        if(l>lim){
            direction=flip?1:D/h%l==0?2:3;
            return;
        }
        while(m<full&&m*l<=lim)m*=l;
        U A=powm(9,D/m,p),B0=powm(25,D/m,p);
        U x=flip?A:B0,y=flip?B0:A,z=1;
        U i=0;
        while(i<m&&z!=y){z=B(z)*x%p;++i;}
        chk(i<m&&z==y);
        direction=i;
    }
    I code(U pow)const{
        U k=min(m,pow);
        U x=k==1?direction:(direction%k)+(flip?k:0);
        return scramble((l<<32)+x);
    }
};
struct Totals{
    U labels=0,groups=0,divs=0,ordered=0,peak=0,cells=0,items=0,maxitems=0,angles=0;
    Big G,R,pay[3],flat[3],zero[3];
    void print(int s){
        cout<<s<<','<<labels<<','<<groups<<','<<divs<<','<<ordered<<','<<peak<<','<<cells<<','<<items
            <<','<<maxitems<<','<<angles<<','<<G.str()<<','<<R.str();
        for(int i=0;i<3;i++)cout<<','<<pay[i].str()<<','<<flat[i].str()<<','<<zero[i].str();
        cout<<endl;
    }
};
struct Worker{
    struct Slot{I now,pos;};
#ifdef BRIDGE_WIDE_SLOT
    static constexpr I bits=24,item_limit=110000000;
#elif defined(BRIDGE_LOW)
    static constexpr I bits=23,item_limit=110000000;
#else
    static constexpr I bits=22,item_limit=40000000;
#endif
    static constexpr I mask=(1u<<bits)-1;
    static_assert(bits<=24);  // position, checked separately in locate(), uses <=23 bits.
    Node ds[divcap];
    vector<Slot> slots;
    vector<Cell> cells;
    vector<Item> a,aux;
    I id=0,radix[4096];
    U num=0,den=1,cut;
    int size=0;
    Totals stat;
    bool detail=false;
    Worker(U lim,I initial=item_limit):slots(SMALL+mask+1),cut(lim){
        cells.reserve(3u*((mask+1)/4));
        a.reserve(initial);aux.reserve(initial);
    }
    inline I locate(const Node& d){
        I i=d.d<SMALL?I(d.d):SMALL+I((d.d*0x9e3779b97f4a7c15ULL)>>(64-bits));
        while(slots[i].now==id){
            I pos=slots[i].pos;
            if(cells[pos].d==d.d)return pos;
            chk(i>=SMALL);i=SMALL+((i+1-SMALL)&mask);
        }
        I pos=cells.size();chk(pos<(mask+1)*3/4&&pos<(1u<<23));
        slots[i]={id,pos};cells.push_back({d.d,d.j,0,0});return pos;
    }
    void extend(U& rest,U p,U D,U h,U g,U n,U ell,bool active){
        int last=size;
        U base=ell<=31?4:2;
        num+=base==4?2:1;den*=base-1;
        U full=1;
        do{rest/=ell;full*=ell;}while(rest%ell==0);
        Codes c{};if(active)c.init(p,D,h,g,ell,full,cut);
        U w=1,v=1,jw=(base-1)*ell-base;
        while(w<full){
            w*=ell;if(n%w==0)v=w;
            chk(size+last<=int(divcap));
            // (2 ell - 1)/(2(ell - I)) at ell, and (2 ell - 1)/(2(ell - 1)) thereafter.
            U ratio=fit(up(B(FIX)*(2*ell-1)*(base-1),2*(w==ell?jw:(ell-1)*(base-1))));
            I code=active?c.code(w):0;
            for(int i=0;i<last;i++){
                auto &d=ds[i];U j=d.j/base;chk(j*base==d.j);
                ds[size++]={d.d*w,d.v*v,j*jw,fit((B(d.scale)*ratio+FIX-1)>>30),d.sig^code};
#ifdef BRIDGE_SIGN
                // Exact frequency support; round the surviving fraction up.
                U m=ell*(v==w?ell:1);
                auto& item=ds[size-1];
                item.density=d.density-d.density/m;
                item.omega=d.omega+1;
#endif
            }
            jw=(base-1)*(ell-1)*w;
        }
    }
    void factors(U r,U p,U D,U h,U g,U n,bool active){
        size=1;ds[0]={1,1,J,FIX,0};num=0;den=1;
        if(r/2>=spf.size()){
            for(U l:primes){
                if(l*l>r||r/2<spf.size())break;
                if(r%l==0)extend(r,p,D,h,g,n,l,active);
            }
        }
        while(r>1){
            U l=r/2<spf.size()?spf[r/2]:0;
            if(!l)l=r;
            extend(r,p,D,h,g,n,l,active);
        }
        chk(num<=20);stat.divs+=size;
    }
    void one(const Entry& e){
        U p=e.p,M=p/2,h=M/e.a,g=M/e.b,D=M/gcd(e.a,e.b),n=gcd(h,g),k=D/n,r=D;
        chk(p<(1ull<<maxbits)&&p%4==3&&e.q>=37&&D%e.q==0&&M%e.a==0&&M%e.b==0);
        do{r/=e.q;}while(r%e.q==0);
        // Legendre signs by p mod 3 and mod 5 (p == 3 mod 4).
        U flag=2*(p%3==1)+(p%5==2||p%5==3);
        factors(r,p,D,h,g,n,flag!=0);
        U coef=gamma16(D,k,max(h,g));
        U A=fit(up(S<<num,den*D)),G=fit(up((S<<num)*coef,B(16)*den*D));
        U l=(p-1)/D;
        B P=4*B(e.a)*e.b,ex=2*(e.a+e.b)+l-3;
        chk(P>ex);
        U rt=root(B(p)<<20);
        U E=fit(min<B>(min(h,g),((p-2+ex)*1024+(P-1-ex)*rt)/(P*1024)));
        B K=mul(B(A)*A,k),C=up(mul(B(A)*A,E),B(n)*n);
        B T0=up(B(A)*rt,n*1024),cap=B(G)*G;
        B T=T0<G?T0*T0:cap;
        for(int j=0;j<size;j++){
            const auto& d=ds[j];I pos=locate(d);
            U R;
            if(j==0) R=fit(min<B>(G,up(B(A)*E,n)));
            else{
                B b=cap,z;
#ifdef BRIDGE_SIGN
                if(T0<G&&!__builtin_mul_overflow(T,B(d.v),&z)){
                    if(D==M&&k==1)z=up(z,4);
                    b=min(b,d.retain(z));
                }
                B full=mul(d.v,C);
                b=min(b,sum(up(K,2*d.d),full));
                chk(d.omega>=1&&d.omega<=20);
                B excess;
                if(!__builtin_mul_overflow(up(K,4*d.d),B(1)<<d.omega,&excess)
                   &&!__builtin_add_overflow(full,excess,&z))b=min(b,d.retain(z));
#else
                if(!__builtin_mul_overflow(T,B(d.v),&z)&&z<b)b=z;
                B r=sum(up(K,d.d),mul(d.v,C));
                if(r<b)b=r;
#endif
                R=fit((B(root(b))*d.scale+FIX-1)>>30);
            }
            Cell& t=cells[pos];
            add(t.R,R);add(t.G,G);
#ifdef BRIDGE_POLAR
            B bound=j&&T0<R?up(T0*d.scale,FIX):B(R);
            add(t.single,U(min(B(R),bound)));
#endif
            if(flag&&R<A){
                chk(a.size()<item_limit);
                U key=(U(pos)<<25)|(U(d.sig)<<2)|flag;
#ifdef BRIDGE_POLAR
                key=pack(key,A-R,R,D/r==e.q);
#endif
                a.push_back({key,A-R});
            }
            if(detail)cout<<"term,"<<p<<','<<d.d<<','<<d.v<<','<<d.j<<','<<d.scale<<','<<d.sig<<','
                 <<flag<<','<<A<<','<<R<<','<<G<<'\n';
        }
    }
    void sortlist(){
        aux.resize(a.size());
        for(int shift=0;shift<48;shift+=12){
            fill(radix,radix+4096,0);
            for(auto x:a)radix[(x.key>>shift)&4095]++;
            I k=0;
            for(auto& x:radix){I t=x;x=k;k+=t;}
            for(auto x:a)aux[radix[(x.key>>shift)&4095]++]=x;
            a.swap(aux);
        }
    }
    void group(const vector<Entry>& rows){
        if(rows.empty())return;
        ++id;chk(id);cells.clear();a.clear();
        U n=rows.size();stat.groups++;stat.labels+=n;stat.peak=max(stat.peak,n);stat.ordered+=n*n;
        for(auto& e:rows)one(e);
        sortlist();
        stat.cells+=cells.size();stat.items+=a.size();stat.maxitems=max<U>(stat.maxitems,a.size());
        size_t t=0;
        for(U pos=0;pos<cells.size();pos++){
            auto& c=cells[pos];U plain[3]{};B ss[3]{};
            stat.G.term(c.j,c.G,c.G);
            stat.R.term(c.j,c.R,c.R);
#ifdef BRIDGE_POLAR
            Polar polar[3];
            while(t<a.size()&&((a[t].key&keymask)>>25)==pos){
                U key=(a[t].key&keymask)>>2;
                Focus mass[4]{};
                do{
                    auto f=a[t++];
                    mass[f.key&3].insert(f.x,unpack(f.key,f.x),f.key>>63);
                }while(t<a.size()&&((a[t].key&keymask)>>2)==key);
                stat.angles++;
                for(int i=0;i<3;i++){
                    auto f=mass[i==2?1:i+1];f.join(mass[i==2?2:3]);
                    add(plain[i],f.x);ss[i]=sum(ss[i],B(f.x)*f.x);
                    polar[i].angle(f);
                }
            }
#else
            while(t<a.size()&&(a[t].key>>25)==pos){
                U key=a[t].key>>2,x[4]{};
                do{add(x[a[t].key&3],a[t].x);++t;}while(t<a.size()&&(a[t].key>>2)==key);
                stat.angles++;
                for(int i=0;i<3;i++){
                    U y=x[i+1];add(y,x[i<2?3:0]);if(i==2){y=x[1];add(y,x[2]);}
                    add(plain[i],y);ss[i]=sum(ss[i],B(y)*y);
                }
            }
#endif
            for(int i=0;i<3;i++){
                U v=root(ss[i]);chk(v<=plain[i]);
#ifdef BRIDGE_POLAR
                v=polar[i].value(v);
#endif
                add(v,c.R);add(plain[i],c.R);
#ifdef BRIDGE_POLAR
                auto q=rows.front().q;
                v=polar[i].discount(v,c.R,q);
                v=polar[i].single_bound(v,c.R,c.single,q,plain[i]-c.R,ss[i]);
#endif
                stat.pay[i].term(c.j,v,v);
                stat.flat[i].term(c.j,plain[i],plain[i]);
                stat.zero[i].part(0,B(U(ss[i]))*c.j);
                stat.zero[i].part(1,(ss[i]>>64)*c.j);
            }
        }
        chk(t==a.size());
    }
};
} // namespace orient
#ifndef BRIDGE_DIRECTION_ONLY
int main(int argc,char**argv){
    chk(argc==5||argc==6);
    int n=stoi(argv[1]),first=stoi(argv[2]),end=stoi(argv[3]);U lim=stoull(argv[4]);
    chk(n>=2&&n<=256&&first>=2&&end<=packed::count&&first<end&&lim>=1&&lim<=65536);
    rlimit mem{3650ull<<20,3650ull<<20};chk(!setrlimit(RLIMIT_AS,&mem));
    auto t=chrono::steady_clock::now();
    init();orient::Worker w(lim);
    vector<Entry> lines;
    unique_ptr<Blocks> input;
    if(argc==5){
        input=make_unique<Blocks>(n);
        cout<<"slice,labels,groups,divs,ordered,peak,cells,items,maxitems,angles,G,R,P01,F01,L01,P10,F10,L10,P11,F11,L11\n";
    }else{chk(first+1==end);w.detail=true;}
    for(int s=first;s<end;s++){
        auto take=[&](int s1,const Entry&e){
            chk(s==s1&&cuts[s]<=e.q&&e.q<cuts[s+1]);
            if(!lines.empty()&&e.q!=lines.back().q){w.group(lines);lines.clear();}
            lines.push_back(e);
        };
        w.stat=orient::Totals{};
        if(w.detail){
            unsigned long long p,q,h,g;
            while(scanf("%llu,%llu,%llu,%llu",&p,&q,&h,&g)==4){
                chk(h&&g&&(p/2)%h==0&&(p/2)%g==0);
                take(s,{q,p,(p/2)/h,(p/2)/g});
            }
            chk(feof(stdin));
        }else input->range(s,s+1,take);
        w.group(lines);lines.clear();
        w.stat.print(s);
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"slice "<<s<<" peak "<<w.stat.peak<<" maxitems "<<w.stat.maxitems
            <<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-t).count()
            <<" peak KiB "<<ru.ru_maxrss<<endl;
    }
}
#endif
