// Replay: bash code/rowsold.sh 0 32
// And: bash code/rowsrun.sh 128 129 sample
#pragma once
#include <vector>
#include <fstream>
struct ByOrder{
    U c,n,small;
    bool operator<(const ByOrder&a)const{return c<a.c;}
};
struct SplitRows{
    using L=vector<U>;
    static constexpr U Z=59049;
    B low=0,high=0,mass=0;
    U n=0,terms=0,cases=0,most=0;
    B large=0;
    static bool large_cube(B w,U M){
        return w>=16384||w*w*w>M;
    }
    static L divs(U n){
        L v{1};
        for(U p=3;p*p<=n;p+=2)if(n%p==0){
            U count=v.size();
            for(U x=p;;x*=p){
                n/=p;
                for(U i=0;i<count;i++)v.push_back(x*v[i]);
                if(n%p)break;
            }
        }
        if(n>1){
            U count=v.size();
            for(U i=0;i<count;i++)v.push_back(n*v[i]);
        }
        return v;
    }
    static U rough(U x){
        U y=gcd(x,U(3*5*7*11*13*17*19*23*29ull*31));
        while(y>1){x/=y;y=gcd(x,y);}
        return x;
    }
    static int length(B x){
        U a=x>>64;
        if(a)return 128-__builtin_clzll(a);
        chk(x!=0);return 64-__builtin_clzll(U(x));
    }
    void pay(const Entry&e,int j){
        U M=e.p>>1,A=e.a,V=e.b,c0=gcd(A,V),q=e.q;
        chk(e.p>>j==1&&M<(1ull<<42)&&M%A==0&&M%V==0&&M%c0==0);
        if(!large_cube(B(A)*V,M))return;
        L d=divs(c0),u=divs(A),v=divs(V);
        vector<ByOrder> cache;
        for(U c:d){
            U r=M/c;
            chk(r%q==0);
            U a=Z,b=Z;
            auto add=[&](U p){if(p>31)a*=2;else{chk(a%3==0&&b%3==0);a=a/3*4;b=b/3*4;}};
            add(q);while(r%q==0)r/=q;
            for(U l=3;l*l<=r;l+=2)if(r%l==0){
                add(l);do{r/=l;}while(r%l==0);
            }
            if(r>1)add(r);
            cache.push_back({c,a,b});
        }
        sort(cache.begin(),cache.end());
        B z=0;U t=0;
        for(U x:u)for(U y:v){
            B w=B(x)*y;
            if(!large_cube(w,M))continue;
            U c=gcd(x,y),k=(x/c)*(y/c);
            chk(B(c)*c*k==w&&B(k)*c<=M);
            auto f=lower_bound(cache.begin(),cache.end(),ByOrder{c,0,0});
            chk(f!=cache.end()&&f->c==c);
            U price=f->n;
            if(rough(k)==1)price+=f->small;
            int l=max(0,(2*length(w-1)+7-j)/3);
            chk(l<63);
            U power=U(1)<<l,r=max(c,power);
            B cost=B(price)*r;
            chk(z+cost>=z);
            z+=cost;t++;cases+=(r>c);
        }
        U g=U((B(1)<<(j+32))/e.p);
        chk(g>=(1ull<<31)&&g<(1ull<<32)&&z>0&&z<=(B(-1)/(g+1)));
        B lo=z*g,hi=lo+z;
        chk(low+lo>=low&&high+hi>=high&&mass+z>=mass&&terms+t>=terms);
        low+=lo;high+=hi;mass+=z;n++;terms+=t;most=max(most,t);large=max(large,z);
    }
    void save(ostream& out,int j)const{
        chk(high-low==mass);
        out<<j<<" "<<n<<" "<<terms<<" "<<cases<<" "<<most<<" "<<wide(large)<<" "
           <<wide(mass)<<" "<<wide(low)<<" "<<wide(high)<<"\n";
    }
};
