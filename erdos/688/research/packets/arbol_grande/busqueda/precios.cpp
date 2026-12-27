// B-312. Búsqueda heurística, separada del verificador entero.
// Se adapta el gradiente de B-307, tabla_fija/busqueda/dual.cpp.
// La fase nunca se convierte a un entero de máquina. Solo entran sus residuos.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

using namespace std;
using V = vector<double>;
using I = vector<int>;

I primes(int m) {
    I out;
    for (int p = 7; p <= m; ++p) {
        bool ok = true;
        for (int j = 2; j * j <= p; ++j) {
            if (p % j == 0) { ok = false; break; }
        }
        if (ok) out.push_back(p);
    }
    return out;
}

struct Smooth {
    int m;
    I current, freeP, front, pin, terms;
    V vals;

    // En modo familia se paga aparte la clase del último primo del prefijo.
    // Se permiten pesos positivos en esa clase y en las de sus hermanos.
    Smooth(int m0, const I &P, const I &residues, int family): m(m0), vals(m+1) {
        for (int p : primes(m)) {
            if (find(P.begin(), P.end(), p) == P.end()) freeP.push_back(p);
        }
        for (int x = 1; x <= m; ++x) {
            bool ok = true;
            for (size_t i = 0; i < P.size()-family; ++i) {
                if (x % P[i] == residues[i]) ok = false;
            }
            if (ok) current.push_back(x);
        }
        I pos(m+1, -1);
        for (size_t j = 0; j < current.size(); ++j) pos[current[j]] = int(j);
        // terms[pin[h]..pin[h+1]) enumera una clase con dos o más sitios.
        // Las clases de un solo sitio quedan dominadas por la opción 1.
        for (int p : freeP) {
            front.push_back(int(pin.size()));
            for (int r = 1; r <= min(p, m-p); ++r) {
                int i = int(terms.size());
                for (int x = r; x <= m; x += p) {
                    if (pos[x] >= 0) terms.push_back(pos[x]);
                }
                if (int(terms.size()) - i >= 2) pin.push_back(i);
                else terms.resize(i);
            }
        }
        pin.push_back(int(terms.size()));
        front.push_back(int(pin.size()-1));
    }

    double evaluate(const V &w, double mu, V &grad, double &truegap) {
        fill(grad.begin(), grad.end(), -1.);
        double value = -accumulate(w.begin(), w.end(), 0.);
        truegap = -value;
        for (size_t pi = 0; pi < freeP.size(); ++pi) {
            int cnt = 0, l = front[pi], r = front[pi+1];
            double hi = 1;
            for (int h = l; h < r; ++h) {
                double t = 0;
                for (int j = pin[h]; j < pin[h+1]; ++j) t += w[terms[j]];
                vals[h-l] = t;
                hi = max(hi, t);
            }
            truegap -= hi;
            double lo = hi - mu;
            vals[r-l] = 1;
            double sum = 0;
            for (int h = 0; h <= r-l; ++h) {
                if (vals[h] > lo) { ++cnt; sum += vals[h]-lo; }
            }
            double level = lo + (sum-mu)/cnt;
            for (;;) {
                double u = 0;
                int k = 0;
                for (int h = 0; h <= r-l; ++h) {
                    if (vals[h] > level) { ++k; u += vals[h]-level; }
                }
                if (k >= cnt || k == 0) break;
                level += (u-mu)/k;
                cnt = k;
            }
            double sq = 0;
            for (int h = l; h <= r; ++h) {
                double f = (vals[h-l]-level)/mu;
                if (f <= 0) continue;
                sq += f*f;
                if (h < r) {
                    for (int j = pin[h]; j < pin[h+1]; ++j) grad[terms[j]] += f;
                }
            }
            value += level + mu*sq/2;
        }
        return value;
    }

    double solve(int steps, int passes, double target, V &result) {
        int nu = int(current.size());
        V x(nu), y(nu), z(nu), g(nu), best(nu);
        double opt = -1e9;
        for (int i = 0; i < nu; ++i) {
            x[i] = min(1.0, 2.7*min(current[i], m+1-current[i])/m);
        }
        y = x;
        double lips = 45., mu = 0.65;
        for (int pass = 0; pass < passes; ++pass) {
            double old = 0., gap = 0.;
            y = x;
            int t = 0;
            int kmax = steps + pass*steps/3;
            for (int k = 0; k < kmax; ++k) {
                double f = evaluate(y, mu, g, gap);
                if (gap > opt) { best = y; opt = gap; }
                if (t > 0 && f > old + 1.e-10) {
                    lips = min(480., lips*1.35);
                    y = x;
                    t = 0;
                    continue;
                }
                if (t > 0 && (t & 7) == 0) lips = max(5., lips*0.91);
                double alpha = double(t)/(t+3);
                for (int i = 0; i < nu; ++i) {
                    z[i] = clamp(y[i]-(mu/lips)*g[i], 0., 1.);
                    y[i] = clamp(z[i]+alpha*(z[i]-x[i]), 0., 1.);
                }
                x.swap(z);
                old = f + mu*0.000005;
                ++t;
                if (opt > target) { result = best; return opt; }
            }
            if (pass >= 2 && old > mu*0.01 && gap < -0.5) break;
            mu *= 0.45;
            if (opt > 0.0001 && (pass >= 9 || (opt > .2 && pass >= 5)
                                             || (opt > .6 && pass >= 4))) break;
        }
        result = best;
        return opt;
    }
};

// R <= 2^24, m <= 800 y p >= 7. Una clase tiene a lo sumo 115 sitios.
// El margen, que combina muchas clases, sí se acumula en 64 bits.
struct Price {
    I costs, w;
    int64_t gap;

    Price(const Smooth &s, const V &best, int R): w(s.m) {
        for (size_t j = 0; j < best.size(); ++j) {
            w[s.current[j]-1] = int(round(best[j]*R));
        }
        gap = accumulate(w.begin(), w.end(), 0LL);
        for (int p : s.freeP) {
            I row(p);
            for (int i = 0; i < s.m; ++i) row[i%p] += w[i];
            int mx = *max_element(row.begin(), row.end());
            costs.push_back(mx);
            gap -= mx;
        }
    }
};

int main() {
    int m, k, steps, passes, family;
    double target;
    while (cin >> m >> k >> steps >> passes >> target >> family) {
        if (k <= 0 || k > 140 || m > 800 || m < 100 || steps <= 0 || steps > 1000
                || passes < 1 || passes > 30 || (family != 0 && family != 1)) return 2;
        I P(k), A(k);
        for (int &p : P) if (!(cin >> p) || p < 7 || p > m) return 2;
        for (int i = 0; i < k; ++i) {
            if (!(cin >> A[i]) || A[i] < 0 || A[i] >= P[i]) return 2;
        }
        Smooth s(m, P, A, family);
        V best;
        double val = s.solve(steps, passes, target, best);
        cout << val;
        if (val > 0) {
            for (int R : {16,32,64,128,256,512,1024,4096,16384,65536,16777216}) {
                if (val*R < 7 && R < 16777216) continue;
                Price it(s, best, R);
                if (it.gap <= 0 || (it.gap < 0.7*R*val && R < 16777216)) continue;
                for (int x : it.w) cout << " " << x;
                for (int x : it.costs) cout << " " << x;
                break;
            }
        }
        cout << endl;
    }
    return 0;
}
