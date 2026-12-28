# Una sucesión de potencias con dos imágenes

28 de diciembre de 2026. Argumento sobre Erdős 810. Se puede imponer que todas las vueltas de un sentido cubran las mismas posiciones activas y que todas las del sentido inverso cubran el **mismo** conjunto aleatorio de huecos. La potencia se toma de una sola permutación sobre las marcas.

## 1. Enunciado

Usamos la hipótesis (1) de [mosaicos](mosaicos.md) pero permitimos cualquier $0<p\le1/2$. Es decir, $A$ es una tabla propia de $n$ filas y $n$ columnas, con a lo sumo $Cn$ colores y cuatro colores distintos en cada rectángulo completo no degenerado. Identificamos $A$ con su máscara, contenida en $D_n$. Se tiene $1_{D_n}\to1_D$ en $L^1$ y $A\to p1_D$ en corte en cuadrículas uniformes, para una región $D$ de medida positiva. El [apartado 5 de mosaicos](mosaicos.md) da una reducción a esta hipótesis después de retirar marcas de un hipotético ejemplo denso.

Sean $R,C_0$ las matrices de tamaño $n\times |A|$ con columnas indexadas por las marcas. En la columna $e=(x,y)$ tienen respectivamente un único uno en $x$ y en $y$. Por tanto $R C_0^\top=A$. Para una permutación $U$ de las marcas usamos matrices con entrada uno en $(e,Ue)$, de forma que
$$
          (RU^j C_0^\top)(x,y)
              =\#\{e:\operatorname{fila}(e)=x,\
                           \operatorname{columna}(U^j e)=y\}.
$$
Las normas $\ell^1$ en esta nota son sumas sin normalizar.

**Teorema.** Sean $t\ge1$ fijo y $\epsilon>0$. Para $n$ suficientemente grande se puede encontrar un conjunto $H\subseteq D_n\setminus A$ y una permutación $U$ de las marcas que preserva el color. Si se fijan tipos arbitrarios $\chi:A\to[k]$, con $k$ fijo, la permutación se puede elegir preservando además esos tipos. Vale
$$
 \begin{split}
     \|RU^j C_0^\top-A\|_1 &\le\epsilon n^2 && (0\le j\le t),\\
     \|RU^{-j}C_0^\top-1_H\|_1 &\le\epsilon n^2 && (1\le j\le t).       \tag{1}
 \end{split}
$$
Todos los ciclos tienen longitud $m=2t+1$ salvo a lo sumo $\epsilon n^2$ puntos fijos. Sobre la unión de los ciclos de longitud $m$, cada potencia positiva indicada da una inyección de las marcas en $A$ al asociar a $e$ el par de su fila y la columna de $U^j e$. Cada potencia negativa da una inyección en $H$ de la misma manera.

Existen probabilidades $\pi_z$ en los huecos de $D_n$, con
$$
                   \left|\sum_z\pi_z-|A|\right|
                                 \le\epsilon n^2,
$$
tales que se puede sortear $H$ reteniendo esos huecos independientemente con las probabilidades $\pi_z$. Con probabilidad tendente a uno existen al menos $cn$ elecciones de $U$ para un mismo $H$ con todas las propiedades anteriores, sin que dos marcas estén juntas en un ciclo en más de una elección. La constante $c>0$ puede depender de los parámetros fijos. No se afirma que todas las $\pi_z$ estén acotadas lejos de uno.

## 2. Cargas antes del sorteo de huecos

Tomamos el torneo $F$ en $\mathbb Z/m$ con arcos $a\to a+j$ para $1\le j\le t$. Una inyección $\phi$ de sus vértices en un grupo de marcas del mismo tipo y color lo realiza si
$$
             h(\phi(a),\phi(a+j))\in A
                      \qquad(1\le j\le t,\ a\in\mathbb Z/m),
$$
con $h((x,v),(u,y))=(x,y)$. Por la condición arcoíris todos los cruces inversos son huecos. Utilizaremos sólo inyecciones cuyo cuadrado completo está en $D_n$.

Cada inyección define una arista de un hipergrafo. Hay una copia de las marcas, $t$ copias de las posiciones activas y $t$ copias de los huecos de $D_n$. En la copia de las marcas tomamos todas las $\phi(a)$, y en las dos copias correspondientes al paso $j$ se toman, para todos los $a$, los cruces
$$
          h(\phi(a),\phi(a+j)),\quad h(\phi(a+j),\phi(a)).
$$
Aunque las posiciones en capas distintas se consideran vértices distintos, en una misma arista los cruces son diferentes incluso olvidando las capas. Esto se debe a la inyectividad de ambas coordenadas sobre las marcas del grupo.

