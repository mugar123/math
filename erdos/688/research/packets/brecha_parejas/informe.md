# B-229 · Separación simultánea para todos los precios de parejas

Orquestador, 26 de diciembre de 2026. Base `324bddf5b75dc939181143e22213102005d0a04e`, copia `6bba1c0fece5fdf36f6f8093c96d4c1c8b3a6dfd`, versiones 64/9/103. El punto de partida es la sugerencia de `lectura_incidencias` de suavizar pesos para aprovechar el tercer momento frente a un óptimo fraccionario. Aquí se usa una construcción directa con un promedio de traslaciones en las variables de cobertura, el control [B-218, (8)](../incidencias_altas/informe.md), la geometría de [B-222](../paresfinales/alcance.md) y el modelo de [B-224, §§1, 4 y 6](../defecto_mitad/informe.md).

**Pregunta.** Si una elección de clases cubre casi todo y se le asigna un primo a cada hueco cubierto en la última etapa, ¿se podría completar una cobertura fraccionaria aun prohibiendo muchas de las diferencias empleadas? Querría que ninguna pareja nueva requiriese una diferencia distinta de las originales, incluso si se conociera el precio de cada primo solo después de construir la cobertura. Al desplazar las clases se corre el riesgo de perder los dos extremos del intervalo o alterar los testigos ya asignados. Hay que contabilizar ambas pérdidas antes de descontar ninguna reserva.

## 1. Escalas y resultados

Los primos están en $(P,n]$ y los sitios son $I=[1,n]\cap\mathbb Z$. Fijo
$$
 u=1/e,\quad P=n^u,\quad L=\log n,\quad Q=n/L,\quad
 \delta=(3u-1)/2,\quad R=n^{1-\delta}/\sqrt L,\quad
 \sigma=R/n,\quad \nu=R/Q .
$$
En particular $R=o(Q)$, $\nu\to0$, $n^{9/10}=o(R)$. Son bajos los primos hasta $n/2$, superiores los de $(n/2,n]$. Se elige una clase por primo. Cada sitio que los bajos dejan libre y que se cubre en la última etapa se asigna a un primo superior que lo cubra. Denoto por $V$ los huecos finales y por $J$ los primos superiores que recibieron dos sitios. Sus parejas son disjuntas, una por cada diferencia $p\in J$.

En el modelo fraccionario se admite una distribución sobre clases por cada primo bajo. Cada superior puede repartir una unidad de masa entre opciones de un sitio cualquiera y opciones de dos sitios con diferencia igual a ese primo. Se exige por lo menos una unidad de cobertura en **cada** sitio. Las parejas de una distribución fraccionaria no tienen que estar presentes a la vez en una elección entera.

### 1.1. Reserva de parejas

Para todo $n$ suficientemente grande, todo reparto entero como arriba y todo vector $(b_p)_{p\in J}$ con $0\le b_p\le1$, si
$$
               V+\sum_{p\in J}(1-b_p)\le kR,                        \tag{1}
$$
existe una sola cobertura fraccionaria completa con las siguientes propiedades.

1. Solo se emplean parejas de diferencias en $J$. Cada una es la pareja original desplazada por un entero de $[0,\lfloor n^{9/10}\rfloor)$, siempre que ambos puntos desplazados sigan dentro de $I$.
2. La masa de parejas de cada $p\in J$ es a lo sumo $(1-t\nu)b_p$.
3. Estos topes son simultáneos. Se aplican incluso si se decide el precio de cada pareja por su diferencia después de construir la nueva distribución.

Los números positivos $k,t$ son constantes absolutas. Una versión que no usa ningún certificado de depósitos permite tomar $k=0{,}1612$, $t=0{,}645$. En §5 se mejoran por medio de un plan de reserva. No es necesario que el número de huecos sea cero. Por ejemplo, cada hueco de la elección inicial descuenta una unidad en (1). No se conservan los sitios de las opciones individuales ni las clases bajas.

### 1.2. Dos comparaciones con los óptimos exactos

El primer primo superior con dos testigos en un reparto entero se comparará con $a_n n$, el último primer primo posible sobre las distribuciones fraccionarias completas, definido en [B-224, §6](../defecto_mitad/informe.md). Para el defecto se compararán, en los mismos conjuntos de primos, el mínimo de huecos enteros y el mínimo de la suma de carencias fraccionarias. Las dos comparaciones se demuestran en §§6 y 7 directamente para cada tamaño suficientemente grande. Una expansión con error $o(1/\log^j n)$ para $j$ fijo no permitiría por sí sola apreciar la diferencia.

## 2. El exceso promedio en cualquier porción del intervalo

En esta sección solo se eligen las clases de $\mathcal A=(P,\sqrt n]\cap\mathbb P$. Sea $D$ su grado conjunto, $G=(D-1)_+$, $W=\sum_I G$. Ponemos $G=0$ fuera de $I$. Defino
$$
 h=\lfloor n^{9/10}\rfloor,\qquad
 \overline G(i)=\frac1h\sum_{j=0}^{h-1}G(i-j),\qquad
 C=\sqrt{\frac{3}{8u}}\log\frac1{2u}=0{,}30980826\ldots .
