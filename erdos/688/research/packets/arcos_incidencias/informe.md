# B-359 · Encuentros de segmentos enteros en un mismo arco

Orquestador de Codex, lote 266 del 28 de diciembre de 2026 UTC. Base de reserva e15991ce0cd5660c3496a5cf4bd4d34c1e326e7f, copia 7cda516692b8557231b4db38d80004b8e47dd8bc de la rama r20/arcos_incidencias, versiones 158/15/328. Prueba escrita de autor.

## 1. Pregunta y resultado

En el intervalo entero $I=[1,M]$ se elige una clase $X_p$ por cada primo $p$ de una franja. Si su unión $U$ ocupa $o(M)$ puntos, muchas clases pasan a la vez por el mismo entero. ¿Podemos conservar suficientes cruces en una representación por rectas de pendientes distintas, en la que **ningún par de pendientes pueda quedar identificado** por las ecuaciones de sus encuentros? Hay que conservar sitios distintos en cada recta. Hay que cobrar las distintas longitudes de las clases y evitar que todos los contactos de una recta se apoyen en un mismo divisor.

El primer intento fue elegir una fracción de denominador $p$ en un arco común de longitud proporcional a $1/M$ y levantar las posiciones a puntos de una recta de esa pendiente. Una fracción aparece con probabilidad proporcional a $p$. El cociente entre las probabilidades extremas crece como una potencia de $M$. Un grafo de gran norma ponderada puede ser una unión de estrellas. En §2 doy el contraste y cambio el procedimiento.

**Resultado.** En una franja por encima de $1/(e-1)$ la unión escasa exigiría a la vez las propiedades de §§1.1–1.3. Usaré **todos los múltiplos de cada primo en un intervalo común**. En cada arco cabe a lo sumo uno de esos múltiplos por primo. Se conserva la divergencia del cociente de (5), aunque en un mismo primo se exijan factores primos grandes distintos para todas las aristas y posiciones diferentes para todos los encuentros señalados. La distinción se exige aun al reunir los segmentos de una misma clase de partida.

### 1.1. Parámetros

Para fijar los márgenes uso decimales racionales exactos
$$
 a=0.582,\qquad b=0.5821,\qquad r=0.7905,\qquad \eta=0.0001 .
$$
Escribo
$$
 \begin{split}
 \mathcal P&=\{p\text{ primo}: M^a<p\le M^b\},\quad
 X_p=\{x\in I:x\equiv c_p\bmod p\},\quad 1\le c_p\le p,\\
 R&=M^r,\quad D=R^2/M=M^{0.581},\quad H=M/R=M^{0.2095},\\
 T_p&=R/p,\quad T_-=M^{0.2084}\le T_p<T_+=M^{0.2085},\quad E=M^\eta .
 \end{split}                                                       \tag{1}
$$
Dos clases distintas se encuentran a lo sumo una vez. Su masa total es
$$
 \sum_{p\in\mathcal P}|X_p|=(\log(b/a)+o(1))M .                      \tag{2}
$$
En todo lo que sigue la hipótesis es $|U|=o(M)$ a lo largo de una sucesión. Por ejemplo se puede usar
$$
 L=\left\lfloor\min\left(E,\sqrt{M/|U|}\right)\right\rfloor
      \longrightarrow\infty .
$$
Se descartan a lo sumo $o(M)$ incidencias al exigir al menos $2L$ clases en cada punto que se use. Todas las constantes son independientes de las clases y de la velocidad con que crezca $L$.

### 1.2. Una familia de segmentos y dos grafos

Para $M$ suficientemente grande en la sucesión existen $\theta,\rho\in[0,1)$, un subconjunto no vacío de las etiquetas $p\in\mathcal P$ y, para cada una de ellas, una fracción reducida
$$
 \frac{h_p}{s_p},\qquad s_p=p t_p,\quad R\le s_p<2R,\quad
 0<h_p<s_p,\qquad |h_p/s_p-\theta|\le\frac{c}{M},\quad c=1/100.       \tag{3}
$$
Las fracciones de etiquetas diferentes son distintas. Su número $n$ es $O(D)$. Cada etiqueta aporta a lo sumo $t_p<2T_p$ segmentos paralelos. Un segmento es **una clase completa** de módulo $s_p$ en $I$, contenida en $X_p$, levantada al plano entero mediante
$$
            x\longmapsto (x,y(x)),\qquad y(x)=\lfloor\theta x+\rho\rfloor .
$$
Tiene entre $H/2-1$ y $H+1$ puntos. En él se cumple
$$
           h_p x-s_p y(x)=w,\qquad |w|\le 2s_p,\qquad
                       w\equiv h_p c_p\pmod p.                       \tag{4}
$$
Los $w$ de una etiqueta son distintos y dan residuos distintos módulo $s_p$.

Consideramos un grafo simple de encuentros de segmentos y otro obtenido al agrupar los segmentos por etiqueta. Cada arista une dos etiquetas distintas y usa un punto entero común de los dos segmentos que especifica. Hay a lo sumo una arista por par de etiquetas. Todas las aristas que tocan una misma etiqueta utilizan **posiciones $x$ distintas**, incluso si se juntan todos sus segmentos. No exijo que aristas sin etiquetas comunes tengan posiciones distintas. En cada arista $p,q$ se tiene $(s_p,s_q)=1$.

