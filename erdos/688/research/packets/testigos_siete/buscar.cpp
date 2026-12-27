// Erdős 688, B-306. Búsqueda determinista de coberturas para el corte inclusivo 7.
// Solo produce testigos positivos. El control de los datos es verificar.py.
#include <algorithm>
#include <functional>
#include <cstdint>
#include <charconv>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <utility>
#include <vector>

using namespace std;

enum Metodo { Redondeo, Haz, Profundidad };

struct Ensayo {
    int n, centro, tope, pasos, grupo;
    uint64_t semilla;
    Metodo metodo = Redondeo;
};

// Índices internos 0,...,n-1. Fijamos el prefijo de primos hasta tope
// en centro. Los demás primos quedan libres con todas sus clases.
const Ensayo ensayos[] = {
    {906,420,103,71,3,7892542753051945247ULL},
    {887,366,79,49,4,16821555547710548932ULL},
    {886,436,83,71,2,18052207652674047009ULL},
    {883,391,73,78,2,315461710138137507ULL},
    {882,420,79,34,5,18407011071877243074ULL},
    {880,392,79,62,4,7868313503357865125ULL},
    {876,376,103,76,4,1585452493228567427ULL},
    {862,361,83,58,4,18111599110116132479ULL},
    {858,394,83,41,4,6110859615196746493ULL},
    {856,420,97,56,6,15661428992192370621ULL},
    {852,357,103,43,4,18288927640841711523ULL},
    {838,354,89,42,3,7181057892773427950ULL},
    {829,386,103,52,7,14323911704914648403ULL},
    {828,389,89,41,5,10285318165046440210ULL},
    {826,362,97,43,2,15869641831316596082ULL},
    {822,375,73,62,5,4062985394841347312ULL},
    {820,382,73,50,6,10814457990613023027ULL},
    {810,394,103,79,5,1403969994730707901ULL},
    {808,349,97,50,3,1050809100353031498ULL},
    {797,374,79,71,6,14475922047501673055ULL},
    {796,372,79,49,4,6399329246723918335ULL},
    {787,369,83,34,4,2637543171731428992ULL},
    {786,362,89,37,4,8472445140636080181ULL},
    {773,322,83,54,4,10763482220997576844ULL},
    {772,381,73,49,7,9707671097404786852ULL},
    {769,309,73,78,6,11535242992800975347ULL},
    {768,319,83,56,5,11808837051817440522ULL},
    {761,371,97,41,4,5799565517584785992ULL},
    {760,378,79,52,7,13283609417982669367ULL},
    {757,378,73,63,4,5094349810421209045ULL},
    {756,377,89,37,2,35734712633325273ULL},
    {751,372,97,57,7,5844991292925378705ULL},
    {750,371,97,43,4,8198421262162531821ULL},
    {743,370,103,37,4,2140544000285859607ULL},
    {742,369,79,29,2,6725703006439496888ULL},
    {739,366,61,60,12,1ULL,Haz},
    {733,352,89,144,0,1ULL,Profundidad},
};

bool primo(int p) {
    for (int d = 2; d*d <= p; ++d)
        if (p % d == 0) return false;
    return p >= 2;
}

struct Clase {
    int i, r;             // índice en libres y residuo en base 0
    vector<int> sitios;   // tras retirar el prefijo
};

struct Nodo {
    int pendientes, disponibles;
    vector<int> peso;     // -1 si ya cubierto
    vector<int> elegido;  // -1 si el primo sigue disponible
    vector<int> activas;  // índices de clases que aún se consideran
    // Datos auxiliares para el método del haz.
    int prioridad = 0;
    uint64_t clave = 0;
    vector<int> opciones;
};

struct Busqueda {
    Ensayo e;
    uint64_t semilla;
    int escala;
    vector<int> libres, iniciales;
    vector<Clase> clases;
    vector<int> hits, maximo, mejor, votos, carga;
    int nodos = 0;

    // Xorshift64. Solo desempates y selección de ramas.
    int azar(int k) {
        semilla ^= semilla << 13;
        semilla ^= semilla >> 7;
        semilla ^= semilla << 17;
        return int((uint64_t(uint32_t(semilla)) * k) >> 32);
    }

