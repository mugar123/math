# RC18 · Revisión ciega de C-18 (distancias a un centro exterior)

Revisor: trabajador Orca `orca_session_id:6251b5b5-3cb5-412c-b6a2-3a9ae5243537`, familia Claude (Opus). 26 de diciembre de 2026, unos 45 minutos.

**Digest revisado:** `SHA256SUMS` con SHA-256 `045e30a172b5c167dc03dfa1f4880d76336a590e1a3648ae9c612d4d0419134a`, en `/workspace/Erdos688/.jobs/revision_afuera/`.

## Entradas leídas

- La skill `blind-review` (`.agents/skills/blind-review/SKILL.md`).
- Todo `paquete/informe.md`, `paquete/verificar.py` y `paquete/gate0_receipt.json`.
- Del manifiesto: `enunciado.txt`, `documentacion.txt`, `originales.txt`, `frontera_centro-informe.md` y `frontera_centro-alcance.md`. Solo hojeé `revision-2350.md`, `688_estado.txt` y `195-serial.log`, que no influyen en el argumento. No abrí `688.md` ni `688_map.tsv`.
- Copias de originales de `originales.txt`. En `bounded.txt` (Alweiss y Luo) leí la ecuación (1.3) y su contexto. En `explicit.txt` (Li) leí el teorema 2. En `dec.txt` (Gorodetsky) leí (1.6), la proposición A.5 y el lema A.4.
- No leí ningún otro texto de investigación, Kanvas, chat ni historial.

## Huellas

- `sha256sum SHA256SUMS` = `045e30a1…0419134a`. El digest coincide.
- `sha256sum -c SHA256SUMS`: los 13 ficheros dan OK, también al terminar la revisión. No he modificado nada de lo recibido.
- Las seis copias de `originales.txt` (pdf y txt de bounded, explicit y dec) dan OK.

## Primer dictamen (2026-12-26T03:49Z, tras leer el enunciado y la prueba, antes de los ataques detallados)

El enunciado parece correcto y no vacío como resultado sobre un modelo restringido. Las clases de $y<p\le n/4$ se fijan en la de un entero $b$ exterior y de altura polinómica. No afirma nada sobre Erdős 688 libre. El peso recae en tres puntos. El primero es la cuenta de capacidad por paridad junto con la disyunción de candidatos. El segundo es la zona lejana, que depende de (P) con densidad positiva. El tercero es el lema (1) de equidistribución media de los lisos módulo primos de $(y,y^K]$. La hipótesis inicial es que no hay objeción, salvo comprobar la cita de (P).

## Controles ejecutados

