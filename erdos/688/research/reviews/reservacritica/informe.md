# R147 · Revisión de la lista exacta en la escala de Dickman

**Dictamen favorable para cada constante fija $0<\kappa<1/4$.** La construcción de [B-147](../../packets/listacritica/informe.md) deja una misma lista completa y los óptimos altos valen $F=h$ e $I=h-g$. El margen de primer orden paga la limpieza. El de segundo orden permite el ajuste exacto aun después de descartar los pares incompletos. No encontré un paso que requiera modificar el enunciado ni la construcción.

Revisión escrita de Codex `auditor_lista`, 26 de diciembre de 2026. El autor es Codex-Orca `listacritica`. Son agentes distintos de la misma familia. No se ha ejecutado Lean ni se cambia el estado matemático del proyecto.

## Alcance fijado antes de comprobar la prueba

Con $L=\log n$, $Q=n/L$, $\rho(u)=\kappa/L$, $y=n^{1/u}$ y $g=\lfloor n e^{-5\sqrt L}\rfloor$, el orden es
$$
 \forall\,\kappa\in(0,1/4)\ \exists\,n_0(\kappa)\quad
 \forall\,n\in\mathbb Z,\ n\ge n_0(\kappa)\quad
 \exists\,(a_p)_{3\le p\le n/2},H\quad
 \forall\,z\in[2,y].
$$
Los índices son primos, hay una sola clase por índice y $z$ es real. La igualdad requerida es
$$
 H=\{i\in[1,n]\cap\mathbb Z:\ i\not\equiv a_p\bmod p
           \text{ para todo primo }z<p\le n/2\}.
$$
Se exige además $\gcd(i-D,\prod_{3\le p\le y}p)=1$ para $i\in H$, con $D=\lfloor n/2\rfloor$. La optimización usa **todos** los primos $P=(n/2,n]\cap\mathbb P$. En $I$ se elige una clase por primo alto. En $F$ se reparte una unidad entre sus clases, con crédito máximo uno por posición. Los cuantificadores permiten que la asignación dependa de $n,\kappa$.

El primer contraste fue rehacer el balance con pérdidas en ambos signos. Busqué en particular intrusos con factores repetidos, coincidencias que exigen el salto $3q$, extremos primos y una arista accidental capaz de aumentar el óptimo entero. El criterio de cierre fue obtener la lista entera y acreditar los dos óptimos o identificar la primera igualdad que fallase. Para el #688 solo se mide la pérdida al completar una elección inferior ya fijada.

## Versión y fuentes

Base científica `402c26240f00741cc062f1c740d52a3a3eea802c`. Rama `r18/auditor_lista` en `d18268012ea406f0693b09b7c18c872ef4250a16`, que solo añade las reservas al catálogo. Versiones de estado, prioridad y catálogo `1/1/1`. La copia empezó limpia, sin remoto, con la reserva de B-147 para este revisor. Se cotejaron las guías, el estado, la ficha, los antecedentes del diario y los intentos previos. Al cotejar la entrega, `main` había pasado a `002aa3b4609c12f49996a02767f1ccf90d15a429` con versiones `2/1/3`. Verifiqué que la ficha, la reserva de B-147 y las fuentes de las que depende esta revisión no cambiaron. Las ejecuciones corresponden a la rama asignada.

El manifiesto de `revision_reservacritica` dio **18/18 OK**. Huellas SHA-256 recalculadas

| Fuente | SHA-256 |
|---|---|
| `SHA256SUMS` | `b27f09416117876c192f02f624d9622936db59dfe7604935531ba618759acf49` |
| `paquete/informe.md` | `609dc243a25becac14918ce9e585e3f15e451514fb59a027966695fd961ed3b1` |
| `paquete/verificar.py` | `41f49b5f70a5d22ff990b09619fe04f051b97416a159bfca065278c65361dca9` |
| `paquete/gate0_receipt.json` | `47d00212ef47eac5737de1a89727cbcb78124a4ffa802f98939dc4b2476deae6` |
| `research/packets/listacritica/informe.md` | `3c680cbfdfdc4c798fcddee1235e3d8d1466f1c420e87ad678251acd66138195` |

El `diff` del último fichero frente al informe congelado solo añade la línea de autoría y fecha. El código y el recibo coinciden byte a byte. El dictamen cubre ambas copias del texto matemático.