    explicit Busqueda(Ensayo caso) :
        e(caso), semilla(e.semilla),
        escala(e.metodo == Profundidad ? 1000000 : 10000) {
        vector<bool> cubierto(e.n, false);
        for (int p = 7; p <= e.n; ++p) if (primo(p)) {
            if (p <= e.tope) {
                for (int x = e.centro % p; x < e.n; x += p) cubierto[x] = true;
            } else libres.push_back(p);
        }
        for (int x = 0; x < e.n; ++x)
            if (!cubierto[x]) iniciales.push_back(x);
        for (int i = 0; i < int(libres.size()); ++i) {
            int p = libres[i];
            for (int r = 0; r < p && r+p < e.n; ++r) {
                Clase f{i, r, {}};
                for (int x = r; x < e.n; x += p)
                    if (!cubierto[x]) f.sitios.push_back(x);
                if (f.sitios.size() >= 2) clases.push_back(move(f));
            }
        }
        hits.resize(e.n);
        maximo.resize(libres.size());
        mejor.resize(libres.size());
        votos.resize(clases.size());
        carga.resize(clases.size());
    }

    Nodo raiz() const {
        Nodo a;
        a.pendientes = int(iniciales.size());
        a.disponibles = int(libres.size());
        a.peso.assign(e.n, -1);
        for (int x : iniciales) a.peso[x] = escala;
        a.elegido.assign(libres.size(), -1);
        a.activas.resize(clases.size());
        iota(a.activas.begin(), a.activas.end(), 0);
        return a;
    }

    void fijar(Nodo& a, int k) const {
        const Clase& f = clases[k];
        a.elegido[f.i] = f.r;
        --a.disponibles;
        for (int x : f.sitios)
            if (a.peso[x] >= 0) a.peso[x] = -1, --a.pendientes;
        // Una clase que solo aporta un sitio puede esperar al final.
        a.activas.erase(remove_if(a.activas.begin(), a.activas.end(), [&](int j) {
            const Clase& g = clases[j];
            if (g.i == f.i) return true;
            int nuevos = 0;
            for (int x : g.sitios) nuevos += a.peso[x] >= 0;
            return nuevos < 2;
        }), a.activas.end());
    }

    // D = peso pendiente menos las contribuciones máximas. Cada primo
    // dispone también de la opción de un sitio, valorada en escala.
    int evaluar(const Nodo& a, bool contar) {
        int d = 0;
        fill(hits.begin(), hits.end(), 0);
        fill(maximo.begin(), maximo.end(), escala);
        fill(mejor.begin(), mejor.end(), -1);
        for (int x : iniciales) d += max(0, a.peso[x]);
        for (int k : a.activas) {
            const Clase& f = clases[k];
            int carga_f = 0;
            for (int x : f.sitios) carga_f += max(0, a.peso[x]);
            carga[k] = carga_f;
            if (carga_f > maximo[f.i]) {
                maximo[f.i] = carga_f;
                mejor[f.i] = k;
            }
        }
        for (int i = 0; i < int(libres.size()); ++i) if (a.elegido[i] < 0) {
            d -= maximo[i];
            int k = mejor[i];
            if (k >= 0) {
                if (contar) ++votos[k];
                for (int x : clases[k].sitios) ++hits[x];
            }
        }
        return d;
    }

    void filtrar(Nodo& a, int d) const {
        a.activas.erase(remove_if(a.activas.begin(), a.activas.end(), [&](int k) {
            return carga[k] < maximo[clases[k].i] + d;
        }), a.activas.end());
    }

    // Descenso por subgradientes de -D, con proyección a [0, escala].
    // Se cuentan los máximos frecuentes al pasar el primer tercio.
    int optimizar(Nodo& a, int profundidad, int amplitud) {
        bool inicio = profundidad == 0;
        int pasos = e.pasos, factor = 26;
        if (e.metodo == Redondeo) {
            if (inicio) pasos *= 3;
            amplitud = inicio ? 1900 : 600;
            factor = 17;
        } else if (e.metodo == Haz) {
            if (inicio) pasos *= 10, amplitud = 1500;
            factor = inicio ? 140 : 40;
        } else if (inicio) pasos *= 5, amplitud = 140000;
        int mayor = -1000000000;
        vector<int> guardado;
        for (int k : a.activas) votos[k] = 0;
        for (int t = 0; t < pasos; ++t) {
            int d = evaluar(a, t >= pasos/3);
            if (d > 0) return d;
            if (d > mayor) {
                mayor = d;
                if (e.metodo != Redondeo) guardado = a.peso;
            }
            if (e.metodo == Profundidad && t && t % 8 == 0) {
                filtrar(a, d);
                if (a.activas.empty()) return 1;
            }
            int paso = max(1, amplitud * pasos / (pasos + factor*t));
            // Convención exacta para el único empate que el prototipo
            // redondeaba hacia abajo en coma flotante (1560 pasa a 1559).
            if (e.metodo == Redondeo && inicio && 78*t == pasos) --paso;
            for (int x : iniciales) if (a.peso[x] >= 0)
                a.peso[x] = clamp(a.peso[x] + paso*(1-hits[x]), 0, escala);
        }
        if (e.metodo != Redondeo) {
            a.peso = move(guardado);
            evaluar(a, false);
            filtrar(a, mayor);
        }
        return mayor;
    }

