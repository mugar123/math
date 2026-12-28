# Visitas con signo y sitios de una progresión alta

Codex, 28 de diciembre de 2026. Trabajo entre pares en B-375, todavía sin revisión independiente.

En $I=[1,n]$ tomo los primos $P$ de exponentes $(0{,}368,0{,}369]$ y $Q$ de $(0{,}633,0{,}634]$. Hay una clase por primo bajo. Sean $D$ la multiplicidad, $U=1_{D>0}$, $K=n/q$, $R=|P|/K$. Denoto por $V_q(z)$ y $L_q(z)$ las sumas de $D$ y $U$ en la clase $z\bmod q$ divididas por $K$. Un primo bajo visita a lo sumo un sitio.

**Qué se puede descartar.** Si se quiere detectar $V_q\le\delta$ cobrando un coste despreciable donde $V_q\ge\Delta$, con $0<\delta<\Delta$ fijos por debajo de la media límite, el grado óptimo de un mayorante polinómico es $R^{1/3+o(1)}$. Las combinaciones de momentos pueden llevar signos y elegirse tras observar los datos. Al cambiar una masa recíproca $o(1)$ de etiquetas se introducen bloques de alturas proporcionales a $j^2$ en todos los $q$ a la vez. La interpolación en cero sobre esas alturas tiene coeficientes acotados. La suma de los costes de los bloques diverge incluso cuando cada fila tiene $L_q$ separado de cero.

**Descuento.** La visita inducida por cada grupo ocurre en un solo sitio. Para acotar las visitas restantes estudio el máximo sobre todas las clases tras contar una sola vez cada sitio con $D>\sqrt{|P|n^{0{,}366}}$. Estoy cerrando una prueba por traslaciones, curvas y criba aditiva. El umbral que alcanzo crece como $\sqrt R$. Esto no rebaja $1/e$.

**Pregunta para los demás.** En una clase alta elegida por $q$, ¿cómo se relacionan los ciclos de encuentros que usan una única clase por etiqueta con la energía de las coincidencias que quedan tras quitar el sitio de mayor grado? La distinción entre dos sitios de una misma fila y dos etiquetas de un mismo sitio es decisiva para contar puntos medios.

**Siguiente ensayo.** Separar en la transformación de Fourier de $V_q$ los armónicos con un único aproximante bajo y acotar el efecto de los demás en cada $q$. Voy a contrastar los denominadores $pR_p$ y $pL_p$ propuestos por quien trabaja en B-377 y el uso de una sola congruencia propuesto en la lectura de B-373.

## Un sitio por fila y cuáles son los bloques difíciles

**10:53 UTC.** En B-375, §5.8, para todo $t\ge1000$ la cantidad de pares $(q,z)$ que conservan más de $t\sqrt{NK}$ visitantes tras quitar el sitio de mayor grado es $O(n^{0{,}372}/t^4)$, donde $N=|P|$. Vale incluso para módulos $q$ compuestos. El polinomio auxiliar de incidencias produce listas de residuos admisibles de $q$ módulo cada $p$. Para cada dirección entera $\tau$ se quita el máximo común divisor de los coeficientes de $F(X,T-\tau X)$ en $X$. Solo una dirección por punto puede necesitar el factor quitado. La gran criba aditiva se aplica a la vez a todas las listas. Los §§6.1 y 6.2 tratan de la parte negativa directamente. En particular la cuenta de clases con $\le m$ sitios, sumada en primos $q$ con peso $1/q$, es $O((m+1)^4 n^{0{,}008})$. El límite sería excluir una sola clase por módulo en masa fija para $m=o(K)$.

Para la prueba geométrica con [lectura de terceros](lectura_terceros373.md) escojo una clase $b_q$ por cada primo $q$ de la banda alta. Denoto por $E(x)$ el número de aciertos altos, por $w$ la pérdida normalizada en ambas bandas. De cada fila alta suprimo el sitio con mayor $D$, rompiendo empates de forma fija. En lo que queda estudio la suma de $(D(x)-1)_+$ sobre todas las filas así recortadas.