Leí íntegramente el informe y el verificador congelados, `documentacion.txt`, `enunciado.txt` y las demostraciones necesarias. De [B-136](../../packets/residuoexacto/informe.md) y [su alcance](../../packets/residuoexacto/alcance.md) usé las reglas combinatorias y el recuento de óptimos, junto con [B-117](../../packets/subgrupos/informe.md), [B-118](../../packets/todosaltos/informe.md) y [sus precisiones](../../packets/todosaltos/alcance.md). Reconstruí las modificaciones sobre [B-138](../../packets/cortedos/informe.md) y las versiones de los teoremas de recuento de [C-12](../../packets/cuarto/informe.md). Para las definiciones leí también [B-114, §§1–2](../../packets/aristascoste/informe.md), SHA-256 `f073871ccef64ff34e32df50f18ae00c4df4966e696572470ed6554cd31594c3`. El manifiesto de esta revisión incluye de B-114 únicamente su alcance.

Cotejé los siguientes pasajes de copias locales. La comprobación de cada cita llega al enunciado utilizado.

* Kelley y Meka, *Strong Bounds for 3-Progressions*, arXiv:2302.05537v6, teorema 1.2, `/workspace/scratch/round15/literatura/roth.txt`, SHA-256 `96015c828c3a93490a3a196cda834230c2d167337bc20ad7da6653a4d3ea2588`. La forma para enteros da el exponente 12 y cuenta ternas ordenadas.
* Harper, arXiv:1408.1662v1, §2.1, p. 12, `/workspace/scratch/round3/review/harper.txt`, SHA-256 `5ba6e80a4497a0ae9ce038096c140e19c873bcb0aa696bc956fbe356f0bdbd6d`. Coinciden el rango de Hildebrand, el error relativo y la estimación logarítmica de $\rho$. No cotejé los originales de Hildebrand o de Bruijn. Asumo el teorema de los números primos (TNP) en la forma clásica $\pi(x)=\operatorname{li}(x)+O(x/\log^5x)$. De él basta sumación parcial para la estimación de Mertens de las sumas de recíprocos.

## §1 · Escala y uniformidad

**Lisos.** La ecuación de Dickman implica $t\rho(t)=\int_{t-1}^t\rho(s)\,ds$ para $t\ge1$, por derivación e igualdad en 1. Un primer cero contradice la integral. Por tanto $\rho$ decrece estrictamente tras 1 y, para $0<\delta<1$,
$$
 \frac{\delta}{t}\rho(t-1+\delta)\le\rho(t)\le\frac1t\rho(t-1).
$$
La segunda desigualdad iterada da $\rho(t)\le1/\lfloor t\rfloor!$. La primera da $-\log\rho(t)\le(t/(1-\delta)+1)\log(t/\delta)$. Por Stirling y luego $\delta\downarrow0$ se recupera $-\log\rho(t)\sim t\log t$. Así $u$ existe y es único para $n$ grande, $u\log u\sim\log L$ y $u\sim\log L/\log\log L$.

En $J=[1-D,n-D]\cap\mathbb Z$ las longitudes sin el cero son $D-1$ y $n-D$. Para cada una, $x=n/2+O(1)$, la condición $\exp((\log\log x)^{5/3+\epsilon})\le y\le x$ se cumple con cualquier $\epsilon>0$ fijo. Tenemos $v=\log x/\log y=u+O(u/L)$, y en el segmento hasta $u$ la derivada está acotada en módulo por $\rho(u-2)=L^{-1+o(1)}$. El cambio aditivo en $\rho$ es $O(L^{-2+o(1)})$. El error relativo de Hildebrand es $O(u\log(u+1)/L)=o(1)$. Al sumar se cuentan $(\kappa+o(1))Q$ lisos con signo, incluidos $\pm1$, sin restringir las multiplicidades de los factores. Esto acredita (1).

**Criba por bloques.** En un intervalo de $N$ enteros se prohíben $b_p\le4$ residuos por primo $5\le p\le z$, con $z\to\infty$ y $\log z=o(\log N)$. Sea $V=\prod(1-b_p/p)$ y $V_j$ el producto parcial en $(z^{2^{-j-1}},z^{2^{-j}}]$. Escribo $A_j$ para el indicador de pasar ese bloque. Con $r$ aciertos de prohibiciones allí, las truncaciones en órdenes $k_j=2(K+j)$ y $k_j+1$ son las sumas parciales de $(1-1)^r$. En particular $U_j\ge A_j\ge0$, $L_j\le A_j$ y $U_j-L_j=\binom r{k_j+1}$. Para acotar por abajo el producto conviene evitar multiplicar los $L_j$, que pueden ser negativos. El telescopado de $\prod U_j-\prod A_j$ mayoriza cada sumando por $(U_j-L_j)\prod_{i\ne j}U_i$.

