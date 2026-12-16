// Here: TMPDIR="$PWD/.work" g++ -O3 -Wall -Wextra -std=c++17 code/fermat_crt.cpp -lgmpxx -lgmp -o .work/fcrt && timeout 6800 .work/fcrt make .work/frows.bin .work/fcrt.bin
// Independent remainder check: timeout 6800 .work/fcrt verify .work/frows.bin .work/fcrt.bin
#define SPLIT_AS_LIBRARY
#include "split21.cpp"
#include <cstdio>
#include <fstream>
#include <vector>
#include <cstdint>
struct FR {uint32_t p,r;};
static_assert(sizeof(FR)==8);
const size_t piece=1<<17;
static bool verify=false;
size_t visited=0,done=0;
vector<Z> tree;
void read_block(ifstream& file,size_t n,vector<FR>& row){
    row.resize(n);
    file.read(reinterpret_cast<char*>(row.data()),n*sizeof(FR));
    require(bool(file));
}
Z getproduct(const FR* start,size_t n){
    if(n<16){
        Z a=1;
        for(size_t k=0;k<n;k++){
            require(start[k].p>3&&start[k].p<2000000000&&start[k].r<start[k].p);
            a*=start[k].p;
        }
        return a;
    }
    size_t h=n/2;
    Z a=getproduct(start,h),b=getproduct(start+h,n-h);
    return a*b;
}
void build(ifstream& file,size_t k,size_t n){
    require(k<tree.size()&&n);
    if(n<=piece){
        vector<FR> row;
        read_block(file,n,row);
        tree[k]=getproduct(row.data(),n);
    }else{
        size_t h=n/2;
        build(file,2*k,h);
        build(file,2*k+1,n-h);
        tree[k]=tree[2*k]*tree[2*k+1];
    }
}
void shrink(Z& z){
    Z().swap(z);
}
void layer(const FR* row,size_t n,vector<Z>& w,size_t k){
    require(k<w.size()&&n);
    if(n==1)w[k]=row->p;
    else{
        size_t h=n/2;
        layer(row,h,w,2*k);layer(row+h,n-h,w,2*k+1);
        w[k]=w[2*k]*w[2*k+1];
    }
}
Z update(const Z& val,const Z& f,const Z& m){
    if(verify)return val%m;
    if(val==1)return f%m;
    Z h=val%m;h*=f;h%=m;return h;
}
Z walk(ifstream& file,vector<Z>& w,const FR* rows,size_t n,size_t k,Z s){
    if(!rows&&n<=piece){
        vector<FR> row;
        read_block(file,n,row);
        vector<Z> local(4*n+4);
        layer(row.data(),n,local,1);
        require(local[1]==w[k]);
        Z r=walk(file,local,row.data(),n,1,std::move(s));
        if(++done%128==0)record("block");
        return r;
    }
    if(n==1){
        require(rows&&s>=0&&s<rows->p);
        visited++;
        if(verify){require(s==rows->r);return 0;}
        Z z;
        require(mpz_invert(z.get_mpz_t(),s.get_mpz_t(),w[k].get_mpz_t())!=0);
        z*=rows->r;
        z%=rows->p;
        return z;
    }
    size_t h=n/2;
    Z& a=w[2*k];Z& b=w[2*k+1];
    Z s1=update(s,b,a);
    Z s2=update(s,a,b);
    shrink(s);
    Z u=walk(file,w,rows,h,2*k,std::move(s1));
    Z v=walk(file,w,rows?rows+h:nullptr,n-h,2*k+1,std::move(s2));
    if(!verify){
        u*=b;v*=a;u+=v;
        if(u>=w[k])u-=w[k];
        require(u>=0&&u<w[k]);
    }
    shrink(a);shrink(b);
    return u;
}
void writenum(FILE* h,const Z& a){
    require(mpz_out_raw(h,a.get_mpz_t())>0);
}
Z readnum(FILE* h){
    Z a;require(mpz_inp_raw(a.get_mpz_t(),h)>0);return a;
}
void begin_work(size_t mb){
    rlimit limit{mb<<20,mb<<20};
    require(setrlimit(RLIMIT_AS,&limit)==0);
    mp_set_memory_functions(newblock,changeblock,release);
    beginStage=Clock::now();
}
#ifndef FCRT_LIBRARY
int main(int argc,char** argv){
    begin_work(3720);
    require(argc==4);
    auto initial=beginStage;
    verify=string(argv[1])=="verify";
    require(verify||string(argv[1])=="make");
    ifstream in(argv[2],ios::binary|ios::ate);require(bool(in));
    size_t len=in.tellg(),n=len/8;
    require(8*n==len&&0<n&&n<=50000000);
    in.seekg(0);
    tree.resize(4*((n+piece-1)/piece)+4);
    build(in,1,n);
    in.seekg(0);
    const Z& M=tree[1];
    bytesM=mpz_size(M.get_mpz_t())*sizeof(mp_limb_t);
    record("tree");
    Z R;
    if(verify){
        FILE*h=fopen(argv[3],"rb");require(h);
        require(readnum(h)==M);
        R=readnum(h);
        require(fgetc(h)==EOF&&!ferror(h));require(!fclose(h));
        require(0<=R&&R<M);
        walk(in,tree,nullptr,n,1,R);
    }else{
        R=walk(in,tree,nullptr,n,1,Z(1));
        FILE*h=fopen(argv[3],"wb");require(h);
        writenum(h,M);writenum(h,R);require(!fclose(h));
    }
    require(visited==n&&size_t(in.tellg())==len);
    record("all");
    cout<<"fermat_crt "<<n<<" "<<mpz_sizeinbase(M.get_mpz_t(),2)<<" "<<residue(M)<<" "<<residue(R)
       <<" "<<mpz_fdiv_ui(M.get_mpz_t(),1000000009)<<" "<<mpz_fdiv_ui(R.get_mpz_t(),1000000009)<<"\n";
    cerr<<"total "<<chrono::duration<double>(Clock::now()-initial).count()<<" max "<<maximum<<"\n";
}
#endif