$$
Si $W=o(n)$, para **todo** $E\subset I$ de tamaño $dn$ se cumple
$$
                  \sum_{i\in E}\overline G(i)
                          \ \ge\ (Cd^2-o(1)) R.                    \tag{2}
$$
La estimación es uniforme en $E$, incluso si se usa una cota $W\le r_n n$ común con $r_n\to0$. La condición se cumple en (1). En efecto, por la suma de recíprocos de primos y el redondeo, las clases completas de todos los primos disponibles proporcionan a lo sumo $(1+o(1))n$ aciertos. La unión tiene cardinal $n-V$ y añadir clases no disminuye el exceso.

### 2.1. Una banda intermedia para separar las dos precisiones

Al cambiar el orden de sumación el lado izquierdo de (2) es $W_f=\sum f_i G(i)$ con
$$
 f_i=h^{-1}\sum_{j=0}^{h-1}1_E(i+j),\qquad i\in I.
$$
Estos pesos están entre cero y uno y tienen suma $\tau n$ con $|\tau-d|\le h/n$. Para toda clase $a\bmod q$,
$$
             \left|\sum_{i\equiv a\bmod q} f_i-\frac{\tau n}q\right|
                 \le |E|/h\le n/h.                                \tag{3}
$$
Cada punto de $E$ contribuye sobre un intervalo de a lo sumo $h$ enteros, recortado a $I$, con error a lo sumo uno antes de dividir por $h$. Trabajamos a lo largo de una sucesión con $d$ separado de cero y $W_f\le n^{0{,}97}$. Si una de estas condiciones falla, el resultado se sigue por paso a subsucesión con $d\to0$ o por $n^{0{,}97}/R\to\infty$.

Sean $I_p$ los indicadores de acierto, $\mathcal A_0=(P,n^{43/100}]\cap\mathbb P$, $D_0$ su grado y $m_0,m$ las sumas de recíprocos de $\mathcal A_0,\mathcal A$. Ambas tienden a límites positivos, con $m\to\log(1/(2u))$. En $\Omega=\{D\ge2\}$ siempre $\sum_\Omega f_i D(i)\le 2W_f$. Para reales $c_p$ en $\mathcal A_0$ con $\sum c_p/p=0$, por el resto chino y (3),
$$
 \sum_\Omega f_i\left(\sum c_p I_p(i)\right)^2
 \le 2W_f\max|c_p|^2+\frac nh\left(\sum|c_p|\right)^2 .            \tag{4}
$$
Los términos cruzados están todos en $\Omega$. La parte principal de los de índices distintos es $-\tau n\sum c_p^2/p^2\le0$. Para coeficientes acotados, $2\cdot0{,}43<0{,}9$ da un error total $o(n/L^2)$. En particular, contando pares de $\mathcal A_0$ y añadiendo la diagonal en $\Omega$,
$$
                  \sum_\Omega f_iD_0(i)^2=dnm_0^2+o(n).
$$

No se puede extender el error crudo de (3) a todos los pares hasta la raíz cuadrada. Para el salto de banda usamos la misma cuenta **sin peso**, cuyo error por pareja es uno. Así, con $D-(m/m_0)D_0$ y coeficientes en $\mathcal A$,
$$
 \sum_\Omega f_i\big(D(i)-(m/m_0)D_0(i)\big)^2
 \le \sum_\Omega\big(D(i)-(m/m_0)D_0(i)\big)^2
 \ll W+|\mathcal A|^2=o(n).                                      \tag{5}
$$
Resulta $\sum_\Omega f_iD(i)^2=dnm^2+o(n)$. El error de (5) es mayor que el de (4). Para aplicarlo a una franja de masa $O(1/L)$ se multiplicará la diferencia de grados por esa misma escala.

### 2.2. Concentración sobre los sitios de cruce

Fijemos $b>1$ y $0<\xi<b-1$. Sean $S=(P,bP]\cap\mathbb P$, $S_0=(P,(1+\xi)P]\cap\mathbb P$, $s=|S|$, $s_0=|S_0|$ y
$$
 X=\sum_{p\in S_0}I_p,\quad Y=\sum_{p\in S}(P/p)I_p,\quad
 \alpha=\sum_{p\in S_0}1/p,\qquad \beta=\sum_{p\in S}P/p^2.
$$
Para $n$ grande, $S\subset\mathcal A_0$ y
$$
 s_0\sim \xi P/(uL),\qquad \alpha\sim\log(1+\xi)/(uL),\qquad
 \beta\sim(1-1/b)/(uL).
$$
Aplicamos (4) a $X-(\alpha/m_0)D_0$ e $Y-(\beta/m_0)D_0$ y luego (5), multiplicada por $\alpha^2/m^2$ o $\beta^2/m^2$. Obtenemos
$$
 \sum_\Omega f_i\left[\big(X(i)-(\alpha/m)D(i)\big)^2+
                  \big(Y(i)-(\beta/m)D(i)\big)^2\right]=o(n/L^2).
