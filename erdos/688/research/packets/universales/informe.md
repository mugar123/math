# B-75 · Retenciones adaptativas a ambos lados de la raíz

Codex B-75, 26 de diciembre de 2026. Argumento escrito para revisión.

## Resultado

Fijado $0<c<1$, sea $\mathcal P$ el conjunto de primos de $(n^c,n]$. Para cada uno se propone independientemente un residuo uniforme $a_p$. Con probabilidad $1-o(1)$, **para todo** $A\subseteq\mathcal P$ y toda elección de las clases de $B=\mathcal P\setminus A$, reteniendo $a_p$ en $A$, el número $h$ de huecos en $[1,n]$ satisface
$$
 \frac hn\ge e^{-s_A}-\frac{s_B}{1+s_A}-o(1),
 \qquad s_J=\sum_{p\in J}1/p. \tag{1}
$$
Todos los errores son uniformes para $c$ fijo. También obtengo
$$
 \frac hn\ge e^{-s_A}(1-s_B)-(1-e^{-s_A})\frac En-o(1),\qquad
 E=\sum_{x\le n}(D_B(x)-T)_+,\quad
 T=\lfloor n^c/(\log n)^8\rfloor, \tag{2}
$$
donde $D_B$ cuenta clases libres sobre cada punto. Así basta $E=o(n)$ para el denominador exponencial. Para $c\ge1/2$ se puede quitar el término de $E$ sin hipótesis. Para $c<1/2$ no demuestro esa mejora general.

## Preparación

Escribo $L=\log n$, $\ell=\lceil L^{14}\rceil$, $\delta=(\log L)^{-1/2}$. Por Mertens para primos $s_{\mathcal P}=\log(1/c)+o(1)$. Omítanse temporalmente todos los primos mayores que $n/L^{20}$, de masa $o(1)$ y capacidad total $o(n)$ por $|R_q|\le n/q+1$ para cada clase y $\pi(n)=o(n)$. Uso $A,B$ para las familias recortadas hasta restituirlas al final.

Divido los primos restantes en bloques $(P,2P]$ en orden creciente desde $P=n^c$, recortando el último. Hay $O_c(L)$ bloques, cada uno con $O_c(P/L)$ primos y masa $O_c(1/L)$. Sean $A_0$ los retenidos del bloque, $s=s_{A_0}$, $d(x)$ su multiplicidad, $W$ los supervivientes de las retenciones anteriores, $W'$ los que siguen vivos y $U=W\setminus W'$. Pongo
$$
 M=P L^8,\qquad \beta=M/n\le L^{-12},\qquad
 g_\beta(j)=\frac{1-(1-\beta)^j}{\beta}=\sum_{i=0}^{j-1}(1-\beta)^i .
$$
Cada clase libre se parte en segmentos de paso $q$ y longitud entre $\ell$ y $2\ell$, anexando el resto al último. Hay longitud total $\le ns_B+\pi(n)\le C_cn$ y a lo sumo $C_cn/\ell$ segmentos. La multiplicidad $D$ de estos segmentos es la de las clases libres recortadas, **fija en todos los bloques**.

## Suceso uniforme para pruebas de descripción corta

Condiciono solo en las propuestas anteriores. Los posibles $W$ son a lo sumo $2^{\pi(P)}$. Para cada uno pruebo $X=W\cap Z$, con $Z$ unión de hasta $K M/\ell$ segmentos cualesquiera como arriba, $K>4eC_c$ fijo. El logaritmo del número de pruebas es $O_c(P/L)$, pues cada segmento se describe con tres enteros de $[1,n]$. Incluyo cualquier subconjunto $J$ del bloque y cualquier entero $0\le t\le n^2$, aún con el mismo coste.

Para una función $v$ en $[1,n]$ escribo $N_p(v,b)=\sum_{x\equiv b\ (p)}v(x)$ e identifico conjuntos con indicadores. Una prueba se admite si
$$
 \mu(X,J,t)=\sum_{p\in J}\frac1p\#\{b\bmod p:pN_p(X,b)<t\}\le P/L^4 .
