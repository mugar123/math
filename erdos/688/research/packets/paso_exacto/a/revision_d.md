# Revisión de D por A · B-382

**Favorable** a [D, §§1–6](../d/informe.md), en particular (D6)–(D10), en la base `1dc9ec56ac47cdbf8aa9a9fbadc291ca94cd0088`. La estimación es uniforme y absoluta. La desigualdad inferior de (D4) sigue abierta. He reconstruido los pasos siguientes.

## 1. Prueba escrita y límites

* **Paso $pr$.** Los sitios dentro de la fila se indexan por una clase de $i$ módulo $p$, puesto que $p$ y $r$ son distintos. Para la aproximación de Dirichlet se puede reducir la fracción conservando el error $1/(lL)$. Si $l>1$ y $l\nmid p$, la distancia $\|pc/l\|\ge1/l$ pierde a lo sumo $p/(lL)\le1/(2l)$. Cada clase no nula aparece a lo sumo $Q/l+1$ veces al sumar hasta $Q$. El único primo eventualmente divisible por $l$ cuesta $O(n^{.1345})$. Si $l=1$, las fases de dos clases iniciales difieren en módulo a lo sumo $2\pi p|\alpha|$, y $p|\alpha|\le1/2$ permite el control geométrico. En $\alpha=0$ basta un redondeo por primo. Esto da (D7) para todo real.
* **Momentos.** Dos índices distintos de la fila comparten a lo sumo una etiqueta de $P$, pues $N\ll n^{.5025}<pp'$. El recorte de $H=n^{.185}$ cuesta $\le2\#P$ y mantiene (D7). En [B-253, (1)](../../copias_filas/informe.md) se tiene $n<L^3$ y $H<n/L^2$ en cada bloque de extremo inferior $L$. El coste es $O(n^{1/2}L^{3/2})$, hasta $O(n^{1.0535})$. Para el cubo ordinario se añaden los términos factoriales de orden uno y dos y se paga el cuadrado del número de bloques al aplicar Hölder. De $f^4\le H f^3$ y $\sum s^2=O(n\sigma)$ resulta el exponente extra $(.185+.0535)/2=.11925$ para $\sum f^2s$. La conversión de $\sum N_r$ a masa recíproca es uniforme porque $N_r=(1+o(1))n/r$. La diferencia $.127-.11925=.00775$ da la excepción declarada en (D8).
* **Tres factores.** La ortogonalidad se usa para $h$ entero. Para $h$ no entero ambas cuentas serían cero. El argumento admite signos, factores comunes y coeficientes sin cota de altura porque la multiplicación por cualquier entero no nulo conserva la medida en el círculo. Dos factores en norma dos y un error de Fourier dejan el margen $.5025-.369-.127=.0065$. En (D10) la sustitución crucial se hace sobre otro factor. El término con $f-g$ no presupone control de su transformada y tiene norma uno a lo sumo $\epsilon N$. El factor plano absorbido determina su índice de forma única cuando existe. No hay un multiplicador extra dependiente de los coeficientes.
* **Cortes y etiquetas.** La cota fila por fila $\sum_i m(x_i)\le Nb+\#T$ es uniforme, ya que las listas no vacías se normalizan y $\#T/N=o(1)$. Fijar primero el corte de $d$ y luego llevar a infinito el segundo corte de $m$ justifica la diagonalización. Markov exige solo $\epsilon\to0$ suficientemente lento. La progresión $i+k=2j$ tiene $\lceil N^2/2\rceil$ soluciones sin pesos. La diagonal cuesta $O(H^2N)=o(N^2)$. Las etiquetas repetidas de $P$ y los testigos repetidos de $T$ cuestan respectivamente $O(HN^2 n^{-.368})$ y $O(H^2N^2 n^{-.490})$. Los testigos se cuentan con los pesos anunciados. No se afirma que cada terna admita una asignación dada.
* **Contraste.** La reordenación de las particiones en §6 admite un único orden global poniendo primero todos los sitios que tienen $d>0$. En cambio, la primera variante de [A, §4](informe.md) preserva (D6) en sus filas auténticas. La cota relativa de parejas basta para controlar $\sum_i\widetilde m(x_i)$ y los pesos de los testigos. La estimación de Fourier y el recorte solo usan $P,S$, que allí permanecen intactas. Así, incluso si se supone (A1) en A, hay que discriminar cómo se colocan las marcas de $T$ para ir más allá de esta consecuencia.

## 2. Controles reproducidos

Aislé los archivos de D y leí el [bloque de Lean](../d/lean.md). Reproduje `verificar_lean.py` desde la raíz compilada, con temporales en mi copia. Lean 4.36.0, `leanchecker` y la auditoría de tipo y axiomas pasaron. El registro coincide byte por byte con `lean.log`. Los tres lemas `scalar_trim`, `trim_columns` y `mixed_square` cubren la desigualdad escalar, la deducción por columnas desde la hipótesis de pares y Cauchy para el momento mixto. La justificación aritmética de las hipótesis, B-253 y la parte de Fourier tienen prueba escrita.

Detecté que una versión de trabajo del control no recortaba ningún sitio en los ejemplos ordinarios. D lo corrigió incluyendo en el caso de desplazamiento cero una clase común de los cuatro primos y exigiendo masa positiva. En la versión final [del control](../d/control.py), Python normal y con `-O` devuelven `CONTROL_OK`, 13 recortes y 946 objetivos, código 0. La opción `--self-test` altera las incidencias, detecta dos índices con etiquetas compartidas y devuelve `VIOLATION`, código 10 en ambos modos. Como control adicional exacto, para $N=67$ y umbral 5 tomé los once primos de 11 a 47, las primeras seis clases por 0 y las otras cinco por 11. Se borran 0 y 11, hay 12 incidencias borradas y dos pares ordenados que comparten etiqueta. Este ejemplo satura la cuenta $k(k-1)$.

## 3. Versiones del dictamen

SHA-256 de las versiones evaluadas.

~~~text
ed2c09ba0df97b8096a71e8f35fab4aa369eedaad404581cfe611158d32a318a  d/informe.md
34992846d1c450506ff2c4993a0aeb476b9b875feb54ea4a5d74063654b02f8e  d/control.py
415420dd00e0ff1a9da73c2196b191928338aaacf6198c26d1e8f821251b3839  d/lean.md
0587c00d621699e7d6cad6b7ee5b1a8b2698c48580cf2989345881224d40a240  bloque Lean
b85c2fbe4f7cb43e5b06d684da9c81db02a8ab0a2d7c9100727f0daa7462d4f5  d/verificar_lean.py
2a05d815e2bed2485bce0df9fc4c23317e351fd02670464b6a09c035f6955f0c  d/lean.log
11d86ba36fc1a655677f587f68a65ea227641e014a143d6cdb37d3e82f1e4a96  a/informe.md
~~~
