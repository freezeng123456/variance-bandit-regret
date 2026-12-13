#pragma once
#include "base.hpp"

template<int type> struct Empirical {
    int k,T;
    Vec total;
    vector<int> count;
    Empirical(int k,int t,double,const Matrix&):k(k),T(t),total(k),count(k){}
    Vec propose(int t,const Memory&, vector<int>&){
        int a=t;
        if(t>=k) {
            double best=std::numeric_limits<double>::infinity();
            for(int i=0;i<k;++i) {
                double score=total[i]/count[i];
                if(type) score-=std::sqrt(std::max(0.,std::log(double(T)/(k*count[i])))/count[i]);
                if(score<best) { best=score; a=i; }
            }
        }
        Vec p(k);
        p[a]=1;
        return p;
    }
    void update(int i,double loss) { ++count[i]; total[i]+=loss; }
};

struct GP {
    int k;
    double noise;
    Matrix cov;
    Vec mean;
    GP(int k,int t,double q,const Matrix& gram):k(k),noise(std::max(1e-8,q/t)),cov(gram),mean(k,0.5) {
        for(auto& row:cov) for(auto& e:row) e*=.04;
    }
    Vec propose(int,const Memory&,vector<int>&) {
        int a=0;
        double best=std::numeric_limits<double>::infinity();
        for(int i=0;i<k;++i) {
            double score=mean[i]-1.5*std::sqrt(std::max(0.,cov[i][i]));
            if(score<best) {a=i; best=score;}
        }
        Vec p(k);
        p[a]=1.;
        return p;
    }
    void update(int i,double y){
        const double diff=y-mean[i], den=noise+cov[i][i];
        const Vec v=cov[i];
        for(int j=0;j<k;++j) {
            const double gain=v[j]/den;
            mean[j]+=gain*diff;
            for(int l=0;l<k;++l) cov[j][l]-=gain*v[l];
        }
    }
};

struct Reference {
    int k,T;
    double Q,logB,c,beta;
    Vec A, m, p;
    Reference(int k,int T,double Q,const Matrix&): k(k),T(T),Q(Q),A(k),m(k) {
        double L=1+std::log(double(T)/k), q=Q/k;
        if(Q>0 && q<L) {
            const double H=std::log(std::exp(1.)+L/q);
            logB=H/2; c=1/H; beta=2*std::sqrt(k);
        } else {
            logB=1; c=1; beta=2*std::sqrt(Q);
        }
    }
    Vec propose(int t,const Memory& memory,vector<int>& cell) {
        if(Q==0) {
            int i=t<k?t:int(std::min_element(m.begin(),m.end())-m.begin());
            Vec result(k);
            result[i]=1.;
            return result;
        }
        const Vec z=project(A,beta,c);
        Vec hinted=A;
        for(int i=0;i<k;++i) {
            if(z[i]<1./T) {
                m[i]=0; cell[i]=127;
            } else {
                double e=std::log(k*z[i])/logB;
                cell[i]=64+int(std::floor(e));
                if(cell[i]<0||cell[i]>=127) throw std::runtime_error("interval range");
                m[i]=std::max(0.,memory.read(i,cell[i]));
            }
            hinted[i]+=m[i];
        }
        p=project(hinted,beta,c);
        return p;
    }
    void update(int i,double y) {
        if(Q==0) { m[i]=y; return; }
        for(int j=0;j<k;j++) A[j]+=m[j];
        A[i]+=std::max(-c,y-m[i])/p[i];
    }
};
