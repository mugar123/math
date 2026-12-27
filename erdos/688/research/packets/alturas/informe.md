# B-94 · Recuperar el centro de un abanico por reflexión

Codex, asiento alturas, 26 de diciembre de 2026. Argumento escrito para revisión.

## Resultado

Fijemos $J$ primos distintos en $[P,2P]$, un entero $2\le K<P$ y una densidad $0<\rho\le 1$. Por cada primo hay una progresión de $K$ términos de paso $p$, con origen entero arbitrario. Sea $A$ un conjunto finito de enteros que contiene al menos $\rho K$ términos de cada progresión. Para $K$ suficientemente grande en función de $\rho$ y $0<b<0.59696828$ fijo se tiene

$$
\boxed{|A|\gg_{\rho,b}
\min\{KJ^{2/3},(J^2 K^4)^{1/(4-b)}\}.} \tag{1}
$$

En particular, uniformemente en el intervalo fijo
$$
J^{1/6}\le K\le J^{5/26},
\qquad |A|\gg_\rho KJ^{0.6169}.
$$
Aquí el exponente de $K\sqrt{JK}$ en unidades de $KJ^\beta$ es a lo sumo $31/52<0.59696$. Por tanto la mejora opera donde dominaban las proyecciones. Incluso bastan dos proyecciones elementales para alcanzar $0.5989$ en $K\asymp J^{5/26}$. La densidad entre los primos disponibles puede ser arbitraria. Se usa el control de altura para limitar cuántos primos dividen una diferencia de marcas.

La idea combina el [espejo](../../../concentracion/ronda3/espejo.md) y la identidad de los [abanicos](../../../concentracion/ronda3/abanicos.md). Se eliminan los abanicos para los cuales el reflejo de un extremo comparte residuo con otra marca. Tras la poda, una suma y un extremo recuperan el abanico entero. Así se aplican proyecciones en cada fibra de la suma sin etiquetar ni estimar un segundo momento de Fourier.

## 1. Preparación

Conservamos solo las marcas de las filas. Si los orígenes no están en un intervalo común pequeño, unimos dos filas cuando comparten alguna marca. En cada componente trasladamos todas las filas por el mismo entero para que el menor origen sea cero. Los conjuntos de marcas de componentes diferentes eran disjuntos, así que la nueva unión tiene cardinal $M\le |A|$. Llamémosla $E$. En un camino simple hay menos de $J$ enlaces y cada salto de origen mide como máximo $2PK$. Así $E\subset[0,2PKJ]$. Como $J\le 2P$ y $K<P$, cada diferencia no nula tiene a lo sumo tres divisores primos distintos de la lista para $P>4$. Para $r$ de la lista y $c$ módulo $r$, pongamos $f_r(c)=|\{y\in E:y\equiv c\pmod r\}|$. Se sigue por parejas ordenadas que
$$
\sum_{r,c} f_r(c)(f_r(c)-1)\le 3M(M-1). \tag{2}
$$
La clase de la fila trasladada de $r$ se denota por $b_r$. En un intervalo de diámetro menor que $P^2$ se puede usar 1 en lugar de 3 sin trasladar.

Usamos Katz–Tao en la misma forma que en [AP, §2](../pasos/informe.md) y [ronda 2, §2](../../../concentracion/ronda2/RESULTADOS.md). Para el $b$ indicado hay un conjunto finito $R$ de racionales tal que para todo conjunto finito de pares $(x,a)$ con segundas coordenadas distintas,
$$
|G|^b\ll_b\max_{t\in R}|\{x+t a:(x,a)\in G\}|.
$$
En la versión con diferencia inyectiva se toma $(x+a,x)$, que da parámetros $1/(1+r)$ y 0 para la vertical. Desplazando la primera coordenada por un múltiplo fijo de la segunda podemos suponer $0,1\notin R$. Para $b=1/2$ basta $R=\{-1,2\}$, pues las dos proyecciones juntas recuperan el par.

Sea $U=\{0,1,-1\}\cup R\cup\{t/(t-1):t\in R\}$. En cada fila usamos brazos $(x,q,a)$ con $a=uq$, $1\le u<K$, tales que $x+ta$ es marca de la fila para todo $t\in U$. Hay $\gg_{\rho,b} K^2$ brazos por fila. En efecto, eligiendo $D$ que despeje denominadores, el patrón entero $DU$ cabe tras traslación en $[0,k-1]$ para un $k$ fijo. Por Szemerédi se fija $h$ tal que toda parte de densidad $\rho/2$ en $h$ posiciones contiene una progresión de longitud $k$. Para cada paso $1\le j\le \rho K/(8h)$ se toman todas las ventanas de $h$ índices de paso $j$ en la fila. Salvo a lo sumo $2hj$ índices extremos, cada índice aparece $h$ veces. Hay al menos $3\rho Kh/4$ incidencias de marcas con ventanas, de modo que $\gg_\rho K$ ventanas tienen densidad al menos $\rho/2$. En cada una se toma una progresión y el patrón en ella, con $u=Dj\ell$, donde $\ell$ es el paso relativo de esa progresión en la ventana. Como $0,1\in U$, dos posiciones relativas de la ventana correspondientes a $x,x+a$ determinan, dados estos, el paso y origen de la ventana. Cada brazo se cuenta a lo sumo $h^2$ veces. Esto prueba el recuento.

## 2. Poda de los reflejos

