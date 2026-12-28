# Correlación por marca con un giro obtenido del residuo

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. Se emplean las notaciones, la subsucesión y el límite de [giros residuales](giros_residuales.md).

Para un color $i$ y pesos $w_e$ en sus marcas $e=(x,y)\in M_i$, ponemos $M_i(w)_{xy}=w_e$ en ellas y cero fuera del emparejamiento. Sea

$$
  B=A-W_n=U\Sigma V^t,\quad a_x=n^{-1/2}\Sigma U^t e_x,
  \quad b_y=n^{-1/2}\Sigma V^t e_y,\quad H_i(w)=U^t M_i(w)V.
$$

Las normas de los vectores son a lo sumo uno y sus dos matrices de segundo momento son iguales a $\Sigma^2/n^2$, de norma de operador $o(1)$.

## Resultado

Para todo $\epsilon>0$ fijo hay $c>0$ tal que, dado cualquier $L\ge1$ fijo y cualquier elección de pesos $1\le w_e\le L$, salvo a lo sumo $\epsilon n^2$ marcas se cumple

$$
             \langle a_x,H_i(w)^t b_y\rangle\le -c.               \tag{1}
$$

El número $c$ no depende de $L$. El orden a partir del cual se obtiene la afirmación sí puede depender de $L$. El conjunto excepcional puede cambiar al cambiar los pesos.

Además, para cierto $L=L(\epsilon)$ y ciertos pesos en ese intervalo hay $\eta>0$ tal que, salvo a lo sumo $\epsilon n^2$ marcas,

$$
      \langle a_x,K_i b_y\rangle\ge\eta,\qquad
      K_i=\frac{H_i(w)-H_i(w)^t}{2L}.                             \tag{2}
$$

Cada $K_i$ es una contracción antisimétrica. Lo relevante en (2) es la elección forzada de vectores por la descomposición singular y la construcción explícita del operador a partir del emparejamiento. Si se permite elegir dos listas arbitrarias, la correlación positiva sola carece de fuerza. Bastaría tomar dos bases ortogonales en sumandos disjuntos y emparejar los vectores de cada color con cuartos de vuelta.

## Demostración de (1)

Se puede suponer $0<\epsilon<p$. Vamos a ver que, para todas las marcas salvo a lo sumo $\epsilon n^2/2$,

$$
                  (W_n M_i^t W_n)_{xy}\ge 2cn.                    \tag{3}
$$

Sean $\tau=\epsilon/32$, $b=\epsilon/(8C)$. Se conservan las marcas con $W_n(x,y)\ge\tau$, lo que cuesta a lo sumo $\epsilon n^2/8$ marcas para $n$ suficientemente grande. En efecto la masa de unos sobre $\{W<2\tau\}$ dividida por $n^2$ converge a su integral de $W$ y $W_n\to W$ en $L^1$. Sean $I$ las clases de una partición en $k$ intervalos de filas casi iguales. Se toma $k$ fijo suficientemente grande para que los promedios $F$ de $W_n$ en las clases, por columna, satisfagan

$$
            \sum_{x,y}|W_n(x,y)-F(x,y)|\le \xi n^2,
            \qquad \frac{8\xi(1+1/b)}{\tau}<\frac{\epsilon}{8}.
$$

Agrupar por clase y color las marcas conservadas. Se descartan a lo sumo $Cb n^2$ marcas al suprimir los grupos de tamaño $s<b|I|$. En los restantes, dar peso $1/s$ a cada pareja ordenada de marcas $(x,y),(u,v)$ en el mismo grupo. Por el recuento de [la nota anterior](giros_residuales.md) la suma ponderada de

$$
        |W_n(x,v)-W_n(u,v)|+|W_n(u,y)-W_n(x,y)|
$$

es a lo sumo $2\xi (1+1/b)n^2$. Descartar las marcas cuya primera posición en una pareja ordenada tenga al menos la mitad de sus compañeros con alguna cruz de valor inferior a $\tau/2$ cuesta a lo sumo $8\xi(1+1/b)n^2/\tau$. Cada marca restante tiene al menos $s/2$ compañeros con las dos cruces de valor al menos $\tau/2$. Como $s\ge bn/(2k)$ queda probado (3), por ejemplo con $c=b\tau^2/(32k)$.

