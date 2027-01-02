// Replay from here: TMPDIR="$PWD/.work" bash code/siftext_cap.sh
#define SIFTEXT_LIBRARY
#include "siftext.cpp"
constexpr int Bins=1536, Rcap=(1<<18)-1;
struct Moment {
    U a=sc;
    V lo,hi,H;
    Moment():lo(Bins),hi(Bins),H(Bins+1){
        H[0]=lo[0]=hi[0]=sc;
        for(int j=1;j<Bins;j++){
            lo[j]=lo[j-1]*64/65;
            hi[j]=(hi[j-1]*64+64)/65;
        }
    }
    void step(int p){
        U f=p<=31?4:2,j=p<=31?3:1,r=p==3?66:32+bits(p)/4;
        r=max(r,up(32*j*p,j*p-f));
        U v=32*j*p,b=v-r*f;
        ck(v>r*f);
        U y0=up(B(sc)*b,v);
        a=prodUp(a,y0);
        V next(Bins+1);
        U mass=0;
        U c0=p==3?0:prodUp(y0,up(B(sc)*(j*p-f),j*p));
        for(int i=0;i<=Bins;i++){
            mass=more(mass,H[i]);
            next[i]=prodUp(H[i],c0);
        }
        int K=p==3?18:p<=7?12:p<=31?7:p<=241?4:p<=4093?3:2;
        U exp=p;
        for(int k=1;k<=K;k++){
            exp=fit(B(exp)*p);
            U y=b+r*k*j*(p-1);
            int shift=1;
            while(shift<Bins&&B(hi[shift])*y>B(sc)*b)shift++;
            ck(shift<Bins);
            U pro=up(B(sc)*f*(p-1),fit(B(j)*exp));
            U h=prodUp(pro,fit(B(k+(p>3))*up(B(sc)*y,v)));
            for(int i=0;i<=Bins;i++){
                auto &z=next[min(i+shift,Bins)];
                z=more(z,prodUp(H[i],h));
            }
        }
        U tail=up(B(24)*sc*(K+2)*(K+2),exp);
        next.back()=more(next.back(),prodUp(mass,tail));
        H.swap(next);
    }
    U lost(int q,U t)const{
        ck(t>0);
        U cut=prodUp(t,a),loss=H[Bins];
        for(int j=0;j<Bins;j++){
            U r=fit(B(q)*lo[j]);
            if(r<cut)loss=more(loss,prodUp(H[j],sc-fit(B(r)*sc/cut)));
        }
        return loss;
    }
    U price(int q,U n,U d)const{
        if(!n)return 0;
        U best=0;
        for(int i=1;i<=16;i++){
            U t=fit(B(n)*i*sc/(B(16)*d));
            if(!t)continue;
            U loss=lost(q,t);
            if(loss>=n)continue;
            U gain=fit(B(2)*prod(t,n-loss)),pay=prodUp(t,prodUp(t,d));
            if(gain>pay)best=max(best,gain-pay);
        }
        return best;
    }
};
U testprice(int p,vector<J>& y){
    array<U,18> s{};Moment z;
    for(size_t t=0;t<groups.size();t++){
        auto &g=groups[t]; int q=g.ps[0];if(q>Rcap)break;
        if(q>241&&y[t]>J(g.tail)){
            U u=fit(B(y[t]-g.tail));
            U b=z.price(q,u,g.denom);
            Z a=Z(1000000000000000000UL)*b*g.weight/(Z(sc)*wc);
            ck(a.fits_ulong_p());s[g.b/4]=more(s[g.b/4],a.get_ui());
        }
        for(int r:g.ps)z.step(r);
    }
    U sum=0;for(auto a:s)sum=more(sum,a);
    printf("%d %lu",p,sum);
    for(int j=7;j<18;j++)printf(" %lu",s[j]);
    puts("");fflush(stdout);return sum;
}
// Check against direct sums over 0 <= K <= 6.
void audit(){
    auto ps=primes(11);
    using Rat=mpq_class;
    vector<Rat> exact(7);
    auto walk=[&](auto& self,size_t t,Rat y,Rat p0,U tau)->void{
        if(t==ps.size()){
            for(int k=0;k<7;k++)if(y*(1<<k)>52)
                exact[k]+=(y-Rat(52)/(1<<k))*p0*tau;
            return;
        }
        int p=ps[t];
        Rat i=Rat(4)/3;
        Rat beta=Rat(p==3?66:p==5?44:p==7?40:37)/32;
        for(int a=0;a<=6;a++){
            Rat w=1-i/p;
            if(a>0){w=i*(p-1)/p;for(int s=0;s<a;s++)w/=p;}
            Rat b=1+beta*(a-(i+a)/p);
            self(self,t+1,y*b,p0*w,tau*(a+(p>3)));
        }
    };
    walk(walk,0,1,1,1);
    Moment z;for(auto p:ps)z.step(p);
    for(int k=0;k<7;k++){
        U a=z.lost(13,(sc/4)<<k);
        ck(exact[k]>0&&exact[k]*sc<=a);
        ck(a<exact[k]*sc*2);
    }
    puts("short direct K=0..6 p=3,5,7,11; 7 caps OK");
}
int main(){
    audit();
    setup(P,Rcap);
    puts("z total dyadic_7_through_17; units 1e-18, downward");
    vector<J> y(groups.size());Row a=calculate(1);
    for(size_t t=0;t<groups.size();t++)y[t]=a[t].a;
    for(int p:primes(41))if(p>7){
        a=calculate(p);
        for(size_t t=0;t<groups.size();t++)y[t]-=a[t].b;
        if(p>=23){U n=testprice(p,y);if(p==37)ck(n>10326000000000000UL);}
    }
}