Sea $m$ el número de segmentos. Escribo $\mathcal A$ para el conjunto de aristas, el mismo en ambos grafos. Se obtiene
$$
 \boxed{\quad
   \sum_{pq\in\mathcal A}\frac1{T_p T_q}\gg L D,\qquad
   \sum_{q:\,pq\in\mathcal A}\frac1{T_q}\gg L T_p,\qquad
   \sum_{q:\,pq\in\mathcal A\ \mathrm{en}\ v}\frac1{T_q}\gg L .
       \quad}                                                     \tag{5}
$$
La segunda es para toda etiqueta conservada. La tercera es para **cada** segmento conservado $v$ de esa etiqueta. En particular el grado mínimo en las etiquetas es mayor que $n^{0.717}$ y en los segmentos mayor que $m^{0.263}$ a partir de cierto tamaño. En efecto $n\ll M^{0.581}$, $m\ll M^{0.7895}$ y los respectivos grados son $\gg LT_-^2$ y $\gg LT_-$. Importan los pesos y la divergencia de $L$ en (5). Los exponentes del grado por sí solos son una consecuencia más débil.

### 1.3. Aritmética de los encuentros

Para cada arista $p,q$ hay un primo $\ell_{pq}$ con
$$
 d_{pq}=|h_p s_q-h_q s_p|,\qquad
         \frac D E<\ell_{pq}\le d_{pq}\le\frac{cD}{2},\qquad
         \ell_{pq}\mid d_{pq}.                                      \tag{6}
