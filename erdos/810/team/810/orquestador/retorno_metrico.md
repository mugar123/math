# Retorno por comparación de las distancias de los dos cruces

28 de diciembre de 2026. Argumento candidato para Erdős 810. Se extiende [el retorno con letras finitas](retorno_por_tipos.md) a etiquetas en un espacio métrico. La motivación es [la recurrencia de fases en transformaciones afines y proyectivas](../../../notes/phase-return.md). No se supone que las etiquetas se equidistribuyan, que vengan de caracteres, ni que las fases de las marcas de colores distintos sean ortogonales.

## Criterio

Sean $X,Y$ de tamaño $n$, $z$ con una ley finita, $p_z:X\to Y$ inyecciones parciales y $D_z$ subconjuntos de sus dominios. Para cada posición supongamos
$$
          \Pr_z[x\in D_z,\ p_zx=y]\le C/n,\qquad C\ge1.          \tag{1}
$$
Para $W:X\times Y\to[0,1]$ sea
$$
       \Lambda(W)=\mathbb E_{z,x,u}1_{x,u\in D_z}
                         W(u,p_zx)W(x,p_zu).
$$
Sólo cuentan términos definidos. Las variables de filas y columnas son uniformes independientes entre sí y de $z$.

Consideramos una sucesión de estos datos. Sea $(G,d)$ un espacio métrico compacto **doblante** fijo, lo que significa que cada bola se cubre por a lo sumo $N$ bolas de la mitad de radio, con $N$ independiente de la bola. Sea $g:X\times Y\to G$ una etiqueta. Para una fila marcada $x\in D_z$ y cualquier fila $u\in X$ escribamos
$$
            L_z(x,u)=d\big(g(u,p_zx),g(x,p_zx)\big).
$$
Los alfabetos discretos finitos, las esferas y los toros de dimensión fija son ejemplos permitidos.

**Teorema.** Sean $\delta,\kappa,\rho>0$ fijos con $\delta\le1$. Se da una partición $\mathcal B$ de las filas de tamaño acotado y un conjunto de posiciones $U$ con $|U|/n^2\le\delta^2/(10^5 C)$. Supongamos que para toda $\epsilon>0$ se pueden retener conjuntos $D'_z\subseteq D_z$ de masa $\mathbb E_z |D'_z|/n\ge\delta$ y pintar las marcas retenidas por tipos $d_z(x)$ de un alfabeto finito de tamaño acotado en función de $\epsilon$, de modo que

1. Si $x\in D'_z$, $u$ está en la parte de $\mathcal B$ de $x$ y $L_z(x,u)\le\rho$, se tiene $W(u,p_z x)\ge\kappa$ salvo si $(u,p_zx)\in U$.
2. En parejas $x,u\in D'_z$ del mismo tipo se cumple
   $$
              |L_z(x,u)-L_z(u,x)|\le\epsilon                        \tag{2}
   $$
   salvo ternas $(z,x,u)$ de medida $o(1)$ para cada $\epsilon$ fija.

Entonces $\liminf_n\Lambda(W)>0$. El umbral para la densidad de $U$ es independiente de $G$, $N$, $\rho$, del número de tipos y del número de partes de $\mathcal B$. La conclusión no da una cota uniforme en todos esos parámetros.

Por ejemplo, sea $A$ la máscara de las marcas y $P$ un promedio de $A$ en una partición del tablero por las clases de filas $\mathcal B$, las clases de columnas y una partición finita de $G$ aplicada a $g$. Supongamos que, para cada $\epsilon>0$, existen recortes de masa al menos $\delta$ con los tipos de (2), tales que en cada marca retenida se tiene $P\ge2\kappa$ y la bola cerrada de radio fijo $\rho$ centrada en su etiqueta queda en la misma parte de $G$. La existencia de tales recortes con margen es una hipótesis adicional. Para $W$ próximo a $P$ basta usar $U=\{P\ge2\kappa,\ W<\kappa\}$, de densidad a lo sumo $\|W-P\|_1/\kappa$, siempre que esta cota respete el umbral del teorema. Si además $\Lambda(A)=\Lambda(W)+o(1)$, se descarta la condición arcoíris de densidad positiva. El caso interesante es que $W$ describa la interacción en el promedio de cruces sin necesidad de aproximar $A$ en $L^1$.

