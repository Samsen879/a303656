// Here: bash code/nonzeroparts.sh
#pragma once
constexpr int cutpoints[]={3,5,37,101,251,401,601,751,1001,1401,2001,3001,5001,7501,9974,
    15001,20001,30001,50001,70001,100001,150001,200001,300001,500001,700001,1000001,2000001,
    4000001,8000001,16777216};
int part(int q){
    return int(std::upper_bound(std::begin(cutpoints),std::end(cutpoints),q)-std::begin(cutpoints))-1;
}