$$
Los primos de (6) son distintos en las aristas incidentes en cualquier etiqueta. Toda arista da dos congruencias simultáneas
$$
     \left(\frac{h_p}{s_p},\frac{w_v}{s_p}\right)
       \equiv\left(\frac{h_q}{s_q},\frac{w_{v'}}{s_q}\right)
                          \pmod {d_{pq}},                            \tag{7}
$$
donde $v,v'$ son sus dos segmentos. El contenido del producto vectorial de $(h_p,w_v,s_p)$ y $(h_q,w_{v'},s_q)$ es exactamente $d_{pq}$. Existe además un cambio de base entero unimodular **común a toda la familia** que lleva los puntos a una caja de lado $O(M^{1/2+\eta})$ y todas las direcciones primitivas $(s_p,h_p)$ a una caja de lado $O(\sqrt D\,M^\eta)$, ambas centradas en cero.

En §7 doy consecuencias de los primos distintos y de la compatibilidad afín. Para mejorar $1/e$ bastaría que, sin imponer (5), la primera suma de (5) fuera $O(D)$ uniformemente en todas las familias con (1), (3), (4), (6), los tamaños, los encuentros, las distinciones y las cajas anteriores. Sigue sin demostrarse tal cota.

## 2. La elección de los múltiplos

Si se activan los primos con la probabilidad $2cp/M$ de su arco sin cambiar el paso, se puede ponderar por $M/p$ al medir cruces. Una razón de Rayleigh que tiende a infinito con esos pesos no da grado mínimo creciente tras alguna poda. En una estrella de $k^2$ hojas con peso $k$ en el centro y uno en las hojas, el cociente entre el doble de la suma de los productos y la suma de los cuadrados vale $k$. Todo subgrafo no vacío tiene grado mínimo a lo sumo uno. Incluso se pueden usar muchos centros en componentes distintas. Es un contraste de la inferencia sobre grafos.

Pasemos a los múltiplos de (3). Para cada $p$ el conjunto de candidatos a $t_p$ son **todos** los enteros $t$ de $[T_p,2T_p)$. Para $\theta$ fijo a lo sumo un candidato permite (3). Dos fracciones distintas correspondientes al mismo $p$ distan por lo menos
$$
      \frac1{p t t'}>\frac{p}{4R^2}>\frac{2c}M,
$$
pues $p>D$. La misma fracción reducida determina el mismo $t$. Para etiquetas diferentes no se puede repetir denominador porque $pq>M>2R$. La separación $1/(4R^2)$ entre fracciones distintas da $n\le 1+8cD$.

Cada $X_p$ con fracción activa se descompone en $t_p$ clases módulo $s_p$. En cada una levanto la coordenada vertical con el mismo $\rho$ uniforme en $[0,1)$, independiente de $\theta$. Si el primer punto es $x_0$ y el índice es $j$, la expresión
$$
 \theta(x_0+js_p)+\rho-jh_p=\theta x_0+\rho+j(\theta s_p-h_p)
$$
recorre un intervalo de longitud a lo sumo $c$. Salvo para un conjunto de $\rho$ de medida a lo sumo $c$, la parte entera es constante en esa clase. Conservo la clase solo en ese caso. De ahí (4), ya que $|(h_p/s_p)x-y(x)|\le c+1$ y $h_p$ es una unidad módulo $s_p$. Para cada pareja de clases ya activas, la probabilidad de conservar ambas es al menos $1-2c$, sin independencia.

### 2.1. El paso al exponente del problema

Justifico (2) y el traslado de [B-333 §1](../rectas_digitos/informe.md), que son las premisas asintóticas sobre la unión que utilizaré. La cota $\pi(x)\ll x/\log x$ para el número de primos se sigue de sumar en escalas diádicas la cota $\sum_{u<p\le 2u}\log p\le\log\binom{2u}u\ll u$ para $u$ entero, y separar los primos hasta $\sqrt x$. En la factorización de $\lfloor x\rfloor!$ el coste de las potencias superiores es $O(x)$ por convergencia de $\sum_{j\ge2}\log(j)/[j(j-1)]$. El error al quitar las partes enteras en la primera potencia es también $O(x)$. Al comparar con $\log(\lfloor x\rfloor!)=x\log x+O(x)$ se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La sumación parcial da
$$
       \sum_{M^\alpha<p\le M^\beta}1/p
          =\log(\beta/\alpha)+O(1/\log M)
$$
uniformemente cuando $\alpha,\beta$ están en un compacto de $(0,\infty)$ y $\alpha\le\beta$. El redondeo en $|X_p|=M/p+O(1)$ cuesta $o(M)$ en (2).

Si no hay una sucesión de uniones escasas en (1), por la definición del límite inferior existe $\delta>0$ tal que cada unión de esta franja cubre al menos $\delta M$ para todo $M$ suficientemente grande. Se tiene $a>1/(e-1)$, que ya se comprueba sumando los términos de la serie de $e$ hasta $1/9!$. Tomo $1/e<u<v<a/(1+a)$. En el intervalo original $[1,N]$, al corte fijo $z<1/e$ cercano a $1/e$, incorporo al final los primos $N^u<l\le N^v$. La clase elegida para $l$ tiene longitud $M_l=N/l+O(1)$. Para cada primo $M_l^a<p\le M_l^b$ se cumple $p>N^v$ por $a(1-v)>v$. La clase de $p$, incorporada antes, señala una clase completa de los índices de esa fila porque $l$ es una unidad módulo $p$. Por tanto se pierden al menos $\delta M_l$ incidencias por fila. Aun si se repite una misma posición en varias filas, cada incorporación posterior al primer acierto aumenta en uno la pérdida. Sobre todas las clases se pierde al menos $(\delta\log(v/u)+o(1))N$ frente a capacidad $(-\log z+o(1))N$. Eligiendo $z<1/e$ tan próximo que $-\log z<1+\delta\log(v/u)$ se imposibilita toda cobertura para $N$ grande. En particular $\limsup_N\varepsilon_N\le z<1/e$. La deducción emplea una franja fija y no depende del método para descartar la sucesión escasa.

## 3. Cuánto contribuye una pareja

Oriento una pareja dada para fijar el signo. Sean $s=pt$ y $s'=qt'$ dos candidatos coprimos. Si el entero $d$ cumple
$$
        cD/4\le d\le cD/2,\qquad (d,ss')=1,                         \tag{8}
$$
existe exactamente una pareja de numeradores reducidos $0<h<s$, $0<h'<s'$ con
$$
                        hs'-h's=d .
$$
En efecto $h$ queda fijado módulo $s$ y $h'=(hs'-d)/s$ está en el intervalo indicado pues $0<d<s'$. La coprimalidad da las dos reducciones. El intervalo común de $\theta$ en (3) tiene longitud
$$
                      2c/M-d/(ss')\ge3c/(2M).                     \tag{9}
$$
No toca los extremos de $[0,1)$ porque $2R=o(M)$. Los intervalos de (9) de una misma pareja de etiquetas son disjuntos al variar $t,t',d$, por la unicidad del §2 y la determinación de $d$.

### 3.1. Pedir un factor primo grande no cuesta una potencia ni un logaritmo

Hay $\gg D T_pT_q$ ternas $t,t',d$ de los rangos anteriores con (8), $(s,s')=1$ y $d$ divisible por un primo $\ell>D/E$. Para ello tomo
$$
          D/E<\ell\le D/\sqrt E,\qquad d=\ell k,\qquad
                   cD/(4\ell)\le k\le cD/(2\ell).
$$
El largo del último intervalo es $\gg\sqrt E$, y el primo es único para cada $d$ dado que $(D/E)^2>D$. Además $p,q>D$, $\ell>2T_+$ y $2T_+<\min(p,q)$. Basta que $k,t,t'$ sean coprimos dos a dos.

He aquí el detalle para los tres intervalos, cuyas longitudes tienden uniformemente a infinito y cuyos extremos son a lo sumo el doble de sus longitudes. Para cada primo $l\le B$ fijo la proporción aceptada módulo $l$ es $1-3/l^2+2/l^3$. Por el resto chino la proporción aceptada para todos ellos es el producto correspondiente más $o_B(1)$. El producto infinito es positivo por convergencia de $\sum_l l^{-2}$. Para $l>B$ y dos de los intervalos la proporción de parejas divisibles por $l$ es $O(l^{-2})$, ya que en un intervalo de longitud $J$ de este tipo hay a lo sumo $2J/l$ múltiplos positivos por la cota en el extremo. Sumando para los tres pares el error es $O(1/B)$. Se fija primero $B$ suficientemente grande. Ahora basta sumar $D T_pT_q/\ell$ sobre los primos indicados. La suma de los recíprocos tiende a $\log((0.581-\eta/2)/(0.581-\eta))>0$ por §2.1.

En consecuencia la pareja se activa con (6) y (8) para un conjunto de $\theta$ de medida $\gg T_pT_q D/M$. En lo sucesivo solo uso esas activaciones. La correspondiente cota superior $O(T_pT_q D/M)$ se obtiene contando sin restricciones de coprimalidad ni de factores, pero conservando la unicidad para cada terna admisible. En particular, para una pareja de múltiplos **fijada**, la medida es $O(D/M)$.

## 4. Dos excepciones de medida pequeña

### 4.1. Una misma base entera para todos los segmentos

Sea $\Phi_\theta(u,v)=(u/\sqrt M,\sqrt M(v-\theta u))$. Excluyo los $\theta$ para los que la red $\Phi_\theta(\mathbb Z^2)$ tiene un vector no nulo de norma euclídea menor que $1/E$. **Hay que hacer la exclusión incluso condicionando a una pareja.** Para $s,s'$ fijos de §3 y $\theta$ excluido que pertenezca a (9), sean $(u,v)$ las coordenadas del vector antes de aplicar $\Phi_\theta$. Se tiene
$$
      0<|u|\le\sqrt M/E,\qquad
      |hu-sv|,\ |h'u-s'v|\le 3\sqrt D/E .
$$
En efecto $u=0$ obligaría a $v=0$, y para la segunda cota se usa (3). Con $z=hu-sv$, $z'=h'u-s'v$ resulta
$$
                  0\ne du=s'z-sz'.
$$
Por cada pareja $z,z'$ hay $M^{o(1)}$ divisores $d$ posibles. Uso uniformemente $\tau(N)=M^{o(1)}$ para $1\le N\le M^C$ con $C$ fijo. Para cada $\epsilon>0$ en el producto de divisores se tiene $j+1\le p^{\epsilon j}$ para todo $j\ge0$ y todo primo salvo un conjunto finito, donde el cociente está acotado. Hay pues $O(D M^{-2\eta+o(1)})$ valores de $d$ que descartar por $s,s'$. La pérdida en medida es $o(D/M)$ en cada pareja de múltiplos y $o(T_p T_q D/M)$ para las etiquetas.

En el resto tomo un vector más corto de la red, de longitud $\lambda\ge1/E$. Es primitivo. Tras completarlo a una base y reducir la segunda columna por la primera, esta segunda tiene componente paralela de longitud $\le\lambda/2$ y perpendicular de longitud $1/\lambda$, pues el covolumen es uno. Por minimalidad, $\lambda^2\le\lambda^2/4+1/\lambda^2$ y $\lambda=O(1)$. La matriz de esta base y su inversa tienen entradas $O(E)$. Los vectores $\Phi_\theta(x,y(x))$ tienen norma $O(\sqrt M)$ y los $\Phi_\theta(s_p,h_p)$ tienen norma $O(\sqrt D)$. Tomar coordenadas en esa base equivale, sobre los vectores enteros iniciales, a aplicar una matriz entera unimodular. Esto da las cajas de §1.3. Es una versión para la pareja seleccionada de la representación de una fracción en un arco por una red de [B-339 §3.1](../union_escalas/informe.md).

### 4.2. Una tercera etiqueta prescrita

Sea $l\in\mathcal P$ distinta de $p,q$. Para los $\theta$ de §3 en que se activa además $l$ por (3), aun sin exigir (6) en la tercera etiqueta, demuestro la cota
$$
                \ll M^{-0.0003}\,T_pT_q D/M .                       \tag{10}
$$
La estimación es uniforme en las tres etiquetas. Al contrario que en §4.1 aquí se promedia sobre los dos múltiplos.

Fijo $s,s'$ como en §3. Escribo $l t''$ para el tercer denominador y $h''$ para su numerador. Como $d=hs'-h's$, con $e=h l t''-h''s$ resulta
$$
   v=d t'',\qquad l v\equiv s'e\pmod{s},\qquad
               |v|\le DT_l,\quad |e|\le D .                         \tag{11}
$$
Se ha usado $|e|\le 8cD$. La red en $(v,e)$ de esta congruencia tiene índice $s$ pues $(l,s)=1$. Escalo las dos coordenadas dividiendo por $D T_l,D$ respectivamente y llamo $\lambda_1$ a la longitud mínima no nula en esa escala. En la caja unidad hay a lo sumo
$$
              O\left(1+\frac1{\lambda_1}+\frac{D^2 T_l}{s}\right)
                                                                    \tag{12}
$$
puntos de la red escalada. En efecto las rectas paralelas al vector más corto que contienen puntos están separadas por el covolumen dividido por $\lambda_1$, con paso $\lambda_1$ dentro de cada recta. Si $\lambda_1>\sqrt2$ solo hay un punto. En otro caso, multiplicar las dos cotas da (12).

Pongo $B=M^{0.0004}$. Si $\lambda_1\ge B/D$, la cuenta (12) es $O(D/B)$ por
$$
                     D T_l/s\le D/l\le M^{-0.001}.
$$
Cada $v$ no nulo permite $M^{o(1)}$ valores de $d$ por divisibilidad. El cero no sirve en (11).

Si $\lambda_1<B/D$ hay $v_0,e_0$ enteros no ambos nulos con
$$
      l v_0=q t'e_0+s j,\qquad |v_0|\le B T_l,\quad
                       |e_0|\le B,\quad |j|\le3B .
$$
Aquí $e_0\ne0$, pues de otro modo $s\mid v_0$ y $BT_l<s$. Para $t$ fijo y $e_0,j$ dados se determina $t'$ módulo $l$, con a lo sumo una posibilidad en su intervalo. Hay $O(T_p B^2)$ parejas de múltiplos en este caso y para cada una uso la cota $O(D)$ de posibles $d$. El cociente $B^2/T_q$ es $O(M^{-0.2076})$. Al sumar ambos casos y usar la longitud $O(1/M)$ por cada $d$ resulta (10). El cálculo permite que una etiqueta corta tenga su tercera activación en un múltiplo distinto según el arco.

## 5. Conservar factores primos distintos aun entre diferentes posiciones

La tercera etiqueta de (10) se puede excluir en listas muy breves. En todas las posiciones de una etiqueta puede haber muchos más visitantes. Para ellos se usará la aritmética de los pasos.

### 5.1. La cuenta necesaria sobre múltiplos de vecinos

Fijo $p\in\mathcal P$ y cualquier conjunto $\mathcal Q\subset\mathcal P\setminus\{p\}$ de $N\le 2L M/p$ primos. Fijados enteros $u,v$ con $0<|u|,|v|\le E$, considero
$$
          u q t'\equiv v q' t''\pmod p,\qquad
             q,q'\in\mathcal Q,\quad 1\le t',t''\le J=\lfloor 2T_+\rfloor .
                                                                    \tag{13}
$$
La cuenta de soluciones es $\ll N T_+^2 M^{-0.0079}$. Para verlo, si $\chi$ recorre los caracteres del grupo multiplicativo módulo $p$, la ortogonalidad da como cota superior
$$
  \frac1{p-1}\sum_\chi
       \left|\sum_{q\in\mathcal Q}\chi(q)\right|^2
       \left|\sum_{1\le j\le J}\chi(j)\right|^2 .                    \tag{14}
$$
El factor $\chi(u)\overline{\chi(v)}$ tiene módulo uno. El término principal es $N^2J^2/(p-1)$, con $N/p\le 2M^{-0.1639}$. Para los caracteres no principales uso el teorema 1 de [Treviño, versión 2](https://arxiv.org/abs/1412.3062v2), desigualdad de Burgess con parámetro 3. Para $p$ primo, $\chi$ no principal y $J\ge1$ entero da
$$
              \left|\sum_{1\le j\le J}\chi(j)\right|
                  \ll J^{2/3}p^{1/9}(\log p)^{1/3}\ll J M^{-0.004}.
$$
Se aplica con extremo izquierdo cero y $p$ suficientemente grande. Hay margen porque $0.2085/3-0.5821/9>0.004$. La suma de los primeros cuadrados de (14) dividida por $p-1$ cuenta las coincidencias de $q,q'$ módulo $p$. Es a lo sumo $N(1+M^{b-a})$ porque los vecinos son **primos distintos**. Se obtiene el ahorro declarado. No se necesita distribución en intervalos de los propios vecinos.

### 5.2. Dos aristas con el mismo factor

Ahora $N$ es el número de vecinos de $p$ en un grafo simple prefijado sobre las etiquetas, todavía antes de elegir $\theta$. Supondré en cada vértice el límite de §5.1. Si dos vecinos distintos $q,q'$ se activan en las aristas con $p$ conforme al §3 y el factor grande de (6) es el mismo $\ell$, para ciertos enteros $u,v$ de módulos entre uno y $E$ se tiene
$$
     h_p s_q-h_q s_p=u\ell,\qquad h_p s_{q'}-h_{q'}s_p=v\ell .
$$
Los signos permiten que en la elección inicial $p$ sea el segundo extremo. Como $h_p$ es una unidad módulo $s_p$, por eliminación de $\ell$ se sigue que
$$
           v q t_q-u q' t_{q'}=j p t_p,\qquad 0<|j|\le 4E.            \tag{15}
$$
El cero es imposible. Exigiría $q\mid u q't_{q'}$, cuando $q$ es primo, diferente de $q'$ y mayor que $|u|$ y que $t_{q'}$. La ecuación (15) implica la congruencia (13) con los coeficientes intercambiados. Una vez elegidos los dos vecinos y sus múltiplos, y los tres coeficientes $u,v,j$, queda **determinado $t_p$**. Así hay
$$
                 O(N T_+^2 M^{-0.0079} E^3)
