#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>
using std::vector;
using Vec=std::vector<double>;
using Matrix=std::vector<Vec>;

// Exact-in-real-arithmetic solver for P(A) in BUCKET.md, c>0 and beta>=0.
inline Vec project(const Vec& A,double beta,double c) {
    if(!(c>0 && beta>=0 && std::isfinite(c+beta))||A.empty()) throw std::invalid_argument("invalid regularization");
    const double low=*std::min_element(A.begin(),A.end());
    double left=beta+2*c,right=beta*std::sqrt(A.size())+2*c*A.size();
    Vec a=A, p(A.size());
    for(double& x:a) {
        x-=low;
        if(!std::isfinite(x)) throw std::invalid_argument("invalid loss");
    }
    auto total=[&](double lambda) {
        double s=0;
        for(std::size_t i=0;i<a.size();++i) {
            double z=a[i]+lambda;
            double y=(beta+std::sqrt(beta*beta+8*c*z))/(2*z);
            p[i]=y*y;
            s+=p[i];
        }
        return s;
    };
    for(int j=0;j<58;++j) {
        const double mid=left+0.5*(right-left);
        if(mid==left||mid==right) break;
        if(total(mid)>1) left=mid; else right=mid;
    }
    const double sum=total((left+right)/2);
    for(double& x:p) x/=sum;
    return p;
}

// Stored raw losses. Only the benchmark driver can choose the mode.
class Memory {
    Vec latest;
    Matrix percell;
    bool pooled;
public:
    explicit Memory(int k,bool pool):latest(k,-1.),percell(k,Vec(128,-1.)),pooled(pool){}
    double read(int i,int cell) const {
        if(cell<0||cell>=128) throw std::out_of_range("cell");
        return pooled?latest.at(i):percell.at(i).at(cell);
    }
    void store(int i,int cell,double y) {
        percell.at(i).at(cell)=y;
        latest.at(i)=y;
    }
};

