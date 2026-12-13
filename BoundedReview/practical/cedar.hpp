#pragma once
#include "base.hpp"

struct Policy {
    int k, horizon, repeats = 0;
    double budgetRate, radius, scatter = 0;
    Matrix cov;
    Vec fit, mean, within, noise;
    vector<int> count;

    Policy(int K, int T, double Q, const Matrix& gram)
        : k(K), horizon(T), budgetRate(Q / T), radius(std::sqrt(Q)),
          cov(gram), fit(K, 0.5),
          mean(K), within(K), noise(K), count(K) {
        for (int i = 0; i < k; ++i) {
            for (double& entry : cov[i]) entry = 0.09 + 0.0225 * entry;
            cov[i][i] += 0.0036;
        }
    }

    Vec propose(int t, const Memory& history, vector<int>& cell) {
        if (radius == 0) {
            int best = std::min_element(mean.begin(), mean.end()) - mean.begin();
            Vec p(k);
            p[t < k ? t : best] = 1;
            return p;
        }
        const double pooled = (6 * budgetRate + scatter) / (6 + repeats);
        const double opportunities = (horizon - t) / std::sqrt(double(k));
        Vec score(k);
        for (int i = 0; i < k; ++i) {
            const int df = std::max(0, count[i] - 1);
            noise[i] = std::min(0.25, (4 * pooled + within[i]) / (4 + df));
            const double s = std::max(1e-12, cov[i][i]);
            const double effective = opportunities * s / (s + noise[i]);
            const double optimistic = fit[i] - 0.7 * std::sqrt(2 * s * std::log1p(effective));
            score[i] = std::clamp(optimistic, mean[i] - radius, mean[i] + radius);
        }
        const double beta = 0.36 * std::sqrt(pooled / (t + k));
        Vec p = project(score, beta, 1e-11);
        const double uniform = 1.0 / (double(horizon) * horizon);
        for (int i = 0; i < k; ++i) {
            p[i] = (1 - uniform) * p[i] + uniform / k;
            cell[i] = int(-std::log2(p[i]));
            const double previous = history.read(i, cell[i]);
            if (previous >= 0 && count[i] > 1) {
                const double delta = previous - mean[i];
                const double local = std::min(0.25, delta * delta * count[i] / (count[i] - 1));
                noise[i] = 0.5 * (noise[i] + local);
            }
        }
        return p;
    }

    void update(int i, double loss) {
        const double diff = loss - mean[i];
        ++count[i];
        mean[i] += diff / count[i];
        if (radius == 0) return;
        if (count[i] > 1) {
            const double increment = std::max(0.0, diff * (loss - mean[i]));
            within[i] += increment;
            scatter += increment;
            ++repeats;
        }
        const double denom = cov[i][i] + std::max(1e-9, noise[i]);
        const double residual = loss - fit[i];
        const Vec column = cov[i];
        for (int a = 0; a < k; ++a) {
            const double gain = column[a] / denom;
            fit[a] += gain * residual;
            for (int b = 0; b <= a; ++b) {
                cov[a][b] -= gain * column[b];
                cov[b][a] = cov[a][b];
            }
        }
    }
};