En el modelo independiente la suma de las probabilidades locales de cada bloque es $\le C$ por Mertens, también en el último bloque. Por $b_p/p\le4/5$ se tiene $V_j\ge e^{-5C}$. Con $\delta_j=C^{k_j+1}/((k_j+1)!\,V_j)$,
$$
 \mathbb E(U_j-L_j)\le V_j\delta_j,\qquad
 V_j\le\mathbb E U_j\le V_j(1+\delta_j).
$$
Se fija $K$ con $\sum\delta_j<1/4$. Dividiendo la expectativa de las correcciones por $\prod\mathbb E U_j$ se pierde a lo sumo $\sum\delta_j$. Las cotas del modelo están así entre $3V/4$ y $e^{1/4}V$.

Cada monomio usa a lo sumo $k_j$ primos por bloque excepto, en una corrección, exactamente $k_j+1$ en el único bloque excedido. La factorización determina ese bloque y el monomio, de modo que no hay multiplicidad adicional al sumar los errores de redondeo. La suma de exponentes es $4K+6$, pues $\sum_{j\ge0}(2K+2j+1)2^{-j}=4K+6$. Para $B_0=z^{4K+6}$ el teorema chino del resto limita el error por $\sum_{d\le B_0}4^{\omega(d)}\le B_0^3=N^{o(1)}$. La comparación de $1-4/p$ con $(1-1/p)^4$ da $V\gg(\log z)^{-4}$ y por tanto el error es $o(NV)$. Esto acredita (2), para intervalos desplazados y elecciones arbitrarias de hasta cuatro residuos distintos por primo. El orden global de truncamiento de B-138 no se ha trasladado a esta escala.

**Dos primos.** Se cuentan los $n/4<q\le n/2$ para los que tanto $q$ como $|t+jq|$ son primos mayores que $n/4$. Con $z=\exp(L^{3/4})<n/4$ ambos pasan la criba. Incluso si $t+jq<0$, la condición local es excluir las raíces de $q(t+jq)$ módulo $p$. Para $1\le|j|\le3$ y $p\ge5$ son dos salvo que $p\mid t$, donde coinciden. El factor corrector es $(p-1)/(p-2)$ una sola vez por divisor primo. Hasta $L$ su producto es $O(\log L)$ por Mertens. Por encima hay a lo sumo $L/\log L$ factores de tamaño $1+O(1/L)$. El producto base $\prod_{5\le p\le z}(1-2/p)\ll(\log z)^{-2}$ da, por (2), la cota $O(n L^{-3/2}\log L)=o(Q)$. Esta vale uniformemente para $0<|t|\le n$. En $t=0$ y $j=\pm1$ fallaría para cada $q\in R$. El paso que elimina el cero antes de limpiar es indispensable.

## §2 · Geometría y protección de los colores

Con $w=n/L^3$ se cumple $n^{9/10}=o(w)$. Para $q\in R=(n/4+w,n/2-30w)\cap\mathbb P$ los dos signos están en $J$ y $2q>n/2+2w$ rebasa incluso el extremo positivo $(n+1)/2$ para $n$ impar. En coordenadas trasladadas, los activos de $X=-n/2+[5w,15w]$ y los puntos de $C_R=R\cup(-R)$ son impares. Los activos de $Y=[5w,15w]$ son pares. La distancia máxima de $Y$ a $C_R$ es menor que $n/2-15w$. Las parejas de una misma paridad no dan diferencias primas altas. Solo queda comprobar diferencias $Y-X$. Las franjas están dentro de $J$ y separadas aun con el desplazamiento de media unidad para $n$ impar.

**Etiquetas.** Para $b=\lceil4L^{2/5}\rceil$, tomamos los primeros $b$ primos a partir de 5 en $\mathcal B$. Entonces $M=6\prod_{p\in\mathcal B}p$ cumple $\log M=O(b\log b)=o(\sqrt L)$ y $M\ge5^b$. En la ventana $n/2+[4w,6w]$ el TNP da $(2+o(1))n/L^4$ primos. Por promedio basta una clase $r\bmod M$ con $\gg n/(ML^4)$, necesariamente reducida. Cada etiqueta $U$ lleva $\lfloor b/2\rfloor$ elementos de $\mathcal B$. En módulo 3 los dos lados de una copia tienen residuos $r,2r$. Para $p\in\mathcal B\setminus U$ son $r,2r$ y para $p\in U$ son $2r,3r$. Son siempre unidades al ser $p\ge5$. La condición de paridad se fija aparte, pues $r$ es impar. En $U\setminus V$ el residuo bajo de $U$ coincide con el alto de $V$. La igualdad de tamaños de las etiquetas distintas garantiza esta diferencia y la opuesta. El divisor es menor que cualquier diferencia cruzada entre lados. En cada lado las etiquetas son inyectivas. Alcanzan para **una distinta por cada par de grupo y copia**, pues $4\log 2>1$ en el exponente de $2^b/(b+1)$ frente a $T\,O(\sqrt L)$ con $T=\lceil\exp(L^{2/5})\rceil$.