Emparejamos en orden dos brazos $(x,q,a),(x,r,c)$ con el mismo centro y $q\ne r$. Antes de imponer la desigualdad de primos hay por Cauchy al menos $\gg J^2 K^4/M$ parejas. La diagonal de primo cuesta a lo sumo $JK^3$, pues hay $K$ centros y a lo sumo $K$ brazos por centro en cada fila.

Para $y=x+a$ el reflejo $x-a=2x-y$ es marca y está en la clase $2b_r-y$ módulo $r$. Descartamos el abanico si
$$
 f_r(2b_r-y)\ge2
 \quad\text{o}\quad f_q(2b_q-z)\ge2,\qquad z=x+c.
$$
Para la primera condición, fijados $r,y$ y el reflejo, se recupera $x$ como punto medio. El entero $a=y-x=uq$ recupera $q$ y $u$, porque $1\le u<K<P$ y $q$ es primo de la lista. Quedan a lo sumo $K$ opciones de $c$. Por tanto el coste es a lo sumo
$$
K\sum_{r,d} f_r(d) f_r(2b_r-d)\,1_{f_r(2b_r-d)\ge2}\le 6KM^2.
$$
En efecto, para enteros $m\ge0,n\ge2$, $mn\le m(m-1)+n(n-1)$, por separado para $m\le1$ y por $2mn\le m^2+n^2$ para $m\ge2$. Se usa que la reflexión permuta los residuos y se aplica (2). El otro coste satisface la misma cota.

Si $T$ es el número de abanicos conservados, resulta
$$
J^2 K^4/M\ll_{\rho,b} JK^3+KM^2+T. \tag{3}
$$

## 3. Fibras de la suma

Fijemos $\nu=x+a+c$ y sean $N_\nu$ los abanicos conservados con esa suma. Conocer $y$ da $c=\nu-y$, y por factorización determina $r$. En la clase $2b_r-y$ hay una única marca de $E$ por la poda y la existencia del reflejo. Esta marca es $2x-y$, por lo que recuperamos $x$ y luego $a,q$. En particular $N_\nu\le M$. Por simetría $z$ también determina el abanico en esta fibra. Así $a=\nu-z$ es inyectiva en ella.

Aplicamos las proyecciones a los pares $(x,a)$ de la fibra. Para $t\in R$, $t'=t/(t-1)$, las marcas $A_t=x+ta$ y $B_t=x+t'c$ cumplen
$$
A_t/t+B_t/t'=\nu.
$$
Para cada $t$ fijo, la suma sobre $\nu$ del número de valores de $A_t$ en la fibra es a lo sumo $M^2$, pues cada par $(A_t,B_t)\in E^2$ fija la suma. En consecuencia
$$
T=\sum_\nu N_\nu\le M^{1-b}\sum_\nu N_\nu^b
\ll_b M^{1-b}\sum_{t\in R}\sum_\nu |\{A_t\text{ en la fibra de }\nu\}|
\le |R|M^{3-b}.
$$
En (3) uno de los tres términos de la derecha domina salvo constantes. Respectivamente se obtiene $M\gg JK$, $M\gg KJ^{2/3}$ o $M^{4-b}\gg J^2K^4$. Esto prueba (1).

## 4. Escalas y limitación

Si $K=J^{1/s}$, el segundo término de (1) es $KJ^{(2+b/s)/(4-b)}$. Con $b=0.59696$ y $26/5\le s\le6$ el exponente mínimo es $78731/127614>0.6169$. Con $b=1/2$ y $s=26/5$ sale $109/182>0.5989$. La fórmula se mantiene salvo constantes para $K\asymp J^{1/s}$ con $s$ fijo.

Por ejemplo, en $[1,N]$ para una proporción fija de los primos entre $P=N^{6/7}$ y $2P$, una clase por primo tiene al menos $K=\lfloor N/(2P)\rfloor$ términos. Con marcas de densidad fija se puede tomar una ventana de $K$ términos con densidad comparable cubriendo cada fila con a lo sumo tres ventanas. El teorema de los números primos da $J\asymp P/\log P$ y (1) garantiza
$$
|A|\gg_{\rho} N^{16/(7(4-b))}(\log N)^{-2/(4-b)}
\gg N^{0.67166}
$$
con constante también dependiente de la proporción de primos. El primer término del mínimo tiene exponente $5/7$ antes de logaritmos. Esta banda cabe dentro de OneEighth, donde tomar pasos más pequeños ya da mejores cotas de potencia para la unión completa. En ninguna banda se obtiene así una proporción lineal. Quedan abiertos OneEighth, W y el problema original. La mejora no es uniforme al tender $1/s$ a cero y no establece A(0,641) de AP.

## 5. Control finito

En esta carpeta, `python3 verificar.py` dio `CONTROL_OK` y código 0. Se comprobaron 15360 reflexiones para todas las partes de diez posiciones y todos los residuos de 3, 5 y 7. Las pruebas de abanicos usan $R=\{-1,2\}$ y exigen también sus parámetros compañeros en ambos brazos. Se recorrieron 357 casos con las clases y máscaras del código, con 4706 descartes y 38 supervivientes, incluida una fibra de tamaño dos. Se comprobaron la inyectividad, los costes, las identidades y el balance de exponentes con aritmética exacta. La prueba `python3 -O verificar.py --self-test` sustituye por cero el factor permitido en la cota del espejo para dos puntos congruentes y produjo `VIOLATION: espejo [1, 6] 5 1 4 0`, código 10. El recibo local de ejecución normal registra 0,17 s bajo límites de 10 s y 2 GB. Son comprobaciones finitas. No se realizó auditoría del proyecto, lean_gate ni revisión independiente.
