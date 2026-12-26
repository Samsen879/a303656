// From this directory: bash code/panel.sh 11 14 7 3 97
// Included by native.cpp when compiled with -DCAL_PANEL.
// Endpoints of a positive fixed point interval. Base R=2^32.
namespace cp {
constexpr W R=W(1)<<32;
static constexpr W up(W a,W b){return (a+b-1)/b;}
struct Range {W lo=0,hi=0;};
static Range coefficient[128][128],recip[62][64];
static void init(){
    for(W v=1;v<=127;v+=2)for(W a=0;a<v;a++){
        W x=R,y=v*v;
        for(I p:primes)if(v%p==0&&a%p){
            x*=p-1;y*=p-2;
        }
        coefficient[v][a]={x/y,up(x,y)};
    }
    for(W i=9;i<62;i++)for(W a=0;a<64;a++){
        // z=a/(128+a) for the lower endpoint of the mantissa bucket,
        // t=(a+1)/(129+a) for the upper endpoint.
        W b=a+1,c=128+b;
        W lower=693147*i+2000000*a/(128+a);
        W upper=693148*i+up(2000000*b*(3*c*c-2*b*b),3*c*(c*c-b*b));
        ck(6000000<lower&&lower<upper&&upper<44000000);
        recip[i][a]={1000000*R/upper,up(1000000*R,lower)};
    }
}
struct Price{
    Range sum;
    void one(W v,W D,W p){
        int i=63-__builtin_clzll(p);
        const Range f=coefficient[v][D%v],r=recip[i][(p>>(i-6))-64];
        ck(f.hi<=R&&r.hi<R/5);
        sum.lo+=f.lo*r.lo/R;
        sum.hi+=up(f.hi*r.hi,R);
    }
    void finish(Cell& c,const Parts& a,B scale,B den){
        if(!sum.hi)return;
        // .996 times (1.320,1.322).
        W x=8217*R/6250,y=up(164589*R,125000);
        for(I j=0;j<a.n;j++){
            W l=a.f[j],f=(l*l-1)*(l-1),g=l*l*(l-2);
            ck(y<32*R);
            x=x*f/g;
            y=up(y*f,g);
        }
        W lower=(B(x)*sum.lo)>>32,upper=(B(y)*sum.hi+R-1)>>32;
        den*=R;
        ck(upper<=((~B(0))-den)/scale&&lower<=upper);
        add(c.vl,scale*lower/den);
        add(c.vh,(scale*upper+den-1)/den);
    }
};
}