**Progresiones y esfera.** Al pasar a índices de la clase $r$ en longitud $N_0=\lceil n/M\rceil+1$, la densidad es $\gg L^{-4}$. Para $d=O(\log L)$, Kelley–Meka da $\ge N_0^2\exp(-O((\log L)^{12}))$ ternas. Restar $\le N_0$ constantes y dividir por dos deja $\ge N_0^2/E$, $E=\exp((\log L)^{13})$. Por Cauchy hay $\ge N_0^3/E^2$ pares con extremo mayor común. Cada una de las diez proximidades prohibidas entre desplazamientos cuesta $O(N_0^2(1+N_0/E^4))$ fijando el extremo y un paso, y dejando un coeficiente no nulo para el otro. El descarte es $o(N_0^3/E^2)$. Fijando ambos pasos quedan $\gg N_0/E^2$ bases. Ya en posiciones, $h_j\le w$ por el ancho $2w$ y los cinco desplazamientos distan al menos $MN_0/E^4\ge\Delta=n/E^4$.

Con $k=\lfloor\sqrt L\rfloor$ y $B_{\rm cif}$ el mayor impar $\le(\Delta/(1000M))^{1/k}$, como en B-136 §3.1, $\log B_{\rm cif}\sim\sqrt L$, $k/B_{\rm cif}=o(1)$ y $W=MB_{\rm cif}^k\sim\Delta/1000=o(w)$. Por base hay al menos $B_{\rm cif}^k12^{-k}$ vectores pequeños. El centro $a=p-Mf(v)$ recorre $O(N_0)$ valores y, fijado $a$, cada $p$ determina un vector por unicidad de cifras. La partición en $\le1+kB_{\rm cif}^2$ normas cuadradas deja
$$
 \gg \frac{B_{\rm cif}^k\,12^{-k}}{E^2(1+kB_{\rm cif}^2)}
 =n\exp\big(-(\log12+2+o(1))\sqrt L\big).
$$
Aquí $\log E,\log M=o(\sqrt L)$ y $\log12+2<5$. Hay al menos $g$ bases y $5g$ colores distintos en $S$ por separación de centros.

**Comprobación de las copias.** Un ciclo con puntos bajos $x,x+h_j$ y altos $x+p_i-h_j,x+p_i$ cabe en las ventanas porque $x=-n/2+7w+o(w)$ y tanto $p_i$ como $p_i-h_j$ están en la ventana de primos. La inyectividad en cada lado usa $h_j\ge\Delta\gg W$. Entre índices de una misma copia, una igualdad con un color de $S$ impone el mismo centro y después $2v_l-v_i=v_d$ sin acarreos. Con las tres normas iguales, la convexidad estricta fuerza $i=l=d$.

Se toman todos los auxiliares $A=\{q\in P\setminus S:q\equiv r\bmod M,\ q\le n/2+10w-n^{9/10}\}$. Se conserva la partición de [B-136, §3.2](../../packets/residuoexacto/informe.md).