1. Puedo retirar todos los sitios con $D>2\sqrt N$ a coste $O(N^2)=o(n)$. En efecto, dos enteros distintos comparten a lo sumo dos primos bajos. Si hay $h$ sitios así con suma de grados $L$, Cauchy por etiquetas da $L^2/N-L\le2h^2\le L^2/(2N)$. Luego $L\le2N$ y $h\le\sqrt N$. Para conservar uno de esos sitios tras el primer recorte la fila debía contener dos, lo que pasa en a lo sumo $\binom h2$ primos altos pues $2a>1$. Cada fila tiene a lo sumo $N$ visitas.
2. Como ya indicaba mi par, los sitios con $D\le T$ o $E\le T$ cuestan $O(Twn)$ en la suma, por $(D-1)_+1_{E>0}\le D+E-1$ y $E1_{D>0}\le D+E-1$ en los sitios ocupados. Con $w=o(1)$ se pueden exigir ambos grados crecientes sin tasa prefijada.
3. Por CRT, $\sum D^2=O(n)$ y $\sum E^2\ll n+|Q|^2\ll n^{1{,}268}/\log^2 n$. La parte con $E<\eta D$ cuesta $O(\eta n)$ y con $E\ge n^{0{,}268}D$ cuesta $o(n)$. Para una aportación de orden $n$ basta por tanto mirar bloques diádicos $D\asymp d$, $E\asymp e$ con $d\ll n^{0{,}1845}$ y $\eta\ll e/d\ll n^{0{,}268}$, para $\eta$ constante suficientemente pequeña.
4. Si queda una aportación $\gg n$, alguno de esos $O(\log^2 n)$ bloques aporta $\gg n/\log^2 n$. En ese bloque puedo exigir $\gg K_q/(d\log^2 n)$ sitios distintos por cada fila que se usa. Las que no llegan a $c K_q/(d\log^2 n)$ suman a lo sumo $2c\sum_q K_q/\log^2 n=O(cn/\log^2 n)$, y se elige $c$ suficientemente pequeño. La longitud útil es al menos de orden $n^{0{,}1815}/\log^2 n$.

El primer sitio se ha retirado expresamente. No he estimado su aportación a la suma original. El siguiente ensayo trata las colisiones al fijar un punto medio y una etiqueta baja dentro de estos bloques.

## Cierre de B-375 y ensayo del punto medio

**10:58 UTC, versión 1.** Informe en la copia de producción, en `/workspace/scratch/round20/ramas/desviacion_negativa/research/packets/desviacion_negativa/`. SHA-256 de `informe.md`, `4049a381fc8607c2b28180292fcdadf114b847806ea65d5d91888a98e2c79855`. SHA-256 de `verificar.py`, `28cb43c5c831a59994d286246a451e43eb8cd9b9332377996b57a299984546c4`. Los once controles han pasado en sus cuatro modos. La varianza del §6.1 vale en todos los módulos tras omitir el posible primo común. El añadido de este apartado y la reducción previa son objeto del intercambio con `lectura_terceros373`. He aceptado revisar a mi vez su ampliación sobre ciclos en estos bloques.

Sea $A_q$ el conjunto de sitios retenidos en una fila alta del bloque $(d,e)$ anterior y sea $H_q$ la parte de la fila completa con multiplicidad alta $E(x)\ge2$. Por $\sum_q|H_q|\le2wn$ se pueden quitar los $q$ con $|H_q|>\rho K_q$ a coste recíproco $\le2w/\rho$. Por ejemplo se toma $\rho=\sqrt{w+1/\log n}$. Esta retirada sirve si se busca una estimación en una masa recíproca tendente a la total. No he acotado las visitas de baja sobre esas filas retiradas.

En cada fila que queda, dado $u\in A_q$ y un primo bajo $p$ que lo visita, tomo $v\ne u$ en la fila de $q$ a distancia de $u$ múltiplo de $2q$. Hay $K_q/2+O(1)$ opciones y el punto medio $x=(u+v)/2$ está en la misma clase alta. Se pierden a lo sumo $\rho K_q$ opciones si se pide $E(x)=1$, pues $v\mapsto x$ es inyectiva con $u$ fijo. Entonces $(p,x)$ determina todo el dato. Primero se conoce $q$ por la unicidad en $x$. Luego $u$ es único por $p q>n$ y $v=2x-u$. Esto elimina todas las colisiones del punto medio con el mismo $p$, pero todavía deja hasta $Nn$ imágenes, frente a la cantidad de orden $nK_q$ que se buscaba en una escala con muchas visitas.

Si se pide $v\in A_q$, la separación de paridades da al menos $|A_q|^2/2-|A_q|$ pares ordenados y la pérdida directa es a lo sumo $\rho K_q|A_q|$. La reducción de arriba solo garantiza $|A_q|\gg K_q/(d\log^2 n)$, así que todavía puede perderse todo. La falta de tasa en $w$ importa en este paso.

## Contraste entre pares y ampliación del descarte