| Control | Resultado |
|---|---|
| `python3 -I verificar.py --self-test` | `VIOLATION: capacidad 13 5 0 2 1`, código 10, como se declara |
| `python3 -I verificar.py` | `margen cercano conservador 15/64 0.234375` y `CONTROL_OK 12576 intervalos`, código 0 |
| `packet_gate.py run --script …/paquete/verificar.py --out research/reviews/afuera/recibo.json --timeout 10 --mem 2G` | `RESULT: PASS`, código 0 |
| Comparación con el recibo congelado | `script_sha256` = `66bf1655…f074972` en ambos. `stdout_sha256` = `21dc6f4e…2def670` en ambos. Coinciden |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`, código 0. Se omiten las constantes porque no se suministran |
| Comprobación propia `scripts/comprobar_gran_criba.py` (SHA-256 `0e75dc97…08b5774`) | `OK`, código 0. `--self-test` usa una cota sin el término $4P^2$ y la detecta con código 10 |

La comprobación propia contrasta con datos exactos de discrepancia, en 4 casos pequeños, la desigualdad de gran criba con constante $(4P^2+4\pi N_1)|F|$ y la desigualdad (2) con constante explícita. Las razones observadas no pasan de 0,04. Esto no prueba nada asintótico. Solo descarta un error de constante o de forma.

Qué cubre el verificador del autor: la capacidad por paridad, el recorrido único de distancias en las dos orientaciones, la lista de candidatos $dq$ y su disyunción con los lisos, la no divisibilidad por el tramo fijo, la unicidad del corte $m=vw$, el árbol de bisecciones hasta 64 y la aritmética racional de los márgenes. Todo ello son pasos finitos. Lo he leído línea a línea. No usa `assert`, así que `-O` no le afecta. La aritmética de márgenes es exacta con `Fraction`. El autotest solo siembra un fallo de capacidad. Es un autotest legítimo, aunque de cobertura estrecha. No comprueba nada analítico, y el informe lo dice.

## Revisión por secciones

### 1. Enunciado

- Definiciones. Con $b<0$ la distancia es $i-b\in(|b|,|b|+n]$, así que $a=-b\ge1$. Con $b>n$ la distancia es $b-i\in[b-n,b-1]$, así que $a=b-n-1\ge0$. En los dos casos $0\le a\le|b|\le n^A$. Es correcto.
- No es vacío. Es un modelo restringido en el que los primos $>n/4$ quedan libres. El informe acota bien su alcance: ni centros interiores ni Erdős 688 general. La observación de que la altura es esencial, por el teorema chino de los restos, es correcta y necesaria.
- Para $A\le1$ la zona lejana está vacía y basta la zona acotada. Por eso es correcto sustituir $A$ por $\max(1,A)$.
- Cosmético. Se excluye $b=0$, que por la reflexión $i\mapsto n+1-i$ equivale a $b=n+1$ ($a=0$), un caso cubierto. Eso no afecta al resultado. El caso $0\le b\le n$ es materia de C-14.

### 2. Entradas analíticas y citas

- **$\Psi(zn,y)=(z+o(1))n/L$ uniforme en $[0,B]$.** Con $\log y=L/u\gg t^{4}$ estamos de sobra en el rango de Hildebrand y en el de (1.6) de Saias según Gorodetsky, con $a=1/3$ y $\log y\ge(\log\log x)^{3+1/4}$. He cotejado (1.6) y la proposición A.5 en `dec.txt`. Como $r(v)\sim\log v$, se tiene $\rho(v)/\rho(u)=\exp(O(\log u\,|\log z|/\log y))\to1$, y $K(-r/\log y)\to1$. La uniformidad en $z$ por una malla y monotonía es estándar. Es correcto.
- **(P).** `bounded.txt` (Alweiss y Luo, arXiv 1707.05437), ecuación (1.3) y texto siguiente: $\pi(x)-\pi(x-h)\gg h/\log x$ para $x^\delta\le h\le x$, atribuido a Baker, Harman y Pintz para todo $\delta\ge0{,}525$. Con $h=x^{21/40}$ esto es exactamente (P) con algún $c_0>0$. La copia de Li (teorema 2, preprint) da además, para $\theta=0{,}525$ y todo $\varepsilon>0$, una cota inferior $>0{,}249\,x^{\theta+\varepsilon}/\log x$ en intervalos de longitud $x^{\theta+\varepsilon}$. Esa variante basta para todo $A<40/21$ con $\theta+\varepsilon<1/A$. No he cotejado el artículo original de BHP. La cita es indirecta, a través de una fuente secundaria fiable, y coincide con lo que recuerdo de BHP (cota inferior con densidad positiva).
- **Reserva de Huxley.** La asintótica $\pi(x)-\pi(x-h)\sim h/\log x$ para $h\ge x^{7/12+\varepsilon}$ (Huxley, 1972) da (P) con todo $c_0<1$ y $\theta=7/12+\varepsilon$. Por tanto el resultado para $A<12/7$ no depende de BHP. Es correcto.
- **Brun–Titchmarsh (Montgomery y Vaughan).** La forma $\le2H/(\varphi(p)\log(H/p))$ para $H>p$ es la clásica. Aquí $H\ge n/D$ y $p\le y^K=n^{o(1)}$, de modo que $\log(H/p)\sim L$. Es correcto.

### 3. Distancias, candidatos y capacidad

- **Capacidad.** Dos posiciones de la misma paridad en la misma clase módulo $p$ impar distan un múltiplo de $2p$. Para $p\in(n/4,n/2]$, tres aciertos exigirían $4p\le n-1$, lo cual es imposible. Para $p>n/2$, dos aciertos exigirían $2p\le n-1$, también imposible. Así $C=2(\pi(n/2)-\pi(n/4))+\pi(n)-\pi(n/2)=(1+o(1))n/L$. Es correcto.
- **Candidatos.** Los lisos impares y los $dq$ con $d$ impar, $d\le D<y$ y $q>n/4$ primo no tienen factores en $(y,n/4]$. Por eso los primos fijos, que solo aciertan cuando $p\mid$ distancia, no los alcanzan. La disyunción es correcta: $q$ es el único factor primo mayor que $y$. La desigualdad $h\ge T-C-E$ es una cota de unión válida frente a cualquier elección de las clases altas.
- **Zona acotada.** Los lisos impares de $(a,a+n]$ son $N(a+n)-N(a)$ con $N(x)=\Psi(x,y)-\Psi(x/2,y)$, lo que da $(1/2+o(1))n/L$. Para $d=1$ el coeficiente es $\min(1,s+3/4)$ y para $d=3$ es $\min(1/3,(s+1)/3-1/4)$. Ambos son crecientes, con mínimos $3/4$ y $1/12$ en $s=0$. Como $a\le Dn$, se tiene $\log a=L+O(1)$ y el TNP da los recuentos uniformes. Total $T\ge(4/3-o(1))n/L$ y margen $1/3$. Es correcto. El valor $1/3$ solo se alcanza en $a=o(n)$, es decir, con $b=n+1+o(n)$ o $b=-o(n)$.
- **Zona lejana.** Si $a>Dn$, todo $q\in(a/d,(a+n)/d]$ supera $n$. Al encajar intervalos $(x-x^\theta,x]$ se pierde a lo sumo $X^\theta\le(2n^A)^\theta=o(n)$, porque $A\theta<1$. Suma: $\ge c_0(1-o(1))n/(d\log X)$, y $\log X\le AL+O(1)\le2L$ porque $A<2$. Con $S\ge4/\beta$ se obtiene $T\ge2n/L$ y un margen $\ge1-o(1)$. Es correcto. Cosmético: conviene decir que $\log X\le2L$ usa $A<2$.

### 4. Libertad adicional ($K=e^{\beta/32}$)

- $M=\log K+o(1)=\beta/32+o(1)$ por Mertens. La diferencia entre $1/(p-1)$ y $1/p$ suma $O(1/y)$.
- Una clase de $p\in\mathcal P$ en posiciones se convierte en una clase en distancias mediante una traslación y, si hace falta, un cambio de signo. Sobre $dq$ induce una clase de $q$ porque $p\nmid d$. La clase $0$ exigiría $q=p$, lo que es imposible porque $q>n/4$. Brun–Titchmarsh da $\le(2+o(1))n/(d(p-1)L)$ por primo. Al sumar por primos la cota vale contra elecciones simultáneas adversarias.
- Margen lejano: $(7\beta/16)S-1\ge3/4$. Es correcto.
- Margen acotado: $1/3-(2\cdot\tfrac43+\tfrac12)M=1/3-\tfrac{19}{6}\cdot\tfrac{\beta}{32}\ge1/3-19/192=15/64$, porque $\beta\le1$. Usar la longitud completa $n/d$ en Brun–Titchmarsh es conservador. Es correcto.
- Cosmético: el informe usa $\beta\le1$ sin decirlo en esta línea. $K$ es absoluta una vez fijada la versión de (P), y depende de $c_0$.

### 5. Lema (1) y separación de variables

Es el paso más delicado de la extensión. Lo he revisado línea a línea.

- **(2).** Para cada $p$, la discrepancia en la clase $r$ es $\sum_c\tilde f_F(c)\tilde f_G(r/c)$ sobre las unidades, porque los términos cruzados se anulan. Cauchy da una cota independiente de $r$. Sobre las unidades, la suma de cuadrados centrada en $|F|/(p-1)$ es a lo sumo la varianza sobre todos los residuos centrada en $|F|/p$, que por Parseval vale $p^{-1}\sum_{j\ne0}|f(j/p)|^2$. Las fracciones $j/p$ con $P<p\le2P$ distan al menos $1/(4P^2)$. El lema de Gallagher da $(4P^2+4\pi N_1)|F|$, porque $\|f'\|_2\le2\pi N_1|F|^{1/2}$ para $F\subset[1,N_1]$. Un segundo Cauchy sobre $p$ da (2). Es correcto, y la comprobación numérica concuerda.
- **Corte $m=vw$.** El corte por el primer prefijo ordenado con producto $\ge R$ es único. Las condiciones $R\le v$, $v/P^+(v)<R$ y $P^+(v)\le P^-(w)$ caracterizan los pares por concatenación, también con primos repetidos. Es correcto, y el verificador lo contrasta.
- **$m<R$.** Coste $O(R\,|\mathcal P|)=n^{1/2+o(1)}$. Es correcto.
- **Subintervalos.** Con $J=\lceil L^4\rceil$, $h/l\le1+1/J$ y los omitidos en $(x/(1+1/J),x]$, la unicidad del corte hace que cada omitido cuente una sola vez. Coste $O_B(nM/J+|\mathcal P|)=o(n/L)$. Es correcto.
- **Árbol.** Cada par $i<j$ aparece exactamente una vez como (hijo izquierdo, hijo derecho) de su ancestro común, y la igualdad corresponde a las hojas. En cada nivel los conjuntos $F$ y los $G$ son disjuntos. Por Cauchy, $\sum_\nu\sqrt{|F_\nu||G_\nu|}\le\sqrt{N_1N_2}$. Se necesita $P^2\le y^{2K}=o(\min(N_1,N_2))$, con $N_2\ge(B+1)n/(2Ry)=n^{1/2-o(1)}$. Así sale $O_B(n/P)$ por nivel. Hay $O(L)$ bandas, $L^4$ subintervalos y $O(L)$ niveles, y $\sum_P n/P\le2n/y$. Total $O(nL^6/y)=o(n/L)$, porque $y=\exp((1+o(1))L\log t/t)$ supera toda potencia de $L$. Es correcto.
- **Uniformidad en $x\le(B+1)n$.** Las cotas solo usan $N_1$ y $N_2$, que no dependen de $x$. Es correcto. Restar dos prefijos da la cota de $E$ para los lisos, $(M/2+o(1))n/L$.

### 6. Casos extremos atacados

- $b=n+1$ y $b=-1$ ($a=0$ y $a=1$) son el peor caso de la zona acotada, con margen $1/3$. El cálculo se sostiene.
- Para $a$ cercano a $Dn$, la frontera entre zonas es correcta en los dos lados. En la zona acotada se usa la uniformidad hasta $B=D$, y en la lejana se usa $a>Dn$.
- $p=n/2$ con $n$ par no da dos aciertos. La capacidad del informe es una cota superior, así que sigue siendo válida.
- Para $A\in[12/7,40/21)$ el resultado depende solo de (P) para BHP, que tiene cita indirecta.
- $A=40/21$ queda excluido explícitamente. Con la variante de Li, todo $A<40/21$ se cubre igualmente. No da más.
- No encontré un contraejemplo pequeño ni una grieta en los pasos discretos.

## Hallazgos

1. [wording] §Entradas, punto 2: (P) para $\theta=21/40$ se apoya en la cita indirecta de Alweiss y Luo (1.3). El autor declara que no cotejó el original de BHP y yo tampoco lo he hecho. Reparación: (i) basta Huxley para $A<12/7$, sin depender de BHP; (ii) para $12/7\le A<40/21$, citar Alweiss y Luo (1.3) como fuente secundaria o cotejar BHP. La reparación (i) la he comprobado: el argumento solo usa (P) con $1/2<\theta<1$, $A<1/\theta$ y algún $c_0>0$.
2. [cosmetic] §Zona lejana: $\log X\le2L$ usa $A<2$. Conviene decirlo.
3. [cosmetic] §Libertad adicional: el margen acotado usa $\beta\le1$. "Absoluta" significa "dependiente solo de $c_0$ de la versión de (P) elegida".
4. [cosmetic] El autotest del verificador solo siembra un fallo de capacidad. Los demás controles no tienen siembra propia. Esto no afecta a la validez, porque son comprobaciones exactas y deterministas.
5. [cosmetic] Excluir $b=0$ es innecesario por la simetría con $b=n+1$.

No hallé ningún gap matemático, error ni contraejemplo.

## Dictamen final

**Sin objeción** al resultado C-18 tal como está redactado en el digest `045e30a1…0419134a`, en sus dos partes. La primera es $h\ge(1/3-o(1))n/L$ para $A<40/21$. La segunda es $h\ge n/(6L)$ liberando $(y,y^K]$ con $K=e^{\beta/32}$. Para $A<12/7$ la conclusión es independiente de BHP. "Sin objeción" no significa "demostrado". Es una revisión en prosa de una sola familia.

## Separación pedida

- **Auditoría del paquete:** el digest y las 13 huellas coinciden, igual que las 6 copias de originales. No he alterado nada de lo recibido.
- **lean_gate:** no aplica y no se ejecutó. El paquete no contiene declaraciones Lean de C-18. `195-serial.log` se refiere a otros módulos y no sustituye nada aquí.
- **Gate 0 / packet_gate:** `run` da PASS con `stdout_sha256` y hash del script idénticos al recibo congelado. `check --strict-warnings` da PASS.
- **Revisión entre familias:** esta es una revisión, de la familia Claude. No conozco la familia del autor. La convergencia requiere otras familias sobre el mismo digest.
- **Estado del problema original:** Erdős 688 sigue abierto en sus partes (i) y (ii). C-18 es un resultado sobre un modelo con centro exterior fijado en $(y,n/4]$.

## Lo que no comprobé

- El artículo original de Baker, Harman y Pintz (2001), el de Huxley (1972) y el de Montgomery y Vaughan (1973). Uso sus enunciados clásicos.
- Las demostraciones internas de Gorodetsky, Saias y Li. Solo cotejé los enunciados citados en las copias.
- Las constantes implícitas de $O_B$ más allá de su forma, y un valor explícito de $n_0$.
- Nada en Lean.
