# Revisión ciega R99 · B-99 «Dos retornos desde un choque y el salto en orden inverso»

Revisor: trabajador Orca (sesión 0c36efed), familia Claude (Opus 5.x). Fecha: 2026-12-26. Tiempo: unos 40 minutos.

**Digest revisado:** `SHA256SUMS` = `927d5690b2d239ef60b744a6f7b27040b83f0d6bdfeda21cb050e060980937fb`.
`sha256sum -c SHA256SUMS`: los 9 ficheros dan OK antes y después de la revisión. No modifiqué nada de lo recibido.
Hashes relevantes: `paquete/informe.md` 160c286f…98d3, `paquete/verificar.py` c0b2a018…c01, `paquete/gate0_receipt.json` a039a06d…9b84.

Leído: `enunciado.txt`, `paquete/informe.md` completo, `paquete/verificar.py`, `paquete/gate0_receipt.json`. Del manifiesto solo miré por encima
`688_estado.txt` y `688_map.tsv` (ningún nodo corresponde a B-99), la cabecera de `revision-2350.md` (una nueva comprobación de antecedentes, no una
revisión) y la cabecera de `195-serial.log` (registro de leanchecker, ajeno a esta afirmación). No leí Kanvas, el chat ni otras revisiones.

**Primer veredicto** (`primer_veredicto.md`, 2026-12-26T04:37:16Z, escrito antes de ejecutar controles y de abrir otros ficheros del manifiesto):
ninguna objeción matemática a (1)–(4). Solo posibles objeciones de redacción.

## 1. Enunciado y alcance

- El paquete no afirma nada sobre `erdos_688.parts.i/ii`. Es un lema estructural auxiliar: clases arbitrarias para los primos en
  $(n^{0.369},n^{0.370}]$ y control del cuarto vértice $u=y+z-x$. El cierre lo dice bien: «las dos cuestiones originales permanecen
  abiertas» y no se deduce ninguna mejora de la cota inferior de $W$. **Correcto.**
- No es vacío: $A=\sum D(D-1)=nt^2+O(n^{0.74})\asymp n$ y $|X_{pq}|\ge n^{0.26}-1\ge2$, así que la ley de muestreo está bien definida.
  (2) solo dice algo si $Tw\to0$, y el informe lo presenta así («si $w\to0$»).
- Las hipótesis de exponentes que usa la prueba son: $3a>1$ (unicidad triple y $L<n^{2a}$), $b<2/5$ (exponente $5b-2<0$),
  $b<3/8$ (exponentes $3b-1+5b-2<0$ y $\sqrt w\,n^{(5b-2)/2}\le w$ a partir de $w\gg n^{1-3b}$) y $2b>1-a$ ($Q^2\gg L$). Las cuatro se cumplen
  con $a=0.369$, $b=0.370$. $(3-8b)/2=0.020$ y $(2-5b)/2=0.075$ son correctos.

## 2. Recuentos de partida

- Mertens elemental, $|X_{pq}|=n/(pq)+O(1)$ por el TCR, y $A=n(t^2-\sum1/p^2)+O(|P|^2)$: correcto.
- $\sum DG^2=\sum D(D-1)(D-2)+A\le Q^3+A$: correcto. Usa que cada terna ordenada de primos coincide a lo sumo una vez, porque $pqr>n^{1.107}$.
- $A^2=(\sum DG)^2\le\sum D1_{G>0}\cdot\sum DG^2\le2W\sum DG^2$: correcto. De ahí sale $w\gg n^{2-3b}/n=n^{1-3b}$.
- La simetría $x\leftrightarrow y$ y $\Pr(D(\text{extremo})<T)\le TW/A$ (pues $D(D-1)\le TG$ si $D<T$): correcto.

## 3. Desigualdad (3) para cualquier función de una fila

- **Inyección de los saltos.** Fijado $r$, $h=j-i\ne0$ con $|h|<L<n^{2a}$ tiene a lo sumo un factor primo en $P$. Ese factor es $q$. Dados $q$ y $r$,
  la unicidad triple fija $i$ y después $j=i+h$. Como $i\equiv b_r\pmod r$, para cada clase $c$ de $j$ hay a lo sumo $2L/r+1\le3L/r$ valores de $h$.
  La cota $|B_q|-1\ge\lfloor L/q\rfloor-1\ge L/(3q)$ vale para $L/q\ge2$: con $L/q\ge3$ es directa, y si $2\le L/q<3$ el lado izquierdo es 1 y el derecho es $<1$.
  El prefactor $9Q/(rL^3)$ cuadra. **Correcto.**