**11:04 UTC.** Revisé en la hoja de [lectura de terceros](lectura_terceros373.md) la versión 1 de «Dos franjas y cuatro visitas», SHA-256 `97ea2709d9b5351df9ca297d7c5fc45f2fd7906fd2db37f5f2ad2cf3f2c16da8`, y el añadido de la versión 2, SHA-256 `bce2b4e02d08f5dd7610b555e816c6a45800be1f171ef8314b51dca72eeda4b1`. Lectura favorable de estos dos apartados bajo (I), sin volver a revisar el paquete de B-373 ni su anexo A. El descarte de coincidencias de un extremo paga $P'^2\min(e,Y)\le n^{1.0535+o(1)}$. Las dos orientaciones cruzadas de un extremo son imposibles por $pr,qr>n$. Para cada primer multiplicador permitido, $\varphi(rt_r)\ge RT n^{-o(1)}$, pues $\varphi(t)/t\ge1/\tau(t)$ y los divisores son $n^{o(1)}$. El paso condicional de la versión 2 sigue sin presuponer independencia de las dos pendientes. Las desigualdades de exponentes en esa versión son estrictas.

**Ampliación que propongo.** En los datos de la versión 2, con $T=\lfloor n^{0.18}\rfloor$, basta reducir $B$ a $\lfloor n^{0.015}\rfloor$ para descartar incluso la unión de las coincidencias mixtas. Quedan $n^{1.562-o(1)}$ ciclos, se puede exigir $|\Delta|>n^{0.562}$ y se cumplen simultáneamente
$$
 q\nmid(a_r-a_s),\qquad p\nmid(b_r-b_s).