## Un promedio sobre histogramas

Para una probabilidad $\mu$ en $G$, $t>0$ y $a,b\in G$ pongamos
$$
  K_t(a,b)=e^{-d(a,b)/t},\qquad p_t(\mu,b)=\int K_t(a,b)\,d\mu(a),
  \qquad F_t(\mu,a)=\int\frac{K_t(a,b)}{p_t(\mu,b)}\,d\mu(b).
$$
Para $t$ fijo el denominador es al menos $e^{-\operatorname{diam}G/t}>0$. Las funciones son continuas incluso en $\mu$ con la topología débil. Se tienen las cotas uniformes
$$
  F_t(\mu,a)\le C_G,\qquad
  J_t(\mu,a):=\int \frac{K_t(a,b)\min(1,d(a,b)/\rho)}
                              {p_t(\mu,b)}\,d\mu(b)
                       \le C_G t/\rho.                            \tag{3}
$$
En efecto en el anillo $jt\le d(a,b)<(j+1)t$ cubrimos por bolas de radio $t/2$ en número polinómico en $1+j$, por iteración de la propiedad doblante. Dentro de cada bola de masa positiva el denominador es al menos $e^{-1}$ por esa masa. Sumando las contribuciones con factores $e^{-j}$ o $(j+1)e^{-j}t/\rho$ se obtiene (3).

Sea $\nu$ una ley de $(\mu,a)$ en la que la ley condicional de $a$ dado $\mu$ es $\mu$. Entonces
$$
              \int f(\mu,a) F_t(\mu,a)\,d\nu
                    \ \longrightarrow\ \int f\,d\nu              \tag{4}
$$
para toda función medible acotada $f$ al tender $t$ a cero. Si $f$ es continua, se puede intercambiar $a$ por $b$ en la integral que define el lado izquierdo, con error tendente a cero por continuidad uniforme y (3), aplicada con cualquier radio fijo de corte. Al integrar después en $a$ se cancela el denominador. Para $f$ general usamos la densidad de las funciones continuas en $L^1(\nu)$ y la primera cota de (3).

## Elección de la escala antes de colorear las marcas

Supondremos por contradicción que $\Lambda(W)\to0$ en una subsucesión. Dada una partición de filas $\mathcal I$ y $(x,y)$, sea $\mu_{\mathcal I}(x,y)$ la ley empírica de $g(u,y)$ para $u$ uniforme en la parte de $x$. Construimos particiones encajadas $\mathcal I_j$ que refinan $\mathcal B$ y de tamaño acotado para cada $j$. Para ello tomamos una sucesión $\phi_i$ densa en la bola unidad de las funciones reales continuas en $G$. Al nivel $j$ imponemos
$$
     \left\|\phi_i(g)-\int \phi_i\,d\mu_{\mathcal I_j}\right\|_\square
                      \le1/j\qquad (i\le j)
$$
por incremento de energía en las filas. La norma de corte usa dos multiplicadores de valor absoluto a lo sumo uno. En cada fallo basta refinar por el signo de un multiplicador extremo en las filas, pues se conserva la coordenada completa de la columna. Por Cauchy la energía de la proyección aumenta más de $1/j^2$ y la suma de las energías de las $j$ pruebas es a lo sumo $j$.

Se pasa a una subsucesión de convergencia de las energías para todos los niveles fijos y las pruebas fijas. Para $j(n)\to\infty$ bastante despacio las energías en esos niveles tienden a los supremos de los respectivos límites. Escribamos $\mu_* =\mu_{\mathcal I_{j(n)}}$ y $d_*(\mu,\lambda)=\sum_i 2^{-i}|\int\phi_i\,d(\mu-\lambda)|$, una métrica para la topología débil. Entonces
$$
 \left\|\phi(g)-\int\phi\,d\mu_*\right\|_\square=o(1)
                  \quad(\phi\text{ continua}),\qquad
 \lim_{j\to\infty}\limsup_n\mathbb E d_*(\mu_{\mathcal I_j},\mu_*)=0. \tag{5}
$$
La segunda afirmación se sigue de la identidad de Pitágoras en las proyecciones y la convergencia de la serie que acota las colas. Para cualquier partición $\mathcal I$ de tamaño acotado que refine $\mathcal I_j$ fijo se tiene también
$$
   \mathbb E d_*(\mu_{\mathcal I},\mu_{\mathcal I_j})
            \le \mathbb E d_*(\mu_*,\mu_{\mathcal I_j})+o(1).       \tag{6}