**Afirmación.** Dada una precisión fija $\xi>0$, se pueden ponderar las inyecciones con pesos no negativos de suma a lo sumo $J/n^{m-1}$ por cada conjunto de $m$ marcas, con $J$ fijo, y encontrar números $l_z\in[0,1]$ sobre los huecos, de manera que en suma absoluta las cargas difieran a lo sumo $\xi n^2$ de las que siguen.

* En las marcas y en cada capa de posiciones activas la carga objetivo es uno.
* En la capa de huecos de cada paso $j$ la carga objetivo en $z$ es $l_z$, la misma para todos los pasos.

Para verlo usamos los apartados 2 y 3 de [mosaicos](mosaicos.md). En el apartado 2 sólo se utiliza $d=1/p$ como factor real en los pesos. Tomamos una ley de listas de grupos disjuntos como en (2) de esa nota y escribimos
$$
          W_{ef}=\mathbb E\sum_{M:\ e,f\in M} \frac{1}{p|M|},
       \qquad
          q_z=\sum_{e,f:\ h(e,f)=z}W_{ef}.
$$
La suma $\|q-1_{D_n}\|_1$ y el número medio de marcas no agrupadas no superan $\delta n^2$ para $\delta$ arbitrariamente pequeño y fijo. Se retiran los grupos con $r_M>\sqrt\delta$ como en (3) de esa nota. En los demás se ponderan las realizaciones del torneo de la forma (5) de allí, con $P_F=p^{\binom m2}$. Se conservan sólo las que están dentro de $D_n$ y se promedian los pesos.

Para detallar la marginal usada esta vez, para un paso fijo $j$ hay exactamente $m$ arcos sobre los que se proyecta. En un grupo de tamaño $s$ la suma de las cargas asignadas a un par ordenado $e,f$ de marcas por esos arcos se aproxima, por (6) de la nota anterior, a
$$
          \frac{m}{mP_Fs}\frac{P_F}{p}\,
                         1_{\{e\ne f,\,h(e,f)\in A\}}
          = \frac{1}{ps}\,1_{\{e\ne f,\,h(e,f)\in A\}}.
$$
Los errores, sumados sobre los pares, tienen la cota $O_{m,p}(\delta^{1/4}s)+o(s)$ antes de retirar inyecciones con posiciones exteriores a $D_n$. El coste de estas últimas y de los grupos retirados es $O_{m,p}(\sqrt\delta n^2)$ en media. Las diagonales $e=f$ de $W$ cuestan $O(n)$ porque los grupos de una lista eran disjuntos y de tamaño lineal. Como allí, la carga de las marcas se aproxima a uno. La de los cruces activos se aproxima a $q_z1_A(z)$, que a su vez se aproxima a $1_A(z)$. En la capa inversa correspondiente se aproxima a
$$
          l'_z=\sum_{e,f:\ h(f,e)=z}W_{ef}\,A(h(e,f))
                         \qquad(z\in D_n\setminus A).
