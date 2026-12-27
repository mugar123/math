# Lectura independiente de las firmas de Edge

Codex, revisión B-252, primera fase. Copia local `498c44d40ce52cb4384f29f6c74243b22cb346b2`, HEAD y main coincidentes, limpia al inicio, sin remoto. Versiones 82/12/141. Esta lectura precede a la consulta del estado matemático, de la ficha, de los informes y de las demostraciones. Para la reconstrucción solo he usado los dos extractos de declaraciones y sus manifiestos en este directorio.

| Entrada | SHA-256 |
| --- | --- |
| `tipos.txt` | `811c5857c77302a230f1c55e0860e31aac8f87c952827d923d42c82061daffed` |
| `premisas.txt` | `6b3f10b40b36b286710d42773e983980585b0fbb35ac8f0f7e76588cc5a3a232` |
| `fuentes.sha256` | `7b693c6093facdbec88bac452cd31bb144c1175280fbae43bdf0e3cbeab8b1cd` |
| `premisas.sha256` | `346a9aabce781b8b3c758c64b45a380f0c0ab5b95ab46aff512baf8a1c63a198` |

## Objetos y orden lógico

Escribo «eventualmente» por «existe un natural N tal que para todo natural n ≥ N». Un parámetro anterior a ese cuantificador puede influir en N. Los posteriores se controlan simultáneamente para cada n. Uso potencias y cocientes reales cuando se comparan exponentes o cardinales.

* Sea \(I_n=\{1,\ldots,n\}\), \(P_n(c)=\{p\text{ primo}:n^c<p\le n\}\). En general la banda de \(u\) a \(v\) usa \(n^u<p\le n^v\). Los pisos naturales de los extremos y el filtro de primos dan precisamente esas desigualdades por `mem_band` y `mem_primes`. El predicado auxiliar `Admissible` fija en cambio \(n^9<p^{25}\) y \(p\le n\). Las firmas finales no se limitan a ese exponente.
* \(E_n=\texttt{epsilonFunction}\ n\) es el supremo real de los c con `Erdos688Prop n c`. Se escoge **una** función \(a:\mathbb N\to\mathbb N\) antes de todos los puntos y para cada \(x\in I_n\) se requiere algún \(p\in P_n(c)\) con \(a(p)\equiv x\pmod p\). Solamente importa el residuo de cada valor. El primo puede depender del punto. Denoto por \(h_n(c,a)\) el cardinal de los puntos sin tal primo para esa función. `mem_holes` caracteriza estos puntos y `subset_holes` dice que quitar primos solo puede agrandar su conjunto, manteniendo a fija.
* \(F_n=\texttt{exponent}\ n\) es el supremo real de los c con `Covers n c`. Aquí basta una distribución sobre \(0,\ldots,p-1\) para cada primo de \(P_n(c)\), de masas reales no negativas que suman uno por primo. Para **todo** punto x la suma de las masas en los residuos de x debe alcanzar uno. No se exige que las distribuciones sean puntuales. `single` realiza la elección entera como caso particular. `Certificate` describe pesos de masa uno sobre los puntos y máximos por primo cuya suma es estrictamente inferior al umbral. Las firmas de Edge no lo exigen como dato.
* Los dos supremos de partida permiten todos los reales. Para \(n>1\), `positive_sup` e `integer_positive_sup` permiten restringirlos a c positivos. Ello no garantiza que un conjunto esté habitado para cada n pequeño ni que se alcance el supremo. Por `criterion`, para \(n>1,c\ge0\), `Covers n c` equivale a \(c<F_n\). En particular, el extremo superior no se incluye en el intervalo de cobertura fraccionaria.
* Pongo \(B=n^{F_n}\), \(S=\texttt{lower}\ n=\{p\text{ primo}:B<p\le2B\}\), \(s=|S|\). Para una asignación a, \(d_x\) es el número de primos de S que aciertan en x. Por `trimmed_eq`, \(T_n(a)=\texttt{Mix.trimmed}\ n\ S\ a\) suma \(d_x(d_x-1)(d_x-2)\) en \(I_n\) solo cuando \(d_x^2\le4s\). Son ternas ordenadas de primos distintos, con contribución cero para grados 0, 1, 2 por la aritmética natural. El corte anula los grados demasiado grandes. Los extremos de `upper` son \(0.38,0.43\) y `width` es el techo de \(n^{0.83}\). Ninguna firma final pide datos sobre esa banda superior o sobre ventanas de esa anchura.

## Nueve conclusiones de las firmas

Defino \(r=e^{-1}\), \(\rho=3r-1\), \(A_0=10^{-20}\), \(K_0=3+\log 4+r\), \(C=e^{-3K_0}/(2\cdot10^{13})\). Por `exponent_range`, \(0<\rho<3/20\). Para abreviar, escribo \(D_n(V)\) por la conjunción

\[
 V<F_n-E_n\quad\land\quad
 \forall c\in\mathbb R,\quad c\ge F_n-\tfrac32 V\ \Longrightarrow \forall a:\mathbb N\to\mathbb N,\quad h_n(c,a)>40nV .
\]