$$
En efecto al promediar el residuo de corte en una partición de $k$ filas, su norma $L^1$ queda acotada por $k$ veces la de corte, sumando sobre las partes las pruebas por el signo de cada promedio de columna. Se aplica a cada término fijo de la serie.

Pasando de nuevo a una subsucesión, la ley de $(\mu_*(x,y),g(x,y),1_U(x,y))$ converge débilmente en el espacio compacto de esas ternas. Para las dos primeras coordenadas la ley límite $\nu$ cumple la hipótesis de (4). De hecho para cada $n$ la ley condicional ya es la indicada, por promediar en una columna y parte de filas. La identidad se conserva al pasar al límite probando contra funciones continuas de las dos coordenadas.

Sea $\xi=\delta^2/10^4$. Usando como $f$ en (4) la esperanza condicional límite de la última coordenada, elegimos **un solo $t>0$ fijo** tan pequeño que
$$
    \mathbb E_{x,y} 1_U(x,y)F_t(\mu_*(x,y),g(x,y))
                  \le |U|/n^2+\xi/C,\qquad
    \sup_{\mu,a} J_t(\mu,a)\le\xi/C                               \tag{7}
$$
para todos los $n$ suficientemente grandes de la subsucesión. Se usa primero (4) con error estricto y luego la convergencia débil a $t$ fijo. Es esencial que todavía podamos elegir los tipos de las marcas. El factor $C_G$ de (3) sólo condiciona la escala elegida.

## Tipos y denominadores

Tomamos $D'_z$ y tipos como en el enunciado con $\epsilon=t\log 2$. Sea $a=e^{-\operatorname{diam}G/t}$. Usaremos un nivel inicial $\mathcal I_0$ de (5), todavía por fijar. Al tipo de cada marca $(x,y)$ añadimos el intervalo de longitud $a$ al que pertenece $p_t(\mu_{\mathcal I_0}(x,y),g(x,y))$. La cota $r$ del número de tipos así ampliados se puede elegir antes del nivel inicial. Fijemos $b=\delta/(128r)$.

Por (5), (6) y continuidad uniforme, podemos elegir $\mathcal I_0$ suficientemente avanzada para que, para **cualquier refinamiento** $\mathcal I$ de tamaño acotado y $n$ suficientemente grande en función de esa cota, se cumplan
$$
\begin{split}
 &\mathbb E_{x,y}\sup_{v\in G}
    |p_t(\mu_{\mathcal I}(x,y),v)-p_t(\mu_*(x,y),v)|\le ab\xi/C,\\
 &\mathbb E_{x,y}\sup_{v\in G}
    |p_t(\mu_{\mathcal I}(x,y),v)-p_t(\mu_{\mathcal I_0}(x,y),v)|\le ab\xi/C,\\
 &\mathbb E_{x,y}|F_t(\mu_{\mathcal I}(x,y),g(x,y))
                         -F_t(\mu_*(x,y),g(x,y))|\le\xi/C.          \tag{8}
\end{split}
$$
En efecto esas funciones de las medidas son uniformemente continuas para el valor fijo de $t$ y $G$ es compacto.

Escribimos $d_s(x,z)$ para los indicadores de los tipos ampliados, extendidos a una partición de todas las parejas $(x,z)$. Aplicamos la misma aproximación por incremento de energía a estas $r$ funciones, ahora particionando los colores $z$ y conservando la fila entera. Escribiendo $q_{j,s}=\mathbb E[d_s\mid x,\mathcal Z_j(z)]$ para los promedios encajados, obtenemos en una subsucesión $q_s^*$ en niveles de crecimiento lento tales que
$$
      \|d_s-q_s^*\|_\square=o(1),\qquad
      \lim_{j\to\infty}\limsup_n \sum_s\|q_s^*-q_{j,s}\|_1=0.
$$
Elegimos dos niveles fijos en el orden siguiente.

