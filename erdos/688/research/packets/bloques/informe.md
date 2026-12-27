# B-55 · Una condición de reparto para las consultas sobre bloques grandes

Codex, trabajador de bloques. Argumento en prosa, pendiente de revisión independiente.

**Resultado parcial.** Si la pérdida es sublineal, en casi toda muestra se pueden cubrir casi todos los contactos una vez en **cada** una de K franjas de consultas prefijadas, con K fijo arbitrario. En cada cubierta las cargas por pareja de etiquetas de lados distintos deben aproximarse simultáneamente a las predichas por CRT, en media absoluta. Además se puede exigir que cada arista usada tenga al menos $n^{0.009}$ caminos alternativos internamente disjuntos de longitud 3 o 5 dentro de **su propia pareja de celdas**, su misma consulta y su mismo intervalo de longitud $\lceil n^{0.997}\rceil$. La última escala admite el redondeo indicado tomando intervalos sucesivos de esa longitud.

Esto da una desigualdad de transferencia a un problema de asignación con restricciones adicionales. Queda abierta la exclusión aritmética de tales asignaciones. No se suponen V ni V′ de [ventanas](../global/ventanas.md).

## 1. Datos y coste observable

Sean $u=0.369,v=0.370$, $D(x)$ el número de clases elegidas que contienen a $x\in[1,n]$ en la banda completa, $W=\sum_x(D(x)-1)_+$ y $w=W/n$. Elegimos A, B y T en franjas de exponentes disjuntas de longitud fija positiva dentro de esa banda. En A y B retenemos las celdas diádicas completas. Partimos T en K franjas fijas de longitud positiva. Los recíprocos de cada familia suman cantidades acotadas superior e inferiormente por constantes positivas por Mertens y la pérdida de las celdas de borde es $O(1/\log n)$. Trabajamos primero con una sola de las franjas de consulta, que denotamos Q. Escribimos $a,b,t$ para las sumas de recíprocos de A, B, Q.

En **cada** celda C de A o B elegimos independientemente un subconjunto uniforme de $m=\lceil n^{0.18}\rceil$ primos sin reemplazo. Sean I,J las uniones respectivas. Para cada primo p de C escribimos $\pi_p=m/|C|$ contando solo primos. Para n grande
$$
 \rho=\min\pi_p\ge n^{-0.190},\qquad \sigma=\max\pi_p\ll n^{-0.189}\log n
$$
por la cota trivial de cardinal y el teorema de los números primos. Las clases de A y B están fijadas **antes** del muestreo.

Una aparición $(p,r,x)$ tiene $p\in I,r\in J$ y x en la fila de paso pr determinada por sus dos clases. Su peso es $c_{pr}=1/(\pi_p\pi_r)$. Llamamos simple a una aparición si ninguna otra aparición usa x en toda la muestra. Sean $Y$ el peso total y $X$ el conjunto de puntos simples, dotado del mismo peso. Por CRT, la identidad válida para **toda** muestra es
$$
 Y/n=\widehat a\widehat b+O(n^{2v-1}),\quad
 \widehat a=\sum_{p\in I}1/(p\pi_p),\quad \widehat b=\sum_{r\in J}1/(r\pi_r).
$$
Dentro de cada celda los pesos recíprocos varían por un factor a lo sumo dos, así que las dos estimaciones están entre la mitad y el doble de sus masas. Sus varianzas son a lo sumo $a n^{-u}/\rho,b n^{-u}/\rho$ por covarianzas no positivas. La identidad usa CRT y $\sum_{p\in I}1/\pi_p=|A|$. En lo sucesivo basta la comparabilidad uniforme $Y\asymp n$.

Para cada $q\in Q$ se elige una clase $b_q$ y un subgrafo $G_q$ de las parejas p,r que tienen una aparición simple en esa clase. Como $p r q>n$ hay un único contacto posible por arista. Cada x se usa a lo sumo una vez en toda Q. Dentro de cada pareja de celdas y cada intervalo consecutivo de longitud $\lceil n^{0.997}\rceil$ (el último puede ser menor), exigimos que toda arista tenga en ese mismo subgrafo al menos $L=\lceil n^{0.009}\rceil$ caminos alternativos simples de longitud 3 o 5 entre sus extremos, disjuntos en vértices interiores. Se admite el grafo vacío.

El coste es la suma de tres cantidades no negativas dividida por n.

* El peso de las apariciones sin uso, incluidas todas las no simples.
* La desviación en el lado A
$$
 \sum_{p\in I,q\in Q}\frac1{\pi_p}
 \left|\sum_{r:pr\in G_q}\frac1{\pi_r}-\frac{b n}{t p q}\right|.
