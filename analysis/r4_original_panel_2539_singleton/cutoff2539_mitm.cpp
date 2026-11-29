#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include "cutoff2539_masks.hpp"
struct Range {std::uint64_t a;std::uint32_t begin,end;std::int64_t offset;};
static_assert(sizeof(Range)==24);
template<class T>std::vector<T> load(const std::string& path){
 std::ifstream f(path,std::ios::binary|std::ios::ate);
 if(!f)throw std::runtime_error("open failed: "+path);
 auto n=f.tellg();if(n<0 || n%sizeof(T))throw std::runtime_error("bad file length");
 std::vector<T> out(static_cast<std::size_t>(n)/sizeof(T));f.seekg(0);
 f.read(reinterpret_cast<char*>(out.data()),n);if(!f)throw std::runtime_error("short read");return out;
}
int main(int argc,char**argv){
 using namespace frozen2539;
 auto t0=std::chrono::steady_clock::now();
 auto b=load<std::uint64_t>("cutoff2539_B.bin");
 auto ranges=load<Range>("cutoff2539_ranges.bin");
 bool benchmark=argc>1&&std::string(argv[1])=="--benchmark";
 std::size_t stride=benchmark?std::max<std::size_t>(1,ranges.size()/4096):1;
 std::uint64_t checked=0;std::vector<std::int64_t> found;
 for(std::size_t r=0;r<ranges.size();r+=stride){
  const auto row=ranges[r];if(row.end>b.size()||row.begin>row.end)throw std::runtime_error("range error");
  checked+=row.end-row.begin;
  for(std::uint32_t j=row.begin;j<row.end;++j){
   auto x=static_cast<std::int64_t>(row.a+b[j])-row.offset;
   if(x<0||x>HI-LO)throw std::runtime_error("interval error");
   if(pass(static_cast<std::uint64_t>(x)))found.push_back(x+LO);
  }
  if(!benchmark&&(r+1)%100000==0)std::cerr<<"ranges "<<r+1<<" / "<<ranges.size()<<", matches "<<checked<<", survivors "<<found.size()<<"\n";
 }
 auto secs=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
 if(!benchmark&&checked!=EXPECTED_MATCHES)throw std::runtime_error("match total error");
 std::sort(found.begin(),found.end());
 std::cout<<"{\"benchmark\":"<<(benchmark?"true":"false")<<",\"checked\":"<<checked<<",\"seconds\":"<<secs<<",\"surviving_t\":[";
 for(std::size_t j=0;j<found.size();++j){if(j)std::cout<<',';std::cout<<found[j];}
 std::cout<<"]}\n";
 if(!benchmark&&(found.size()!=1||found[0]!=0))return 2;
}
