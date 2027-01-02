// Here: g++ -std=c++17 -O3 -Wall -Wextra code/unmerge.cpp -o .work/unmerge && .work/unmerge check
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <stdexcept>
#include <string>
struct Row{std::uint32_t p,q,h,g;};
static_assert(sizeof(Row)==16);
static void test(bool v){if(!v)throw std::logic_error("split verification failed");}
int main(int argc,char**argv){
    test(argc==2);bool chk=std::string(argv[1])=="check";
    test(chk||std::string(argv[1])=="recover");
    FILE *full=fopen(".work/full4.bin","rb");
    test(full);
    FILE *part[2];
    part[0]=fopen(".work/rays2b.bin",chk?"rb":"wbx");
    part[1]=fopen(".work/upper4.bin",chk?"rb":"wbx");
    test(part[0]&&part[1]);
    Row x{},y{};std::uint64_t n[2]={};
    while(fread(&x,1,sizeof(x),full)==sizeof(x)){
        test(x.p>10000000&&x.p<=4000000000u);
        int i=x.p>2000000000u;
        if(chk){
            test(fread(&y,1,sizeof(y),part[i])==sizeof(y)&&!memcmp(&x,&y,sizeof(x)));
        }else test(fwrite(&x,1,sizeof(x),part[i])==sizeof(x));
        ++n[i];
    }
    test(feof(full)&&!ferror(full)&&ftell(full)==94650316l*16&&fclose(full)==0);
    test(n[0]+n[1]==94650316);
    for(auto f:part){
        if(chk)test(getc(f)==EOF&&feof(f)&&!ferror(f));
        test(!fclose(f));
    }
    printf("%llu %llu %s PASS\n",(unsigned long long)n[0],(unsigned long long)n[1],argv[1]);
}