En cada marca la identidad exacta es $(A M_i(w)^t A)_{xy}=w_e$. Al expandir $A=W_n+B$ se tiene

$$
  (B M_i(w)^t B)_{xy}=w_e-(W_n M_i(w)^t W_n)_{xy}
                    -(B M_i(w)^t W_n+W_n M_i(w)^t B)_{xy}.
$$

La suma de los valores absolutos de los dos últimos productos sobre $M_i$ es $o_L(n^2)$, uniformemente en $i$ y en sus pesos. En efecto aproximamos $W_n$ por una matriz $F$ de rango fijo $k'$ con $\|W_n-F\|_F\le\zeta n$ y $\|F\|_F\le n$. La suma sobre un emparejamiento de los valores absolutos de cualquier matriz no supera su norma nuclear por dualidad contra el emparejamiento con signos. La norma nuclear de $B M_i(w)^t F$ es a lo sumo $L\|B\|_{op}\sqrt{k'}n=o_{L,k'}(n^2)$ y el resto cuesta a lo sumo $L\|B\|_F\zeta n\le L\zeta n^2$. Se trata igual el otro producto y se hace tender $\zeta$ a cero.

Por $w\ge1$ y la no negatividad de $W_n$ el término cuadrático de $W_n$ es al menos el de (3). Sumando los errores sobre los $m\le Cn$ colores y usando Markov se obtiene (1), pues

$$
         \langle a_x,H_i(w)^t b_y\rangle=n^{-1}(B M_i(w)^t B)_{xy}.
$$

## Elección de pesos para (2)

Aplicamos (1) con $\epsilon/2$. Para cada color sea $G_i$ la matriz, indexada por las marcas de ese color, con entradas

$$
  G_i((x,y),(u,v))=\frac1n (U\Sigma U^t)_{xu}(V\Sigma V^t)_{yv}.
$$

Es semidefinida positiva por el teorema del producto de Schur y

$$
             (G_i w)_{(x,y)}=\langle a_x,H_i(w)b_y\rangle.
$$

Minimizar $w^tG_i w$ en $[1,L]^{|M_i|}$, con $L>1$. En el mínimo, $G_i w$ sólo puede ser negativo en una coordenada con $w_e=L$ y sólo puede ser positivo si $w_e=1$. Por tanto

$$
 (L-1)\sum_{e:(G_i w)_e<0}|(G_i w)_e|
       =(\mathbf1-w)^tG_i w\le \mathbf1^tG_i w\le \mathbf1^tG_i\mathbf1\le |M_i|.
$$

Se han usado la positividad, Cauchy-Schwarz, la minimalidad y $\|H_i(\mathbf1)\|_{op}\le1$. Al elegir $L$ con $2/((L-1)c)<\epsilon/2$, la suma de las marcas con $(G_i w)_e<-c/2$ es inferior a $\epsilon n^2/2$. En las demás marcas que cumplen (1), la diferencia entre ambos productos es al menos $c/2$. Así (2) vale con $\eta=c/(4L)$.

## Alcance

Si se quieren operadores ortogonales, se puede duplicar la dimensión y sustituir $K_i$ por

$$
   \begin{pmatrix} K_i & (I+K_i^2)^{1/2}\\ -(I+K_i^2)^{1/2}&-K_i\end{pmatrix}.
$$

Esta matriz antisimétrica tiene cuadrado $-I$ por conmutación de $K_i$ con la raíz. Los vectores se sitúan en el primer sumando. Se mantiene la cota escalar, sin obtener una igualdad vectorial en las posiciones marcadas. También se mantiene la limitación de [la nota previa](giros_residuales.md). Con $o(n^3)$ infracciones, el término $w_e$ de la expansión cambia por un error de suma $o_L(n^3)$ y el argumento aún se aplica. No se ha eliminado la necesidad de usar la exclusión exacta para refutar el caso general.