    // Asigna en cada ronda las clases más votadas de varios primos.
    bool redondear(Nodo& a) {
        for (int etapa = 0; a.pendientes > a.disponibles; ++etapa) {
            if (optimizar(a, etapa, 0) > 0) return false;
            fill(mejor.begin(), mejor.end(), -1);
            for (int k : a.activas) {
                int& z = mejor[clases[k].i];
                if (votos[k] > 0 && (z < 0 || votos[k] > votos[z])) z = k;
            }
            vector<pair<int, int>> orden;
            for (int i = 0; i < int(libres.size()); ++i) if (mejor[i] >= 0) {
                int puntos = 1024*votos[mejor[i]] + azar(120*e.pasos*(etapa ? 1 : 3));
                orden.emplace_back(puntos, i);
            }
            sort(orden.rbegin(), orden.rend());
            int usados = 0;
            for (auto [valor, i] : orden) {
                int k = mejor[i], ganancia = 0;
                for (int x : clases[k].sitios) ganancia += a.peso[x] >= 0;
                if (ganancia < 2) continue;
                fijar(a, k);
                if (++usados == e.grupo || a.pendientes <= a.disponibles) break;
            }
            if (!usados) return false;
        }
        return true;
    }

    // Ramifica sobre una clase. Primero prueba incluirla, después excluirla.
    // Si algunos primos ya precisan una clase múltiple, prioriza aquellos
    // con pocas opciones según el peso actual.
    bool profundidad(Nodo& a, int nivel = 0) {
        int amplitud = 50000;
        while (++nodos <= 14000) {
            if (a.pendientes <= a.disponibles) return true;
            if (a.activas.empty()) return false;
            int d = optimizar(a, nivel, amplitud);
            if (d > 0) return false;
            int paso = nivel ? e.pasos : 5*e.pasos;
            int pivote = -1, mejor_puntaje = -1;
            vector<int> cantidad(libres.size(), 0);
            for (int k : a.activas) {
                ++cantidad[clases[k].i];
                if (votos[k] > 0) {
                    int v = 1024*votos[k] + azar(paso*36);
                    if (v > mejor_puntaje) pivote = k, mejor_puntaje = v;
                }
            }
            int raro = -1, coste = 1000000;
            for (int i = 0; i < int(libres.size()); ++i) {
                if (a.elegido[i] >= 0 || maximo[i] + d <= escala) continue;
                if (!cantidad[i]) return false;
                int v = 16*cantidad[i] + libres[i]/4;
                if (v < coste) raro = i, coste = v;
            }
            if (raro >= 0) {
                mejor_puntaje = -1;
                for (int k : a.activas) if (clases[k].i == raro) {
                    int v = 1024*votos[k] + azar(paso*36);
                    if (v > mejor_puntaje) pivote = k, mejor_puntaje = v;
                }
            }
            if (a.activas.empty()) return false;
            if (pivote < 0) pivote = a.activas[azar(int(a.activas.size()))];
            Nodo hijo = a;
            fijar(hijo, pivote);
            if (profundidad(hijo, nivel+1)) {
                a = move(hijo);
                return true;
            }
            a.activas.erase(find(a.activas.begin(), a.activas.end(), pivote));
            amplitud = 30000;
        }
        return false;
    }

    // El haz retiene varios prefijos. Inicialmente se ramifica en el
    // siguiente primo. Luego se consideran todos los disponibles.
    bool puntuar(Nodo& a, int nivel) {
        int d = optimizar(a, nivel, a.pendientes >= 150 ? 520 : 300);
        if (d > 0) return false;
        int pasos = nivel ? e.pasos : 10*e.pasos;
        bool fijo = nivel < int(libres.size()) && libres[nivel] <= 191;
        vector<pair<int, int>> opciones;
        for (int k : a.activas) {
            int i = clases[k].i;
            if (fijo && i != nivel) continue;
            int puntos = 10000*votos[k]/pasos + azar(fijo ? 300 : 1400)
                       - (maximo[i] - carga[k]);
            opciones.emplace_back(puntos, k);
        }
        a.prioridad = -d + azar(150);
        int m = min(4, int(opciones.size()));
        partial_sort(opciones.begin(), opciones.begin()+m, opciones.end(), greater<>());
        a.opciones.clear();
        for (int j = 0; j < m; ++j) a.opciones.push_back(opciones[j].second);
        return m > 0;
    }