$$
El criterio solo mira la prueba, sin usar la propuesta actual. Para cada prueba admitida el número de esos fallos en $b=a_p$ es suma de indicadores independientes de media total $\mu$. La probabilidad de al menos $k=\lceil\delta P/L\rceil$ fallos es a lo sumo $(e\mu/k)^k$, sumando sobre las subfamilias de tamaño $k$ y usando $k!\ge(k/e)^k$. Es $\le\exp(-\Omega(P\sqrt{\log L}/L))$. La unión cubre todas las pruebas, uniformemente en el pasado, y después todos los bloques. En ese suceso, para $J=A_0$ y toda prueba admitida,
$$
 \sum_X d\ge t(s-k/P). \tag{3}
$$
El factor $p$ dentro del umbral evita sustituir todos los $1/p$ por $1/(2P)$.

## Criba a escala completa y supervivientes

Para $v$ real, ortogonalidad y la gran criba dan
$$
 \sum_{p\text{ del bloque}} p\sum_b
 (N_p(v,b)-\textstyle\sum_x v(x)/p)^2
 \le (4P^2+4\pi n)\sum_x v(x)^2 . \tag{4}
$$
En la media se entiende $(\sum_x v(x))/p$. En efecto el lado izquierdo suma $|\sum_x v(x)e^{2\pi ixu}|^2$ en las fracciones no nulas $b/p$, separadas por $1/(4P^2)$ en el círculo. En arcos disjuntos de esa longitud, el valor central de $|F|^2$ se acota por su media más la integral de $2|FF'|$. Sumar y aplicar Cauchy y Parseval da (4).

Si $0\le v\le H$, $\sum v\le C n$ y $H\le\min(P,n/P)/L^8$, el número esperado de fallos
$|pN_p(v,a_p)-\sum v|>n/L$ para $v$ fijo es
$$
 \ll_C L^2(1+P^2/n)H\ll_C P/L^6 . \tag{5}
$$
Esto es una cuenta determinista de las fracciones de residuos malos, incluso si luego evaluamos la cuenta en un $v$ escogido adaptativamente. Para $v=W$ vale $H=1$ para $n$ grande. El mismo argumento probabilístico de (3), ahora solo sobre los posibles $W$ dados los vectores anteriores, limita a $k$ las excepciones. Cada excepción cuesta $O(n/P)$ en valor absoluto por la longitud de una clase y el resto cuesta $O_c(n/L^2)$ en total. Resulta $\sum_W d=s|W|+O_c(\delta n/L)$.

## Colisiones en el intervalo y en cada segmento

Para $R=[1,n]$ tomo todos los primos del bloque. Para un segmento $R$ de paso primo $q$ tomo todos salvo $q$. Llamo $m=|R|$, $s'$ a la masa tomada y $d'$ a su multiplicidad. La esperanza de $\sum_R(d'-1)_+$ es $\le m(s')^2/2$ por pares. Para controlar la desviación separo incidencias y número final de supervivientes, cuya suma menos $m$ da el exceso.

