# Lectura independiente 30 · B-341

Registro previo a la consulta del informe, el dictamen del autor y las pruebas. Leí mediante `git show` únicamente estas dos entradas matemáticas de `965558db4f062a0f6a1bb066fc70e7495b94293a` en `research/statement_checks/lectura30/`.

| Entrada | SHA-256 |
| --- | --- |
| `tipos.txt` | `79542b004c12040a85299a5e66937b248bff4b8d0d85c035694a5c0a29482aca` |
| `premisas.txt` | `5dd0cd7dd2720f2f52830b018cfebf68a86a54b5098885ac8e2a950e53638a51` |

## Objetos y orden lógico

Para naturales \(M,k\), \(C(M,k,b)\) cuenta los puntos de \([1,M]\) alcanzados al menos una vez por las clases \(b(q)\bmod q\) para primos \(k<q\le M\). Una función de naturales en naturales fija simultáneamente todas las clases. El complemento dentro de un conjunto finito \(X\), usando los módulos \(P\), es `missed X P g`. La banda \(B_n(u,v)\) usa \(n^u<p\le n^v\), por la premisa `mem_band`. Los grados cuentan módulos distintos. En `lost` y `redundancy` la resta de uno está truncada en cero. `missing` cuenta sitios sin incidencia y `nominal` suma techos para módulos positivos.

La hipótesis **Cubes** dice que para cada real fijo \(d<1/7\) existe \(J(d)\) tal que para todo natural \(j\ge J(d)\) y toda asignación \(b\) se tiene \(C(8^j,4^j,b)\ge d\,8^j\). La uniformidad en \(b\) queda dentro de cada cola. Solo se piden estas escalas y este corte. Ninguna declaración suministra esa hipótesis. No se exige alcanzar \(1/7\) ni hay un mismo umbral para todos los \(d\).

## Las 18 declaraciones

Uso \(T(P)=\sum_{q\in P}1/(q-1)\), \(P(y,k)=\{q\text{ primo}: k<q\le y\}\), \(\eta=10^{-7}\), \(A=6/7+10^{-6}\), \(F=(6/7+\eta)(1+\eta)^2\) y \(R(S,p)=\max(1,3\log p/(2S))\).

1. `conserve` garantiza alguna asignación con al menos \(|X|e^{-T(P)}\) puntos sin cubrir en todo conjunto finito \(X\), si todos los módulos de \(P\) son mayores que uno. No requiere primalidad.
2. `missed_card` da la partición exacta de \([1,M]\) entre cubiertos y omitidos para la misma asignación y \(P(M,k)\).
3. `complete` convierte la cota \(dM\) para **toda** asignación a corte \(k\) en \(C(M,p,b)\ge[1-(1-d)e^{T(P(p,k))}]M\) para cualquier \(p,b\). No impone \(k\le p\le M\) ni restringe \(d\).
4. `toll_upper` acota \(T(P(p,k))\) por \(\log\log p-\log\log k+7/\log k\) para \(1<k\le p\).
5. `eta_pos` afirma \(\eta>0\).
6. `cap_pos` afirma \(A>0\).
7. `ratio_one` afirma \(R(S,p)\ge1\) sin pedir positividad de \(S\).
8. `inverse_product` da \(e^{T(P(p,k))}\le(1+\eta)^2 R(S,p)\) para todo \(p\) si \(k>1,S>0,7/\log k\le\log(1+\eta),2S\le3\log k(1+\eta)\).
9. `kernel_eventually` da, para \(0<u<v<1\) y error fijo \(e>0\), en toda una cola de \(n\), \(K_n(u,v)=\sum_{p\in B_n(u,v)}\log p/[p(\log n-\log p)]\le\log((1-u)/(1-v))+e\). Solo se declara una cota superior.
10. `tile` lleva la cota uniforme \(dm\) en longitud \(m\) a \(vdm\) en longitud \(vm\), a igual corte, para todo \(v,b\), incluso \(v=0\).
11. `blocks` parte de la cota uniforme \((1-Ft)m\), con \(t\ge1\), \(p,m>0\) y \(10^7m\le\lfloor n/p\rfloor\). Concluye \(C(\lfloor n/p\rfloor,p,b)\ge (1-At)n/p\), con cociente real a la derecha.
12. `row`, bajo Cubes, da esa misma forma de cota con \(t=R(\log n-\log p,p)\) para `rowActive`, eventualmente para todos los primos \(n^{9/25}<p\le\sqrt n\) y todas las asignaciones. Cuenta sitios de la clase de \(p\) también alcanzados por algún primo mayor, hasta \(\lfloor n/p\rfloor\). La cota puede ser no positiva.
13. `gain_le`, bajo Cubes, asegura eventualmente para toda asignación una redundancia en la lista de primos admisibles de al menos \(nG_n\). Para \(H_n(u,v)=\sum_{p\in B_n(u,v)}1/p\), se define \(G_n=(1-A)H_n(9/25,2/5)+H_n(2/5,7/16)-(3A/2)K_n(2/5,7/16)\).
14. `loss_for_cut` traslada esa cota, bajo Cubes, a `lost` en \(B_n(c,1)\) para cada \(c\le9/25\) fijo. El tipo no exige un umbral común en \(c\).
15. `gain_lower` da incondicionalmente \(G_n>2168530/100000000\) para todo \(n\) suficientemente grande. Es una cota sobre la expresión analítica.
16. `holes`, bajo Cubes, da estrictamente más de \(6n/10^6\) puntos sin cubrir en \([1,n]\), eventualmente y para toda asignación, al corte \(c_*=35999/100000\).
17. `exclude`, bajo Cubes, excluye eventualmente la existencia de una asignación que cubra todo \([1,n]\) al corte \(c_*\), con primos estrictamente mayores que \(n^{c_*}\) y a lo sumo \(n\).
18. `limit`, bajo Cubes, da \(\limsup_{n\to\infty}\epsilon(n)\le c_*\), donde \(\epsilon(n)\) es el supremo real de los exponentes con cobertura.

## Límites de la lectura

Las premisas enuncian puentes de primalidad, pisos, sumas y complementos, estimaciones de Mertens y Abel, límites de masas y techos, transferencia a filas, control de la pérdida y hechos del supremo. En particular `transfer` produce una asignación local que puede depender de la fila y de la asignación global. `sum_active` es una desigualdad. `lost_le` lleva los huecos al lado de la capacidad nominal. `sup_le_of_no_cover` permite una desigualdad débil para el supremo sin exigir que se alcance.

Los tipos por sí solos no certifican los términos de prueba ni la validez de las premisas. Tampoco establecen una cota incondicional para el problema global a ese corte, un límite ordinario, desigualdad estricta del supremo ni del límite superior, un umbral efectivo o una conclusión para todos los tamaños pequeños.
