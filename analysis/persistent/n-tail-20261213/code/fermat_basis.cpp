// Here: TMPDIR="$PWD/.work" g++ -O3 -Wall -Wextra -std=c++17 code/fermat_basis.cpp -lgmpxx -lgmp -o .work/fbasis && timeout 6800 .work/fbasis make .work/fcrt.bin .work/fbasis.bin
// Check only the four witness integers: timeout 1800 .work/fbasis verify .work/fcrt.bin .work/fbasis.bin
#define FCRT_LIBRARY
#include "fermat_crt.cpp"
#include <array>
#include <algorithm>

using Sz=long;
Sz bits(const Z& a){return a==0?0:mpz_sizeinbase(a.get_mpz_t(),2);}
struct Transform{
    Z a,b,c,d;
    Transform(long a=1,long b=0,long c=0,long d=1):a(a),b(b),c(c),d(d){}
    void addrow(const Z& q){
        mpz_submul(a.get_mpz_t(),q.get_mpz_t(),c.get_mpz_t());
        mpz_submul(b.get_mpz_t(),q.get_mpz_t(),d.get_mpz_t());
    }
    void exchange(){swap(a,c);swap(b,d);}
    void apply(Z& u,Z& v,const Z& x,const Z& y) const{
        u=a*x;mpz_addmul(u.get_mpz_t(),b.get_mpz_t(),y.get_mpz_t());
        v=c*x;mpz_addmul(v.get_mpz_t(),d.get_mpz_t(),y.get_mpz_t());
    }
};
static uint64_t steps=0;
static Sz fullstep=0;

