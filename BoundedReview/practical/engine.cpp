#include "base.hpp"
#include "controls.hpp"
namespace cedar {
#include "cedar.hpp"
}
namespace iris {
#include "iris.hpp"
}

struct Game {
    int panel, family, k,T,start;
    double Q,amp;
    Matrix gram;
    const double *mu,*noise,*coin;
    int* actions;
    double *observed,*prob;
    long long* counts;
    template<class P> void play(bool pooled) {
        P policy(k,T,Q,gram);
        Memory mem(k,pooled);
        vector<int> recency(k,-1), cell(k);
        int bursts=0;
        for(int t=0;t<T;++t) {
            std::fill(cell.begin(),cell.end(),0);
            Vec p=policy.propose(t,mem,cell);
            if(int(p.size())!=k) throw std::runtime_error("bad length");
            double total=0;
            int i=-1;
            for(int j=0;j<k;++j) {
                if(!std::isfinite(p[j]) || p[j]<0 || p[j]>1+1e-9) throw std::runtime_error("bad probability");
                if(cell[j]<0 || cell[j]>=128) throw std::runtime_error("cell");
                total+=p[j];
            }
            if(std::abs(total-1)>1e-9) throw std::runtime_error("normalization");
            double u=coin[t]*total, cs=0;
            for(int j=0;j<k;++j) {
                cs+=p[j];
                if(cs>u){ i=j; break; }
            }
            if(i<0 || !(p[i]>0)) throw std::runtime_error("draw");
            actions[t]=i;
            prob[t]=p[i]/total;
            const double x=mu[i], a=noise[t], ber=a<x?1.:0.;
            double y=x;
            if(!panel) {
                if(family==2) y=x+amp*(2*a-1);
                if(family==3 && t>=start && t<start+(T+15)/16) y=ber;
                if(family==4) y=ber;
            } else if(family==1) {
                if(t==0) y=a<.125?1.:(8*x-1)/7.;
                else if(observed[0]==1.) y=ber;
            } else if(family==2) {
                if(i==(t>0?actions[t-1]:0)) y=x+(a<.5?-.18:.18);
            } else if(family==3) {
                int oldest=int(std::min_element(recency.begin(),recency.end())-recency.begin());
                if(i==oldest) y=a<.15?0.:x/.85;
            } else if(t>=2 && actions[t-1]!=actions[t-2] && bursts<(T+7)/8) {
                ++bursts;
                y=ber;
            }
            observed[t]=y;
            recency[i]=t;
            mem.store(i,cell[i],y);
            policy.update(i,y);
        }
        counts[0]=mem.requests;
        counts[1]=mem.populated;
        counts[2]=mem.changed;
        counts[3]=mem.older;
    }
};

extern "C" int trial(int which,int panel,int family,int k,int T,int start,double Q,double amp,
 const double* gram,const double* mu,const double* noise,const double* coin,
 int* actions,double* observed,double* prob,long long* counts) {
    try {
        Matrix G;
        for(int i=0;i<k;++i) G.emplace_back(gram+40*i,gram+40*i+k);
        Game g{panel,family,k,T,start,Q,amp,G,mu,noise,coin,actions,observed,prob,counts};
        switch(which) {
            case 0: g.play<Empirical<1>>(false); break;
            case 1: g.play<Empirical<0>>(false); break;
            case 2: g.play<GP>(false); break;
            case 3: case 4: g.play<Reference>(which==4); break;
            case 5: case 6: g.play<cedar::Policy>(which==6); break;
            case 7: case 8: g.play<iris::Policy>(which==8); break;
            default: return 1;
        }
    } catch(const std::exception&) {return 2;} catch(...) {return 3;}
    return 0;
}