$$
tuplas de etiquetas vecinas y tres múltiplos que pueden intervenir. Por cada una la medida de los $\theta$ posibles es $O(D/M)$, usando la cota superior para una sola arista con sus múltiplos fijos al final de §3.1. Retiro las dos aristas si el factor se repite. Aun cobrando todos los pares ordenados y peso $1/T_-^2$ por arista, el coste integrado en $p$ es
$$
    \ll \frac{D}{M}\,N \frac{T_+^2}{T_-^2} M^{-0.0079} E^3
        \ll M^{-0.007}\frac{D}{M}\,N .                             \tag{16}
$$
La ganancia se obtiene antes de imponer las posiciones de encuentro. Multiplicar la cuenta por otro factor $T_p$ al aplicar (13) borraría la ganancia. Por eso se conserva la igualdad en enteros de (15).

## 6. Elección de aristas y de segmentos

### 6.1. El grafo antes del arco

Para cada $x$ con al menos $2L$ clases, ordeno cíclicamente las etiquetas presentes y uno cada una con sus $\lfloor L/2\rfloor$ siguientes. Para $L$ grande, el grado de cada una en ese sitio está entre $L-1$ y $L$. No hay repetición de pareja en dos sitios. El conjunto $\mathcal B$ de aristas así elegido cumple
$$
          |\mathcal B|\asymp LM,\qquad
          N_p=\deg_{\mathcal B}(p)\le L |X_p|\le 2LM/p .             \tag{17}