* En los grupos exteriores la paridad del índice da diferencias en $2M\mathbb Z$ entre primos. El redondeo, incluso en los empates, tiene error constante. Ambos extremos son inyectivos. La media cruzada permanece en la misma componente del complemento de las ventanas y bajo el tope. Para $q=n/2+e$ los extremos ideales son $-n/2+10w-e/2$ y $10w+e/2$. El margen es al menos $n^{9/10}/2$, mayor que $M+Z$ con $Z=\lfloor n^{4/5}\rfloor$.
* Dentro de cada ventana, con cifra entera $f(v)$ y parámetro común $z_0$ de la copia, las reglas de posición baja $z_0+Mf(v)$ y $z_0-M(f(v)-e)/2$ con $e=f(v)\bmod2$ son inyectivas en ambos lados por grupo. En la segunda se separa por $e$. Los cruces son $a_c+Mf(2v-v')$ o $a_c+M(f(v)+f(v'))/2$. Se quedan a $\le3W/2$ del centro, por lo que solo ese centro puede aportar un color protegido. En los ciclos y en las ventanas esto deja los cruces a $\le2W$ de la ventana de primos, bajo el tope. Los puntos se desplazan $O(W+Z)=o(w)$ alrededor de las posiciones dadas por el centro.
* En la primera cifra grande, las anteriores tienen módulo en $2v-v'$ de a lo sumo $3B_{\rm cif}/8$. La cifra crítica tiene módulo entre $(1/8-1/30)B_{\rm cif}$ y $(1/2+1/30)B_{\rm cif}$ por el signo e intervalo comunes. La diferencia con una cifra protegida de módulo $\le B_{\rm cif}/20$ es no nula y menor que $B_{\rm cif}$ en valor absoluto. La reducción sucesiva excluye la congruencia.
* Con todas las cifras pequeñas, sea $\sigma$ la norma cuadrada de la esfera. En una capa diádica superior, $2(\|v\|^2-\sigma)>(\|v'\|^2-\sigma)$, por lo que $\|2v-v'\|^2=2\|v\|^2-\|v'\|^2+2\|v-v'\|^2>\sigma$. En la misma esfera solo escapa $v=v'$, cuya diferencia es el propio auxiliar fuera de $S$. Bajo la esfera, $v+v'=2v_i$ contradice la convexidad. La comparación de vectores es válida por cifras equilibradas, también tras duplicar el último cruce.

El número de grupos es $O(k+\log B_{\rm cif}+\log k)=O(\sqrt L)$. La elección posterior de versiones individuales solo retira puntos de cada copia. Entre copias distintas se aplica la divisibilidad por etiquetas. Por tanto los $2g$ ciclos y $a_0=|A|\le n/M+1$ parejas tienen puntos disjuntos, toda diferencia prima alta pertenece a $S\cup A$ y las de $S$ se dan precisamente en los ciclos.

## §3 · Supervivencia y lista previa a la reserva

Llamamos ordinarios a los primos $y<p\le n/2$ fuera de $R$. Todos los divisores primos de $M$ son menores que $y$ para $n$ grande. Se sortean las traslaciones de las copias de forma uniforme e independiente. En cada copia la traslación tiene al menos $Z/(2M)$ opciones en progresión de paso $M$. Para primos impares hasta $y$ ajenos a $M$, el paso es invertible y cada objeto de hasta cuatro puntos prohíbe hasta cuatro residuos distintos del índice. Los divisores impares de $M$ ya se evitaron. Como $\log y=o(\log(Z/(2M)))$, (2) da probabilidad $\gg(\log y)^{-4}=u^4 L^{-4}$.

El soporte de una versión de un objeto reúne los divisores ordinarios de $v-d$ para cada punto $v$ de la versión y $0\le d\le16$. Hay a lo sumo 68 expresiones, todas no nulas y de módulo $\le n$. Cada una tiene a lo sumo $u$ divisores primos distintos mayores que $y$ por producto. Al examinar las versiones de un objeto en orden, se guarda una si pasa la prueba de coprimalidad y su soporte evita los anteriores ya guardados para ese objeto. Condicionando solo en su pasado, cada uno de los $\le68Tu$ primos a evitar produce probabilidad de choque $\le1/y+O(M/Z)$ por expresión, porque el paso es invertible. Así se resta a lo sumo $O(Tu(1/y+M/Z))=o(L^{-4})$ **antes** de condicionar por coprimalidad. Se puede usar $a=L^{-4}$ como probabilidad inferior de guardar. Para los indicadores sucesivos $X_j$, $\mathbb E(e^{-X_j}\mid\text{pasado})\le1-a(1-e^{-1})$. Iterar y aplicar Markov a $e^{-\sum X_j}$ da la cota $\exp(-(1/2-e^{-1})aT)$ para obtener $\le aT/2$. Como $aT/L\to\infty$, la unión sobre $O(n)$ objetos fija traslaciones aptas para todos.

Con esas traslaciones fijas, las clases ordinarias independientes dan masa $1-\eta$ al cero y $\eta/16$ a cada uno de $1,\ldots,16$, con $\eta=L^{-6}$. Cada primo ordinario es mayor que 16 y a lo sumo cuatro de los dieciséis residuos no nulos tocan una versión. Fuera del soporte ninguna elección puede alcanzarla. La probabilidad de sobrevivir es al menos $\beta=(3\eta/4)^{68u}$. La independencia de las versiones guardadas se necesita solo dentro de cada objeto y se sigue de los soportes disjuntos. El fallo tiene probabilidad $\le\exp(-aT\beta/2)$ por objeto, con $\log(aT\beta)\sim L^{2/5}$. Otra unión basta.

Fuera de $C_R$ un no liso distinto de cero tiene divisor ordinario, salvo el posible $+(n+1)/2$ primo si $n$ es impar. El extremo negativo llega solo a $-(D-1)$. Un factor de $R$ solo puede dar sus dos signos. La esperanza de supervivientes adicionales no lisos es $\le n\eta+1$. Para el cero basta cualquier ordinario, existente por el TNP, con probabilidad de supervivencia $\le\eta$. Cada punto de $C_R$ solo puede caer por un divisor de $t-d$ con $1\le d\le16$, con probabilidad $\le16u\eta$. La suma esperada de ambas cuentas sin el cero es $O(n\eta+1+Qu\eta)=o(n/L^3)$. Markov y unión con los fallos anteriores conservan una realización que incluye el borrado del cero.

Tras elegir una versión superviviente por objeto, $|H_*|=8g+2a_0=o(n/L^2)$. La lista $B$ toma **todos** los supervivientes fuera de $H_*\cup C_R$, incluidas las versiones descartadas que sigan vivas. Por (1) y el control anterior $s=|B|\le(\kappa+o(1))Q$. Una pérdida de signo afecta a un único par. Con $R'$ los pares completos se tiene $|R\setminus R'|\le n/L^3$ y la renuncia a ambos signos de cada incompleto cuesta a lo sumo $2n/L^3$ respecto del total inicial.

## §4 · Limpieza, paridad y simultaneidad

Sea $m=|P|=\pi(n)-\pi(n/2)$. Los extremos abiertos de $R$ y sus desplazamientos cuestan $O(w+1)$ en recuento bruto. El desarrollo del TNP
$$
 \pi(cn)=cn/L+c(1-\log c)n/L^2+O(n/L^3)
$$
para $c=1,1/2,1/4$ da
$$
 2|R'|-m
 =3\pi(n/2)-2\pi(n/4)-\pi(n)+O(w+1+n/L^3)
 =\tfrac12\log 2\, n/L^2+O(n/L^3).
$$
El término en $1/L$ se cancela. El coeficiente de $\log2$ en el siguiente es $3/2-1=1/2$. En particular $|R'|\sim Q/4$ y los intervalos abiertos de $r_1,r_2$ contienen cada uno $(0{,}01+o(1))Q$ completos.

Para $t\in B$, cada $v\in H_*$ impide a lo sumo un $q\in R'$, porque $0<|t-v|\le n-1<(n/4)^2$. Un impacto en $C_R$ da $t+jq\in C_R$, $1\le|j|\le3$ por el diámetro. Con $t\ne0$, (3) descarta $o(Q)$ opciones uniformemente **por paso**. Se resta el número de especiales ya usados y dos apartados. Aún quedan $\ge(1/4-\kappa-o(1))Q$ opciones aunque el orden dependa de la historia. No hay que sumar los vetos de intrusos anteriores. Un especial puede borrar varios intrusos. Se sigue asignando un primo nuevo a cada uno de los $s$ elementos originales de $B$, y todos los especiales preservan $H_*\cup C_R$.

La clase cero provisional del resto de $R$ toca solamente el cero y los dos signos propios en $J$. Quedan exactamente $8g+2a_0+2s$ puntos. Para $h=m+a_0+4g$ faltan
$$
 f=m-a_0-4g-2s\ \ge(1/2-2\kappa-o(1))Q,\qquad
 2(|R'|-s)-f=2|R'|-m+a_0+4g\longrightarrow+\infty .
$$
Así, para $e=f\bmod2$, $k=(f-3e)/2$ es entero y $0\le k\le |R'|-s-2$, incluso retirando siempre los dos apartados.

* La clase de 1 de un completo libre tiene en $J$ solo los posibles impactos $1,1\pm q$ porque $2q>n/2+2w$. El 1 está fuera de los puntos permitidos. Los otros dos son pares de módulo mayor que $15w$. El cambio libera dos signos.
* Para $e=1$ se libera $r_2$ y se usa en $r_1$ la clase de $r_2$. Los únicos otros impactos posibles son $r_2-jr_1$ para $j=1,2,3$, en $(0{,}11,0{,}13)n$, $(-0{,}18,-0{,}15)n$ y $(-0{,}47,-0{,}43)n$. Los dos primeros están fuera de las franjas permitidas y el tercero es par y negativo. En particular tampoco se pierde $-r_2$. El saldo es $+3$ y se completa con $k$ parejas.

La lista $B$ se calculó **antes** de las clases provisionales, de modo que cambiar estas clases deja todos sus puntos cubiertos. Los incompletos conservan cero. El resultado trasladado es $H_*$ más exactamente $m-a_0-4g$ aislados de $C_R$. Ambos tipos son coprimos con los primos impares hasta $y$, por selección o por primalidad y tamaño. Para pasar a $[1,n]$ se suma $D$ a los puntos y se toma $D+d\bmod p$ como clase para cada residuo trasladado $d$, incluso si este procede de un valor negativo. Para cada primo impar $\le y$ se fija la clase de $D$.

Esta última asignación funciona para cualquier subfamilia. En $z=y$ no entra un posible primo igual a $y$. Al bajar el corte aparece al cruzarlo estrictamente. En $z=2$ sigue excluido el 2. Un primo igual a $n/2$ es ordinario y uno igual a $n$ es alto. Se conservan ambas paridades, por lo que añadir el primo 2 en cualquier clase destruiría la igualdad.

## §5 · Óptimos y límite de la afirmación

Una clase de un primo de $P$ contiene a lo sumo dos posiciones, y dos deben distar el primo. Para $p=n$ solo cabe una. Asignar cada acierto a un único primo muestra $I\le m+\nu$, siendo $\nu$ el máximo de parejas disjuntas de colores distintos. Realizar esas parejas y dirigir los demás primos a puntos libres prueba $I=\min(h,m+\nu)$.

En el ciclo $j$ del índice $i$ la matriz de diferencias es
$$
 \begin{pmatrix}p_i-h_j&p_i\\p_i-2h_j&p_i-h_j\end{pmatrix}.
$$
El emparejamiento diagonal repite color. El otro necesita $p_i$, compartido entre los dos ciclos. Por eso en un emparejamiento con colores distintos a lo sumo uno de los dos ciclos puede aportar dos aristas. Se logran tres aristas de $S$ por índice usando $p_i,p_i-2h_1$ en el primero y $p_i-h_2$ en el segundo. Fuera de los ciclos no hay aristas de $S$. En cualquier emparejamiento de colores distintos, los de $A$ dan a lo sumo $a_0$ aristas en total, incluidas las accidentales. Las parejas propias alcanzan ese número sin choque. Así $\nu=3g+a_0$ e $I=m+3g+a_0=h-g$.

Con semipesos en los ciclos y peso uno en las parejas propias se saturan todos los activos. Los colores $p_i,p_i-h_1,p_i-h_2$ usan la unidad completa. Los otros dos dejan dos medias unidades por índice que pueden destinarse al mismo aislado. Junto con $m-5g-a_0$ unidades de colores libres, esto paga exactamente los $m-4g-a_0$ aislados. Así $F=h$ por la propia cota de crédito.

Para $\kappa>1/4$ también se justifica la advertencia probabilística sobre la receta. Los lisos no nulos, salvo $t=d$ para $1\le d\le16$, se pierden con probabilidad $O(u\eta)$ por la unión sobre los divisores de $t-d$. En esperanza se pierden $o(Q)$ y por Markov también a esa escala con probabilidad tendente a uno. Después de retirar $H_*$ quedan $(\kappa+o(1))Q$ intrusos típicamente. Solo se agota el método que gasta un primo distinto por cada intruso de la lista inicial.

## §6 · Comprobaciones reproducibles

Desde la raíz de la copia, con Python 3.12.14, se comprobaron las huellas y se ejecutaron los dos modos del verificador sin modificar el paquete.

```sh
P=/workspace/Erdos688/.jobs/revision_reservacritica
(cd "$P" && sha256sum SHA256SUMS && sha256sum --check SHA256SUMS)
diff -u "$P/paquete/informe.md" research/packets/listacritica/informe.md
python3 -B "$P/paquete/verificar.py" --self-test
python3 -B "$P/paquete/verificar.py"
python3 -B -O research/reviews/reservacritica/control_revisor.py --self-test
python3 -B -O research/reviews/reservacritica/control_revisor.py
```

El negativo del autor devolvió 10 con `VIOLATION: lista exacta 1000000 None [-396883, 396883, 500000]`. El modo normal dio `CONTROL_OK` y código 0, con 190 bytes y SHA-256 `73f1ad35cfa39c178fd80f6f6096f9bf60306ebeb39c4cf3538480582196ce87`. Coinciden con el recibo tanto la salida como la huella del script.

| $n$ | $y$ | Completos de 18 799 | Especiales | Paridad de $f$ | $F$ | $I$ |
|---:|---:|---:|---:|---|---:|---:|
| 1 000 000 | 13 | 18 742 | 7 212 | par | 36 964 | 36 963 |
| 1 000 003 | 17 | 18 742 | 10 372 | impar | 36 965 | 36 964 |

El verificador del autor recompone las listas en posiciones originales, incluidas las bajadas del corte. Cada diferencia prima alta tiene un extremo par, por lo que su recorrido recupera el grafo entero. Comprueba los semipesos en extremos y colores, y obtiene $\nu=3$ enumerando subconjuntos de las ocho aristas. La salida $I=m+\nu$ se deduce de la identidad. El ensayo toma $g=1,a_0=0$ y parámetros específicos.

**Control adversario del revisor.** El [programa independiente](control_revisor.py) tiene SHA-256 `d6c070747a2a51d9b59bd426fd3d0507cc14c9c1194f2a9dc7a2c4c1aae9cf91`. Usé $w=160,g=1,a_0=1$, dos ciclos de color central 351289, pasos 30 y 66 y una pareja auxiliar de color 351343. Este color aparece además entre los dos ciclos. Hay diez aristas en total. El programa enumera todos sus subconjuntos, obtiene $\nu=4$ y construye explícitamente las clases altas enteras y fraccionarias, recalculando sus créditos en $[1,n]$. Ensaya además el activo $2048=2^{11}$, un corte no entero y tres situaciones del extremo. Para $700701$ el punto $+(n+1)/2=350351$ es un intruso primo. Para $700702$ ese primo es ordinario y para $700703$ el propio $n$ es primo.

| $n$ | $y$ | Completos | $s$ | Intrusos ya borrados al asignarlos | $f$ | $F$ | $I$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 700 701 | 19 | 13 549 | 13 086 | 85 | 421 | 26 603 | 26 602 |
| 700 702 | 33/2 | 13 549 | 6 970 | 24 | 12 652 | 26 602 | 26 601 |
| 700 703 | 17 | 13 550 | 9 774 | 29 | 7 045 | 26 603 | 26 602 |

El modo normal dio `CONTROL_REVISOR_OK`, código 0 y SHA-256 de salida `b3dd8c5c09867369625120dde8b3fb760e3a652072bc866ecd5fee752a861765`. El negativo admite una sola colisión al tercer salto. El intruso $t=-349690=-2\cdot5\cdot11^2\cdot17^2$ es liso para $y=19$. Con $q=175433$ se tiene $t+3q=176609\in C_R$, sin impacto prohibido en los dos primeros saltos. El programa detectó exactamente la pérdida de ese signo, código 10 y `VIOLATION: lista con tercer salto 700701 (-349690, 175433, 176609) [176609]`. La exigencia de examinar ambos sentidos hasta el tercer salto está justificada.

En la rama aislada, `git diff --check` terminó con código 0 y se comprobaron también los espacios finales en los dos ficheros nuevos. `PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py` devolvió código 0 con «1496 archivos, 305 módulos, 140 lemas y objetivos, 11 investigaciones y 5 reservas. Control local OK.»

## Límites y siguiente paso

Los cálculos son contrastes finitos. La revisión asintótica es escrita y usa los insumos externos indicados. No se ha verificado formalmente, calculado un umbral efectivo en $n$ ni estudiado la prioridad bibliográfica. El corte máximo tiene exponente $1/u\to0$, y $g=n^{1-o(1)}$ es a la vez $o(n/L^A)$ para cualquier $A$ fijo. No se obtiene una cota sobre $\varepsilon_n$ ni se resuelve I o II del #688. La asignación inferior puede cambiar en esas preguntas.

El extremo $\kappa=1/4$ queda abierto en esta prueba. En él desaparecen tanto la holgura garantizada al elegir el siguiente especial como la cota inferior útil para $f$. El término positivo de $2|R'|-m$ solo controla la otra desigualdad. Un ensayo posterior concreto sería estimar cuántos intrusos se pueden agrupar en clases admisibles de un mismo primo, conservando el veto de los dos signos. Los borrados repetidos observados aquí no dan una cota asintótica de ese ahorro.