$$
* La desviación en el lado B, intercambiando A y B, I y J, p y r, a y b.

Sea $F_Q$ el mínimo en las clases y los grafos. Solo necesita conocer las clases de I,J. La desigualdad obtenida para **todo** perfil inicial es
$$
 \boxed{\displaystyle
 \mathbb E_{I,J}\sum_{i=1}^K F_{T_i}
 \ll_K \sqrt{w+n^{2v-1}}+w+n^{-0.079}\log n+n^{-0.035}
       +n^{-0.001}(\log n)^2.} \tag{1}
$$
Las constantes dependen también de las franjas. Por tanto basta probar para algún K y alguna partición fija una cota inferior constante positiva de esta esperanza uniforme en las clases de A,B. Equivale, salvo constantes, a una probabilidad positiva de coste separado de cero, pues los grafos vacíos dan coste acotado. Si $W=o(n)$, Markov da coste conjunto $o(1)$ con probabilidad $1-o(1)$. La conclusión se refiere a masa ponderada, sin prometer buen comportamiento en cada celda individual.

## 2. Alineación y asignación antes de la muestra

Escribimos $d_U$ para el grado de U, $g_U=(d_U-1)_+$ y $\lambda=b/t$. Las normas y medias en x se normalizan por n. Con M el número de primos de la banda completa, el cómputo de pares da
$$
 \|g_B-\lambda g_Q\|_2^2\le (1+\lambda)^2 M^2/n+2\lambda w.
$$
En efecto $g_B^2\le d_B(d_B-1)$ y se usa CRT para cada pareja distinta. En el producto cruzado $d_Bd_Q-g_Bg_Q\le (D-1)_+$. Además $\|d_A\|_2^2\le a+a^2+(M+M^2)/n$. Al reponer los indicadores de grado positivo usamos $d_A1_{d_B>0}\le(D-1)_+$ y lo mismo para Q. Luego
$$
 E_A:=\sum_x d_A|d_B-\lambda d_Q|
 \le n\|d_A\|_2\|g_B-\lambda g_Q\|_2+(1+\lambda)W. \tag{2}
$$
Tenemos la versión $E_B$ simétrica.

Para **cada aparición completa** $(p,r,x)$ en A,B con $d_Q(x)>0$ elegimos de manera independiente un q uniforme entre los que aciertan en x, usando las clases originales. Si $d_Q=0$ no se asigna nada. El total sin asignar es a lo sumo $E_A$. Para p,q fijos, la media de la cuenta asignada antes de muestrear es
$$
 \mu_{pq}=\sum_{x\in R_p\cap R_q}d_B(x)/d_Q(x).
$$
Así
$$
 \sum_{p,q}|\mu_{pq}-\lambda n/(pq)|\le E_A+\lambda |A||Q|. \tag{3}
$$
Para verlo se resta primero $\lambda |R_p\cap R_q|$. Al sumar errores absolutos en x, las $d_Q(x)$ copias cancelan el denominador y CRT cubre el redondeo. La misma asignación sirve para B.

## 3. Muestreo y puntos repetidos

Fijos p,q, sea $Z_{pq}$ la suma de $1/\pi_r$ sobre las r muestreadas asignadas a q para p, calculada aunque p no salga. Para cada r hay como máximo un x admisible por CRT triple. Los indicadores de asignación para distintas r son independientes y el muestreo sin reemplazo de r tiene covarianzas no positivas. Por ello
$$
 \mathbb E Z_{pq}=\mu_{pq},\qquad
 \operatorname{Var}Z_{pq}\le\mu_{pq}/\rho.
$$
La selección de p es independiente de $Z_{pq}$. Tras promediar $1_{p\in I}/\pi_p$, Cauchy da un coste de fluctuación antes de dividir por n de a lo sumo
$$
 \sum_{p,q}\sqrt{\mu_{pq}/\rho}
 \le\sqrt{|A||Q|(nab+|A||B|)/\rho}\ll n^{1-0.035}.
$$
Aquí $\sum\mu_{pq}$ cuenta como máximo todas las apariciones completas. Se repite para r,q. El peso esperado sin asignar sigue acotado por $E_A$.

Condicionando a que salgan p,r, la probabilidad de otra aparición en x es a lo sumo $\sigma(d_A(x)+d_B(x)-2)$, pues basta otra etiqueta y la probabilidad condicional en la misma celda solo baja. Por tanto el peso esperado de **todas** las apariciones no simples es a lo sumo
$$
 \sigma\sum_x d_A d_B(d_A+d_B-2)\le \sigma M^3.