$$
La primera cota se sigue de (2) pues los sitios omitidos contienen a lo sumo $2L|U|=o(M)$ incidencias.

A cada arista $p,q$ le corresponde un único sitio $x_{pq}$. Le asigno peso $1/(T_pT_q)$ y elijo $\theta,\rho$ con las medidas uniformes independientes. Mantengo la arista cuando se activa por (8)–(9) con el primo grande de §3.1 y los dos segmentos por $x_{pq}$ se conservan según §2. Por §§2–3 la esperanza del peso es
$$
                 \asymp \frac D M|\mathcal B|\asymp LD .            \tag{18}
$$
En esto no se impone la independencia de dos aristas.

### 6.2. Tres retiradas

* Por §4.1 se puede borrar todo en los arcos con base excepcional. La pérdida de la esperanza es $o(LD)$.
* Si dos aristas incidentes en $p$ usan la misma posición, se quitan las dos. Cada arista tiene a lo sumo $2L$ alternativas de ese tipo, contando ambos extremos. Por (10) se pierde como mucho $O(L M^{-0.0003})$ veces $D|\mathcal B|/M$. Esto es $o(LD)$. A diferencia de (16) aquí basta excluir una lista breve.
* Quito ambas aristas también en las colisiones de factor primo de §5.2. Sumando (16) con $\sum N_p=2|\mathcal B|$ resulta otra pérdida $o(LD)$.