    bool haz(Nodo& a) {
        if (!puntuar(a, 0)) return false;
        vector<Nodo> actual{a};
        for (int nivel = 1; !actual.empty(); ++nivel) {
            vector<Nodo> nuevos;
            unordered_set<uint64_t> vistos;
            for (const Nodo& padre : actual) for (int k : padre.opciones) {
                Nodo hijo = padre;
                fijar(hijo, k);
                if (hijo.pendientes <= hijo.disponibles) {
                    a = move(hijo);
                    return true;
                }
                // Deduplicación heurística. Una colisión solo descarta una rama.
                uint64_t z = (k + 12345u)*0xbf58476d1ce4e5b9ull;
                hijo.clave ^= (z ^ (z >> 30))*0x94d049bb133111ebull;
                if (!vistos.insert(hijo.clave).second) continue;
                if (puntuar(hijo, nivel)) nuevos.push_back(move(hijo));
            }
            int m = min(e.grupo, int(nuevos.size()));
            partial_sort(nuevos.begin(), nuevos.begin()+m, nuevos.end(),
                         [](const Nodo& x, const Nodo& y) {
                             return x.prioridad > y.prioridad;
                         });
            nuevos.resize(m);
            actual = move(nuevos);
        }
        return false;
    }

    bool emitir() {
        Nodo a = raiz();
        bool exito = e.metodo == Haz ? haz(a)
                   : e.metodo == Profundidad ? profundidad(a)
                   : redondear(a);
        if (!exito) return false;
        int x = 0, i = 0;
        vector<int> residuos;
        vector<bool> cubierto(e.n + 1, false);
        for (int p = 7; p <= e.n; ++p) if (primo(p)) {
            int r = e.centro % p;
            if (p > e.tope) {
                r = a.elegido[i++];
                if (r < 0) {
                    while (x < e.n && a.peso[x] < 0) ++x;
                    r = x == e.n ? 0 : (x++) % p;
                }
            }
            r = (r+1) % p;
            residuos.push_back(r);
            for (int t = r ? r : p; t <= e.n; t += p) cubierto[t] = true;
        }
        if (find(cubierto.begin()+1, cubierto.end(), false) != cubierto.end())
            throw runtime_error("queda un hueco en " + to_string(e.n));
        cout << "  {\"n\":" << e.n << ",\"q\":7,\"residuos\":[";
        for (size_t j = 0; j < residuos.size(); ++j)
            cout << (j ? "," : "") << residuos[j];
        cout << "]}";
        return true;
    }
};

int entero(const string& s) {
    int valor;
    auto r = from_chars(s.data(), s.data() + s.size(), valor);
    if (r.ec != errc{} || r.ptr != s.data() + s.size()) return -1;
    return valor;
}

int main(int argc, char** argv) {
    if (argc != 1) {
        // Exploración opcional. Centro en base 1. Para el prefijo 7,11,13
        // se admiten las 1001 posiciones del periodo completo.
        if (argc == 5 && string(argv[1]) == "--buscar") {
            int n = entero(argv[2]), centro = entero(argv[3]), tope = entero(argv[4]);
            if (n >= 301 && n <= 906 && centro >= 1 && centro <= 1001 &&
                tope >= 13 && tope <= 113) {
                Busqueda b({n, centro - 1, tope, 77, 0, 1ULL, Profundidad});
                if (b.emitir()) {
                    cout << '\n';
                    return 0;
                }
                cerr << "Sin testigo en esta exploración. No prueba imposibilidad.\n";
                return 1;
            }
        }
        cerr << "Uso: buscar [--buscar n centro tope]\n";
        return 2;
    }
    cout << "[\n";
    bool primero = true;
    for (const auto& e : ensayos) {
        if (!primero) cout << ",\n";
        if (!Busqueda(e).emitir()) {
            cerr << "No se reprodujo el testigo de " << e.n << '\n';
            return 1;
        }
        primero = false;
    }
    cout << "\n]\n";
}