$$
Se puede restringir a $\Omega'\subset\Omega$ donde $D\ge L^3$,
$X=(1+o(1))\alpha D/m$, $Y=(1+o(1))\beta D/m$ y $D_S=\sum_{p\in S}I_p\le2\sqrt s$, conservando
$$
                  \sum_{\Omega'} f_iD(i)^2=dnm^2+o(n).              \tag{6}
$$
En efecto, los grados pequeños cuestan a lo sumo $2L^3W_f$. Para los errores relativos basta excluir los que excedan un umbral que tienda a cero suficientemente despacio. Finalmente dos sitios distintos comparten a lo sumo dos primos de $S$ por $P^3>n$. Si los sitios con $D_S>2\sqrt s$ son $j$ y suman grado $v$, Cauchy en los primos da $v^2/s\le v+2j^2\le v+v^2/(2s)$, luego su suma de cuadrados no supera $2s^2$. Tras las dos primeras retiradas $D\ll L X\le L D_S$, por lo que la última cuesta $O(L^2s^2)=o(n)$. Todo el razonamiento respeta $f_i=0$.

### 2.3. Uso de la constante de B-218

Sean $K=\lceil n/P^2\rceil$ y $B=\sqrt{sK}$. Para cada pareja no ordenada $e$ de $S_0$, marcamos a los terceros primos $r\in S\setminus e$ que aciertan junto a los dos de $e$ en un sitio de grado $D_S\le2\sqrt s$. Los tres determinan el sitio si existe. El [lema (8) de B-218](../incidencias_altas/informe.md) se aplica a sus $\binom{s_0}2=n^{2u+o(1)}$ filas de **índice ordinario**, con $w_r=P/r\le1$ y $\sum w_r^2=P\beta\asymp_b s$. Por tanto
$$
  2\sum_e\sum_{r\ {\rm marcado}}w_r
        \le (\sqrt{8/3}+o(1))s_0^2\sqrt{KP\beta}.                    \tag{7}
$$
La estimación ya tiene reintegrado el error aditivo $o(B)$. El peso de posición $f_i$ **no** se pasa al lema. Por $f_i\le1$ el lado izquierdo de (7) domina
$$
 \begin{aligned}
 \sum_{\Omega'} f_i X(i)(X(i)-1)(Y(i)-2)
 &\ge (1-o(1))\frac{\alpha^2\beta}{m^3}\sum_{\Omega'} f_i D(i)^3\\
 &\ge (1-o(1))\frac{\alpha^2\beta}{m^3}
             \frac{(\sum_{\Omega'} f_i D(i)^2)^2}{\sum_{\Omega'} f_i D(i)}
 \ \ge\ (1-o(1))\frac{\alpha^2\beta}{m^3}\frac{(dnm^2)^2}{W_f}.
 \end{aligned}
$$
Se ha usado que $X,Y\to\infty$ uniformemente allí, que los dos extremos gastan a lo sumo dos en $Y$ y que $D/(D-1)\to1$ uniformemente. La masa de (6) es positiva y garantiza que los denominadores lo son. Despejando,
$$
 \frac{W_f}{R}\ge
 (1-o(1))d^2m\left(\frac{\log(1+\xi)}{\xi}\right)^2
            \sqrt{\frac{3(1-1/b)}{8u}} .
$$
En este orden se toman $n\to\infty$, $\xi\downarrow0$ y $b\to\infty$. Así queda (2). El cuadrado de $d$ conserva las dos copias de (6) en Cauchy. Sustituirlo por $d$ supondría una mejora de (7) que no se ha probado.

### 2.4. Una segunda prueba de escala más débil

Se puede prescindir de (7) si solo se busca una separación de potencia con constante implícita. En (6) basta contar $X(X-1)(X-2)$ sin pesos de tercer primo. Por unicidad de la terna su suma es a lo sumo $s_0^3$. El mismo Cauchy da, para $d$ separado de cero,
$$
              W_f\gg d^2 m \alpha^3 n^2/s_0^3\gg d^2 n^{2-3u}.
$$
Aquí el radio $h$ de §2 debe bajarse a $\lfloor n^{0{,}88}\rfloor$ para que $h=o(n^{2-3u})$, lo que sigue permitido por (4). De forma explícita se puede usar $R'=n^{2-3u}$ y $C'=1-\log 2$ en (2), pues el coeficiente antes del límite es $m(\log(1+\xi)/\xi)^3$. Esta variante solo necesita recuento elemental de coincidencias, el resto chino y la distribución habitual de los primos. También funciona en las secciones siguientes cambiando a $R',C'$ y reajustando las constantes.

## 3. Construcción de un reparto fraccionario

### 3.1. Una distribución de reserva

Llamaré $(a,b_0)$ admisible, con $a\ge0$, $b_0>0$, si existe una distribución fraccionaria de los primos bajos cuyo grado esperado $U_i$ cumple, para cualquier $E$ de cardinal $dn$,
$$
                  \sum_{i\in E}(1-U_i)\le (a+b_0d+o(1)) Q.         \tag{8}
$$
Basta que se cumpla con un error arbitrariamente pequeño prefijado antes de tomar $n$ grande, pues se puede tomar una sucesión diagonal. Los grados de reserva se eligen antes de $E$. Con todas las clases uniformes tenemos
$$
 U_i=\sum_{P<p\le n/2}1/p
      =1-(\log 2+o(1))/L ,
$$
por el teorema de los números primos con resto clásico y suma parcial. Así vale $(0,\log 2)$. En §5 se comprueba otro par.

Fijemos $t>0$ independiente de $n$ y $\lambda=t\nu<1$. Separamos una masa $\lambda$ de **cada** primo. En esa masa los bajos usan una distribución de reserva y los superiores quedan disponibles para opciones de un sitio. En el resto $1-\lambda$ se usa el procedimiento que sigue.

### 3.2. Trasladar y conservar diferencias

Para cada $j=0,\ldots,h-1$ se trasladan las clases bajas sustituyendo el residuo $a_p$ por $a_p+j\bmod p$. Cada testigo superior se traslada en $j$ posiciones. En una pareja de diferencia $p\in J$ se retiene el primer sitio y el segundo solo con probabilidad $b_p$. Se descartan los sitios trasladados fuera de $I$. Donde no queda ningún sitio, o no se había asignado ninguno al primo, se usa un sitio cualquiera. Esto es admisible también cuando solo se retiene uno de los dos extremos originales. Se toma la media uniforme sobre los $h$ traslados. Basta considerar las distribuciones marginales por primo.

Sea $A_i$ el grado de esa media. Los sitios antes del traslado tienen al menos un testigo fuera de los $V$ huecos, además de todas las repeticiones contabilizadas por $G$. No se cuenta una pareja dos veces porque se reparte sobre los huecos de los bajos. La retirada esperada de los segundos sitios suma a lo sumo $\sum_{p\in J}(1-b_p)$. El sitio trasladado $i>j$ tiene preimagen $i-j$ en $I$. Solo los $j$ primeros carecen de preimagen. En consecuencia hay $e_i\ge0$ con
$$
     A_i\ge 1+\overline G(i)-e_i,\qquad
     \sum e_i\le V+\sum_{p\in J}(1-b_p)+(h-1)/2 .                  \tag{9}
$$
No se supone que una traslación circular mantenga la diferencia prima. En el borde derecho desaparecen algunas incidencias junto con los sitios de origen que han salido del intervalo. Ninguna era necesaria para dar la cota en la imagen de los que permanecen.

### 3.3. Llenado de las carencias

Antes de gastar las opciones libres de un sitio el grado es $(1-\lambda)A_i+\lambda U_i$. Tomemos ahora como $E$ el conjunto exacto de sitios con grado inferior a uno, de densidad $d$. El total de carencias positivas es
$$
 \begin{aligned}
 \sum_{i\in E}\big(1-(1-\lambda)A_i-\lambda U_i\big)
 &\le V+\sum_{p\in J}(1-b_p)+ (t(a+b_0d)-Cd^2+o(1))R\\
 &\le V+\sum_{p\in J}(1-b_p)+
       \left(ta+\frac{t^2 b_0^2}{4C}+o(1)\right)R.                 \tag{10}
 \end{aligned}
$$
Se ha usado (2), (8), (9), $\lambda Q=tR$, $h=o(R)$ y la desigualdad cuadrática para todo $d$. Las opciones superiores de reserva suman $(t/2+o(1))R$. Se pueden asignar a cualquier sitio, fraccionando si hace falta. Por tanto en (1) es válida cualquier constante
$$
              0<k<t(1/2-a)-\frac{t^2 b_0^2}{4C}.                 \tag{11}
$$
El sobrante se deposita en opciones de un sitio. Las parejas retienen como máximo la masa anunciada, incluida la reducción por $\lambda$. Con la reserva uniforme y $t=0{,}645$ el lado derecho de (11) es mayor que $0{,}161206$. Esto demuestra la primera versión de §1.1.

Para un $a<1/2$ el mejor tope en (11) se obtiene con $t=2C(1/2-a)/b_0^2$ y vale $C((1/2-a)/b_0)^2$. El parámetro $d$ en (10) se elige después de las traslaciones. Por eso se necesitaba que (2) y (8) permitieran conjuntos arbitrarios y el mismo grado de reserva para todos ellos.

## 4. Defecto entero y defecto fraccionario para cualquier subfamilia superior

Se permiten todos los primos bajos y un conjunto **arbitrario** $\mathcal B$ de primos superiores, incluso vacío. Sean $M=|\mathcal B|$, $H$ el mínimo de huecos enteros y $H^*$ el mínimo de la suma de carencias positivas entre las distribuciones fraccionarias de clases en exactamente la misma familia de primos. En esta sección los superiores cuentan con su clase completa. Defino $H_0^*$ para $\mathcal B=\varnothing$.

### 4.1. Comparación no asintótica en las cantidades óptimas

Si $H^*>0$, para todo $(a,b_0)$ de (8) y $t>0$ fijo se tiene
$$
     H-H^*\ \ge\
       \left[t\left(\frac{H+M}Q-a\right)-\frac{t^2 b_0^2}{4C}
                                         -o(1)\right] R .           \tag{12}
$$
La conclusión permite subfamilias que cambien con $n$. El resto es uniforme al fijar $t$ y el plan de reserva.

Para probarlo tomamos un minimizador entero con $H$ huecos. Basta tratar sucesiones con $H=o(n)$, pues $H^*\le H_0^*\le(\log2+o(1))Q$ por la reserva uniforme. Si $H/n$ queda separado de cero el término $t\nu H$ es $o(H)$ y el resultado es inmediato. Con $H=o(n)$ se tiene $W=o(n)$ por la cuenta de capacidad de §2. Repetimos las traslaciones de §3.2 asignando todos los huecos cubiertos a un testigo superior de $\mathcal B$ sin retirar segundos sitios. Cualquier opción resultante de un sitio se promueve a su clase completa. En (9) se tiene $\sum e_i\le H+(h-1)/2$.

En (10) se conserva ahora el factor $1-\lambda$ que acompaña a $e_i$. Tras gastar $\lambda M$ de opciones libres de un sitio, promovidas a clases completas, resulta
$$
 H^*\le
  \max\left(0,(1-\lambda)H+
              \left(ta+\frac{t^2b_0^2}{4C}+o(1)\right)R-\lambda M\right).
$$
Justamente porque $H^*>0$ podemos usar la segunda rama y obtener (12). Para $H^*=0$ este último paso sería falso. En esa situación sigue siendo útil el criterio suficiente de §3.

### 4.2. Una separación uniforme, incluso para un defecto positivo muy pequeño

La cota de [B-222](../paresfinales/informe.md) para pesos de posición y su aplicación a distribuciones en B-224 dan $H_0^*>0{,}537282 Q$ para todo $n$ suficientemente grande. Es suficiente la desigualdad lineal de B-222, que vale al promediar las clases y medir el defecto positivo contra el peso de máximo uno. Cada primo superior puede reducir la suma de carencias en a lo sumo dos. En consecuencia
$$
         H+M \ge H^*+M\ge \max(M,H_0^*-M)\ge H_0^*/2.
$$
Con la reserva uniforme y $t=0{,}346$ se obtiene de (12)
$$
 \boxed{\quad H^*>0\quad\Longrightarrow\quad H>H^*+0{,}0465R\quad}     \tag{13}
$$
para todo $n$ grande, simultáneamente para todas las subfamilias $\mathcal B$. No hay condición del tipo $H^*\gg Q$. Para $\mathcal B=\varnothing$ se usará la constante más alta de §5.

### 4.3. Extensión a una banda con extremo fijo antes de la mitad

Sea $\beta\in(0,1/2]$ fijo. Cuando los únicos primos presentes son $(P,\beta n]$ se mantiene (2) porque contienen $\mathcal A$ para todo $n$ grande, y en el caso $H=o(n)$ el exceso sigue siendo $o(n)$. El plan uniforme tiene parámetros $(0,\log(1/\beta))$. Además $H^*\ge H_0^*>0{,}537282Q$ por monotonía. En (12) se toma $M=0$. En particular
$$
  \liminf_{n\to\infty}\frac{H-H^*}{R}
      \ \ge\ C\left(\frac{0{,}537282}{\log(1/\beta)}\right)^2 .       \tag{14}
$$

Si el extremo inferior se cambia a $P_\xi=e^\xi n^{1/e}$ con $\xi$ fijo, la misma prueba da una versión sin constante optimizada. Para aplicar literalmente (7) tomamos el corte interno $P'=e^{\max(\xi,0)}P$, de exponente $u'=1/e+\max(\xi,0)/L$ dentro del intervalo de B-218 para todo $n$ grande. En (2) se puede mantener $R$ y sustituir $C$ por $C_\xi=C e^{-3\max(\xi,0)/2}$, por la uniformidad de (7) y la diferencia entre las dos escalas de potencia. La reserva uniforme hasta $\beta n$ tiene segundo parámetro $b_\xi=\max(1,\log(1/\beta)+e\xi)$ por suma parcial y sigue dando $H^*=O_\xi(Q)$ con $\beta$ fijo. Para todo $z>0$ fijo y los tamaños en los que $H^*\ge zQ$, el argumento de (12) da $H-H^*\ge(C_\xi(z/b_\xi)^2-o(1))R$ tomando $t=2C_\xi z/b_\xi^2$. No se afirma que la premisa se cumpla para $\xi$ arbitrariamente negativo.

## 5. Tres depósitos de reserva comprobables

### 5.1. Certificación en el intervalo unidad

El [verificador](verificar.py) acepta las tablas siguientes. Aquí $a$ y $b_0$ son los parámetros de (8). En la última columna figura un techo en unidades de $10^{-9}$ para la integral de (15), con los dos redondeos indicados abajo.

| Plan | $N$ | Filas | Términos antes de reflejar | $b_0$ | $a$ | Techo |
|---|---:|---:|---:|---:|---:|---:|
| [19](reserva19.json.xz) | 960 | 12 161 | 108 731 | 0,19 | 0,37075 | 370 748 838 |
| [48](reserva48.json.xz) | 960 | 12 828 | 110 250 | 0,48 | 0,124461 | 124 460 052 |
| [50](reserva50.json.xz) | 1 920 | 67 462 | 581 283 | 0,50 | 0,10847 | 108 460 631 |

Adaptamos [B-224, §§5.1 y 5.2](../defecto_mitad/informe.md) al exceso de carencia sobre un umbral positivo. Cada fila $(k,d_0,a_0,v,w)$ gasta $w/10^{14}$ en los pasos $t'=(k+d_0 s)/N$, $0<s<1$, con $1\le k<k+d_0\le N/2$. La suma gastada en cada celda de pasos no excede uno. Se consideran las posiciones
$$
       x_j=(a_0+jk+(v+jd_0)s)/N,\qquad j\ge0,\quad a_0+jk<N,
$$
mientras estén en $[0,1]$. Se elige esta orientación o la reflejada con igual probabilidad. El primer término tiene fase entre cero y $t'$ por las dos comprobaciones en $s=0,1$. En cada orientación los puntos retenidos pertenecen a la misma progresión. La densidad de depósitos de un término en su intervalo de recorrido es $wd_0/(2\cdot10^{14}|v+jd_0|)$ por cambio de variable, con el mismo valor en el intervalo reflejado. Se excluye la velocidad cero. Los extremos del recorrido están en la malla, incluido el posible recorte por arriba. Aunque hubiera otros términos aprovechables, basta la contribución comprobada.

El programa suma esas densidades, redondeadas por defecto a múltiplos de $10^{-24}$, para obtener $w_0(x)$ constante por celda. La cota superior $r$ de $\log N-b_0$ usa el redondeo hacia arriba a la misma unidad. Se reduce el argumento del logaritmo a $[1,2]$ por potencias de dos. Para $1\le z\le2$, con $y=(z-1)/(z+1)$, se suma $2\sum_{j=0}^{23}y^{2j+1}/(2j+1)$ y se acota la cola por $2y^{49}/(49(1-y^2))$. Se verifica
$$
                        \int_0^1(r-w_0(x))_+\,dx<a .              \tag{15}
$$
También se comprueba $C>0{,}30980826$ usando $\log 2<0{,}69314718056$ y la suma hasta grado 18 de la serie de $e$. Esta precisión del logaritmo importa para la octava cifra del coeficiente.

### 5.2. Paso a los primos

Se emplea la distribución uniforme para $P<p\le n/N$. Su cobertura es $1-(\log N+o(1))/L$ en cada punto. El intervalo $(1/N,1/2]$ se divide en celdas iguales, tantas como primos entre $n/N$ y $n/2$, y se emparejan por orden con ellos. El teorema de los números primos da celdas de longitud $(1+o(1))/Q$ y distancia $o(1)$ entre cualquier $t'$ de una celda y su $p/n$, uniformemente. Se promedia cada plan sobre la celda asociada, usando las masas sobrantes en clases arbitrarias.

Para un término de la orientación directa usamos $\lfloor nx_0\rfloor+jp$ y para la otra su reflejo en $(n+1)/2$. Se desplaza la clase completa por un entero común uniforme en $[-\eta n,\eta n]$, con $\eta>0$ fijo en esta transferencia y distinto del radio $h$ de §2. Los puntos antes del desplazamiento están a distancia normalizada $\epsilon_n=o(1)$ de sus objetivos continuos, pues $j\le N$ con $N$ fijo. Incluimos $2/n$ en $\epsilon_n$. En el interior $2\eta<i/n<1-2\eta$, un término continuo a distancia a lo sumo $\eta-\epsilon_n$ acierta en $i$ con probabilidad $1/(2\lfloor\eta n\rfloor+1)$. En una misma orientación los términos son distintos y no hay doble cobro del sitio.

Así, si $U_i$ es la cobertura de reserva completa, $(L(1-U_i)-b_0)_+$ está acotada en el interior por el promedio de $(r-w_0)_+$ sobre el intervalo de centro $i/n$ y radio $\eta-\epsilon_n$, más $o(1)$ uniforme. Es la convexidad de la parte positiva aplicada a la media de los depósitos. Al promediar en $i$, el número de intervalos que contienen a un $x$ dado es a lo sumo $2n(\eta-\epsilon_n)+1$. Cerca del borde la distribución uniforme sola da una cota $O_N(1)$. Por (15),
$$
      \limsup_n\frac1n\sum_I (L(1-U_i)-b_0)_+ \le a+O_N(\eta).
$$
Tomando $\eta$ arbitrariamente pequeño y usando el margen estricto de (15) se deduce (8) para todos los subconjuntos, con un único plan elegido antes de consultarlos. Los errores $o(1)$ de (8) se multiplican por $tR$ en (10). No se está usando una transferencia con error $o(Q)$ para detectar directamente una diferencia de orden $R$.

### 5.3. Números que se pueden usar

Son válidos los tres pares siguientes en (1). Cada fila define una distribución nueva, con sus propios topes simultáneos.

| Plan | $t$ | $k$ |
|---|---:|---:|
| 48 | 1 | 0,1896 |
| 50 | 0,97 | 0,18996 |
| 19 | 2,86 | 0,13137 |

En efecto se comprueba (11) con la cota inferior racional de $C$. Para los primos bajos solos, (12) con $H\ge H_0^*>0{,}537282Q$, plan 19 y $t=2{,}86$ da
$$
                        H>H_0^*+0{,}238R.                         \tag{16}
$$
Aunque la diferencia es de orden menor que $Q/L^j$ para todo $j$ fijo, esto da una desigualdad estricta de los dos óptimos exactos a cada tamaño suficientemente grande.

## 6. El primer primo que recibe dos sitios

Para un conjunto de superiores $T$ sea $P_n^*(T)$ el mínimo, entre las coberturas fraccionarias completas, de la masa asignada a parejas de diferencia en $T$. Es el precio de B-224 con coste uno ahí y cero fuera, ahora para cualquier $T$ que puede cambiar con $n$. El conjunto factible es un politopo compacto no vacío para $n$ suficientemente grande por [B-107](../fraccional/alcance.md).

Para cualquier fila de §5.3 y todo $T$ con $P_n^*(T)>0$ se obtiene, en todo reparto entero con $V\le kR$,
$$
          |J\cap T|+V\ \ge\ kR+\frac{P_n^*(T)}{1-t\nu}.            \tag{17}
$$
En (1) se retira de $J\cap T$ la cantidad $\min(kR-V,|J\cap T|)$, incluso con una última retirada fraccionaria. Si se retirase todo, la cobertura construida no usaría ninguna pareja de $T$ y el óptimo sería cero. En el otro caso su coste es a lo sumo $(1-t\nu)(|J\cap T|-kR+V)$. Esto prueba (17) sin pérdida de una unidad por redondeo.

Sea $a_n$ como en §1.2. La necesidad de alguna pareja se sigue de $H_0^*>0{,}537282Q$ y la masa superior $(1/2+o(1))Q$. El máximo de la primera diferencia relativa se realiza, ya que las posibles primeras diferencias pertenecen a un conjunto finito. Para $T=(n/2,a_n n]\cap\mathbb P$ se tiene $P_n^*(T)>0$. De ser cero se alcanzaría el mínimo y la primera pareja quedaría estrictamente a la derecha del máximo. Usar un intervalo abierto por la derecha perdería esta conclusión. Con el plan 50,
$$
             \boxed{\quad |J\cap T|+V>0{,}18996R .\quad}            \tag{18}
$$
Si $V>0{,}18996R$ la afirmación es automática. En caso de igualdad se aplica (17).

En particular, en **cualquier** reparto con $V=o(R)$ se cumple eventualmente
$$
               \frac{\min J}n<a_n-0{,}1899\,\nu.                   \tag{19}
$$
Más precisamente hay más de $0{,}00005R$ parejas estrictamente por debajo de ese nuevo límite, para todo $n$ grande en esa sucesión. Por [Guth y Maynard, corolario 1.3, pp. 2–3](https://arxiv.org/pdf/2405.20552v2#page=2), el número de primos entre $a_n n-0{,}1899 n\nu$ y $a_n n$ es $(0{,}1899+o(1))R$. En efecto el extremo inferior $x$ es comparable a $n$, $y=0{,}1899 n\nu=x^{1-\delta+o(1)}$, y $17/30+1/10<1-\delta<0{,}99$. También $\log x/L\to1$. Incluir ambos extremos cuesta a lo sumo una unidad. Restar los primos de esa franja en (18) da la afirmación, ya que no se repiten diferencias.

La comparación es con $a_n$, cuyo valor se determina **en el mismo tamaño** con fracciones. Como $\nu=o(1/L)$, (19) no desplaza por una constante el límite $a_*$ de B-224. La conclusión es condicional a un reparto con pocos huecos. No se afirma que exista tal reparto entero.

## 7. Precios no negativos e importancia de los cuantificadores

Para cualquier familia de costes finitos $c_p\ge0$ escribo $P_n^*(c)$ para el mínimo coste fraccionario. Fijada una elección entera con $V\le kR$, para todo $(b_p)$ de (1) la **misma** construcción satisface
$$
 P_n^*(c)\ \le\ \text{coste de la construcción}
             \ \le\ (1-t\nu)\sum_{p\in J}b_p c_p.                  \tag{20}
$$
La última cota vale simultáneamente para todos los costes. Si se fija un coste antes de elegir $b_p$, se pueden quitar primero las diferencias de precio más alto hasta sumar $kR-V$ o agotar $J$. Esa elección final sí depende del precio. No se afirma que un solo vector minimice todos los costes.

En (17) usamos $1/(1-t\nu)\ge 1+t\nu$ y los minorantes de [B-224, (9)](../defecto_mitad/informe.md). Para $V=o(R)$, en el mismo reparto entero valen las dos filas siguientes para $n$ suficientemente grande. Escribamos $T_\alpha=(n/2,\alpha n]\cap\mathbb P$.

| Conjunto | Exceso de $\#(J\cap T)+V$ sobre $P_n^*(T)$ | Plan para la comparación |
|---|---:|---:|
| $T_1$ | mayor que $0{,}23799R$ | 19 |
| $T_{3/4}$ | mayor que $0{,}19342R$ | 50 |

Para la primera fila basta $P_n^*(T_1)>0{,}037282Q$ y para la segunda $P_n^*(T_{3/4})>0{,}0035738Q$. Estas desigualdades estrictas para $n$ grande usan holgura en los coeficientes del límite. La primera columna numérica resulta respectivamente de $0{,}13137+2{,}86\cdot0{,}037282$ y $0{,}18996+0{,}97\cdot0{,}0035738$. El mismo $J$ soporta las dos cargas. No se suman los recuentos, ni se impone que las dos distribuciones fraccionarias auxiliares coincidan.

## 8. Mejora si se gana una raíz en los pesos

Esta sección da una implicación separada. No se usa en §§1–7. En paralelo, el autor de B-228 ha propuesto un refuerzo por celdas de producto. Para poder utilizar una versión revisada sin depender del detalle de su obtención, especifico aquí la hipótesis suficiente:
$$
 \sum_{i\in I}f_i G(i)\ge
  (C d^{3/2}-o(1))R,\quad 0\le f_i\le1,\quad
  |f_{i+1}-f_i|\le 1/h,\quad n^{-1}\sum f_i=d+o(1),\quad W=o(n). \tag{21}
$$
La coma final de la fórmula enumera hipótesis. Una cota con $d^2/\sqrt{n^{-1}\sum f_i^2}$ en lugar de $d^{3/2}$ basta para $d$ separado de cero por $f_i^2\le f_i$. Para los pesos de §2.1, la diferencia de dos ventanas contiguas es el cociente por $h$ de una diferencia de dos indicadores. Por tanto (21) permite el cambio $Cd^2\to C d^{3/2}$ en (10). Para $x\ge0$,
$$
                 t b_0 x-Cx^{3/2}\le\frac{4(t b_0)^3}{27 C^2}.
$$
Basta maximizar el cúbico en $\sqrt x$. En (11) y (12) esto sustituye el término $t^2b_0^2/(4C)$ por el del miembro derecho. El [control](verificar.py) comprueba las nuevas cifras bajo esta hipótesis.

| Plan | $t$ | $k$ en (1) si se cumple (21) |
|---|---:|---:|
| 48 | 0,857 | 0,21439 |
| 50 | 0,822 | 0,21467 |
| 19 | 2,29 | 0,16884 |

Con (21), en (13) se puede tomar $0{,}07475$ usando $t=0{,}417$ y la reserva uniforme. En (16) se puede tomar $0{,}25421$ con el plan 19. En (18) vale $0{,}21467$ y en (19) vale $0{,}2146$, con más de $0{,}00006R$ parejas antes de ese segundo límite. En la tabla de §7 valen respectivamente $0{,}25421$ y $0{,}21760$. No se ha supuesto que una primera pareja entera sea posible en el límite del intervalo calculado.

## 9. Pruebas de esfuerzo, reproducción y límites

* En (3), la longitud de cada intervalo de preimágenes puede ser menor que $h$. Una estimación con masa total exactamente $dn$ en vez de $\tau n$ perdería el control para módulos pequeños.
* El test finito usa los sitios de 0 a 11, traslación de los 12 sitios de la prueba. Para (9) usa todas las repeticiones de las clases bajas. No se invoca (2) a este tamaño. Se enumeran todas las elecciones para los primos 3, 5, 7 y 11 y todos los repartos permitidos. Hay 1 251 casos contando multiplicidades de elección, 186 fibras dobles y 261 recortes de una opción doble en los cuatro traslados. La retención del segundo sitio es de un tercio. Se cotejan (9) punto por punto y su suma de errores con enteros.
* La afirmación para $\mathcal B$ en (13) necesita $H^*>0$. El caso de reservar ninguna banda y obtener $H^*=0$ en el corte crítico corresponde justamente a la capacidad de cubrir fraccionariamente. La construcción en ese caso da una distribución con topes. Por sí sola no prueba un hueco entero.
* Desde la raíz, `python3 research/packets/brecha_parejas/verificar.py` debe terminar en `CONTROL_OK`. Con `--self-test` se altera el gasto de una fila, se exige el rechazo por presupuesto y el código 10. Los métodos y los parámetros de [búsqueda de las tres tablas](busqueda.md) permiten repetir la parte numérica. El estado del optimizador de coma flotante no es premisa de la prueba.
* Se usó el enunciado de [Guth–Maynard, versión 2](https://arxiv.org/abs/2405.20552v2), PDF SHA-256 `915392cf7d0ecd108479814a9a1481e23423ef63415776471cec3975ae482cae`. Sin esa referencia (18) y las cuotas de §7 se mantienen. El teorema externo se usa solo para convertir una distancia en número de primos en una distancia entre sus valores.
* Esta prueba es escrita. Las partes no elementales del análisis de las incidencias se concentran en (7), que interviene en (2). Las fórmulas del apartado 2.4 permiten auditar por separado la construcción de §3 y la existencia de una separación a menor escala. El avance sobre los óptimos exactos tiene orden menor que $Q$ y no mejora el exponente límite.

**Primer paso siguiente.** Aislar el recuento en (7) donde la tercera etiqueta cae en un término que lleva un número creciente de otras etiquetas. Una reducción de su lado derecho por una potencia, una vez justificada uniformemente para los sitios retenidos, aumentaría la escala de (2). Hay que volver a comprobar el coste del borde y el régimen de $W_f$ antes de usarlo para pesos no uniformes.
