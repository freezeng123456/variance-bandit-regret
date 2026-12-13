#pragma once
#include "base.hpp"

struct Policy {
    int k, horizon;
    double budgetVar, repeatSS = 0;
    int repeats = 0;
    Matrix cov;
    Vec center, rawMean, ss, observationVar;
    vector<int> n;

    Policy(int K, int T, double Q, const Matrix& gram)
        : k(K), horizon(T), budgetVar(Q > 0 ? std::max(1e-6, Q/T) : 0.), cov(gram), center(K, .5),
          rawMean(K), ss(K), observationVar(K), n(K) {
        for (int i = 0; i < k; ++i) {
            for (int j = 0; j < k; ++j) {
                cov[i][j] = .25 + .032 * gram[i][j] + .008 * (i == j);
            }
        }
    }

    Vec propose(int t, const Memory& history, vector<int>& cell) {
        if (budgetVar == 0) {
            Vec p(k);
            const int best = std::min_element(rawMean.begin(), rawMean.end()) - rawMean.begin();
            p[t < k ? t : best] = 1;
            return p;
        }
        const double prior = budgetVar;
        const double pooled = (8 * prior + repeatSS) / (8 + repeats);
        const double base = std::clamp(pooled, .15 * prior, .25);
        Vec score(k);
        for (int i = 0; i < k; ++i) {
            const double left = double(horizon - t) / (k * (1 + n[i]));
            const double bonus = std::sqrt(.9 * std::max(0., cov[i][i]) * std::log1p(left));
            score[i] = std::clamp(center[i], 0., 1.) - bonus;
        }
        const double beta = .18 * std::sqrt(base / (1 + t));
        Vec p = project(score, beta, 1e-5 / (1 + t));
        for (int i = 0; i < k; ++i) {
            cell[i] = std::clamp(int(-std::log2(p[i])), 0, 127);
            const double prev = history.read(i, cell[i]);
            const int df = std::max(0, n[i] - 1);
            const double local = (4 * base + ss[i]) / (4 + df);
            // A single noisy visit should not make a site look nearly certain.
            const double floorVar = n[i] ? .15 * prior : std::max(.15 * prior, .1 * std::sqrt(prior));
            const double v = std::clamp(local, floorVar, .25);
            observationVar[i] = v;
            if (prev >= 0) {
                const double d = prev - std::clamp(center[i], 0., 1.);
                const double surprise = std::min(6., d*d / v);
                observationVar[i] *= .75 + .4 * surprise;
            }
        }
        return p;
    }

    void update(int i, double loss) {
        const double delta = loss - rawMean[i];
        ++n[i];
        rawMean[i] += delta / n[i];
        const double inc = delta * (loss - rawMean[i]);
        ss[i] += inc;
        repeatSS += inc;
        if (n[i] > 1) ++repeats;
        if (budgetVar == 0) return;
        const Vec column = cov[i];
        const double denominator = observationVar[i] + std::max(0., column[i]);
        const double residual = loss - center[i];
        for (int j = 0; j < k; ++j) {
            const double gain = column[j] / denominator;
            center[j] += gain * residual;
            for (int r = 0; r <= j; ++r) {
                cov[j][r] -= gain * column[r];
                if (r != j) cov[r][j] = cov[j][r];
            }
        }
    }
};