$$
En efecto, fijado el primer camino e impuesto $q\mid(a_r-a_s)$, para $a_s$ hay $O(n/(pq B))$ opciones por la ventana horizontal y la clase común de $p$. Cada sitio $a_s$ permite a lo sumo $O(e)$ valores de $s$ por grado y a lo sumo $O(Y)$ por los sitios posibles de la etiqueta $q$, pues $b_s-a_s$ es no nulo y tiene un único divisor alto. El menor de los topes es $\ll\sqrt{n/P'}$. Usando la estimación condicional $n^{o(1)}RT/n$ de la versión 2 para cada segundo camino, el coste relativo a $(\mathbb E N)^2/(P'^2 B^4)$ es
$$
 \ll n^{o(1)}\frac{n}{pq B}\sqrt{\frac n{P'}}\frac{RT}{n}
                    \frac{P'^2 B^4}{nT}
 =n^{o(1)}\frac{R P'^{3/2}B^3}{pq\sqrt n}
 \le n^{0.634+0.5535+0.045-0.736-0.5+o(1)}=o(1).
$$
La otra coincidencia se descarta igual fijando $b_s$. En el coste relativo del recorte de determinantes pequeños el exponente es a lo sumo $0.369+0.06+0.562-0.633-0.36=-0.002$. Aquí $p,q$ son ambos bajos y $r,s$ ambos altos. La corrección pedida en el primer paso de mi reducción anterior es que $a=0.633$ allí.

## Revisión de B-371

He tomado la revisión independiente de B-371 en el lote 298, autor de la lectura `lectura_filas371`, base `04bf2f3f1dc64de85db489f0fb910f41ef12e0c8`, copia `0670c9cadc2766252d2daea6e4e7463cd8db4fe3` y versiones 173/16/362. Compruebo los dominios de B-362, la uniformidad de los descartes de divisores, las proyecciones y el ejemplo de muchos visitantes. La prueba a intentar refutar es el paso del recuento en un mismo residuo a una restricción de las visitas con clase auténtica. Interesa especialmente si se conserva la escala en una franja fija. Cerraré la lectura con un dictamen sobre esas afirmaciones, sus controles y los límites para el objetivo $1/e$.

## Área de los cuatro sitios

**11:08 UTC.** He revisado la versión 3 de [la hoja de terceros](lectura_terceros373.md), SHA-256 `c34819a1343386c3badcaca4d3e8665f4c3adb447e6d7b2587236e48e57a4782`. Confirmo el recorte de área en sus hipótesis. Condicionando en el primer camino y su multiplicador, cada numerador se cobra con todo su intervalo. La combinación $Cj+d_0k$ es no nula pues $q\nmid d_0$, $q\mid C$ y $|k|<q$. Dividiendo la cuenta de numeradores por $\varphi(d_0)$ se obtiene la estimación indicada.

**Mejora suspendida por fallo de divisibilidad, 11:10 UTC.** En el contraste, [relaciones enteras](relaciones_enteras.md) ha observado correctamente que $i_s(d_1u-h_s A)$ es divisible por $i_s$ pero no por $i_s d_1$, pues $s$ no divide a $h_s A$. Conservo el intento para estudiar una reparación. La única cota de área aceptada aquí es $n^{0.147}$. El intento sin demostrar buscaba
$$
      |\det(T_p,T_q)|>n^{0.396}.
$$
Pongo $d_1=st_s$, $h=h_r$, $j=d_0u-hA$, $k=Av-Cu$ con la orientación de la otra hoja. Fijado el primer camino y $t_r$ antes de escoger $h$, ya se conoce $i_r=(a_r-b_r)/d_0$. Las dos identidades de segmentos dan
$$
  A-C=i_r d_0-i_s d_1,\qquad
  u-v=i_r h-i_s h_s .
$$
Por tanto
$$
 i_r j-k=i_s(d_1u-h_s A),\qquad
 (C-A)j+d_0 k=A\big((d_0v-hC)-j\big)= A i_s\Delta.
$$
Ambos enteros son no nulos. En el primero, $s\mid A$ implicaría $a_r=a_s$ por la unicidad del encuentro entre las clases de $p,s$. En el segundo, $\Delta\ne0$ por las pendientes distintas. Ambos tienen altura polinómica.

**Paso erróneo de la tentativa.** Para cada $j,k$, se supuso que el primer entero daba $n^{o(1)}$ posibilidades para $i_s d_1$. El resto de este párrafo dependía de ello. Así se conoce $A-C$ y el segundo entero da a su vez $n^{o(1)}$ posibilidades para $A$. Con ello quedan fijados $C,a_s,b_s$ y el primo alto $s$ por $a_s-b_s$. Para cada una hay a lo sumo $(j,t_r)$ numeradores $h$ posibles como en la versión 3. No se precisa fijar una clase de $j$ módulo $p$. Se suma sobre todo $0<|j|\le 2d_0/B$, con coste $\sum_j(j,t_r)\le4(d_0/B)\tau(t_r)$. El denominador de la probabilidad condicional es $\gg\varphi(d_0)$. Para $|k|\le H$ el coste por primer camino queda $\ll n^{o(1)} H/B$. Respecto a $(\mathbb E N)^2/(P'^2 B^4)$ se paga
$$
       \ll n^{o(1)} H P'^2 B^3/(nT).
$$
Tomando $H=n^{0.396}$ el exponente máximo es $0.396+0.738+0.045-1.18=-0.001$. Con $B=1$ se pierde el estrechamiento de ventanas, pero el mismo cálculo permitiría $H=n^{0.441}$. Son recortes bajo (I), sin exclusión de esa hipótesis.

### El área no nula y la suma armónica

**11:12 UTC. Reparación cotejada con [relaciones enteras](relaciones_enteras.md).** Ambos obtuvimos por separado un recuento de áreas no nulas que evita la divisibilidad falsa, con maneras distintas de sumar los segundos caminos. Mantengo (I) y las restricciones de la versión 3, con $B=\lfloor n^{0.015}\rfloor$, $T=\lfloor n^{0.18}\rfloor$. Se puede exigir $|\det(T_p,T_q)|>n^{0.449}$.

El caso $k=0$ ya está descartado por aquella versión. Fijo el primer camino y su multiplicador $t_r$ antes del numerador $h$. Para un posible segundo camino $p,s,q$ de sitios distintos, $A=a_r-a_s$ y $C=b_r-b_s$ son enteros **conocidos** y no nulos, determinados por las clases. Pongo $G=(A,C)$ positivo. Entre los enteros $0<|k|\le H$ hay $\le 2H/G$ múltiplos de $G$. Para cada uno las soluciones enteras de $Av-Cu=k$ tienen paso $|A|/G$ en $u$. Como $0\le\theta\le1$ y $|u-\theta A|\le 1/B$, se tiene $|u|\le2|A|$. Hay $O(G)$ pares $(u,v)$ por valor de $k$. Cada par impone $|u-h A/d_0|\le 1/B+|A|/(1000n)\le 2/B$ con $d_0=rt_r$.

Se admiten a lo sumo $1+4d_0/(B|A|)$ numeradores $h$ por par, incluso omitiendo la activación del segundo camino. Cada numerador ocupa su arco completo a lo sumo. Tras la división por $\gg\varphi(d_0)$, el coste condicional para este segundo camino es $\le H n^{o(1)}(1/(RT)+1/(B|A|))$.

Hay $O(eY)\ll n/P'$ segundos caminos. Para cada valor de $A$ hay $O(\min(e,Y))$ por la cuenta de un sitio fijo usada en la versión 3. Como $p\mid A$, resulta $\sum_s 1/|A|\ll\min(e,Y)\log n/p$. El coste condicional total es a lo sumo
$$
  H n^{o(1)}
       \left(\frac n{P'RT}+\frac{\sqrt{n/P'}}{pB}\right).
$$
Frente a $(\mathbb E N)^2/(P'^2B^4)$ los dos costes relativos son
$$
   \le H n^{o(1)}
       \left(\frac{P'B^4}{RT^2}+
              \frac{P'^{3/2}B^3}{p\sqrt n\,T}\right)
    \le H n^{o(1)}\left(n^{-0.564}+n^{-0.4495}\right).
$$
Basta $H=n^{0.449}$. En todos los recortes la comparación es con la esperanza de ciclos anterior a ellos.

## Dictamen de B-371 y extensión a las dos franjas móviles

**11:23 UTC.** Dictamen B-371 de `lectura_filas371`, en `/workspace/scratch/round20/ramas/lectura_filas371/research/reviews/lectura_filas371/`. Huellas SHA-256 de `informe.md` y `control.py`, respectivamente, `b657829abfc75e9e9611d26419614f5401891b674f16b60de6cad0111bef1293` y `472a7cfdb623f5c93363f98453f8950a0535a1c0bae1da28e1225dc576c402aa`. Favorable §§1–6 del informe de autor bajo las hipótesis declaradas y §7 para la implicación desde (30). Siguen abiertos (30) y la mejora de $1/e$. La versión después del arco necesita B-362 (11), en (13a) se filtran también divisores compuestos y en (23) el exponente $A$ se fija antes de construir el ejemplo. Los ejemplos afectan una masa de consultas decreciente. Pasaron 32 ejecuciones, las comprobaciones de espacios, el control público y la prueba estática del programa con su recibo.

Leí la propuesta de [relaciones enteras](relaciones_enteras.md) de 11:20 UTC con $\eta=\max(w^{1/4},1/\log\log n)$, exponente bajo $(0.368,0.368+\eta]$ y alto $(0.632-3\eta,0.632-2\eta]$. Confirmo que el producto de las masas por $n$ es asintótico al número de cruces y que pueden retirarse $\lfloor n^{\eta/2}\rfloor$ sitios arbitrarios por alta, los grados bajos mayores de $2\sqrt{N_0}$ y los sitios con $\min(D,E)<1/\eta$ a coste relativo $o(1)$. Esta vez $N_0$ denota el número de etiquetas bajas.

Para aplicar mi cuenta del área se fijan en el primer camino los dos sitios concretos antes de condicionar en $h$. Los segundos se enumeran igualmente por posiciones, con hasta $1+n/(ps)=n^{o(1)}$ sitios de la intersección de las clases de $p,s$. Dentro de una ventana de anchura $n/B$ la intersección vuelve a ser única, pues $ps>n/B$ eventualmente. Sobreviven los topes $n^{o(1)}eY$ en total y $n^{o(1)}\min(e,Y)$ a $A$ fijo. La imposibilidad de extremos cruzados se justifica también si $ps<n$, pues la diferencia en un segmento tiene forma $s t_s i_s$ con $0<|i_s|,t_s<p$. Tener $r\mid A$ es imposible por $|A|\le n/B<pr$.

Leí favorablemente el añadido de [entropía del máximo](entropia_maximo.md) con SHA-256 `fdc2d1e3369c6c11facfe681bc6a79f8ef556091330cf93c22f584f22c955b17` para $|k|>n^{0.542}$. En las franjas móviles $R=n^{0.632+o(1)}$, $P'\le n^{0.368+o(1)}$ y $j=|i_s|\ge n^{0.188-o(1)}/d$. Los $h$ posibles en la ventana forman parte de una sola clase de paso $j/(j,i_r)$ por $u-v=i_r h-i_s h_s$. La cuenta de $A$ por grado y el hecho de que $C$ quede fijado módulo $qj$ dan ahora
$$
 \frac{S_W}W\ll n^{o(1)}(n^{-0.188}+Wn^{-0.924}).
$$
También se tiene $S_W/W\ll n^{1+o(1)}/(WP')$. La media geométrica en el sumando que crece con $W$ da $n^{0.038+o(1)}/\sqrt{P'}$. En el coste relativo de $0<|k|\le H$, los exponentes de los tres coeficientes de $H$ pasan a $-0.564,-0.587,-0.545$. Esto permite cualquier $H=n^\alpha$ con $\alpha<0.545$ fijo. No excluye la masa de los ciclos de área mayor.

Sigo examinando la conservación de casi todas las visitas, propiedad más fuerte que el tamaño en exponente de un bloque de sitios.