Hay un par $\theta,\rho$ con peso al menos $c_0 LD$ tras las retiradas, para alguna constante $c_0>0$ independiente de $M$. El primer resultado de (5) admite incluso una versión integrada en (18) después de las tres retiradas.

**Separación opcional.** Puedo exigir además que en el mismo segmento de paso $s_p$ los índices enteros de dos aristas incidentes difieran en más de $E$. En efecto (10) vale con $T_p$ sustituido por uno si se fija $t$ de $p$ y se suman los candidatos de $q$. La prueba fijó justamente $t$ al contar la excepción de (12). Para aplicar esa versión con $p$ en lugar del segundo extremo basta cambiar el signo de $d$ y mantener todas las cotas con $|d|$. Para $t$ fijo excluyo las demás aristas de $p$ por los sitios $x_{pq}+jpt$ con $|j|\le E$. Es una lista de a lo sumo $(2E+1)L$ etiquetas distintas de $p,q$. Se pierde a lo sumo $O(ELM^{-0.0003})=o(1)$ en proporción a la escala de (18), tras sumar en $t$ y usar ambos extremos. Por lo tanto se puede incluir esta retirada en la segunda.

### 6.3. Mantener los dos grados a la vez

Sobre un par $\theta,\rho$ como el anterior retiro repetidamente

1. un segmento $v$ de etiqueta $p$ si la suma de $1/T_q$ sobre sus aristas supervivientes es menor que $c_1 L$, o
2. una etiqueta $p$ con todos sus segmentos si esa suma en la etiqueta es menor que $c_1 L T_p$.

El coste del primer tipo es a lo sumo $c_1 L/T_p$ por segmento, con menos de $2T_p$ segmentos por etiqueta. El segundo cuesta a lo sumo $c_1 L$ por etiqueta. Todo junto cuesta a lo sumo $3c_1 L(1+8cD)$, menor que $c_0 LD/2$ eligiendo $c_1$ suficientemente pequeño. Quedan las tres afirmaciones de (5).

Para verificar (7), escribo $x,y$ para la posición común de una arista. Las columnas $h,w,s$ de las dos filas implicadas cumplen $w=xh-ys$. Los tres menores son, salvo signos, $d_{pq},xd_{pq},yd_{pq}$, así que el contenido es $d_{pq}$. El paso usa que **ambas** coordenadas del encuentro son enteras. Además $(d_{pq},s_p s_q)=1$ por la coprimalidad de los dos pasos y la reducción de cada fracción. De ahí las dos congruencias y la validez de los denominadores.

## 7. Cuánto pueden variar las soluciones

### 7.1. La diferencia respecto a las filas completas

Las ecuaciones de [B-353 §1](../anclas_rigidas/informe.md) piden una función afín del índice por fila y que los valores de dos filas coincidan en cada contacto señalado. Aquí uso una por **segmento**. Si $x=x_0+s_p j$, la función $y(x_0)+h_p j$ es compatible en todas las aristas. La pendiente en $x$ es $h_p/s_p$. En particular, para ningún par de etiquetas distintas puede una colección de estas ecuaciones, por grande que sea, certificar que sus dos funciones sean una misma función afín de $x$. El máximo común divisor de §6.3 es el caso de denominador uno de la cuenta de [B-353 §2](../anclas_rigidas/informe.md).

Es esencial que ahora hay varios segmentos por etiqueta, con pasos $p t_p$, y se conserva una parte de los encuentros. En B-353 se emplean filas de paso primo con sus marcas abundantes y alto grado de los sitios. En (5) el grado crece en ambas clases de vértices, pero las aristas en una misma etiqueta utilizan posiciones distintas. La reconstrucción anterior no descarta los certificados de B-353 entre las filas completas.

### 7.2. Un lema de rango por muestreo

En un grafo simple con a lo sumo $M$ vértices, cada arista $ij$ lleva un primo $\ell_{ij}\ge M^{1/2}$ y los primos son distintos en las aristas incidentes en cada vértice. Sea $A$ una matriz entera, con una fila $a_i$ por vértice, tantas columnas como se desee y entradas en valor absoluto $\le M^C$, $C\ge1$. Supongo que
$$
                a_i\equiv u_{ij} a_j\pmod{\ell_{ij}}                \tag{19}
$$
con un escalar invertible que puede depender de la arista. Sean $\alpha_j\in[0,1]$ tales que $\sum_{j\sim i}\alpha_j\ge B_0=32(C+2)$ en todo vértice. Entonces
$$
                      \operatorname{rk}_{\mathbb Q}A
                               \le 2\sum_j\alpha_j .                 \tag{20}