using U128=__uint128_t;
static U128 little(const Z& x){
    static_assert(GMP_NUMB_BITS==64&&sizeof(long)==8);
    U128 a=mpz_getlimbn(x.get_mpz_t(),1);
    return (a<<64)|mpz_getlimbn(x.get_mpz_t(),0);
}
// The transform is only a way to find witnesses. Verification does not rely
// on the Euclidean steps, the high-bit approximation, or on convergence.
Transform top_pair(const Z& x,const Z& y,Sz k){
    Sz n=max(bits(x),bits(y));
    if(k<1||!n)return Transform();
    if(n>2*k+58){
        unsigned long s=n-2*k-58;
        Z a,b;
        mpz_tdiv_q_2exp(a.get_mpz_t(),x.get_mpz_t(),s);
        mpz_tdiv_q_2exp(b.get_mpz_t(),y.get_mpz_t(),s);
        return top_pair(a,b,k);
    }
    require(n>=k);
    if(k<=34){
        U128 a=little(x),b=little(y);
        long m=x>=0?1:-1,u=0,v=0,w=y>=0?1:-1;
        if(b>a){swap(a,b);swap(m,v);swap(u,w);}
        const U128 lim=U128(1)<<(n-k);
        while(b>=lim){
            U128 raw=a/b;
            require(raw<(U128(1)<<k));
            long q=raw;
            // All coefficients are signed continuants bounded by
            // max(a_initial,b_initial) / (last divisor), hence <2^k.
            a-=raw*b;swap(a,b);
            m-=q*v;u-=q*w;swap(m,v);swap(u,w);
        }
        steps++;
        return Transform(m,u,v,w);
    }
    auto A=top_pair(x,y,k/2);
    Z c,d;
    A.apply(c,d,x,y);
    const Sz target=n-k;
    // If a partial quotient is very large use a full Euclidean step.
    while(max(bits(c),bits(d))-target>=k){
        if(bits(d)>bits(c)){swap(c,d);A.exchange();}
        if(!d)return A;
        Z q,r;mpz_tdiv_qr(q.get_mpz_t(),r.get_mpz_t(),c.get_mpz_t(),d.get_mpz_t());
        c.swap(r);A.addrow(q);swap(c,d);A.exchange();
    }
    Sz work=max(bits(c),bits(d))-target;
    if(work<=0)return A;
    auto B=top_pair(c,d,work);
    shrink(c);shrink(d);
    Transform T;
    B.apply(T.a,T.c,A.a,A.c);
    B.apply(T.b,T.d,A.b,A.d);
    if(k>fullstep/9&&fullstep>10000000)record("segment");
    return T;
}
using Pair=array<Z,4>;
Pair search(const Z& M,const Z& R){
    Sz h=bits(M);
    fullstep=h/2;
    Transform t=top_pair(M,R,fullstep);
    record("search");
    Pair u;
    t.apply(u[1],u[3],M,R);
    u[0].swap(t.b);u[2].swap(t.d);
    return u;
}
void verify_pair(const Z&M,const Z&R,const Pair& u){
    require(0<=R&&R<M);
    Z d=u[0]*u[3];mpz_submul(d.get_mpz_t(),u[1].get_mpz_t(),u[2].get_mpz_t());
    require(d==M||d==-M);
    for(int i:{0,2}){
        d=u[i]*R;d-=u[i+1];require(mpz_divisible_p(d.get_mpz_t(),M.get_mpz_t()));
    }
}
void read_pair(FILE*h,Pair& u){
    for(auto&v:u){
        // mpz_out_raw uses a 4-byte zero for 0.
        require(mpz_inp_raw(v.get_mpz_t(),h)>0);
    }
    require(fgetc(h)==EOF&&!ferror(h));require(!fclose(h));
}
void show_pair(const Z&M,const Z&R,const Pair& u){
    cout<<"basis "<<bits(M)<<" "<<residue(M)<<" "<<residue(R)<<"\n";
    for(auto&v:u)cout<<(v<0?-1:v>0?1:0)<<" "<<bits(v)<<" "<<residue(v)<<" "<<mpz_fdiv_ui(v.get_mpz_t(),1000000009)<<"\n";
    Z t=max(abs(u[0])+abs(u[2]),abs(u[1])+abs(u[3]));
    cout<<"bound_bits "<<bits(t)<<" gap_doubled "<<(2*bits(t)-bits(M))<<"\n";
}
int main(int argc,char**argv){
    begin_work(3800);
    auto initial=beginStage;
    if(argc==2&&string(argv[1])=="test"){
        quiet=true;
        gmp_randclass gen(gmp_randinit_mt);gen.seed(1234);
        size_t cases=0;Sz loss=0;
        for(Sz n:{5,10,34,63,64,65,75,123,124,125,128,193,300,444,1000,1024,1025,13571,32767,50000,1000000})
            for(int j=0;j<20;j++){
                Z m=gen.get_z_bits(n);mpz_setbit(m.get_mpz_t(),n-1);
                Z r=gen.get_z_range(m);
                if(j==0)r=0;else if(j==1)r=1;else if(j==2)r=m/2;else if(j==3)r=m-1;
                else if(j==4)r=m/3+7;
                if(r>=m)r-=m;
                auto u=search(m,r);verify_pair(m,r,u);
                if(j>4)for(auto&v:u)loss=max(loss,bits(v)-n/2);
                cases++;
            }
        cout<<"test "<<cases<<" loss "<<loss<<"\n";
        return 0;
    }
    require(argc==4);verify=string(argv[1])=="verify";require(verify||string(argv[1])=="make");
    FILE*h=fopen(argv[2],"rb");require(h);
    Z M=readnum(h),R=readnum(h);
    require(fgetc(h)==EOF&&!ferror(h));require(!fclose(h));
    require(0<=R&&R<M&&M>1);
    bytesM=mpz_size(M.get_mpz_t())*sizeof(mp_limb_t);
    record("input");
    Pair u;
    if(verify){
        h=fopen(argv[3],"rb");require(h);read_pair(h,u);
    }else{
        u=search(M,R);
        record("lift");
    }
    verify_pair(M,R,u);
    record("certificate");
    if(!verify){
        h=fopen(argv[3],"wb");require(h);
        for(auto&v:u)writenum(h,v);
        require(!fclose(h));
    }
    show_pair(M,R,u);
    cerr<<"steps "<<steps<<" total "<<chrono::duration<double>(Clock::now()-initial).count()<<" max "<<maximum<<"\n";
}