$$
Cada terna ordenada de etiquetas distintas aparece a lo sumo una vez. Esto también da, para una sola pareja de celdas C,D, un error relativo $O(\sigma n^{3v-1})$ respecto al peso esperado de sus filas, usando $|C||D|M$ en lugar de $M^3$ y $n/(pr)\gg n^{1-2v}$. Cada arista borrada eleva el numerador del coste como máximo en tres veces su peso.

## 4. Caminos alternativos con los contactos localizados

En todo grafo bipartito simple de partes de tamaño m pueden borrarse
$$
 O(m^{4/3}L^{2/3}) \tag{4}
$$
aristas dejando la propiedad de caminos de §1. En efecto se borra una arista defectuosa cada vez. Al borrarla se registra un conjunto de a lo sumo $4(L-1)$ vértices interiores que corta todos sus caminos alternativos de longitud 3 o 5 aún presentes. Basta la unión de interiores de una familia maximal disjunta.

Si $L\ge m$ la cota es trivial. En otro caso se retiene cada vértice independientemente con probabilidad $z=1/(8L)$. Del historial de borrados se conservan las aristas con ambos extremos retenidos y ningún vértice de su corte retenido. Cada una sobrevive con probabilidad al menos $z^2/2$ por unión. No queda ciclo de 4 ni 6, pues la primera arista borrada de ese ciclo habría conservado un camino evitándole el corte. Un grafo bipartito así sobre V vértices tiene $O(V^{4/3})$ aristas. Con e aristas se pueden podar vértices de grado menor que $e/V$ hasta obtener un subgrafo no vacío si $e>0$. Si $e/V\ge2$, la exploración hasta profundidad tres desde un vértice contiene al menos $(e/V)(e/V-1)^2$ vértices distintos por ausencia de ciclos de longitud hasta seis. El caso restante es inmediato. Para V binomial de media $2mz>1/4$, $\mathbb E V^{4/3}\le(\mathbb E V^2)^{2/3}\ll(mz)^{4/3}$. Comparar las esperanzas prueba (4).

Aplicamos (4) por q, pareja de celdas e intervalo. El peso borrado es a lo sumo
$$
 O\left(\rho^{-2} n^v (\log n)^2 n^{0.003} m^{4/3} L^{2/3}\right)
 =O(n^{0.999}(\log n)^2).
$$
El argumento vale incluso sustituyendo los intervalos por cualquier coloración de las aristas con $O(n^{0.003})$ colores. Sumando con (2), (3) y §3 se obtiene (1), pues el mínimo no supera el coste de la realización construida.

Cada camino da una relación entera concreta. Al recorrer su ciclo, dos contactos consecutivos difieren en $q s_j h_j$ donde $s_j$ es la etiqueta compartida y $0<|h_j|\le n^{0.997}/(q s_j)$. Por telescopía $\sum_j s_j h_j=0$. Los contactos son distintos por la asignación y al fijar la arista los caminos no comparten etiquetas interiores. La relación sola pierde las clases y la compatibilidad de los contactos. No he obtenido una contradicción a partir de ella.

## 5. Una prueba suficiente solo con máximos truncados

Para $Z\subseteq X$ sea $M_q^c(Z)$ el máximo peso de Z en una clase de q, y $|Z|_c$ su peso. Definimos
$$
 B_q=\frac{b\widehat a n}{t q},\qquad
 H_Q=\frac1n\max_{Z\subseteq X}\left(|Z|_c-\sum_{q\in Q}\min\{M_q^c(Z), B_q\}\right).
$$
Entonces **$0\le H_Q\le F_Q$**. En efecto, para cada q el peso usado en Z no supera su máximo. Si supera $B_q$, el exceso está acotado por la desviación del lado A para q, por desigualdad triangular. Lo que queda sin usar se carga al primer término del coste. La elección de Z puede depender de la muestra y de todas las clases de I,J. También vale la misma prueba si en vez de $M_q^c(Z)$ maximizamos solo sobre subgrafos que cumplen la condición de caminos, contando únicamente sus contactos en Z pero permitiendo caminos fuera de Z.

Por consiguiente (1) vale con H en lugar de F. **Bastaría encontrar un déficit lineal después de truncar**. Incluso con $Z=X$ se deduce una condición para una hipotética pérdida sublineal. Como $\sum_{q\in Q}B_q=b\widehat a n$, $|X|_c/n=\widehat a b+o(1)$ en probabilidad por §§1,3 y $H_Q=o(1)$, se tendría
$$
 \sum_{q\in Q}\frac1q\left(1-\frac{M_q^c(X)}{B_q}\right)_+=o(1)