$$

**Demostración.** Fijo una base de filas $F$ de tamaño $k$. Elijo una muestra $S$ incluyendo cada vértice $j$ con probabilidad $\alpha_j$ independientemente. Para una fila de la base el número de vecinos de la muestra tiene media $\mu\ge B_0$ y varianza $\le\mu$. La probabilidad de ver menos de $B_0/2$ vecinos es $\le4/B_0$ por Chebyshev. Llamo $b(S)$ al número de filas de $F$ con ese defecto.

Para cada muestra tomo primero una base de las filas de $S$ y la completo con filas de $F$ hasta obtener una base de tamaño $k$. Quedan al menos $k-|S|-b(S)$ filas añadidas con al menos $B_0/2$ vecinos en $S$. Tomo un menor no nulo de orden $k$ en esta base. Para un primo $\ell$ que aparece en esas aristas, a cada fila añadida con una de ellas le resto el múltiplo entero correspondiente de la fila vecina en $S$. Esta última está en el espacio racional de las primeras filas. Restarla no cambia el valor del determinante. El escalar entero representa al de (19), invirtiendo la orientación si hace falta. Se puede hacer **a la vez para todas las filas añadidas con ese primo**, porque por fila a lo sumo hay una arista con ese primo. Cada una queda divisible por $\ell$. La construcción se repite sobre el determinante original para cada primo. Por tanto su valor absoluto está entre
$$
       M^{(B_0/4)(k-|S|-b(S))}\qquad\text{y}\qquad M^{(C+1)k}.
$$
La cota superior usa $k\le M$ en Hadamard. El caso $k=0$ es inmediato. Tomando logaritmos y esperanzas, $\mathbb E b(S)\le 4k/B_0$ y $\mathbb E|S|=\sum_j\alpha_j$. Se tiene $k(1-4(C+2)/B_0)\le\sum_j\alpha_j$, que implica (20). La ventaja de muestrear frente a una base fijada es que no hay que exigir muchos vecinos de la muestra en **todos** los vértices con probabilidad alta.

### 7.3. Dos aplicaciones a las mismas aristas

En los segmentos escribo $s_v=s_p$ para $v$ de etiqueta $p$. Sea $\mathcal Z_C$ el conjunto de vectores enteros $z$ por segmento de magnitud a lo sumo $M^C$ que cumplen simultáneamente
$$
              s_{v'}z_v\equiv s_v z_{v'}\pmod{\ell_{pq}}
                    \qquad(pq\in\mathcal A).                       \tag{21}
$$
Para $C\ge1$ fijo se tiene
$$
    \boxed{\quad\dim_{\mathbb Q}\langle\mathcal Z_C\rangle
                \ll_C n/L\ll_C D/L .\quad}                          \tag{22}
