# B-346 · Elegir las etiquetas antes de conocer las clases

Orquestador de Codex, lote 242 del 28 de diciembre de 2026 UTC. Base de reserva `7966edaa1d865144844df60d1740536cc91820d6`, copia `6e6a94e2bcab0867d2a4a48b754ae52b53527642` en `r20/etiquetas_previas`, versiones 143/15/304. Prueba escrita de autor. El objetivo incondicional sobre $1/e$ sigue abierto.

## 1. Preguntas y resultados

Sea $P$ la banda de primos $(n^u,n^v]$ para $1/3<u<v\le1/2$ fijos. Un perfil $D$ elige un resto $z_q$ por cada $q\in P$. Identifico a veces el perfil con su grado $D(x)$ en $I=\{1,\ldots,n\}$. Con media uniforme $E$ pongo
$$
 g_D=(D-1)_+,\qquad w_D=E g_D,\quad w_*=\min_D w_D,\quad
 L=\lceil\log_2 n\rceil,\qquad \gamma=(3v-1)/2.
$$
¿Puede una misma lista de primos servir para todos los perfiles? Hay dos sentidos de «servir». Por **lectura** entiendo dar al algoritmo los restos verdaderos en esos primos. Por **representación** entiendo permitirle otros restos, coherentes en las repeticiones. La secuencia de primos se denomina muestra de etiquetas y, al equiparla con los restos, palabra.