1. **cost**. Para cada n se tiene `Pass.Cost n`. Para todos los reales d y v, si \(n>1\), \(\log n\ge40\), \(d\le1\), \(v>0\), \(v\log n\le1/8\) y \(n^{1/5}\le n^d v\log n\), para toda a vale \(h_n(d,a)\le h_n(d-v,a)+640nv\). Misma función en ambos lados. Es precisamente el tipo de `SieveSlice.cost` empaquetado. No da el coste para desplazamientos arbitrarios.
2. **endpoint**. Eventualmente para toda a, \(h_n(F_n,a)>n^{1-\rho}/(8\cdot10^{16})\). El argumento de la banda es el supremo fraccionario exacto.
3. **separation**. Eventualmente \(D_n(A_0 n^{-\rho})\). El número de huecos exigido es estrictamente mayor que \(4\cdot10^{-19}n^{1-\rho}\), incluido el umbral inferior de c y sin tope superior sobre c. No hay premisa de cribado ni de momentos en esta firma o en la anterior.
4. **coefficient_pos**. La constante C definida arriba es estrictamente positiva. Como orientación, \(C\simeq 3.19768\cdot10^{-20}\).
5. **with_coefficient**. Fijado cualquier \(0<A<C\), eventualmente \(D_n(A n^{-\rho})\). El umbral de n puede depender de A. La firma excluye \(A=C\).
6. **scaled**. Fijado cualquier \(0<A<C\), eventualmente \(n^\rho(F_n-E_n)>A\). Da una cota inferior C para el límite inferior entendido en los reales extendidos. No asegura convergencia, igualdad del límite inferior ni una desigualdad eventual con C mismo.
7. **positive**. Existe N tal que para todo \(n\ge N\), los dos supremos restringidos a exponentes estrictamente positivos, en orden fraccionario menos entero, difieren en más de \(V=A_0 n^{-\rho}\). Además, simultáneamente para **todo** \(c\in[F_n-V,F_n)\), c es positivo, hay cobertura fraccionaria y no hay cobertura entera. Para cada a existe un conjunto finito \(U\subseteq I_n\) de cardinal estrictamente mayor que \(40nV\) en el que para cada x y **todo** primo \(n^c<p\le n\) falla la congruencia. U puede depender de n, c y a. No se afirma que todas las asignaciones dejen libre un mismo conjunto ni que U sea el conjunto completo de huecos. El intervalo de coexistencia de estas propiedades es más corto que el semieje de la cota de huecos de `separation`.
8. **witness**. Eventualmente existe c con el valor prescrito \(F_n-A_0n^{-\rho}\) y todas las propiedades de punto del apartado anterior, incluido el orden \(\forall a\,\exists U\,\forall x\in U\,\forall p\) admisible. Se elige c antes de a. Puede variar con n. La conclusión no repite la desigualdad entre supremos.
9. **from_triples**. Eventualmente, para **todos** los reales L,V, si
   \[
   n\le L,\qquad n^{-3/20}\le V,\qquad 12V\log n\le1,\qquad
   \forall a,\ T_n(a)\le L,\qquad
   2\cdot10^{13}\,V B^3L\le n s^3,
   \]
   entonces \(D_n(V)\). La cota de ternas es uniforme, incluso respecto de asignaciones distintas de aquella en la conclusión. Todos los límites de las hipótesis son inclusivos. El enunciado permite escoger L y V en función de n y no afirma que existan con esas propiedades.

## Reconstrucción que conviene contrastar

Las otras premisas sugieren la siguiente verificación independiente de las constantes y los cuantificadores.

* `holes_at_endpoint` da eventualmente \(h_n(F_n,a)>Q=n^2/(2\cdot10^{10}B^3)\) para toda a. `numerical_scale` da simultáneamente \(n^j/B^3>n^{j-3r}/(4\cdot10^6)\) para \(j=1,2\). Con \(j=2\) se obtiene `endpoint`. El coeficiente \(1/(8\cdot10^{16})\) excede \(1000A_0\).
* Para cada \(K>K_0\), `eventually_scale` ofrece eventualmente las mismas dos comparaciones con \(\ge\) y factor \(e^{-3K}\). Si \(0<A<C\), por continuidad cabe escoger antes de n un K estrictamente mayor que \(K_0\) con \(2\cdot10^{13}A<e^{-3K}\). Esto explica el umbral abierto para A.
* Para cualquier \(A>0,0<q<3/20\), `power_scale` convierte las dos premisas eventuales, coste y \(h_n(F_n,a)>1000A n^{1-q}\) para toda a, en \(D_n(A n^{-q})\) eventualmente. Sirve con \(q=\rho\). Multiplicar la primera desigualdad por \(n^\rho\) para n positivo da la versión escalada. `positive_range` usa \(n>1,V>0,V<F_n-E_n\) y una cota estricta H de huecos para todo \(c\ge F_n-3V/2\) y toda a. Con \(H=40nV\) se lee `positive`. Para el testigo puede tomarse el extremo izquierdo porque \(V>0\).
* `at_endpoint` da eventualmente, supuesto el coste, \(D_n(V)\) para cada V admitido si \(h_n(F_n,a)>1000nV\) para toda a. La pérdida de \(640n(3V/2)=960nV\) deja \(40nV\). Para `from_triples` probaría \(H=1000nV\). Si \(H<Q\), basta `holes_at_endpoint`. Si \(Q\le H\), `holes_with_triples` basta con \(H\le n\), \(n\le L\), la cota uniforme T y \(2\cdot10^{10}H B^3L\le n^2s^3\), bajo su umbral eventual. Para n suficientemente grande, \(12V\log n\le1\) implica \(H\le n\) y el presupuesto final se obtiene multiplicando el presupuesto de la firma por n. Sería arriesgado omitir la comparación entre H y Q.

## Prueba de posible discrepancia

Contrastaré si las fuentes preservan el corte inclusivo de las ternas, el extremo abierto de la banda, la uniformidad en a y el lugar de A respecto a N. Una afirmación para \(A=C\), una cota de ternas sin hipótesis o la sustitución del testigo móvil por un exponente fijo no se leen en estos tipos. La separación probada tiene escala \(n^{-\rho}\) que tiende a cero. Por sí sola no fuerza una brecha límite positiva ni decide la cobertura para un exponente fijo como \(9/25\). Esta es una lectura de firmas, sin comprobación de sus demostraciones ni ejecución de Lean.