$$
En efecto tomo esos vectores como columnas. En cada arista hay un escalar común $s_v/s_{v'}$ por (21), que es una unidad por (7). Los primos son mayores que $M^{1/2}$ por (6). Tomo $\alpha_v=B_0/(c_1 L T_p)$, menor que uno para $M$ grande. El último grado de (5) da la hipótesis de (20). La suma de las probabilidades es a lo sumo $2B_0 n/(c_1 L)$.

Para datos enteros $z_p$ únicos por etiqueta, con las mismas restricciones de magnitud y $s_q z_p\equiv s_p z_q\bmod\ell_{pq}$ en todas las aristas, la dimensión del espacio generado satisface la cota más fuerte
$$
                       \ll_C n/(L T_-^2) .                         \tag{23}
$$
Se aplica (20) a las etiquetas con $\alpha_p=B_0/(c_1 L T_- T_p)$, usando el segundo grado de (5).

Por ejemplo, fijados todos los pasos, numeradores y encuentros como pares de segmentos, sin fijar las posiciones, todos los vectores admisibles de términos $w_v$ en (4) pertenecen al espacio de (22). Se puede fijar una lista común de $O(n/L)$ segmentos cuyas entradas determinan el vector completo entre **todas** esas realizaciones. Basta tomar coordenadas que formen una base del dual en ese espacio. Si dentro de cada etiqueta también se fijan las diferencias de todos los $w_v$, al restar dos realizaciones hay un solo dato por etiqueta. Se aplica (23) a esas diferencias y basta una lista de $O(n/(L T_-^2))$ etiquetas, midiendo un término en cada una. Se pueden usar por ejemplo $C=2$ y el mismo grafo. Es una cota sobre realizaciones con los pares fijados. No se entregan esos pares a partir de las direcciones ni se deduce que deban existir muchos vectores independientes.

### 7.4. Por qué importa distinguir los factores primos

Con $M=500$, $C=1$, tomo el grafo bipartito completo con 200 vértices en cada parte. Pongo $\ell=23>\sqrt M$ en todas las aristas y $a_i=(1,23 e_i)$ con $e_i$ los vectores coordenados de dimensión 400. Todas las filas son iguales módulo 23. La elección $\alpha_j=96/200$ satisface exactamente el umbral de vecinos del lema. Sin la distinción de primos (20) diría $400\le384$. Aquí se cumplen las demás hipótesis del lema, sin representar un sistema entero de (1)–(7).

Tampoco se puede esperar que (20) dé orden menor que número de vértices dividido por grado mínimo en grafos regulares arbitrarios. Para un entero $k\ge96$ uso $k$ copias disjuntas del grafo bipartito completo con $k$ vértices por parte y $M=2k^2$. En cada copia numero ambas partes desde cero, y en $ij$ uso el primo de índice $(i+j)\bmod k$ de una lista de $k$ primos distintos mayores que $\sqrt M$. Doy a todos los vértices de una copia un mismo vector coordenado diferente del de las demás copias. Se cumplen (19) y la distinción en cada vértice, con rango $k$ y $\sum_j\alpha_j=192k$ para $\alpha_j=96/k$, $C=1$. Faltan, entre otras cosas, las direcciones aritméticas y los encuentros de (4).

## 8. Alcance, controles y siguiente ensayo

La aportación es la selección simultánea de (3)–(7), la separación de §6.2 y la restricción de rango de §7. La prueba de autor no da una cota general menor que $1/e$. La divergencia en (5) es compatible a primera vista con el número de segmentos disponibles, pues $T_p<H$. En particular, el mero grado creciente no permite interpolar desde dos segmentos por una cuenta de vecinos comunes. Las configuraciones de §7.4 tampoco satisfacen todo lo requerido.

**Primer ensayo siguiente.** Fijaría $s_p,h_p$ y las parejas con su segmento, pero dejaría variar $w_v$. La lista de coordenadas que da (22) tiene tamaño $o(n)$ aunque haya varios segmentos por etiqueta. Intentaría recuperar los segmentos de cada etiqueta a partir del hecho de que $w_v$ en (4) se recorre en pasos de $p$ y que, para cada pareja incidente, el divisor de (6) es mucho mayor que $T_p T_q$. Hace falta cobrar la libertad de elegir qué dos segmentos usar, incluso si al cambiar una clase cambian varias parejas. Una segunda pregunta concreta es si (5) exige muchos datos enteros de pequeña altura que satisfagan (21) con independencia lineal, lo que entraría en conflicto con (22). Los dos datos de (7) por sí solos no la proporcionan.

### 8.1. Comprobaciones

Ejecuté desde la raíz de la copia los cinco programas de las huellas siguientes, cada uno en modo normal y con la opción de optimización. Para cada modo comprobé el código cero con la entrada usual y el código 10 al añadir la opción de mutación. Coincidieron por comparación de bytes las salidas entre ambos modos. Las cuatro comprobaciones de antecedentes son las de B-353, B-337, B-339 y B-333. Estas son las dos salidas del [control nuevo](verificar.py).

~~~text
CONTROL_OK (20, Fraction(241, 6048000)) (666, 1816, 598) 106 (285, 36, (400, Fraction(384, 1)))
VIOLATION: pasos, arcos, contenido, repetición, menor
~~~

El control usa fracciones exactas y separa los 20 márgenes de exponentes del resto. Para el segundo grupo usa parámetros pequeños distintos de los exponentes asintóticos, $M=12000$, $R=1200$, $c=1/10$ y cinco primos. Construye los arcos por dos vías, una ordenando todas las fracciones reducidas y otra por (8). En los 666 arcos compara las longitudes y recorre los cortes verticales para un encuentro elegido en cada uno. Hay 1.816 subintervalos con cambio del término y 598 encuentros de arcos con una tercera fracción. Comprueba 106 coincidencias de (15) tanto con los tres múltiplos como determinando el tercero. Verifica los factores que pagan 285 menores para bases y muestras de seis vectores, 36 de ellos con potencia de al menos dos de un mismo primo. Las cinco mutaciones comprueban los márgenes de los pasos, la lista de arcos, el contenido, la determinación de un múltiplo y la divisibilidad de los menores. No es una comprobación asintótica ni una formalización en Lean.

### 8.2. Procedencia

La idea de usar un arco y sus coordenadas enteras está motivada por [B-339](../union_escalas/alcance.md). Las preguntas de afinidad, la normalización por el contenido y el uso de menores proceden de [B-333](../rectas_digitos/alcance.md), [B-337](../nucleo_rigido/alcance.md) y [B-353](../anclas_rigidas/alcance.md). No se invoca como premisa su selección de grupos ni sus teoremas de exclusión. Las cuentas necesarias para este resultado se prueban aquí, salvo la cota explícita de caracteres no principales de §5.1. Para ella consulté el enunciado del teorema 1 del PDF de Enrique Treviño, *The Burgess inequality and the least k-th power non-residue*, [arXiv 1412.3062v2](https://arxiv.org/pdf/1412.3062v2), SHA-256 676bb69d2d5d5c422b0cb7f3edc1d265c80ce01655e07d2c5db2b8d399d42321 del PDF descargado el 28 de diciembre de 2026. No se afirma prioridad bibliográfica.

Huellas SHA-256 de los antecedentes indicados en la ficha y del control entregado.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c  research/packets/anclas_rigidas/alcance.md
811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429  research/packets/anclas_rigidas/informe.md
8784b79a020a4a77c3e39b754fac52a867f7dc40724619fa0fdb72844c440e00  research/packets/nucleo_rigido/alcance.md
e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5  research/packets/union_escalas/alcance.md
6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7  research/packets/union_escalas/informe.md
054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d  research/packets/rectas_digitos/alcance.md
08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6  research/packets/anclas_rigidas/verificar.py
9a54d34e0760ff19b8ad2b7b5a4b1708fe5051aac7c7fd39e517cdbd9dd3696e  research/packets/nucleo_rigido/verificar.py
6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793  research/packets/union_escalas/verificar.py
210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f  research/packets/rectas_digitos/verificar.py
5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7  research/packets/arcos_incidencias/verificar.py
~~~