$$
en probabilidad. El recíproco total de los q con máximo inferior a $(1-\eta) B_q$ sería $o(1)$ para cada $\eta>0$. Para esta versión basta por tanto una fracción positiva de consultas insuficientes, aunque los restantes máximos sean arbitrariamente grandes.

### Comparación lógica sobre los mismos bloques

Si sobre la muestra grande hay un Z de peso al menos $\alpha n$ con suma de máximos en T a lo sumo $Cn$, entonces
$$
 \sum_i H_{T_i}\ge K\alpha-C.
$$
Basta partir T en $K>C/\alpha$ franjas. Esto incluye la versión de V′ para bloques grandes sobre una fracción positiva de la masa de parejas de celdas, sumando sus subconjuntos y quitando puntos no simples. El peso por aparición es constante dentro de cada pareja y la pérdida total de las no simples es $o(n)$ en probabilidad. No se identifica este muestreo con las ventanas cortas consecutivas de la nota original.

La siguiente separación muestra por qué la truncación importa incluso sin imponer los caminos. Es un **modelo abstracto de incidencias**, no un contraejemplo aritmético. Conservemos las etiquetas muestreadas y longitudes de fila $l_{pr}=\lfloor n/(pr)\rfloor$, pero demos a cada fila puntos distintos $(p,r,k)$ con $0\le k<l_{pr}$. En cada consulta se particionan los puntos en q clases abstractas. Se conserva la restricción de una arista por pareja y clase.

Sea $\ell$ primo entre $\max l_{pr}$ y $2\max l_{pr}$, y $h=\lceil\log n\rceil$. Reservemos $h\ell$ consultas excepcionales de T indexadas por $0\le j<h,0\le d<\ell$. Existen por $1-2u<u$ y su masa recíproca es $o(1)$. En la consulta $(j,d)$ la clase cero contiene exactamente los puntos con
$$
 k\equiv j\,i(p)+d\pmod\ell,
$$
donde $i(p)$ es el índice de p en I, menor que $\ell$ para n grande. Los otros puntos reciben clase $k+1<q$. Cada punto pertenece a h clases distinguidas y dos de estas clases se cortan en a lo sumo $|J|$ puntos, pues dos rectas distintas se cruzan en a lo sumo un índice. Así **para todo Z** la suma de máximos es al menos $h|Z|_c$. Falla toda cota tipo V′ de constantes fijas en este modelo.

Para cada consulta ordinaria numeramos todos los puntos consecutivamente por filas y usamos el índice módulo q. Cada fila tiene longitud menor que q. Dentro de cada pareja de celdas disponemos las filas contiguamente, por lo que $M_q^c(X)\le Y/q+O(\rho^{-2}\log^2 n)$ al contar por segmentos de peso constante. El error acumulado es $O(n^{0.75}\log^2 n)=o(n)$. Las excepcionales aportan tras truncar a lo sumo $o(n)$ y las ordinarias a lo sumo $tY+o(n)$ con $Q=T$. Como $t\le\log(v/u)+o(1)<1$, se obtiene $H_T\ge(1-t)Y/n-o(1)\gg1$. La exigencia de demostrar déficit truncado es así estrictamente más débil en el modelo de consultas. La separación no afirma independencia lógica entre conjeturas sobre residuos de enteros reales.

## 6. Reproducción y alcance

En este directorio, con Python 3.10 o posterior, ejecutar por separado

~~~sh
python3 -O verificar.py --self-test
python3 -O verificar.py
~~~

El negativo pide dos caminos disjuntos en el cuadrado de contactos $17,102,204,323$ para $n=350$, $I=\{5,7\}$, $J=\{11,13\}$ y $q=17$. Solo hay uno. Se obtuvo código 10 y una línea VIOLATION:. Restaurado el umbral uno se obtuvo CONTROL_OK y código 0.

El control recorre los 512 grafos de partes de tamaño tres, dos umbrales y las 64 máscaras de vértices para comprobar el argumento del corte. Para $n\in\{211,349,380\}$ y seis perfiles explícitos por n verifica (2), (3), la cuenta de solapamientos y 648 cálculos de media y varianza por enumeración exacta de muestras y asignaciones locales. Comprueba además 768 casos de truncación sobre el cuadrado, un déficit superior a la mitad con 33 consultas excepcionales y ocho ordinarias, el modelo de nueve filas con $\ell=11$, de una a siete pendientes, y los tres márgenes de exponentes. Son controles finitos de pasos del argumento. El verificador no decide la premisa de déficit, W, la mejora de $1/e$, el corte $9/25$ ni el límite cero. Sin Lean, auditoría global ni revisión entre familias en este encargo.
