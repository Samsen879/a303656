// Data format used by "bash code/extend.sh 0 2". All sizes in bytes.
#pragma once
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
#ifdef BRIDGE_FRAMES
#include <zstd.h>
#endif
namespace packed {
using Word=uint64_t;
struct Entry {
    Word q,p,a,b; // the last two fields are M/h, M/g (not sorted)
    bool operator<(const Entry& t) const {return std::tie(q,p)<std::tie(t.q,t.p);}
};
inline void chk(bool ok) { if(!ok)throw std::logic_error("packed data invariant"); }
#if defined(BRIDGE_44)
constexpr unsigned maxbits=44;
constexpr unsigned divcap=8192;
constexpr unsigned rootlimit=2097152;
constexpr Word lastcut=1ull<<43;
#elif defined(BRIDGE_43)
constexpr unsigned maxbits=43;
constexpr unsigned divcap=8192;
constexpr unsigned rootlimit=1048576; // r=1 for q=3, otherwise r<M/5+1
constexpr Word lastcut=1ull<<42;
#elif defined(BRIDGE_MEMORY) || defined(BRIDGE_LOW)
constexpr unsigned maxbits=42;
constexpr unsigned divcap=8192;
constexpr unsigned rootlimit=1048576;
constexpr Word lastcut=1ull<<41;
#else
constexpr unsigned maxbits=39;
constexpr unsigned divcap=2048;
constexpr unsigned rootlimit=524288;
constexpr Word lastcut=1ull<<40;
#endif
constexpr Word cuts[]={3,5,37,101,251,401,601,751,1001,1401,2001,3001,5001,7501,
    9974,15001,20001,30001,50001,70001,100001,150001,200001,300001,500001,700001,
    1000001,2000001,4000001,8000001,1ull<<24,1ull<<27,1ull<<30,1ull<<33,1ull<<37,lastcut};
constexpr int count=sizeof(cuts)/sizeof(Word)-1;
constexpr Word magic=2026122601ull;
#ifdef BRIDGE_FRAMES
constexpr Word output_version=magic+1;
#else
constexpr Word output_version=magic;
#endif
struct Header {Word version,lo,hi,pos[count+1],rows[count+1];};
static_assert(sizeof(Header)==8*(3+2*(count+1)));
inline Word border(Word i){return i?(i<<31):10000000;}
inline std::string path(std::string prefix,int i){return prefix+std::to_string(i)+".pack";}
struct File {
    FILE *f;
    Header head{};
#ifdef BRIDGE_FRAMES
    // Version 2 compresses independent pieces of each slice. A reader built
    // for these blocks can also open version 1 (raw byte stream).
    static constexpr size_t chunk=65536;
    std::vector<unsigned char> plain=std::vector<unsigned char>(chunk);
    std::vector<unsigned char> code=std::vector<unsigned char>(ZSTD_compressBound(chunk));
    size_t len=0,at=0;
    void flushFrame(){
        if(!len)return;
        size_t n=ZSTD_compress(code.data(),code.size(),plain.data(),len,2);
        chk(!ZSTD_isError(n)&&n<=code.size());
        uint32_t size=n;
        chk(fwrite(&size,sizeof size,1,f)==1&&fwrite(code.data(),1,n,f)==n);
        len=0;
    }
    void putByte(unsigned char z){
        if(len==chunk)flushFrame();
        plain[len++]=z;
    }
    int getByte(){
        if(head.version==magic)return getc_unlocked(f);
        if(at==len){
            uint32_t size=0;chk(fread(&size,sizeof size,1,f)==1&&size&&size<=code.size());
            chk(fread(code.data(),1,size,f)==size);
            len=ZSTD_decompress(plain.data(),chunk,code.data(),size);
            chk(!ZSTD_isError(len)&&len&&len<=chunk);
            at=0;
        }
        return plain[at++];
    }
    void resetFrame(){at=len=0;}
    bool ended()const{return at==len;}
#else
    void flushFrame(){}
    void putByte(unsigned char z){chk(putc_unlocked(z,f)!=EOF);}
    int getByte(){return getc_unlocked(f);}
    void resetFrame(){}
    bool ended()const{return true;}
#endif
#ifdef BRIDGE_MEMORY
    File(std::string name,const char *mode):f(buffer_file(name,mode)){chk(f);}
#else
    File(std::string name,const char *mode):f(fopen(name.c_str(),mode)){chk(f);}
#endif
    File(const File&)=delete;
    File& operator=(const File&)=delete;
    void close(){if(f){chk(!fclose(f));f=nullptr;}}
    ~File(){if(f)fclose(f);}
};
struct Writer: File{
    void put(Word x){
        for(;x>=128;x>>=7)putByte((x&127)|128);
        putByte(x);
    }
    Writer(std::string name,Word lo,Word hi,const std::vector<Entry>& rows):File(name,"wb"){
        head.version=output_version;head.lo=lo;head.hi=hi;
        chk(fwrite(&head,sizeof head,1,f)==1);
        size_t j=0;
        for(int s=0;s<=count;s++){
            flushFrame();long off=ftell(f);chk(off>0);head.pos[s]=off;head.rows[s]=j;
            if(s==count)break;
            Word q=1,m=0;
            while(j<rows.size()&&rows[j].q<cuts[s+1]){
                auto e=rows[j];chk(e.q>=cuts[s]&&e.q%2&&e.p%4==3);
                chk(!j||rows[j-1]<e);chk(e.p>lo&&e.p<=hi);
                chk(e.a%2&&e.b%2&&(e.p/2)%e.q==0);
                unsigned a=std::min<Word>(10,e.a/2),b=std::min<Word>(10,e.b/2);
                putByte(a+11*b+128*(e.q!=q));
                if(e.q!=q){put((e.q-q)/2-1);q=e.q;m=lo/(4*q);}
                chk(e.p/(4*q)>=m);put(e.p/(4*q)-m);m=e.p/(4*q);
                if(a==10)put(e.a/2-10);
                if(b==10)put(e.b/2-10);
                j++;
            }
        }
        chk(j==rows.size());chk(!fseek(f,0,SEEK_SET));chk(fwrite(&head,sizeof head,1,f)==1);
        close();
    }
};
struct Reader: File{
    Word q=1,m=0,left=0;
    int slice=-1;
    explicit Reader(std::string name):File(name,"rb"){
        chk(fread(&head,sizeof head,1,f)==1&&(head.version==magic||head.version==output_version));
        chk(head.lo%4==0&&head.hi%4==0&&head.lo<head.hi&&head.hi<=(1ull<<maxbits));
        chk(head.pos[0]==sizeof head&&!head.rows[0]);
#ifdef BRIDGE_LOW
        static_assert(BRIDGE_LOW>0&&BRIDGE_LOW<count);
#ifdef BRIDGE_FUSED
        int stop=head.hi<=(1ull<<39)?count:(head.hi<=(1ull<<41)?16:(head.hi<=(1ull<<42)?11:(head.hi<=(4608ull<<31)?8:5)));
        chk(BRIDGE_LOW<=stop);
#else
        const int stop=BRIDGE_LOW;
#endif
        chk(!fseek(f,0,SEEK_END)&&Word(ftell(f))==head.pos[stop]);
#else
        chk(!fseek(f,0,SEEK_END)&&Word(ftell(f))==head.pos[count]);
#endif
        for(int i=0;i<count;i++)
            chk(head.rows[i]<=head.rows[i+1]&&head.pos[i]<=head.pos[i+1]);
    }
    void start(int s) {
#ifdef BRIDGE_LOW
        chk(s<BRIDGE_LOW);
#endif
        chk(s>=0&&s<count);slice=s;resetFrame();
        chk(!fseek(f,long(head.pos[s]),SEEK_SET));q=1;m=0;left=head.rows[s+1]-head.rows[s];
    }
    Word get() {
        Word t=0;
        for(unsigned r=0;r<42;r+=7){
            int b=getByte();chk(b>=0);t|=Word(b&127)<<r;
            if(b<128)return t;
        }
        chk(false);return 0;
    }
    Entry next(){
        chk(left>0);int c=getByte();chk(c>=0&&c%128<=120);
        if(c>=128){q+=2*(get()+1);m=head.lo/(4*q);c-=128;}
        m+=get();Word a=c%11,b=c/11;
        if(a==10)a+=get();
        if(b==10)b+=get();
        Word p=(4*m+2)*q+1;
        chk(cuts[slice]<=q&&q<cuts[slice+1]&&head.lo<p&&p<=head.hi);
        if(!--left)chk(ended()&&Word(ftell(f))==head.pos[slice+1]);
        return {q,p,2*a+1,2*b+1};
    }
};
}