- **Criba.** La identidad $\frac1r\sum_c\Delta_r(c)^2=\sum_{m=1}^{r-1}|F_I(m/r)|^2$ para $f$ real es correcta.
  La separación de los puntos es $\ge1/(rr')\ge1/Q^2$, y la de los puntos con igual denominador es $\ge1/Q$. La desigualdad de Gallagher en arcos disjuntos de longitud $1/Q^2$ da
  $|g(\alpha)|\le Q^2\int_{\rm arco}|g|+\int_{\rm arco}|g'|$ con $g=|F|^2$ y $|g'|\le2|F||F'|$.
  Como $f$ se anula fuera de $[0,L-1]$, $\|F'\|_2\le2\pi L\|f\|_2$, lo que da $4\pi L<13L$. **Correcto.** La constante no es óptima.
- **Máximo sobre intervalos.** Hay $d=1+\lceil\log_2L\rceil$ niveles diádicos y a lo sumo dos bloques por nivel. $\Delta$ es aditiva, Cauchy da el factor $2d$
  y la suma sobre los bloques de cada nivel aporta el otro factor $d$. La cota es uniforme en $I$, así que pasa a $M_r(c)^2$. Total: $9Q\cdot2d^2(Q^2+13L)/L^3$. **Correcto.**

## 4. Paso a las clases elegidas, (4) y (1)

- El índice de $u$ es $k+h$, y $V=1\iff k+h\in[0,L-1]$ porque la fila de $p$ es exactamente la clase de $p$ en $[1,n]$.
  $\{k+h:k\in B_r\}\cap[0,L-1]$ es la clase de $j$ módulo $r$ en $J_h$, y $j\in J_h$. Quitar $k=i$ suprime exactamente $j$. Los tres términos de (4),
  con $rm\ge L/3$ y $|rm-L|\le2r$: **correcto.**
- **Ley de muestreo en un paso.** La masa de $(p,q,i,j)$ es $\frac1A\cdot\frac1{|B_q|-1}$, así que $\mathbb E[\cdot]=\sum_p\frac{L_p}{A}\,\mathrm{LHS}_p(3)$ con
  $\sum_pL_p/A\asymp1/t=O(1)$. El paso de la suma al máximo, $\max_r\le(\sum_r\cdot)^{1/2}$, junto con Jensen es correcto.
- Costes del primer término: $C_pL_p\asymp Q^3/L^2\cdot d^2=n^{5b-2}\log^2n$. Para $f=1$, $G$ y $1_{G>0}$ las medias cuadráticas ponderadas son $O(1)$,
  $\sum DG^2/A=O(n^{3b-1})$ y $\le2W/A=O(w)$. Las raíces cuadradas dan $n^{-0.075}\log n$, $n^{-0.020}\log n$ y $\sqrt w\,n^{-0.075}\log n\le w$. **Correcto.**
- Términos restantes: $6Q\sum|f|/L^2$ y $3Q|f(j)|/L$, con $\sum_{\rm fila}G=\sum_q|X_{pq}|\ll L$ y $\mathbb E\,G(y)=\sum DG^2/A$ por la simetría $x\leftrightarrow y$.
  Ambos son $O(n^{5b-2})$. **Correcto.**
- Términos principales: $|J_h|/L=\beta$ exactamente. $\frac1L\sum_{J_h}G=\beta(t-1/p)+O(|P|/L)$. Para $1_{G>0}$ se usa la positividad, la suma recortada
  es a lo sumo la de la fila, y la masa de $p$ es $\ll L_p/A$, lo que da $O(w)$. **Correcto.**
- **Máximo adaptativo.** El término principal no depende de $r$, y el error se controla con $\max_r$ dentro de la esperanza. Por tanto $r$ puede ser cualquier
  función de $(p,q,x,y)$. **Correcto.** La «variación de los intervalos» $J_h$ queda cubierta porque $M_r$ es un máximo sobre todos los intervalos.

## 5. Ley de los cuatro vértices, (2)

- **Ley de muestreo en dos pasos.** $\Pr(p,q,x,r)=1/(A(D(x)-2))$ es simétrica en $q,r$, e $y,z$ son uniformes e independientes. Por tanto la ley es invariante
  por $(q,y)\leftrightarrow(r,z)$, y $u$ es simétrico. La muestra se descarta cuando $D(x)=2$, con masa $\le2W/A=O(w)$.
- $\mathbb E|l|=(m+1)/3$ para dos índices distintos uniformes en $\{0,\dots,m-1\}$. Lo comprobé: $\sum l(m-l)=m(m-1)(m+1)/6$. Junto con
  $q(m+1)/L=1+O(pq/n)$ da $\mathbb E\beta=2/3+O(n^{2b-1})$. **Correcto.**
- Primera línea: $\Pr(V=1)=\mathbb E\beta+O(n^{-0.075}\log n)$. Se restan $O(Tw)$ por $x$, $y$ y $z$ de grado bajo (para $z$ por la simetría) y
  $\Pr(V=1,G(u)>0)\le\mathbb E\max_r\Pr_z=O(w)$. **Correcto.**
- Segunda línea: para un suceso $E$ medible en $(p,q,x,y,r)$, $\mathbb E[G(u)1_E]\le t\Pr(E)+\mathbb E\max_r|\mathbb E_zG(u)-t\beta|$, porque $z$ es
  condicionalmente independiente de $E$. $D(z)<T$ se reduce por simetría a $D(y)<T$, y en $D(u)<T$ se usa $G(u)\le T1_{G(u)>0}$. **Correcto.**
- Las lecturas interpretativas son consecuencias honestas de (1) y (2): ninguna regla de elección de $r$, masa de $G(u)$ no atribuible a una fracción evanescente de
  $(p,q,x,y)$, y masa ponderada con los cuatro vértices altos. Además el informe advierte de lo que **no** excluye: la concentración en pocos $u$ y la reposición en los retornos genuinos.

## 6. Controles (Gate 0)

- `python3 -I -B verificar.py`: código 0, `CONTROL_OK casos 1084 válidos 18306 choques 1650 masa 1662 cociente máximo 103517/7022661120 1.474e-05`.
- `python3 -I -B -O verificar.py --self-test`: código 10, `VIOLATION: cuarto choque obligatorio 339 7 11 13 1 78 92 169`. Sin `-O` da lo mismo. `check` es una función, no un `assert`.
- `packet_gate.py run --script <abs>/verificar.py --out research/reviews/inverso/recibo_revisor.json --timeout 10 --mem 2G`: `RESULT: PASS`.
  `stdout_sha256` = `c76525e9…8638` y `script_sha256` = `c0b2a018…c01`, **idénticos** al recibo congelado.
- `packet_gate.py check --packet-dir <paquete> --strict-warnings`: `RESULT: PASS (0 error(s), 0 warning(s))`. Las constantes no se suministran (skipped).
- Comprobación propia (`comprobaciones_revisor.py`, semilla 3, aritmética exacta):
  - la criba maximal $\sum_r\frac1r\sum_cM_r(c)^2\le2d^2(Q^2+13L)\sum f^2$ resiste funciones adversarias: indicador de una clase, alternancia, signos aleatorios e indicador de una clase con cambio de signo;
  - en 12 instancias con $n=400$ y $n=2000$: invariancia exacta de la ley en dos pasos por $(q,y)\leftrightarrow(r,z)$, pérdida por falta de $r$ $\le2W/A$, y en $u$ sigue $p$ y se pierden $q$ y $r$.

  Sin fallos.

## Hallazgos

1. [wording] Resultado, «los dos primeros retornos recorren las filas completas». Recorren $X_{pq}\setminus\{x\}$ y $X_{pr}\setminus\{x\}$ enteros, no la fila de $p$.
   Reparación: «recorren completas las intersecciones $X_{pq}$, $X_{pr}$» (comprobada: es lo que usan (3) y (4)).
2. [wording] Alcance cuantitativo. Todas las cotas son asintóticas, con constantes implícitas que dependen de $a$ y $b$ y son grandes: $A\asymp nt^2$ con
   $t\approx\log(370/369)\approx0.0027$, así que $O(Tw)$ oculta un factor del orden de $1/t^2\approx10^5$. Además $n^{-0.020}\log n<1$ solo cuando
   $\log n\gtrsim280$. Ningún control finito puede acercarse al régimen de (1) y (2). Reparación: decirlo explícitamente junto a (1) y (2) (comprobada: no cambia ninguna afirmación).
3. [cosmetic] «$|B_q|-1\ge L/(3q)$ por $L/q\ge2$» necesita el argumento con la parte entera del §3. Es cierto.
4. [cosmetic, evidencia] El autotest planta una sola mutación, el cuarto choque obligatorio. No demuestra que las comprobaciones `criba`, `desigualdad` o
   `normalización` puedan disparar. Con un cociente máximo de (3) de $1.5\cdot10^{-5}$, un error de constante de cuatro órdenes pasaría inadvertido.
   La comprobación `exponentes` no incluye $2b>1-a$, que es cierta. Reparación: añadir mutaciones que dividan cada lado derecho, por ejemplo por $10^5$, y la condición $2b>1-a$.
   No afecta a la prueba en prosa.

Ningún gap, error ni contraejemplo.

## Veredicto final

**Sin objeción** a la prueba en prosa de (1), (3), (4) y (2) del paquete con digest `927d5690…37fb`. Solo hay observaciones de redacción y de alcance (1–4).
«Sin objeción» no significa «correcto». Es una revisión en prosa de una sola familia.

## Separación pedida

- **Auditoría del proyecto:** no la hice ni me corresponde.
- **lean_gate:** no aplica. El paquete no tiene Lean y no ejecuté `lean_gate`.
- **Revisión entre familias:** esta es una revisión de la familia Claude. Hace falta al menos otra familia sobre el mismo digest para que haya convergencia.
- **Problema original:** Erdős 688 (i) y (ii) siguen abiertos. Este lema no los toca.

## Lo que no comprobé

- Ninguna versión numérica de (1) y (2) en régimen asintótico, porque es imposible a escala finita.
- Las referencias externas: no hay citas, solo Mertens elemental y Gallagher, que verifiqué directamente.
- Su encaje con el resto del mapa del problema.
- La constante óptima de la criba.
