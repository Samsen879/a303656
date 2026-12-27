// Inside namespace orient, only with BRIDGE_POLAR. See POLAR.md.
// From here: bash code/polarfold.sh 512 2 3
constexpr U keymask=(U(1)<<48)-1;
inline unsigned kloss(U x){chk(x!=0);return x<=32767?0:49-__builtin_clzll(x);}
inline U pack(U key,U x,U r,bool eligible){
    unsigned l=kloss(x);
    U k=min(r,x)>>l;
    chk(key<=keymask&&k<32768);
    return key|(k<<48)|(U(eligible)<<63);
}
inline U unpack(U key,U x){
    U k=((key>>48)&32767)<<kloss(x);
    chk(k<=x);
    return k;
}
struct Focus{
    U x,y,z,high;
    B self;
    void insert(U a,U k,bool eligible){
        if(eligible)self=sum(self,B(a)*a);else add(high,a);
        add(x,a);add(y,a-k);add(z,k>a/3?0:a-3*k);
    }
    void join(const Focus& v){
        add(x,v.x);add(y,v.y);add(z,v.z);add(high,v.high);self=sum(self,v.self);
    }
};
struct Polar{
    // Keep sixteen largest angles in a group and the seventeenth mass.
    Focus top[16];
    U next=0;
    int used=0;
    B half=0,quarter=0,high2=0,cross=0,self=0;
    void angle(Focus f){
        if(!f.x)return;
        chk(f.high<=f.x);
        self=sum(self,f.self);
        high2=sum(high2,B(f.high)*f.high);
        cross=sum(cross,B(f.high)*(2*B(f.x)-f.high));
        half=sum(half,B(f.y)*f.y);
        quarter=sum(quarter,B(f.z)*f.z);
        if(used==16&&f.x<=top[15].x){next=max(next,f.x);return;}
        if(used==16)next=max(next,top[15].x);
        else ++used;
        int j=used-1;
        while(j>0&&top[j-1].x<f.x){top[j]=top[j-1];--j;}
        top[j]=f;
    }
    struct Knot {U t,w;};
    static U curve(B V,Knot* knots,int n,U low){
        U last=0;
        B W=0;
        for(int j=0;j<=n;j++){
            U t=j==n?low:max(low,knots[j].t);
            chk(!last||last>=t);
            if(V>=B(t)*t||t==low){
                B v;
                if(V<B(t)*t)v=B(t)+up(V,t);
                else if(last&&V>B(last)*last)v=B(last)+up(V,last);
                else v=root(4*V);
                chk(v>=W);
                return fit((v-W+1)/2);
            }
            chk(j<n&&knots[j].w&&t==knots[j].t);
            last=t;
            V=sum(V,B(t)*knots[j].w);
            W+=knots[j].w;
        }
        chk(false);return 0;
    }
    static B times(B x,U b,U c){
        chk(b<=c&&c);
        return x/c*b+((x%c)*b)/c;
    }
    U discount(U P,U R,U q)const{
        chk(P>=R&&q>=3);
        if(q>=(U(1)<<30)||P>=(U(1)<<63)||!self)return P;
        U excess=P-R,h=root(high2);
        B b=h<excess?B(excess-h)*(excess-h):0;
        B z=B(excess)*excess;
        if(z>cross)b=max(b,z-cross);
        B d1=b>self?times(b-self,2*q-1,q*q):0;
        B d2=times(b,3*q-1,q*(q+1));
        d2=d2>self?d2-self:0;
        B loss=max(d1,d2);
        chk(loss<=z);
        return loss?root(B(P)*P-loss):P;
    }
    U single_bound(U paid,U R,U single,U q,U plain,B ss)const{
        chk(single<=R&&ss>=cross&&q>=3);
        if(!used||B(R)+plain>=(U(1)<<63)||q>=(U(1)<<30))return paid;
        U largest=top[0].x;
        chk(plain>=largest);
        B c=min(B(R)*root(ss),B(R)*largest+B(single)*(plain-largest));
        B b=ss-cross;
        B d1=b>self?times(b-self,2*q-1,q*q):0;
        B d2=times(b,3*q-1,q*(q+1));
        d2=d2>self?d2-self:0;
        B loss=max(d1,d2);
        chk(loss<=ss);
        return min(paid,root(B(R)*R+ss+2*c-loss));
    }
    U value(U old)const{
        if(used<=1||old>=(U(1)<<60))return old;
        Knot a[32];
        int n=0;
        for(int j=0;j<used&&j<3;j++){
            auto f=top[j];
            if(f.x>f.y)a[n++]={2*f.x,2*(f.x-f.y)};
        }
        U first=curve(half,a,n,used>3?2*top[3].x:0);
        chk(first<=old);
        n=0;
        for(int j=0;j<used;j++){
            auto f=top[j];
            chk(f.x>=f.y&&f.y>=f.z&&2*f.x+f.z>=3*f.y);
            if(f.y>f.z)a[n++]={4*f.y,f.y-f.z};
            if(2*f.x+f.z>3*f.y)a[n++]={2*f.x+f.y-f.z,2*f.x+f.z-3*f.y};
        }
        sort(a,a+n,[](const Knot& left,const Knot& right){return left.t>right.t;});
        U second=curve(quarter,a,n,4*next);
        return min(first,second);
    }
};
