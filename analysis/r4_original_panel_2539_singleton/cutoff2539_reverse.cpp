#include <algorithm>
#include <chrono>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include "cutoff2539_reverse_bits.hpp"
using I=std::int64_t;
std::vector<I> read_array(const char*name){
 auto bytes=std::filesystem::file_size(name);
 if(bytes%8)throw std::runtime_error("array byte alignment");
 std::vector<I> v(bytes/8);
 std::ifstream file(name,std::ios::binary);
 file.read(reinterpret_cast<char*>(v.data()),bytes);
 if(!file||!std::is_sorted(v.begin(),v.end())||std::adjacent_find(v.begin(),v.end())!=v.end())
  throw std::runtime_error("array data");
 return v;
}
int main(int argc,char**argv){
 std::uint32_t endian=1;
 if(*reinterpret_cast<unsigned char*>(&endian)!=1)throw std::runtime_error("little endian host required");
 using namespace reverse2539;
 auto began=std::chrono::steady_clock::now();
 const auto outer=read_array("cutoff2539_reverse_outer.bin");
 const auto inner=read_array("cutoff2539_reverse_inner.bin");
 if(outer.front()<0||outer.back()>=period||inner.front()<0||inner.back()>=period)
  throw std::runtime_error("residue bounds");
 if(maximum-minimum+1>=period)throw std::runtime_error("period width");
 bool benchmark=argc>1&&std::string(argv[1])=="--benchmark";
 std::size_t step=benchmark?std::max<std::size_t>(1,outer.size()/4096):1;
 std::size_t left=inner.size(),right=inner.size(),prefix=inner.size(),suffix=inner.size();
 std::uint64_t count[3]={0,0,0};std::vector<I> answer;
 for(std::size_t h=0;h<outer.size();h+=step){
  const I a=outer[h];
  while(left>0&&inner[left-1]>=period+minimum-a)--left;
  while(right>0&&inner[right-1]>period+maximum-a)--right;
  while(prefix>0&&inner[prefix-1]>maximum-a)--prefix;
  while(suffix>0&&inner[suffix-1]>=2*period+minimum-a)--suffix;
  if(!(prefix<=left&&left<=right&&right<=suffix))throw std::runtime_error("interval order");
  auto visit=[&](std::size_t first,std::size_t end,unsigned layer){
   count[layer]+=end-first;
   for(auto h2=first;h2<end;++h2){
    I t=a+inner[h2]-static_cast<I>(layer)*period;
    if(t<minimum||t>maximum)throw std::runtime_error("candidate bound");
    if(permitted(static_cast<std::uint64_t>(t-minimum)))answer.push_back(t);
   }
  };
  visit(0,prefix,0);visit(left,right,1);visit(suffix,inner.size(),2);
  if(!benchmark&&(h+1)%500000==0)std::cerr<<"outer rows "<<h+1<<" / "<<outer.size()<<", survivors "<<answer.size()<<"\n";
 }
 std::sort(answer.begin(),answer.end());
 auto seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-began).count();
 std::cout<<"{\"benchmark\":"<<(benchmark?"true":"false")<<",\"join_layers\":["<<count[0]<<','<<count[1]<<','<<count[2]<<"],\"count\":"<<count[0]+count[1]+count[2]<<",\"seconds\":"<<seconds<<",\"surviving_t\":[";
 for(std::size_t j=0;j<answer.size();++j){if(j)std::cout<<',';std::cout<<answer[j];}
 std::cout<<"]}\n";
}