1. **Lectura de un perfil previo.** Entrenando con pares de muestras sucesivas se puede recuperar un perfil $B$ con $w_B\le (39/25)w_D+o(1)$ con probabilidad de fallo $\le\exp(-c n^\gamma\log n)$, para una constante $c>0$. Se usan $O(n^\gamma L^3)$ etiquetas independientes con probabilidad proporcional a $1/q$. La garantía admite alteraciones de una fracción decreciente de los datos por un adversario que ve cada pareja de muestras completa y todo el pasado. Hay versiones que controlan la distancia entre los excesos o usan el certificado aditivo de [B-199](../comun_precio/informe.md). Véanse (1), (12) y (13).
2. **Representación simultánea.** Con la misma cota de tamaño y salvo probabilidad $\le\exp(-c' n^\gamma\log n)$, se pueden fijar las etiquetas **una sola vez**. Para cada perfil $D$ hay una palabra en ellas que da una familia $C$ de una clase por primo con
$$
             w_C+\|g_C-g_D\|_2^2+w_{C\cup D}\ll_{u,v} w_D+L^{-1}.
$$
La unión cuenta una sola vez cada clase distinta. También hay listas calculables de masa total a lo sumo uno. Si se fija una tolerancia $w_0=o(1)$, para todo $D$ con $w_D\le w_0$ existe una palabra cuyas listas omiten masa verdadera $O_{u,v}(\sqrt{w_0+1/L})$ y tienen pérdida conjunta del mismo orden. La palabra puede depender de $D$, las etiquetas no. Se puede hacer que la palabra sea una lectura literal de un perfil que solo difiere de $D$ en masa $O(n^{\gamma-u}L^3)$.
3. **Límite de la lectura simultánea.** Si hubiera perfiles de pérdida $o(1)$ en una sucesión infinita, ninguna muestra previa en primos de masa $o(1)$ podría servir, con las respuestas literales, para producir listas de masa acotada que retuvieran casi todas las clases de cada uno de esos perfiles y de todos los demás de pérdida $o(1)$. Vale también para consultas deterministas adaptativas con el mismo límite de masa a lo largo de cada camino. La dificultad se manifiesta ya con traslaciones enteras acotadas.
4. **Consecuencia para el #688.** Para $1/e<u<v$ basta dar un mínimo de pérdida de las salidas separado de cero sobre muestras de etiquetas de probabilidad $\exp(-o(n^\gamma\log n))$. Para $(u,v]=(0.36,0.48]$ hay una regla para la que bastaría el mínimo $0.031542$ en tales muestras. En ambos casos se pide el mínimo sobre **todas** las maneras coherentes de rellenar los restos de la muestra. La posibilidad de usar sucesos raros no aporta la cota sobre el mínimo.

### 1.1. Punto de partida y prueba adversa

La potencia $\gamma$ de las muestras dobles y la recuperación con pérdidas lineales ya aparecen en [B-190 §§3–7](../recuperacion/informe.md), [B-197](../penalizacion/informe.md) y B-199. Los menús al estrechar la franja proceden también de [B-102](../distancia/informe.md). [B-203](../etapas_potencia/alcance.md) busca error aditivo con otro coste de descripción. [B-189](../soporte_critico/alcance.md) ya plantea sucesos raros para un máximo diferente, en soportes de ternas elegidos con otra ley. Aquí se estudian salidas que son perfiles enteros sobre la banda completa.

En [B-345](../semilla_global/informe.md) hay una actualización con pesos multiplicativos y una cota en esperanza, sin necesidad de conocer la pérdida. Intenté pasar de la esperanza a una estimación simultánea. La consulta en una clase sola puede tener un salto enorme al cambiar un dato, y una estimación simultánea que exigiera leer siempre los restos originales se puede refutar mediante el ensayo del §8. La solución parcial consiste en comparar **una suma de logaritmos** con pagos auxiliares que dividen por el grado verdadero solo en la prueba. Se controla el cambio de la suma por dato, aunque coincidan todos los primos en un mismo sitio. La concentración se usa una segunda vez en un repertorio de perfiles generado con una banda más corta. Para que el criterio de aplicación mejore, hay que conservar la potencia de etiquetas y la pérdida lineal a la vez que se reduce la probabilidad de fallo.

## 2. Algoritmo con dos muestras por ronda

La prueba finita vale para cualquier conjunto no vacío $P$ con $n^{1/3}<\min P\le Q=\max P\le\sqrt n$ y $s=\sum_{q\in P}1/q\le1$. Pongo $N=|P|$, $U=N^2/n$, $X_{q,b}=1_{x\equiv b\bmod q}$ y $X_q=X_{q,z_q}$. Sean
$$
 0<\rho\le1/8,\quad m=\left\lceil\sqrt{Q^3/n}\right\rceil,\qquad
 T=\left\lceil L/\rho^2\right\rceil .
$$
En cada una de las $T$ rondas se sortean dos listas de $m$ primos, de manera independiente y con reposición, con ley $1/(sq)$. De inicio los datos de cada primo son su etiqueta y su clase verdadera. Se permiten sustituciones de datos de la ronda por otros pares válidos de etiqueta y clase. La estrategia de sustitución puede depender de $D$, de ambas listas de la ronda y de las anteriores, y de azar independiente de las listas futuras. Sea $\tau$ la fracción efectivamente sustituida entre los $2mT$ datos, incluso aleatoria. Las repeticiones alteradas pueden ser incoherentes. Para cada perfil y estrategia fijados de antemano se probará, salvo probabilidad a lo sumo
$$
                      \exp(-mT\rho^2/324),                              \tag{1}
$$
una cota con término aditivo $70\rho+20\tau+O(U)$. No se unen las excepciones de todas las estrategias a posteriori.

### 2.1. Parámetros

Para cada variante se usan una sucesión no creciente $0\le k_d\le 1/d$ para $d\ge2$, incrementos $0\le h_b\le1$ con $h_0=h_1=0$ y un número $0\le\lambda\le1$.

| Variante | $k_d$ | $h_b$ para $b\ge 1$ | $\lambda$ |
|---|---|---|---|
| A, estimar el exceso | $1/d$ | $0$ | $0$ |
| B, factor $39/25$ | [B-197 §2](../penalizacion/informe.md#2-la-desigualdad-de-tres-enteros) | $1-1/b$ salvo $h_3=67/100$ | $0$ |
| C, coste aditivo | [B-199 §4](../comun_precio/informe.md#4-certificado-aditivo-mediante-la-ley-producto) | $1-1/b$ | $4s/45$ |

En B, $k_d=1/(2d)$ para $d=2,3$ y $k_d=1/(2(d-1))-1/(d-1)^3$ para $d\ge4$. En C, $k_d=(d/2-a_d)/(d(d-1))$ con $a_2,\ldots,a_5=2/3,1/2,53/100,7/25$, $a_d=1/5$ en $6\le d\le10$ y cero desde once. Son las pendientes de los certificados indicados. La monotonía se comprueba por los cuatro primeros valores y las fórmulas restantes. Para B, $1/(2j)-1/j^3$ decrece desde $j=3$. Para C, $k_{10}=4/75>1/20=k_{11}$. Pongo $a(y)=k_{2+\lfloor y\rfloor}$ para $y\ge0$. En particular $0\le y a(y)\le1$.

### 2.2. Actualización

Cada clase de cada primo tiene peso inicial uno. Al principio de cada ronda se normalizan los pesos por primo y se obtienen probabilidades $z_{q,b}'$. La prima distingue estas probabilidades de los restos verdaderos $z_q$. En esa ronda $B$ denota el perfil de ley producto con probabilidades $z'$, y $\mathbb E_z$ la esperanza en él. Escribo $f_q(x)=z'_{q,x\bmod q}$.

Denoto por $\overline{\phantom{A}\cdot\phantom{A}}$ la media en las $m^2$ parejas de índices $\iota$ cruzando las listas recibidas. Para cada pareja de datos $(p,b_p),(r,b_r)$ de las listas defino
$$
 F_\iota=s^2pr\,1_{p\ne r}X_{p,b_p}X_{r,b_r},\qquad
 P_\iota=P\setminus\{p,r\},\qquad y_\iota=\sum_{q\in P_\iota} f_q .
$$
Se tiene $E F_\iota\le2$ por el resto chino, aun para clases modificadas. El pago, el precio y su recorte racional son
$$
 \begin{split}
 A_{q,b}&=q\,\overline{1_{q\in P_\iota} E[F_\iota X_{q,b}a(y_\iota)]},\\
 C_{q,b}&=q E[X_{q,b}\mathbb E_z h_{1+B_{-q}}]+\lambda z'_{q,b},
 \qquad \widehat C_{q,b}=\rho\lfloor C_{q,b}/\rho\rfloor .
 \end{split}                                                            \tag{2}
$$
Aquí $B_{-q}$ es el grado sin el primo $q$. Se multiplican todos los pesos anteriores por
$$
                    1+\rho(A_{q,b}-\widehat C_{q,b}).
$$
Como $q E X_{q,b}\le 1+q/n\le2$, el precio pertenece a $[0,3]$ y el factor es positivo. Las probabilidades anteriores a la ronda se usan en todos los pagos. No hay división por el grado real en el algoritmo.

En las variantes B y C se puede devolver un perfil con pérdida a lo sumo la media de $\mathbb E_z w_B$ en las rondas. Se elige una ronda que minimice esa esperanza y se fijan las clases por orden creciente de los primos sin subir la esperanza condicional. Para el siguiente primo $q$ el incremento al usar $b$ es $E[X_{q,b}(1-\prod_{p\ne q}(1-f_p))]$, con los valores ya fijados donde corresponda. En A se conserva también la media de $\mathbb E_z g_B$ para el §6. Todos los empates se resuelven por el índice o resto menor.

Para $\rho$ racional, el coste por palabra es polinómico en $n,1/\rho$ y en la longitud binaria de $\rho$. Se pueden recorrer todos los sitios. Los coeficientes de $\prod_{p\ne q}(1-f_p+f_p Z)$ dan la ley requerida en (2). Cada incremento tiene denominador controlado sin acumular los de esas evaluaciones. En efecto $\widehat C$ es múltiplo de $\rho$ y $a(y)$ usa una tabla de $N+1$ racionales de longitud polinómica. Para $A$ basta el producto de sus denominadores, el cuadrado de un denominador de $s$ y $nm^2$. Los pesos sin normalizar son productos de $T$ factores con estos límites. Las normalizaciones y el cálculo de las leyes producto se hacen por sumas y productos de un número polinómico de estos racionales. El procedimiento completo no presupone que se pueda enumerar en tiempo polinómico el conjunto de palabras.

## 3. Comparación con los datos anteriores a toda sustitución

Fijo el pasado de una ronda. En este apartado y en el §4, salvo indicación contraria, $F_\iota,P_\iota,y_\iota$ se calculan con las listas **originales** de la ronda, aunque el estado $z'$ ya incorpore los cambios de las rondas pasadas. Uso $\mathbb E_t$ para la esperanza de las dos listas originales condicionada en el pasado. Introduzco
$$
 B_q^*=q\,\overline{1_{q\in P_\iota} E[F_\iota X_q
                   \min(a(y_\iota),2/D)]},\qquad
 P^*=\overline{E[F_\iota y_\iota a(y_\iota)]}.                           \tag{3}
$$
La mínima se define como cero si $D<2$, donde $F_\iota=0$. Se está acotando el pago de una clase verdadera en una ronda sin cambios. La suma de los pagos de predicción con pesos $z'_{q,b}/q$ sería exactamente $P^*$. Por pareja, antes de promediar, la contribución a $P^*$ está entre cero y dos. La contribución total a $\sum_q B_q^*/q$ está entre cero y cuatro porque los sitios de una pareja de primos distintos tienen $D-2$ aciertos disponibles y
$$
          E[F_\iota (D-2)\min(a(y_\iota),2/D)]\le 2E F_\iota\le4.        \tag{4}
$$
Aunque un solo primo tenga un pago enorme, esta suma está acotada.

### 3.1. Segundo momento de un pago

Sea $H_q(p,r)$ el sumando de $B_q^*$ antes de promediar las $m^2$ parejas. Es cero si se repite alguna etiqueta de la terna. En los demás casos se tiene
$$
 0\le H_q\le 2Q^3/n\le2m^2,\qquad
 \mathbb E_r H_q(p,r)\le 2s q p\,E[X_q X_p]\le4\quad (p\ne q).
$$
La primera desigualdad usa que una terna se encuentra a lo sumo en un sitio de $I$. Para la segunda, cada $r$ aporta con probabilidad $1/(sr)$. Al cancelarla, la suma de $X_r$ en los sitios de $X_qX_p$ vale $D-2$ y basta el término $2/D$. Lo mismo sucede al fijar $r$. Escribo $\alpha=\mathbb E_t B_q^*\le4$. Dos parejas sin índice común son independientes. Con un índice común el producto tiene esperanza a lo sumo $4\alpha$ al condicionar en ese índice, y para una misma pareja es a lo sumo $2m^2\alpha$. Así
$$
               \mathbb E_t(B_q^*)^2\le\alpha^2+8\alpha/m+2\alpha\le56. \tag{5}
$$
Este argumento distingue índices y valores. Dos sorteos distintos pueden dar el mismo primo.

### 3.2. Logaritmo y presupuesto de cambios

Defino $l_c(b)=\rho^{-1}\log(1+\rho(b-c))$ en $b\ge0$, $0\le c\le3$. Es creciente y de constante de Lipschitz menor que dos. Como $\log(1+x)\ge x-x^2$ para $x\ge-3/8$, se tiene
$$
 l_c(b)\ge b-c-\rho(b-c)^2 .
$$
La desigualdad se comprueba por la derivada $x(1+2x)/(1+x)$ de la diferencia. Sea
$$
 Z_t=\sum_q\frac{l_{\widehat C_{q,z_q}}(B_q^*)}{q}
                -P^*+\sum_{q,b}\frac{z'_{q,b}\widehat C_{q,b}}q .
$$
De (5), $\mathbb E_t(B_q^*-\widehat C_{q,z_q})^2\le56+9$. Quitar el redondeo en la parte negativa de $l$ solo baja la cota, y en la suma ponderada final se pierde a lo sumo $\rho s$. Queda
$$
 \mathbb E_t Z_t\ \ge\
 \mathbb E_t\left[\sum_q B_q^*/q-P^*\right]+
          \sum_{q,b}z'_{q,b} C_{q,b}/q-\sum_q C_{q,z_q}/q-66\rho .      \tag{6}
$$

Si se cambian $r_t$ datos de la ronda, se tocan a lo sumo $m r_t$ parejas. Las demás contribuciones a $A_{q,z_q}$ de (2) dominan las correspondientes de $B_q^*$. Por monotonía, Lipschitz y (4), al usar los pagos recibidos en la suma de logaritmos se baja a lo sumo $8r_t/m$. En el término de predicción, pasar a las parejas recibidas aumenta $P^*$ a lo sumo $2r_t/m$. Los precios ya estaban fijados. La suma en $t$ de los logaritmos de la clase verdadera de cada primo está acotada por el logaritmo de la suma de los pesos de ese primo al final. Esta última suma es
$$
 q\prod_{t=1}^T\left(1+\rho\sum_b z'_{q,b,t}
                           (A_{q,b,t}-\widehat C_{q,b,t})\right)
$$
con los pagos efectivamente recibidos. Usando $\log(1+x)\le x$ en cada factor y sumando con peso $1/(\rho q)$, se obtiene en **cada** realización
$$
 \frac1T\sum_t Z_t
 \le \frac{\sum_q(\log q)/q}{\rho T}+\frac{10}{mT}\sum_t r_t
 \le \rho+20\tau.                                                       \tag{7}
$$

### 3.3. Probabilidad de fallo

Cambiar un dato original sin variar el estado de entrada mueve $Z_t$ en valor absoluto a lo sumo $18/m$. En efecto (4) permite retirar y reponer las $m$ parejas afectadas con coste total a lo sumo $16/m$ en los logaritmos. El término $P^*$ cambia a lo sumo $2/m$. Se consideran solo las listas originales en $Z_t$. No se requiere que la estrategia de sustitución varíe poco.

Revelo las $2m$ entradas de la ronda una a una. Los incrementos de la esperanza condicional de $Z_t$ tienen media condicional cero y recorrido de longitud a lo sumo $18/m$, por independencia de los restantes datos y la cota de cambios. Una variable centrada de recorrido $a$ tiene logaritmo de su momento exponencial a parámetro $h$ a lo sumo $h^2 a^2/8$. La segunda derivada es una varianza bajo otra ley en el mismo intervalo, acotada por $a^2/4$ tomando como centro el punto medio. Se aplica dos veces el teorema fundamental del cálculo desde cero. Por tanto
$$
 \mathbb E_t\exp[h(\mathbb E_t Z_t-Z_t)]\le \exp(81h^2/m).
$$
Iterar sobre las rondas mediante condicionamiento y aplicar Markov con $h=m\rho/162$ da
$$
 \Pr\left\{\frac1T\sum_t(\mathbb E_t Z_t-Z_t)>\rho\right\}
          \le \exp(-mT\rho^2/324).
$$
La predicción puede haber cambiado mucho por las rondas previas. En el condicionamiento se usa solamente que el siguiente par de listas conserva su ley. Una estrategia que conozca los datos futuros no está cubierta por esta prueba.

## 4. Desigualdad común de las tres variantes

En un sitio de grado verdadero $d\ge2$ y para cualquier $y\ge0$ vale
$$
 (d-2)\min(a(y),2/d)-y a(y)\ge(d-2-y)k_d .                               \tag{8}
$$
Si no actúa el recorte, usar monotonía de $k$ a cada lado de $y=d-2$. Si $a(y)>2/d$, se tiene $d>2(2+\lfloor y\rfloor)$, y por ello
$$
 (d-2)(2/d-k_d)\ \ge\ 1-2/d\
 >\ 1-\frac1{2+\lfloor y\rfloor}\ \ge\ y a(y)\ \ge\ y(a(y)-k_d).
$$
Esta desigualdad es el motivo por el que se puede usar (4) sin perder el término lineal.

Escribo $d=D(x)$, $b=B(x)$, $c=\sum_q X_q(x) X^B_q(x)$, donde $X^B_q$ es la indicadora elegida por $B$ en $q$. La letra $b$ denota aquí el grado completo. Pongo
$$
 V=\sum_{q,j}(z'_{q,j})^2/q,\qquad t_0=\sum_q z'_{q,z_q}/q .
$$
Al promediar en dos etiquetas originales se cancela $s^2pr$ y se suman todas las parejas ordenadas de aciertos distintos del sitio. En cada pareja se aplica (8) con $y=y_\iota$. La suma de los $y_\iota$ en el sitio, para $d\ge2$, es la esperanza bajo $z'$ de $d(d-1)b-2(d-1)c$. Para cada acierto común se excluyen las $2(d-1)$ parejas que lo tocan. Así
$$
 \mathbb E_t\left[\sum_q B_q^*/q-P^*\right]\ge
 E\mathbb E_z\,g(d)k_d[d(d-2-b)+2c],
 \qquad g(j)=(j-1)_+ .
$$
Se adopta $k_0=k_1=0$. La diferencia de precios de (6) es exactamente
$$
 E\mathbb E_z[(b-c)h_b-(d-c)h_{b+1}]+\lambda(V-t_0).
$$
En efecto los $c$ aciertos comunes descuentan el mismo incremento en ambos lados. En los $b-c$ aciertos solo de $B$ se quita un acierto con incremento $h_b$, y en los $d-c$ solo de $D$ se añade con incremento $h_{b+1}$. Para aplicar la fórmula de (2) la clase de $B$ que se sustituye es independiente de las demás.

Denoto por $\operatorname{av}$ la media de las $T$ rondas. De (6), (7) y §3.3, fuera del fallo (1), con $\epsilon=70\rho+20\tau$,
$$
 \operatorname{av}\left(E\mathbb E_z
 \{g(d)k_d[d(d-2-b)+2c]+(b-c)h_b-(d-c)h_{b+1}\}
                    +\lambda(V-t_0)\right)\le\epsilon .                  \tag{9}
$$
Los términos proporcionales a $\rho$ suman a lo sumo $68\rho$. He redondeado la cota hacia arriba. La desigualdad es de media y no afirma que el estado de la última ronda sea bueno.

## 5. Qué se obtiene de la desigualdad común

### 5.1. Distancia en A

Dos clases de primos distintos se cortan en $n/(pq)$ sitios con error a lo sumo uno. Por tanto, para cualquier perfil $B$, con $S_2=\sum_{p\ne q}1/(pq)$,
$$
      |w_B+\|g_B\|_2^2-S_2|\le U,\qquad
      |E(db-c)-S_2|\le U.                                               \tag{10}
$$
La primera fórmula usa $g_B^2+g_B=B(B-1)$. La segunda quita todos los pares con la misma etiqueta, incluso cuando las clases son iguales. En A, omitiendo el término positivo con $c$, el integrando de (9) es al menos
$$
 g(d)(d-2-b)\ \ge\ g(d)^2-g(d)g(b)-2g(d).
$$
El producto escalar da $\|g_D\|_2^2-\langle g_D,g_B\rangle=(\|g_D-g_B\|_2^2+\|g_D\|_2^2-\|g_B\|_2^2)/2$. Por (9) y (10),
$$
 \boxed{\quad\operatorname{av}\mathbb E_z
       \big[w_B+\|g_B-g_D\|_2^2\big]\le5w_D+2\epsilon+2U .\quad}        \tag{11}
$$
En particular $\Psi=\operatorname{av}\mathbb E_z g_B$ es calculable y no negativa, $E\Psi=\operatorname{av}\mathbb E_z w_B$ y $\|\Psi-g_D\|_2^2$ no excede el término medio de distancia en (11).

### 5.2. Precio B

Para B y C uso la expresión
$$
 J_{k,h}=g(d)k_d[d(d-2-b)+2c]+(b-c)h_b-(d-c)h_{b+1}
                               +(db-c-d(d-1))/2 .
$$
Por (10), añadir el último término a (9) cuesta a lo sumo $U$. En B, el lema (2) de [B-197](../penalizacion/informe.md) dice $J_{k,h}\ge g(b)-(39/25)g(d)$ para enteros $d,b\ge0$, $0\le c\le\min(d,b)$. Se usan exactamente sus incrementos y pendientes, incluso para $b=3$. La [precisión de su dictamen](../../reviews/penalizacion/precision.md) da holgura cero en $(1,2,1)$. Por §2.2 la salida cumple
$$
 \boxed{\qquad w_{\rm sal}\le (39/25)w_D+\epsilon+U.\qquad}               \tag{12}
$$

### 5.3. Precio C

Uso aquí el certificado puntual y la cota para ley producto de [B-199 §§4.1–4.4](../comun_precio/informe.md), de acuerdo con su [alcance](../comun_precio/alcance.md). Es importante que la comparación (9) sea válida **antes** de redondear las clases. Pongo
$$
 M=4/45,\quad (K_1,A_1)=(4/3,1/18),\qquad (K_2,A_2)=(787/600,33/500).
$$
Explico la aplicación a una ronda. Para $x_0=d-c$, $v_0=\sum_q f_q^2$, cualquiera de los dos pares da
$$
 \mathbb E_z[J_{k,h}+K_i g(d)-g(b)+A_i x_0(x_0-1)]
                 \ge M g(d)(1-v_0)_+ .
$$
El certificado (5) y §4.4 de B-199 se aplican para todos los grados enteros y toda coincidencia admisible, con las pendientes C. Usan los términos $T_j(b)=(b-j)(b-j-1)/((b+1)(j+1)(j+2))$. En el paso a su (7) la generatriz de la suma de Bernoulli independientes de parámetros $f_q$ da $\mathbb E_z T_j(b)\ge (j-v_0)/((j+1)^2(j+2))$, además de no negatividad. La independencia es condicional en el estado de la ronda. No se aplica esa desigualdad directamente a la mezcla de rondas.

Se cumple $E[g(d)v_0]\le sV+U$ pues $g(d)\le d-X_q$ y $E[X_{q,j}(d-X_q)]\le s/q+N/n$. Por independencia de clases en $B$, $E\mathbb E_z[x_0(x_0-1)]\le (s-t_0)^2+U$, contando pares de etiquetas verdaderas cuya clase no se repite en $B$. Además $t_0^2\le sV$. Al sumar $\lambda(V-t_0)=Ms(V-t_0)$, los términos que contribuyen a la minoración son al menos $M\max(w_D,t_0^2)-Ms t_0-MU$. Luego, **en cada ronda** y con el par $i$ que convenga,
$$
 \mathbb E_z w_B-E\mathbb E_z J_{k,h}-\lambda(V-t_0)
 \le K_i w_D+A_i(s-t_0)^2+Ms t_0-M\max(w_D,t_0^2)+(A_i+M)U.
$$
Si $w_D\le w_0$ y $2s/5\le\sqrt{w_0}\le s$, el lado derecho sin el error es creciente en $w_D$ a $t_0$ fijo. Para $t_0\le2s/5$ se usa $i=1$ y $2-M/A_1=2/5$. Para $t_0\ge2s/5$ se usa $i=2$. Con $w_D$ sustituido por $w_0$, la derivada antes de $\sqrt{w_0}$ es $Ms-2A_2(s-t_0)>0$ en ese tramo, y después es $(M-2A_2)s+2(A_2-M)t_0<0$. Por tanto (9) da
$$
 \begin{split}
 w_{\rm sal}&\le F(s,w_0)+\epsilon+(1+A_2+M)U,\\
 F(s,w_0)&=\max\{(K_1-M)w_0+A_1s^2,\quad
       (K_2-M)w_0+A_2(s-\sqrt{w_0})^2+Ms\sqrt{w_0}\}.
 \end{split}                                                            \tag{13}
$$
El estado y la regla de decisión son los mismos para los dos precios auxiliares. La elección de $i$ solo se hace en la prueba. Se evita sustituir un $t_0$ medio en una potencia no lineal.

### 5.4. Cambios realizados después de ver la muestra completa

Para $1/L\le\rho\le1/8$ y $n$ grande, (11), (12) y (13) admiten incluso una garantía simultánea frente a todas las sustituciones de hasta $\lfloor m/5000\rfloor$ datos completos, incluyendo sus etiquetas. Para ello se fija de antemano un guion de índices y pares sustitutos. Esta estrategia es admisible en §2, conservando el término $20\tau$. El número de guiones es a lo sumo
$$
        (1+2mT\textstyle\sum_{q\in P} q)^{\lfloor m/5000\rfloor}
                          \le \exp(4mL/5000)
$$
por $m\le 1+n^{1/4}$, $T\le L^3+1$ y $\sum_q q\le n$. Se permiten símbolos vacíos de relleno. Unir las excepciones de (1) cuesta, **por variante y perfil**, probabilidad a lo sumo $\exp(-mL/500)$, pues $1/324-4/5000>1/500$. Ahora se puede elegir el guion tras observar todo. El argumento de §2 solo sin esta unión no lo permitiría.

## 6. Puntuaciones y listas desde una banda parcial

Vuelvo a $P=(n^u,n^v]\cap\mathbb P$ con exponentes fijos como en §1. Sea $A=(n^u,n^\alpha]\cap\mathbb P$, $u<\alpha\le v$, $t=\sum_A1/q$, $r=s/t$. Se permite $A=P$. Pongo $\rho=1/L$ y considero $n$ suficientemente grande. Se tiene $s=\log(v/u)+O(1/L)$, $t=\log(\alpha/u)+O(1/L)$ y $N\ll Q/L$. Basta la estimación de Mertens por sumación parcial y la de Chebyshev, como en [B-199 §6](../comun_precio/informe.md). Para la cota $Q\asymp n^v$ basta el postulado de Bertrand. Así $s<1$, $t$ está separado de cero y
$$
      R=N^2/n+\sum_P q^{-2}=O(L^{-2}),\qquad Q N/n=O(1/L).
$$
Las constantes implícitas pueden depender de los tres exponentes. No se estrecha una banda con constantes uniformes al tender su anchura a cero.

### 6.1. De un promedio a una clase por primo

Entreno con la variante A restringida a $A$. Sean $D$ un perfil en $P$, $D_A$ su restricción y $B$ el perfil de ley producto sobre $A$ en cada ronda. Supongo que se ha cumplido (11) para $D_A$, con $\tau=O(1/L)$. Escribo
$$
       h=w_D+1/L,\qquad \Phi=r\,\operatorname{av}\mathbb E_z g_B.
$$
Al ampliar la banda se conserva una aproximación cuadrática. En efecto $E[D_A g_D]=E[D_A(D-1)]\ge ts-R$ y $E[1_{D_A>0}g_D]\le w_D$. Por (10) se deduce
$$
 \|g_D-r g_{D_A}\|_2^2\le 2r w_D+(1+r)^2R .
$$
Por $w_{D_A}\le w_D$ y (11), con $G=r g_B$,
$$
 \operatorname{av}\mathbb E_z\|G-g_D\|_2^2\ll h,\qquad E\Phi\ll h .
$$
La media de $\|G\|_2^2$ está entre $s^2-O(h)$ y $s^2+O(R)$ por (10) y (11). Restar la varianza para obtener $\|\Phi\|_2^2$ cuesta a lo sumo la media de $\|G-g_D\|_2^2$. De modo que
$$
 s^2-O(h)\le\|\Phi\|_2^2\le s^2+O(R),\quad
 \|\Phi-g_D\|_2^2\ll h,\qquad \langle\Phi,g_D\rangle\ge s^2-O(h).         \tag{14}
$$

Para cada clase pongo $\beta_{q,b}=q E[X_{q,b}\Phi]$. Para un perfil cualquiera $C$ escribo $\Delta_C=\sum_{q\in P}(s-\beta_{q,C_q})_+/q$. La cota por clase $g_B\le\sum_{p\in A,\ p\ne q} X^B_p$ vale incluso si se consulta en $q$ una clase distinta. Por el resto chino,
$$
 \beta_{q,b}\le s+r Q N/n,\qquad
 \Delta_D\le s^2-\langle \Phi,D\rangle +s r Q N/n\ll h.
$$
Elijo $C$ maximizando $\beta$ por separado en cada primo, luego $\Delta_C\le\Delta_D$. Para toda elección con $\Delta_C\ll h$ se tiene
$$
 \begin{split}
 w_C+\|g_C-\Phi\|_2^2
 &= E[C(C-1)]+\|\Phi\|_2^2-2\langle \Phi,C\rangle
                               +2\langle \Phi,1_{C>0}\rangle\\
 &\le 2\Delta_C+O(R)+2E\Phi\ll h.
 \end{split}                                                            \tag{15}
$$
Aplicando (14) queda $w_C+\|g_C-g_D\|_2^2\ll h$.

Para comparar la unión de dos perfiles cualesquiera $C,D$ con coincidencia activa $c(x)$ hay una identidad exacta
$$
 CD-c-g_C g_D= 1_{\{CD>0\}}(C+D-c-1).
$$
En efecto si ambos grados son positivos se desarrolla $(C-1)(D-1)$. Fuera de la intersección basta pagar la pérdida de cada perfil por separado. De (10) resulta
$$
 w_{C\cup D}\le \frac32(w_C+w_D)+\frac12\|g_C-g_D\|_2^2+2U.              \tag{16}
$$
En sentido inverso la media del lado izquierdo de la identidad no supera $w_{C\cup D}$, de donde $\|g_C-g_D\|_2^2\le2w_{C\cup D}+4U$. Esto permite juntar dos aproximaciones sin suponer que $C$ y $D$ elijan los mismos restos en muchos primos. Compárese con [B-102 §3](../distancia/informe.md).

### 6.2. Listas de masa uno y pérdidas de toda la lista

Fijo $w_0=o(1)$ con $w_D\le w_0$ y pongo $h_0=w_0+1/L$, $\theta=\sqrt{h_0}$. Si el parámetro es racional se puede comparar con $\theta$ por cuadrados. Las listas no incluyen los primos de $P$ mayores que $\sqrt n/L$. Su masa es $O(\log L/L)=O(\theta)$ por Mertens. Para los primos restantes tomo la clase preferente que maximiza $\beta$ y luego las demás con $\beta\ge s-\theta$, incorporándolas en orden decreciente de puntuación hasta agotar los candidatos o hasta la primera que haría exceder masa uno, sin incluirla. Las preferentes caben pues $s<1$.

Sea $\mathcal B$ cualquier familia de clases distintas de los primos retenidos. Escribo $b_0=\sum_{\mathcal B}1/q\le2$, $\Delta_{\mathcal B}=\sum_{\mathcal B}(s-\beta_{q,b})_+/q$ y $V_0$ para el grado conjunto. Hay a lo sumo $2\sqrt n/L$ clases. Entre distintas clases de un mismo primo no hay intersecciones. Por eso
$$
 EV_0=b_0+O(1/(\sqrt n L)),\qquad E[V_0(V_0-1)]\le b_0^2+4/L^2 .
$$
La cota $E[V_0\Phi]\ge b_0s-\Delta_{\mathcal B}$, (14) y Cauchy sobre la covarianza dan, si $b_0\ge1$,
$$
            s(b_0-\sqrt{b_0})\le\Delta_{\mathcal B}+O(h_0).
$$
Para todo $b_0\le 2$ resulta $b_0\le1+O(\Delta_{\mathcal B}+h_0)$. Además el cálculo de (15), sustituyendo $\Phi$ por $(b_0/s)\Phi$, da
$$
 E(V_0-1)_+ +\|g(V_0)-(b_0/s)\Phi\|_2^2\ll \Delta_{\mathcal B}+h_0 .       \tag{17}
$$

La lista final tiene coste de déficit a lo sumo $\Delta_D+\theta=O(\theta)$. Por (17) su pérdida es $O(\theta)$. Las clases verdaderas de puntuación inferior al umbral pesan a lo sumo $\Delta_D/\theta=O(\theta)$. Si se omitió otra clase verdadera de los primos retenidos, la masa de las listas es mayor que $1-n^{-u}$. Agrego a la familia de listas todas esas omisiones de puntuación alta para la prueba. La masa combinada no supera $1+s\le2$ y su déficit es $O(\theta)$. Por la cota anterior a (17) su masa no supera $1+O(\theta)$, así que las omisiones añadidas pesan $O(\theta)$ también. Se prueba el coste de todas las omisiones. La pérdida de incluir todas las clases verdaderas en la unión de listas sigue siendo $O(\theta)$ por el número de incidencias añadidas, incluido el redondeo $N/n$.

## 7. Una muestra de etiquetas para todos los perfiles

En este apartado $m$ corresponde a $P$, $T=L^3$, y se usa la variante A. Fijo $\alpha=(u+v)/2$ para una primera descripción en la banda menor $A$. El tamaño por lado $m_A$ es $O(n^{(3\alpha-1)/2})$. Considero la colección finita $\mathcal D_n$ de todas las salidas preferentes en $P$ del §6.1 a partir de palabras coherentes en $A$. Una entrada tiene a lo sumo $\sum_{q\in A}q\le n$ posibilidades. Por tanto
$$
     \log|\mathcal D_n|\le 2m_A L^3\log n=o(mL).
$$
Para cada $D$ en $P$ existe $D'\in\mathcal D_n$ con
$$
             w_{D'}+\|g_{D'}-g_D\|_2^2\ll w_D+L^{-1}.                    \tag{18}
$$
Basta tomar una palabra de la banda menor, leída en $D$, para la que se cumpla (11). Existe por (1) y se aplica §6.1. No se necesita saber reconocer esa palabra a partir de las etiquetas solas.

Ahora sorteo **una** muestra $\omega$ de $2mT$ etiquetas en $P$. Para cada $D'$ de la colección, aplico §5.4 a las respuestas literales de $D'$ sobre esa muestra. Salvo probabilidad a lo sumo
$$
              |\mathcal D_n|\,\exp(-mL/500)\le\exp(-mL/600)              \tag{19}
$$
para $n$ grande, vale (11) para todos esos $D'$ a la vez, incluso con los cambios de §5.4. No he unido las excepciones sobre todos los perfiles de $P$. Para un $D$ cualquiera uso (18) y relleno la muestra común con las clases de su representante $D'$. Entonces, para la ley producto de las rondas en $P$,
$$
 \operatorname{av}\mathbb E_z[w_B+\|g_B-g_D\|_2^2]
 \le 2\operatorname{av}\mathbb E_z[w_B+\|g_B-g_{D'}\|_2^2]
                +2\|g_D-g_{D'}\|_2^2\ll w_D+1/L .
$$
En el caso de cambios permitidos por §5.4 se usa $20\tau=O(L^{-3})$. El resto del §6 se aplica con $A=P$, $r=1$, ya con el término de comparación $D$. Demuestra las garantías simultáneas de §1. Una misma salida preferente representa a todos los $D$ que admiten ese $D'$ con la constante de (18). La construcción es polinómica por palabra, sin afirmar un procedimiento polinómico para hallar el representante.

La elección coherente sin cambios del §5.4 se obtiene también como respuesta literal del perfil $D''$ que usa las clases de $D'$ solo en los primos de $\omega$ y las de $D$ en los demás. Sus clases diferentes de las de $D$ tienen masa $\le 2mT n^{-u}$, y $|w_{D''}-w_D|\le2mT(n^{-u}+1/n)$. Esto tiende a cero porque $\gamma\le 1/4<u$. No se asegura que $D''$ preserve una cobertura fuera del contexto de la pérdida en $P$.

## 8. Por qué hay que distinguir las respuestas originales

Hay una separación más fuerte que la de listas de masa acotada. Supóngase que, a lo largo de una sucesión infinita de tamaños, existen perfiles $D$ con $w_D=o(1)$. Un lector determinista consulta primos y recibe sus restos literales. Puede elegir cada primo a partir de las respuestas anteriores. Supongamos que en el camino de respuestas cero el conjunto $S$ de primos consultados tiene $\sum_{q\in S}1/q=o(1)$. En particular sirve cualquier lector que siempre consulte $O(n^\gamma L^3)$ etiquetas.

Sea $k=Q=\max P$. Para cada $0\le j<k$, desplazo el perfil $D$ entero sumando $j$ a cada resto módulo su primo y, después, impongo la clase cero en todos los primos de $S$. Llamo $D_j$ al resultado. Recorrer un intervalo desplazado cambia a lo sumo $j$ sitios en cada extremo y el grado no supera $N$. El segundo cambio cuesta a lo sumo las incidencias de las nuevas clases. Por tanto
$$
      \max_{j<k}w_{D_j}\le w_D+kN/n+\sum_{q\in S}1/q+N/n=o(1).
$$
Todos los $D_j$ inducen el mismo camino del lector, por inducción en las consultas.

Sean $\mathcal L_q$ las listas que devuelve en ese camino y $b=\sum_q|\mathcal L_q|/q$. Para cada $\alpha\in(u,v)$, la masa media acertada fuera de $S$ en los primos $q>n^\alpha$ es a lo sumo
$$
 \frac1k\sum_{j=0}^{k-1}\sum_{\substack{q>n^\alpha\\q\notin S}}
             \frac{1_{z_q+j\bmod q\in\mathcal L_q}}q
 \le\sum_{\substack{q>n^\alpha\\q\notin S}}
       \frac{|\mathcal L_q|}{q}\left(\frac1q+\frac1k\right)
 \le 2n^{-\alpha}b .                                                    \tag{20}
$$
La masa de ese tramo fuera de $S$ tiende a $\log(v/\alpha)>0$. En particular, si se exige masa omitida $o(1)$ para todos los $D_j$, hace falta $b\ge c_\alpha n^\alpha$ para cada $\alpha<v$ suficientemente próximo a $v$. Así se exige
$$
                          b\ge n^{v-o(1)}.
$$
El exponente es óptimo en el sentido de que listar todos los restos cuesta $N\le n^v$. Si $b=o(n^u)$, la misma cuenta en todos los primos fuera de $S$ da un perfil de pérdida $o(1)$ para el que la masa total acertada tiende a cero. La construcción requiere la existencia hipotética de $D$, y no prueba que exista tal perfil. Al elegir una muestra aleatoria después de fijar un perfil, el perfil adverso de este argumento podría depender del resultado, por lo que no contradice (1).

También resulta imposible que una sola salida $C$ de ese camino tenga $w_{C\cup D_j}=o(1)$ para todos los $j$. Por la inversa de (16) y la desigualdad triangular se tendría $w_{D_i\cup D_j}=o(1)$ uniformemente. Tómese un entero **fijo** $l$ con $l\log(v/u)>1$. Fuera de $S$, los $l$ primeros traslados son distintos en cada primo para $n$ grande. La pérdida de la unión de esas $l$ restricciones es a lo sumo la suma de las pérdidas individuales más las de sus uniones por parejas. En cada sitio con $a$ perfiles activos se pagan $a-1$ aciertos adicionales si $a\ge1$, y $\binom a2$ los cubre al no haber clases compartidas. El coste sería $o(1)$, mientras que la masa de incidencias por sitio tiende a $l\log(v/u)>1$. Esta contradicción concierne a la pérdida conjunta, no a devolver alguna salida de pérdida pequeña independiente del objetivo.

## 9. Criterios de pérdida y elección de la franja

Con $\rho=1/L$ se tiene $m\asymp n^\gamma$, $T=L^3$. Dada una secuencia de etiquetas $\omega$, denoto por $R_i(n,\omega)$ la pérdida mínima al ejecutar la variante $i$ de §2.2 para todos los restos coherentes de $\omega$. Tomo $i=$ B o C. Siempre se tiene $w_*\le R_i(n,\omega)$. El número de palabras, aun variando las etiquetas, es $\le\exp(O(n^\gamma L^4))$. Defino
$$
 R_i^{+}(n,\omega)=
        \max_{\operatorname{dist}(\omega',\omega)\le\lfloor m/5000\rfloor}
                          R_i(n,\omega'),
$$
donde se pueden sustituir etiquetas en ese número de posiciones por otras cualesquiera de $P$. Fijo un perfil minimizante $D$ **antes** del sorteo. Para cada $\omega'$ su lectura literal sobre $\omega'$ es una de las sustituciones de datos de §5.4 y conserva la coherencia. Por (12), con probabilidad al menos $1-\exp(-mL/500)$,
$$
     w_*\le R_{\rm B}(n,\omega)\le R_{\rm B}^+(n,\omega)
                   \le(39/25)w_*+O(1/L).                                \tag{21}
$$
La fórmula análoga para C usa $F(s,w_0)+O(1/L)$ cuando $w_*\le w_0$ y $2s/5\le\sqrt{w_0}\le s$. Las probabilidades se toman en la ley de etiquetas de §2. No se asigna ley aleatoria a los restos al minimizar.

### 9.1. Mejora estricta

Si $u>1/e$ y existe $d>0$ con
$$
            \Pr_\omega\{R_{\rm B}^{+}(n,\omega)\ge d\}
                         \ge \exp(-o(n^\gamma\log n))                   \tag{22}
$$
para todo $n$ suficientemente grande, (21) implica $\liminf w_*\ge 25d/39$. En efecto (22) supera la probabilidad de fallo para cada tamaño grande, de modo que se intersectan los dos sucesos. De hecho basta probabilidad estrictamente mayor que $\exp(-mL/500)$. A la inversa, con $\liminf w_*>0$ se obtiene (22) con probabilidad uno para algún $d$. La flexibilidad de (22) deja elegir unas pocas etiquetas incluso después del sorteo. La prueba de autor no establece esa condición.

En cualquier cobertura de $I$ con todas las etiquetas admisibles al corte fijo $c<u$, la capacidad por sitio no supera $\log(1/c)+O(1/L)$ por Mertens y el error de una posición por primo. La pérdida de $P$ se paga dentro de la pérdida de la cobertura, por monotonía al añadir clases. Así (22) implicaría
$$
                   \limsup_n\varepsilon_n\le \exp(-1-25d/39)<1/e .
$$
Se excluye primero todo corte fijo estrictamente entre esa cota y $u$, y se aplica monotonía al supremo. Por ejemplo para $u=0.36788$, $v=0.36789$ se tendría $\gamma=0.051835$. El número de etiquetas de la muestra es sublineal incluso respecto al tamaño de la banda. La mejora buscada requiere controlar los restos simultáneamente.

### 9.2. Dos criterios para el corte $0.36$

Pongo $u=9/25$ y $w_0=\log(25/9)-1+2\cdot10^{-7}$. Con $s_\infty=\log(v/u)$ se tiene $2s_\infty/5<\sqrt{w_0}<s_\infty$ en ambas filas. El [control racional](verificar.py) comprueba las siguientes cotas superiores estrictas.

| $v$ | $\gamma$ | $s_\infty$ | Primera expresión de (13) | Segunda expresión de (13) | Umbral $d$ |
|---|---|---|---|---|---|
| $0.4800$ | $0.22000$ | $\log(4/3)$ | $0.0315419$ | $0.0315413$ | $0.031542$ |
| $0.4665$ | $0.19975$ | $\log(311/240)$ | $0.0306752$ | $0.0306926$ | $0.030693$ |

Bastaría en **una** fila la hipótesis (22) con $R_{\rm C}^+$ y los parámetros de esa fila. De lo contrario, en cualquier subsucesión con $w_*\le w_0$, (13) y la continuidad en $s$ harían que la probabilidad del suceso exigido fuera a lo sumo $\exp(-mL/500)$. Por tanto la hipótesis implica $w_*>w_0$ eventualmente y
$$
          \limsup_n\varepsilon_n\le \exp(-1-w_0)
                    =0.36\exp(-2\cdot10^{-7})<0.35999993 .
$$
La primera fila emplea el umbral aditivo de B-199. En la segunda se acorta la banda y baja la potencia del tamaño de la muestra. Esto no ordena la dificultad de las hipótesis. A modo de control de escala, para clases uniformes independientes la esperanza de la pérdida tiende a $s_\infty-1+u/v$, mayor que el umbral en ambos casos. En cada sitio la probabilidad de no acertar es $\prod_{q\in P}(1-1/q)$ y su logaritmo es $-s+O(\sum_P q^{-2})$. Esa comparación de medias no da una cota sobre ningún mínimo.

## 10. Alcance, controles y relevo

La prueba nueva usa en §5.2 el lema de tres enteros de B-197 y en §5.3 los dos certificados puntuales y el argumento de la ley producto de B-199. Revisé esas demostraciones, el alcance de las dos investigaciones y la corrección de la igualdad en B-197. Reconstruí las identidades de muestreo y las de excesos que se emplean en §§2–8. Las lecturas de los demás antecedentes han sido dirigidas a las secciones citadas. Las comparaciones con B-189, B-203 y B-345 dan contexto y no se toma su conclusión como premisa. Las cotas de masas usan las estimaciones de primos expuestas en B-199 §6. La lectura del diario y de los intentos históricos fue parcial.

En la base de esta copia ejecuté con Python 3.12.14 y Git 2.56.1 los programas de estos seis directorios bajo `research/packets` en modo ordinario y optimizado, con y sin `--self-test`. Cada ejecución se limitó a siete segundos de pared, siete de CPU y 2 000 000 000 bytes de espacio de direcciones. Las 24 devolvieron los códigos 0 y 10 esperados, con las mismas salidas entre ambos modos. Los comandos de reproducción sin el límite local de recursos son

~~~sh
for f in recuperacion distancia penalizacion comun_precio semilla_global etiquetas_previas
do
  python3 -B "research/packets/$f/verificar.py"
  python3 -B "research/packets/$f/verificar.py" --self-test
  python3 -B -O "research/packets/$f/verificar.py"
  python3 -B -O "research/packets/$f/verificar.py" --self-test
done
~~~

El [programa nuevo](verificar.py) comprueba las tres variantes de (8) con racionales. Encuentra 1.520, 732 y 708 casos con recorte activo en su malla. Con 14 primos, $n=32768$ y $m=6$, compara (4), (5) y la consulta agregada de (8) con la cuenta directa en sitios. El ensayo usa clases que se encuentran todas en 777 y compara con una ley producto sobre dos clases por primo. La identidad de los incrementos de precio se prueba aparte en 896 combinaciones. Se verifican (16), el promedio de traslaciones de (20), los costes de los cambios y las cifras de §9.2. Para encerrar $\log x$ se toman los términos impares hasta 47 de la serie en $r=(x-1)/(x+1)$ con resto entre cero y $2r^{49}/(49(1-r^2))$. En la segunda expresión de (13) basta sustituir la raíz por $147145/10^6$ manteniendo $w_0$ fijo en el primer sumando, por la monotonía de §5.3. Como falla provocada se cambia $2/D$ por $1/D$ en (8). El resultado exacto es

~~~text
VIOLATION: recorte 1/D, modo A, d=4, y=1, holgura -1/12
~~~

El control no sustituye la demostración de la cota exponencial, las comparaciones de límites ni la revisión matemática independiente. No se usó Lean en este paquete. Se comprobó el paquete con la compuerta local, el control público y la revisión de espacios de Git. La referencia de integración seguía en la copia del lote al cotejar las fuentes.

**Primer obstáculo.** El conjunto de perfiles de §7 tiene menos descripciones que la familia libre, pero basta que una palabra coherente en cada muestra tenga pérdida pequeña para frustrar (22). Un ensayo siguiente es usar la libertad de reemplazar hasta $\lfloor m/5000\rfloor$ etiquetas en (21) para exigir un subconjunto prescrito de primos con restricciones aritméticas en sus productos. Hay que controlar los pagos de las clases que no se han prescrito y respetar que puedan depender de todo el subconjunto. Cambiar solo unas etiquetas sin aprovechar una relación entre ellas no da una cota sobre el mínimo.