$$
Este número es a lo sumo $q_z$ por simetría. Truncarlo a $l_z=\min(1,l'_z)$ cuesta en total a lo sumo $\delta n^2$. Así queda probada la afirmación para $\delta$ suficientemente pequeño y después $n$ suficientemente grande. En particular $|\sum_z l_z-|A||\le\xi n^2$ porque cada arista contiene igual número de marcas que de huecos de cada capa.

## 3. Un solo conjunto para todas las potencias negativas

Pongamos $\pi_z=\max(l_z,\xi)$ para $0<\xi<1$. Sorteamos $H$ mediante variables Bernoulli independientes de esos parámetros. Cada inyección $\phi$ usa un conjunto $E_\phi$ de $mt$ huecos distintos. Si su peso anterior era $w_\phi$, lo cambiamos a
$$
            w'_\phi=w_\phi
                    \prod_{z\in E_\phi}\frac{1_{\{z\in H\}}}{\pi_z}.
                                                                    \tag{2}
$$
La media del nuevo peso coincide con el anterior. El nuevo límite por conjunto de $m$ marcas es $J'/n^{m-1}$, con $J'=J\xi^{-mt}$. Para los vértices de marcas o cruces ocupados las medias de las cargas se mantienen. En un vértice de hueco $z$, condicionado a que se conserva, la media es la carga anterior dividida por $\pi_z$.

En todas estas afirmaciones sobre cargas, la varianza, condicional en el último caso, es $O(1/n)$ uniformemente. En efecto hay $O(n^{m-1})$ inyecciones incidentes en cualquier vértice, por fijación de una marca o de dos marcas tras elegir un color para el cruce. Una vez fijada una inyección de la suma, sólo $O(n^{m-2})$ otras comparten con ella alguno de sus huecos relevantes. Aquí se omite $z$ en la suma condicionada y se permite la coincidencia del hueco en capas distintas. Es la cota de codegrados de [mosaicos, §4](mosaicos.md), sumando sobre un número acotado de capas. La cota es válida también para la colección de inyecciones, pues cada grupo tiene a lo sumo $m!$ ordenaciones. Dos sumandos que no comparten ninguno de estos huecos son independientes. Por (2) la varianza queda acotada por una constante por
$$
              n^{m-1}n^{m-2}\big(n^{-(m-1)}\big)^2=1/n.
$$
Por Cauchy y Markov, con probabilidad tendente a uno la suma absoluta de las discrepancias respecto a las medias indicadas en los vértices retenidos es $o(n^2)$.

Falta comparar las medias condicionales con uno en los huecos retenidos. Si $b_{zj}$ era la carga de $z$ para el paso $j$ antes del sorteo, el coste es
$$
       \sum_z 1_{\{z\in H\}}\sum_{j=1}^t
                      |b_{zj}/\pi_z-1|.
$$
Su media es $\sum_{z,j}|b_{zj}-\pi_z|\le (t+1)\xi n^2$. Los sumandos agrupados por $z$ son independientes y acotados por una constante, usando $\pi_z\ge\xi$ y las cotas del número y peso de las inyecciones incidentes. Luego el coste supera su media en a lo sumo $o(n^2)$ con probabilidad tendente a uno. En conjunto, con esa probabilidad las cargas difieren de uno en suma absoluta a lo sumo $((t+2)\xi+o(1))n^2$ sobre las marcas, los cruces activos y las $t$ copias del mismo $H$.

## 4. Redondeo

Se aplica el argumento de [mosaicos, §4](mosaicos.md) al hipergrafo de las inyecciones con peso nuevo, ahora de uniformidad $r=m^2$. En detalle, si queremos impedir que se repitan parejas de marcas entre familias, prohibimos antes de cada ronda los grupos que contengan alguna de las parejas ya usadas. Cada familia cuesta a lo sumo $\binom m2 n^m$ grupos prohibidos. Después de $cn$ familias el coste adicional en las cargas es a lo sumo $crJ'\binom m2 n^2$, menor que $\xi n^2$ eligiendo $c>0$ suficientemente pequeño.

Recortamos los excesos sobre uno. La suma de los déficits de cobertura no supera $(1+r)((t+3)\xi+o(1))n^2$. Con $Q=n^{m-1}/J'$ se elige a lo sumo una inyección de cada grupo, con probabilidades $Q$ veces los pesos recortados y con independencia entre grupos. Hay una elección con todos los grados a distancia a lo sumo $Q^{2/3}$ de su media y con codegrados $O(n^{m-2})$. Por Pippenger y Spencer tras regularización se obtienen $(1+o(1))Q$ emparejamientos. En particular para $\xi$ suficientemente pequeño en función de $\epsilon$ y $t$ se obtiene uno con menos de $\epsilon n^2/3$ vértices sin cubrir en total. Las constantes se mantienen al prohibir las parejas de las familias anteriores. Esto permite obtener las $cn$ familias anunciadas con la misma elección de $H$.

Cada inyección escogida da el ciclo $U\phi(a)=\phi(a+1)$ y se dejan fijas las marcas no cubiertas. La disjunción en las demás clases de vértices da las inyecciones de los dos sentidos en las posiciones prescritas. Cada punto fijo agregado aumenta el error $\ell^1$ en a lo sumo uno para cada potencia. Esto demuestra (1). También $|\sum_z\pi_z-|A||\le 2\xi n^2$, que satisface la cota pedida. $\square$

## 5. Comprobaciones y alcance

En orden once, con aritmética módulo once, se pueden tomar
$$
      X=(0,9,2,5,10),\qquad Y=(0,10,1,8,5).
$$
Para cada $i$ se asigna el color $i$ a las cinco marcas $(X_a+i,Y_a+i)$. La permutación $U$ aumenta $a$ en una unidad módulo cinco sin cambiar $i$. Las potencias $0,1,2$ dan exactamente la máscara inicial, con diferencias columna menos fila en $\{0,1,3,6,10\}$. Las potencias $-1,-2$ producen exactamente la máscara de diferencias en $\{2,5,7,8,9\}$. El [verificador](verifica_potencias_giros.py) comprueba esta tabla y otra de orden siete, incluida la condición arcoíris original. También enumera dos ejemplos de muestreo en (2) con coincidencias de huecos entre inyecciones y verifica los momentos primero y segundo con fracciones. La [salida](verificacion_potencias_giros.txt) se obtiene sin aleatoriedad con

~~~sh
python3 -B verifica_potencias_giros.py
~~~

El tamaño de la región de huecos elegida es aproximadamente el de la máscara original. Al crecer $t$ se ha impuesto la compatibilidad de las potencias dentro de cada ciclo, sin cubrir una región mayor de huecos. El umbral para $n$ y el número de elecciones garantizadas dependen de $t$. Tampoco se sabe que la recoloración de las posiciones cubiertas por el color de su ciclo preserve la hipótesis inicial. No se ha deducido la imposibilidad de densidad positiva.