* Primero $j$ con $\sum_s\|q_s^*-q_{j,s}\|_1\le b\delta/512$ para $n$ grande. Refinamos $\mathcal I_0$ a $\mathcal I$ registrando para toda parte $Z$ de $\mathcal Z_j$ los intervalos de longitud $b/2$ de cada $q_{j,s}(x,Z)$. El tamaño de $\mathcal I$ está acotado por un $K$. Ponemos $s_*=\delta/(32K)$.
* Después $j'\ge j$ con $\sum_s\|q_s^*-q_{j',s}\|_1\le\min(b\delta/512, ab s_*\xi)$ para $n$ grande.

Para una parte $I$ de $\mathcal I$ escribimos $s_I=|I|/n$, $r_{IZs}=\mathbb E_{x\in I}q_{j,s}(x,Z)$ y $p(x,y)=p_t(\mu_{\mathcal I}(x,y),g(x,y))$. En cada $D'_z$ retenemos sólo las marcas $(x,y)$ con $I=I(x)$, $Z=\mathcal Z_j(z)$ y tipo ampliado $s$ que cumplan
$$
   s_I\ge s_*,\qquad r_{IZs}\ge b,\qquad
   |q_{j',s}(x,z)-q_{j,s}(x,Z)|\le b/2,\qquad
   |p(x,y)-p_t(\mu_{\mathcal I_0}(x,y),g(x,y))|\le a.
$$
Las pérdidas de masa son a lo sumo $\delta/32$, $rb$, $\delta/128$ y $b\xi$ respectivamente por el promedio de cada tipo, la elección de niveles, (8) y (1). Quedan conjuntos $M_z$ de masa al menos $\delta/2$.

## Pesos y recuento

Para $x,u\in M_z$ de la misma parte $I$ y tipo ampliado $s$, con $y=p_z x$, damos el peso
$$
                w_z(x,u)=
            \frac{K_t(g(u,y),g(x,y))}{s_I r_{IZs}p(x,y)} .          \tag{9}
$$
Fuera de esas parejas damos peso cero. Se tiene $0\le w_z(x,u)\le1/(s_*ab)$. Las dos orientaciones tienen pesos a distancia multiplicativa a lo sumo ocho salvo un conjunto de ternas de medida $o(1)$. En efecto (2) da un factor dos en los numeradores. Los dos valores de $p$ son al menos $a$ y difieren en a lo sumo $3a$ por la letra adicional de los tipos.

La masa total del peso es al menos $\delta^2/4-\xi-o(1)$. En efecto sustituimos el numerador primero por $p_t(\mu_*(u,y),g(x,y))$. El error es $o(1)$ por (5) aplicado en $u,y$ tras cambiar $x$ por $y=p_z x$ a $z$ fijo. Para justificar el parámetro variable $g(x,y)$ se toma una red finita en $G$ y se registra su valor redondeado en el multiplicador de $y$. El error de red se hace arbitrariamente pequeño por continuidad uniforme, pues los denominadores ya están acotados. El segundo cambio, a $p_t(\mu_{\mathcal I}(u,y),g(x,y))=p(x,y)$, cuesta a lo sumo $\xi$ por la primera cota de (8). En efecto para $u,y$ fijos la masa en $z$ de marcas de la columna $y$ con fila $x\in I(u)$, sumada en $x$, es a lo sumo $Cs_I$ por (1). Esto cancela el denominador $s_I$. Queda
$$
   \mathbb E_z\sum_{I,s}\frac{(|M_{z,I,s}|/n)^2}{s_I r_{IZs}}
       \ge (\mathbb E_z|M_z|/n)^2
$$
por Cauchy, donde se ha separado $M_z$ por parte y tipo y se omiten los denominadores nulos que no tienen marcas retenidas.

Para acotar la masa perdida por el primer cruce usaremos cualquiera de las funciones
$$
     B(u,y)=1_U(u,y),\qquad
     B(u,y;x)=\min(1,d(g(u,y),g(x,y))/\rho).
$$
En la segunda mantenemos $x$ como argumento. Se tiene, respectivamente,
$$
\begin{split}
  \mathbb E_{z,x,u} w_z(x,u) 1_U(u,p_zx)
       &\le 2C\,\mathbb E_{u,y}1_U(u,y)F_t(\mu_{\mathcal I}(u,y),g(u,y))
                     +\xi+o(1),\\
  \mathbb E_{z,x,u} w_z(x,u)1_{L_z(x,u)>\rho}
       &\le 2C\,\mathbb E_{u,y} J_t(\mu_{\mathcal I}(u,y),g(u,y))
                     +\xi+o(1).                                  \tag{10}
\end{split}
$$

Para verlo cambiamos $x$ por $y=p_z x$. Mantenemos las condiciones sobre $x$. Para $u$ conservamos sólo su parte $I$, su tipo $s$ y $|q_{j',s}(u,z)-q_{j,s}(u,Z)|\le b/2$. Sustituimos el indicador de tipo $d_s(u,z)$ por $q_s^*(u,z)$ con error $o(1)$ por la cota de corte en $u,z$. En efecto para cada $y$ fijo se separan $I,s$, las partes de $\mathcal Z_{j'}$ y una red finita para $g(x,y)$ como antes, esta vez en el multiplicador de $z$. La condición de cercanía de las medias depende sólo de $u$ en cada parte. La segunda función $B$ también es continua en el parámetro redondeado. Cambiar después a $q_{j',s}$ cuesta a lo sumo $\xi$ por la elección de $j'$ y el máximo del peso sin el indicador de tipo. Por la cercanía y por la oscilación de las medias gruesas en $I$, $q_{j',s}(u,z)\le r_{IZs}+b\le2r_{IZs}$.

Para $u,y$ fijos podemos ya sumar sobre todas las marcas de la columna $y$ con $x\in I(u)$ usando (1). La cota restante es
$$
          \frac{2C}{n s_I}\sum_{x\in I}
          \frac{K_t(g(u,y),g(x,y))B(u,y;x)}{p(x,y)}.
$$
En el primer caso se usa $B(u,y;x)=1_U(u,y)$. Por la definición del histograma de esa columna en $I$ resultan las dos cotas (10).

Por (7), (8) y la cota para $|U|$, las pérdidas por las dos causas en el primer cruce son en total a lo sumo $12\xi+o(1)$. En el segundo se pierde a lo sumo ocho veces esa cantidad, salvo $o(1)$, por la comparación de los pesos. Como $108\xi+\xi<\delta^2/4$, queda una masa acotada inferiormente en la que ambos valores de $W$ son al menos $\kappa$, por el primer supuesto del teorema. El peso está acotado con todos los parámetros fijos, de modo que $\Lambda(W)\to0$ es imposible.

## Una forma de verificar la comparación de distancias

Supongamos que existen isometrías $\pi_{z,x}$ de $G$ para las marcas y una involución isométrica $\lambda_z$ tales que
$$
     J_z(x,u)=\pi_{z,u}g(x,p_z u),\qquad J_z(x,u)=\lambda_z J_z(u,x)
$$
en las parejas marcadas. Basta que la segunda igualdad se cumpla salvo un conjunto de ternas de medida $o(1)$, siempre que los valores diagonales sean fijos por $\lambda_z$ en las marcas retenidas. Como $L_z(x,u)=d(J_z(u,x),J_z(x,x))$, la diferencia de las dos distancias es a lo sumo $d(J_z(x,x),J_z(u,u))$. Se toman como tipos celdas de diámetro a lo sumo $\epsilon$ en una partición finita de $G$ para esos valores diagonales. No se requiere ninguna ley común para las isometrías o las diagonales.

La prohibición local de dos cruces por sí sola no implica la comparación para la etiqueta binaria de ocupación. Tómese una sola permutación identidad con todas sus posiciones marcadas y sea $A(x,y)=1_{x\le y}$. Con $g=A$ y la métrica discreta, las dos distancias en cada pareja de filas distintas son cero y uno en algún orden. Si se retienen al menos $\delta n$ marcas con $r$ tipos, hay al menos $\delta^2n^2/r-n$ parejas ordenadas de filas distintas retenidas del mismo tipo. Para $\epsilon<1$ todas incumplen (2). El ejemplo carece de la dispersión (1) y deja abierta la cuestión de qué se deduce al exigir además esa hipótesis y densidad positiva.

## Detección mediante fases

Una aplicación adicional combina el teorema con el primer supuesto de [la nota sobre fases](../../../notes/phase-return.md). Usamos (1), $\mathbb E_z|D_z|/n\ge\delta_0>0$ y una máscara binaria $A$ que vale uno en las marcas. Sea $\mathcal F$ una familia de fases de módulo uno que contiene la constante uno. Supongamos que en toda subsucesión
$$
      \sup_{\phi\in\mathcal F}\|B\phi\|_\square=o(1)
      \quad\Longrightarrow\quad
      \mathbb E_{z,x,u} 1_{x,u\in D_z} B(x,p_z u)H(u,p_z x)=o(1)
$$
uniformemente para $B,H$ reales de valor absoluto a lo sumo uno. Aquí se permite la norma de corte con multiplicadores complejos. Para cada sucesión de listas de fases de longitud acotada, elegidas en función de $n$, usemos sus valores conjuntos como etiqueta $g$ en un toro con la métrica del máximo de las distancias angulares. Supongamos que existe una constante $\delta_1>0$ independiente tanto de las listas y su longitud como de $\epsilon$, tal que para toda sucesión de esas listas y toda $\epsilon>0$ se cumple (2) en un recorte de masa al menos $\delta_1$, con un número de tipos acotado en $n$ a sucesión y precisión fijas. Entonces $\liminf\Lambda(A)>0$.

En efecto, si $\Lambda(A)\to0$ a lo largo de una subsucesión, aproximamos $A$ por esperanzas condicionales $P_j$ sobre particiones encajadas por clases de filas, clases de columnas e intervalos angulares de listas finitas de fases. Las complejidades son acotadas para cada $j$. Para imponer $\sup_\phi\|(A-P_j)\phi\|_\square\le 1/j$ se registra en cada fallo la fase y los dos multiplicadores redondeados con error a lo sumo $1/(10j)$ en cada dato, con valores de módulo a lo sumo uno. La ganancia en energía es al menos $1/(4j^2)$ por Cauchy. En la incorporación número $l$ de una fase se rota la malla de sus intervalos para que las posiciones a distancia angular menor que $\delta_1 2^{-l}/(16C)$ veces la longitud de un intervalo respecto de una frontera ocupen una fracción a lo sumo $\delta_1 2^{-l}/(8C)$. Esto se consigue promediando la rotación.

Como en (5), tras extraer una subsucesión y elegir índices de crecimiento lento obtenemos $W$ con $\sup_\phi\|(A-W)\phi\|_\square=o(1)$ y $\lim_j\limsup_n\|W-P_j\|_1=0$. El supuesto de detección y la simetría dan $\Lambda(W)=o(1)$. Fijamos $\kappa=\delta_1/(16C)$ y tomamos un nivel fijo $j$ con
$$
       |\{P_j\ge2\kappa,\ W<\kappa\}|/n^2
               \le (\delta_1/2)^2/(10^5 C)
$$
para $n$ grande, posible por Markov. Usamos este conjunto como $U$. De las marcas del recorte de masa $\delta_1$ se pierden a lo sumo $2C\kappa$ por la condición $P_j\ge2\kappa$, por (1) y por el promedio condicional. Las fronteras cuestan a lo sumo $\delta_1/8$ en masa por (1). En las marcas restantes basta tomar un radio $\rho$ estrictamente menor que todas las anchuras de las franjas descartadas, con una cota positiva para $j$ fijo. Si la lista es vacía basta cualquier radio positivo. La clase de la fila y la cercanía de las fases garantizan la misma parte en la columna de la marca. Se cumplen así ambas condiciones del teorema con $\delta=\delta_1/2$, contradicción. El número de fases puede cambiar con $n$ dentro de una cota fija, completando con la fase constante.

## Comprobación finita

Con Python 3, `python3 -B verifica_retorno.py` reproduce la [salida racional](verifica_retorno.out) del [verificador](verifica_retorno.py). Se usan las traslaciones en grupos cíclicos pequeños y las etiquetas $g(x,y)=xy+y^2+1$ en el anillo correspondiente. Tras renombrar las letras, la expresión $J_z(x,u)=xu+z(x+u)$ es simétrica. Se comprueba la reciprocidad de los pesos, el término principal de Cauchy, el error de sustituir la frecuencia de la columna y el valor exacto de la masa entrante tras sustituir el tipo por su frecuencia. Se ensayan los núcleos de igualdad y $2^{-d}$ con la distancia cíclica. La masa entrante del segundo núcleo puede superar uno. Para el control del conjunto malo se usa (4), no una cota puntual por uno. La comprobación no incluye los argumentos de límite.