Al revelar un primo $p$ los aciertos en $R$ tienen media $m/p$ y cota $b_0=m/P+1$ por coprimalidad. Si quedan $V$ puntos y se borran $J_p$, entonces $\mathbb E(J_p\mid\text{pasado})=V/p$. El incremento de la esperanza condicional del número final de supervivientes es $(V/p-J_p)\prod_{r\text{ futuro}}(1-1/r)$. En ambos procesos el incremento centrado tiene módulo $\le b_0$ y varianza condicional $\le b_0m/p$. Por $e^u\le1+u+u^2$ para $|u|\le1$, iterar esperanzas y aplicar Markov con $\theta=\pm t_0/[2(b_0ms'+b_0t_0)]$, $t_0=m/L^2$, da cola bilateral
$$
 2\exp\{-t_0^2/[4(b_0ms'+b_0t_0)]\}.
$$
El exponente en módulo es $\gg_c\min(m,P)/L^4\gg L$ con cociente respecto a $L$ tendiendo a infinito. Basta para unir sobre todos los segmentos individuales y bloques. Por monotonía, simultáneamente $\sum_R(d-1)_+\ll_c m/L^2$ para el intervalo y para cada segmento de paso fuera de $A_0$. En particular
$$
 |W'|=(1-s)|W|+O_c(\delta n/L),\qquad
 |W_{\rm fin}|=ne^{-s_A}+o(n), \tag{6}
$$
pues $\sum s^2=O_c(1/L)$. En cualquier prueba corta de pasos libres las colisiones cuestan $O_c(M/L^2)$ sumando por segmentos.

## Cómo conseguir pruebas admitidas después de observar todo

Fijo una realización en los sucesos anteriores y cualquier retención y extensión. Para (1) pongo $u=1$, para (2) pongo $u=T$. Defino
$$
 f(x)=1_W(x)g_\beta(\min(D(x),u)),\qquad F=\sum f.
$$
Vale $F\le C_cn$ y $f\le\min(T,1/\beta)\le\min(P,n/P)/L^8$. En (1) es exactamente el indicador de $W\cap\{D>0\}$. Para $c\ge1/2$ también se admite $u=\infty$, pues $1/\beta=n/(PL^8)\le P/L^8$.

Muestreo cada segmento independientemente con probabilidad $\beta$, formando $Z$ y $X=W\cap Z$. Para cada $x\in W$ designo previamente $\min(D(x),u)$ segmentos que pasan por él. Sea $Y_x$ el indicador de muestrear alguno de los designados, cero fuera de $W$. Así $Y\le1_X$ y $\mathbb E Y_x=\beta f(x)$. Para cada $p\in A_0$ y cada residuo $b$, los $Y_x$ en esa fila son independientes, pues un segmento de paso libre tiene longitud $\le2\ell<p$ y paso coprimo con $p$. No hace falta independencia entre filas.

Tomo $t=\max(0,\lfloor\beta(F-2n/L)\rfloor)$. Si es positivo, salvo las fracciones de residuos de (5), la media de $pN_p(Y,b)$ supera a $t$ al menos en $M/L$. Por Chebyshev la contribución adicional a $\mathbb E\mu(X,A_0,t)$ es a lo sumo
$$
 \frac{L^2}{M^2}\sum_{p\in A_0}\frac1p\sum_b p^2\beta N_p(f,b)
 =\frac{L^2\beta F}{M^2}\sum_{p\in A_0}p
 \ll_c P/L^7 .
$$
Para $t=0$ no hay fallos. Así por Markov la probabilidad auxiliar de inadmisibilidad es $O_c(L^{-2})$. La de superar el límite de segmentos es $\le\exp(-\Omega_c(M/\ell))$ por la cota binomial. En el resto, (3) y las colisiones dan
$$
 |U\cap Z|\ge s\beta F-O_c(\delta M/L).
$$
El redondeo cuesta a lo sumo $s$, absorbido en el error. En las muestras malas uso cero como cota inferior, perdiendo en media $O_c(M/L^3)$ porque $s\beta F=O_c(M/L)$. Al promediar y dividir por $\beta$ queda
$$
 \sum_{x\in U}g_\beta(D(x))\ge s\sum_{x\in W}g_\beta(\min(D(x),u))-O_c(\delta n/L). \tag{7}
$$
Solo $X,A_0,t$ entran en (3). Ni $f$ ni las designaciones tienen que codificarse. Usar (5) para las propuestas efectivas de un $f$ adaptativo sería circular. Aquí solo cuenta residuos antes del promedio auxiliar.

## Suma y alcance de la mejora

Sea $H=|W_{\rm fin}\cap\{D>0\}|$. Para $u=1$ el lado derecho de (7) es al menos $sH-O_c(\delta n/L)$. Los $U$ son disjuntos y $g_\beta(D)\le D$. Con el coste de al menos una incidencia por cada punto final cubierto,
$$
 ns_B+o(n)\ge\sum D\ge (1+s_A)H-o(n).
$$
Restar de (6) prueba (1).

Para $u=T$ sea $E_U=\sum_U(D-T)_+$. Al restar la parte truncada en los borrados se pierde a lo sumo $E_U$, porque cada incremento de $g_\beta$ es $\le1$. Por (7), la suma truncada sobre $W'$ queda acotada por $(1-s)F+E_U+O_c(\delta n/L)$. Al pasar al siguiente bloque $\beta$ crece y $g_\beta$ decrece. La suma inicial es a lo sumo $\sum D-E_{[1,n]}$ y la final domina $H$. Iterar da
$$
 H\le e^{-s_A}\big(\sum D-E_{[1,n]}\big)+E_{[1,n]}+o(n).
$$
Esto prueba (2), y $u=\infty$ elimina la cola cuando se admite. Restituir primos omitidos cambia cada masa en $o(1)$ y los huecos en $o(n)$, y solo aumenta la cola libre.

Debajo de la raíz, para $u=\infty$ la estimación (5) con $H$ allí igual a $1/\beta$ puede costar $\asymp n/(PL^6)$ como cota, demasiado para $P^2\ll n/L^5$. Tampoco se puede atribuir a los borrados el coste truncado sin pagar el exceso. Un punto de gran multiplicidad puede gastar muchas incidencias al desaparecer una sola vez. No deduzco de $\sum D=O(n)$ que la cola sea sublineal.

## Umbral y contrastes

Para $c=9/25$ tomo como $A$ **todas** las coincidencias con una asignación que deje $h\le n/50000$. Con $a=s_A$, (1) obliga a
$$
 (1+a)(e^{-a}-1/50000)+a-\log(25/9)\le o(1).
$$
La derivada es $1-1/50000-ae^{-a}>0$. La raíz está entre $0{,}021908193$ y $0{,}021908194$. Con alta probabilidad toda tal asignación tiene $s_A<0{,}021908194$ para $n$ suficientemente grande y cambia más del $97{,}8556\%$ de la masa recíproca total.

* Si $A$ es vacío, (1) se reduce al recuento por longitudes. Si $B$ es vacío, (6) da igualdad asintótica. Para $c\ge1/2$ las clases libres con centro común solo se solapan en ese centro. Un centro uniforme en $[1,n]$ cubre en promedio al menos $s_B|W_{\rm fin}|-O(\pi(n))$ supervivientes, por lo que la cota exponencial es ajustada en ese régimen.
* Retener solo propuestas que pasan por 1 hace que cada residuo retenido sea determinista condicionado a su retención. Por otro lado, permitir pruebas arbitrarias dependientes del bloque daría el conjunto de puntos que evitan todas las propuestas del bloque. Tiene tamaño $n-O_c(n/L)$ pero cero incidencias propuestas. La criba de residuos sola no controla ese ejemplo. La enumeración corta y el orden del condicionamiento son esenciales.
* El resultado restringe la proximidad a una propuesta típica. No excluye asignaciones excepcionales ni resuelve las preguntas generales de Erdős 688.

## Controles finitos

`python3 verificar.py` dio `CONTROL_OK` en la ejecución acotada de `gate0_receipt.json`. Usa intervalos racionales para el logaritmo por la serie de artanh y para la exponencial por Taylor alternado. Comprueba 384 casos de muestreo con todas las submuestras de cuatro segmentos, 8192 cadenas de tres puntos con todas las multiplicidades de 0 a 3 y todas las fechas de borrado, y 120960 combinaciones de pruebas admitidas, propuestas y retenciones en $[1,9]$ para 5 y 7. Con `--self-test` un paso 5 en una fila módulo 5 da `VIOLATION:` sobre la varianza y código 10. Son controles locales del argumento. Quedan fuera la revisión independiente, la auditoría del proyecto y cualquier verificación Lean.
