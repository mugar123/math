# B-229 · Dictamen independiente sobre el defecto y las parejas

Revisión de Codex, agente `lectura_brecha_parejas`, 26 de diciembre de 2026. La [propuesta](../../packets/brecha_parejas/informe.md) es del orquestador. Base `7e053a7197a222c20694511fd1208bdc589e60e1`, copia `2a52144bb43fa4799c6459cff69f8b61addfaba0`, versiones 65/9/104. Solo cambia la reserva de la tarea en el catálogo, sin remoto en esta copia.

## Intento inicial de refutación

Examino si al corte estricto $P=n^{1/e}$ y para cada tamaño grande puede fallar la separación del mínimo de huecos entero frente al fraccionario para alguna subfamilia superior de defecto positivo, o la anticipación de la primera pareja en algún reparto entero con $o(R)$ huecos finales. Empiezo por poner todo el error de la suma de cruces al borde derecho y en primos cerca de la raíz, y por intentar hacer fallar la construcción en el borde izquierdo. Bastaría un solo error no uniforme a la escala usada, una opción doble cobrada dos veces, un gasto de paso mayor que uno o un precio nulo en la ventana cerrada para invalidar el paso correspondiente. El criterio de parada es aislar el primer fallo con su alcance residual o reconstruir las implicaciones y contrastar las constantes. La cuestión de la existencia de las coberturas enteras del #688 queda aparte.

## Dictamen y alcance

**Sin objeción matemática a §§1–7 como afirmaciones de existencia y desigualdades eventuales.** Entiendo «existe una sola cobertura» en §1.1 como «existe una misma cobertura para todos los precios». Los cuantificadores son, para cada fila de constantes, todo $n$ suficientemente grande, todo reparto entero, todo vector $b$ que cumple (1), alguna distribución admisible y, por último, todo precio finito no negativo. Una afirmación de unicidad carecería de justificación. Cuando se aplican los márgenes estrictos de (11) queda masa sobrante para opciones individuales que se puede distribuir de distintas maneras. Tampoco se minimizan todos los precios simultáneamente. El ejemplo exacto de §6 de esta revisión separa ambas lecturas.

| Bloque de B-229 | Alcance que considero probado |
|---|---|
| (2)–(7) | Con $W=o(n)$, para todos los subconjuntos, con el mismo promedio unilateral y exponente $2$ de la densidad. La entrada de [B-218](../../packets/incidencias_altas/informe.md) es su (8) para índices ordinarios. |
| (8)–(11), (15) | Los tres planes sirven, uno por vez, para cualquier reparto con presupuesto (1). Sus parámetros cubren todos los conjuntos de sitios deficitarios. |
| (12)–(14), (16) | Si $H^*>0$, en la familia exacta de primos de §4, incluso cuando $H^*/Q$ tiende a cero. La extensión con $P_\xi$ y parámetro $z$ requiere $H^*\ge zQ$. |
| (17)–(20) | Comparaciones a igual tamaño. (17) requiere $P_n^*(T)>0$ y $V\le kR$. (18) vale sin hipótesis sobre $V$. La distancia y la cuota de (19) requieren $V=o(R)$ y una estimación de primos en intervalos cortos. |
| §8 | La implicación desde (21) y las cifras reforzadas son correctas. Esta revisión no establece (21) ni evalúa la propuesta paralela para probarla. |

## 1. Prueba de (2) y dos escalas de error

Usaré $u=1/e$, $P=n^u$, $L=\log n$, $Q=n/L$, $\delta=(3u-1)/2$, $R=n^{1-\delta}/\sqrt L$, $\nu=R/Q$, $h=\lfloor n^{9/10}\rfloor$. La familia $\mathcal A$ consta de los primos de $(P,\sqrt n]$, con **una clase por primo**. Escribo $D$ para su grado, $G=(D-1)_+$ prolongado por cero, $W=\sum G$, $\Omega=\{D\ge2\}$. Con $E\subset I=\{1,\ldots,n\}$ de tamaño $dn$,
$$
  h f_i=\#(E\cap[i,i+h)),\qquad
  h\sum_i f_i=\sum_{y\in E}\min(y,h),\qquad
  W_f=\sum f_iG(i)=\sum_{y\in E}\overline G(y).
$$
Cada $y$ da una ventana de preimágenes. Frente a la longitud efectiva dividida por el módulo, el error de una clase es a lo sumo uno. Después de sumar y dividir por $h$ queda (3), con $\tau n=\sum f_i$ y $|\tau-d|\le h/n$. Sustituir $\tau$ por $d$ en (3) sería falso para $E=\{1\}$, módulo dos, residuo cero y $h>2$. El error sería $1/2$ frente al tope $1/h$.

Supóngase que (2) falla con una pérdida fija en unidades de $R$. Como $W_f\ge0$, necesariamente $d$ queda separado de cero y $W_f\le n^{0{,}97}$ al pasar a la sucesión del fallo. Mantengo $W=o(n)$ como premisa separada. Esta forma de contradicción admite conjuntos elegidos con todos los demás datos. Escribo $\mathcal A_0$ para la parte hasta $n^{0{,}43}$, $D_0$ para su grado y $m_0,m$ para las sumas de recíprocos de $\mathcal A_0,\mathcal A$. Tienden a $\log(0{,}43/u)>0$ y $1-\log 2>0$ por el teorema de los números primos.

Para coeficientes reales centrados por $\sum c_p/p=0$, con $I_p$ los indicadores y $\|Z\|_f^2=\sum_\Omega f_i Z(i)^2$, la identidad exacta es
$$
 \left\|\sum c_p I_p\right\|_f^2
 =\sum_p c_p^2\sum_\Omega f_i I_p(i)
  -\tau n\sum_p c_p^2/p^2+
   \sum_{p\ne q}c_pc_q
          \left(\sum_I f_i I_p(i)I_q(i)-\frac{\tau n}{pq}\right).
$$
Los términos de índices distintos ya están en $\Omega$ y representan una sola clase módulo $pq$. La diagonal positiva cuesta a lo sumo $2W_f\max|c_p|^2$. En $\mathcal A_0$, para coeficientes acotados, el último término tiene módulo $O((n/h)n^{0{,}86})=O(n^{0{,}96})$. Esto da (4) con error $o(n/L^2)$. Sin centrar, la misma expansión para $D_0$ añade $\tau n m_0^2$ y el descuento por $p^{-2}$ es $O(n/P)$. Así $\|D_0\|_f^2=dnm_0^2+o(n)$.

Hasta la raíz uso coeficientes $1-(m/m_0)1_{p\in\mathcal A_0}$ y peso uno. En la última suma el error por pareja es a lo sumo uno. Como $|\mathcal A|=O(\sqrt n/L)$,
$$
  \|D-(m/m_0)D_0\|_f^2\ll W+n/L^2=o(n).
$$
La desigualdad triangular da $\|D\|_f^2=dnm^2+o(n)$. **Aquí no se ha probado un error $o(n/L^2)$**. Para $b>1$, $0<\xi<b-1$ fijos defino $S_0=(P,(1+\xi)P]\cap\mathbb P$, $S=(P,bP]\cap\mathbb P$ y $s_0=|S_0|$, $s=|S|$. Sean $D_S$ y $X$ los grados de $S$ y $S_0$, $\alpha=\sum_{S_0}1/p$, $Y=\sum_S(P/p)I_p$ y $\beta=\sum_S P/p^2$. Entonces la identidad útil es
$$
 X-\frac{\alpha}{m}D
   =X-\frac{\alpha}{m_0}D_0
    -\frac{\alpha}{m}\left(D-\frac m{m_0}D_0\right).
$$
Para $Y$ se reemplaza $\alpha$ por $\beta$. Las primeras diferencias están centradas en $\mathcal A_0$ y el segundo factor exterior es $O(1/L)$. Las dos normas cuadradas resultan $o(n/L^2)$. Esta distinción permite $W$ tan grande como $o(n)$ aunque $W_f$ deba ser pequeño en la sucesión considerada.

Por suma parcial, $\alpha,\beta\asymp_{\xi,b}1/L$. Si la suma de los dos errores cuadráticos anteriores es $\epsilon_n n/L^2$, se pueden excluir los desacuerdos relativos mayores que $\epsilon_n^{1/4}+1/L$. El coste en $\sum f_iD^2$ es $O_{\xi,b}(n\sqrt{\epsilon_n})$. Los grados inferiores a $L^3$ cuestan $\le 2L^3W_f=o(n)$. Después de estas dos retiradas $D\ll_{\xi,b} L X\le O_{\xi,b}(L D_S)$. Dos sitios distintos comparten a lo sumo dos primos de $S=(P,bP]\cap\mathbb P$ por $P^3>n$. Si hay $j$ sitios de grado $D_S>2\sqrt s$ y suman grado $v$, con $s=|S|$, Cauchy en los primos da $v^2/s\le v+2j(j-1)\le v+v^2/(2s)$. El coste de retirarlos es $O_{\xi,b}(L^2 s^2)=o(n)$ por $v\le2s$ y $D_S\le s$. Queda (6), incluidos conjuntos con muchos pesos cero.

### Qué aporta (8) de B-218

Leí en B-218 los §§1–4, el §7 y el apéndice pertinentes, y cotejé la [reconstrucción independiente](../lectura_incidencias/informe.md) de esa estimación. Uso su alcance admitido. Las filas son las parejas **distintas no ordenadas** de $S_0=(P,(1+\xi)P]\cap\mathbb P$, mientras los terceros se buscan en todo $S$. Los puntos $(pq:z_e:1)$ son primitivos, de altura $\le n$ eventualmente y distintos por factorización única. Para $K=\lceil n/P^2\rceil$ cada fila usa el índice $0\le t<K$, con representante positivo $1\le z_e\le pq$. Un tercero da a lo sumo un sitio. El recorte es por $D_S\le2\sqrt s$ y se conservan todas las marcas de ese recorte en la media. Con $N=\binom{s_0}2=n^{2u+o(1)}$, se satisface $N\ge n^{1-u+\eta}$ con $\eta>0$ fijo por $3u-1>0$.

En particular el descuento temporal de marcas en B-218 es $O_{\epsilon,b}(K)=o(\sqrt{sK})$ por fila en media. Cauchy para el vector que repite $w_r=P/r$ en sus $K$ índices da el factor $\sqrt{K\sum w_r^2}$. La constante cuadrática antes del límite en el grado de interpolación es $(8/3)(1+\epsilon/u)+o(1)$. Al enviar $\epsilon$ a cero queda la cota de su (8) con error **aditivo** $o(\sqrt{sK})$. Es aplicable porque $\sum w_r^2=P\beta$ y $P\beta/s\to1/b>0$. Multiplicar por $2N=s_0(s_0-1)$ da (7). No se requiere uniformidad al hacer crecer $b$ con $n$.

En cada sitio retenido la contribución de los terceros, sumada sobre las dos ordenaciones de cada pareja inicial, es al menos $X(X-1)(Y-2)$. Allí $X,Y\gg_{\xi,b}L^2$. Multiplicar por $f_i\le1$ conserva la comparación con (7), sin pasar estos pesos al lema de B-218. Aplicando Cauchy a $\sqrt{f_iD(i)}$ y $\sqrt{f_iD(i)^3}$ sobre $\Omega'$,
$$
 (\sqrt{8/3}+o(1))s_0^2\sqrt{KP\beta}
 \ \ge\ (1-o(1))\frac{\alpha^2\beta}{m^3}
 \frac{(dnm^2)^2}{W_f}.
$$
El denominador es positivo por (6) y $\sum_{\Omega'} f_iD(i)\le(1+o(1))W_f$ por el umbral $L^3$. Con $s_0\sim\xi P/(uL)$, $\alpha\sim\log(1+\xi)/(uL)$ y $\beta\sim(1-1/b)/(uL)$ se obtiene
$$
 W_f/R\ge(1-o(1))d^2m\left(\frac{\log(1+\xi)}{\xi}\right)^2
            \sqrt{\frac{3(1-1/b)}{8u}} .
$$
El orden $n\to\infty$, $\xi\downarrow0$, $b\to\infty$ da (2) con $C=(1-\log 2)\sqrt{3e/8}$. La contradicción inicial prueba la uniformidad sobre $E$ y sobre perfiles con $W\le r_n n$ para cada $r_n\to0$. No se deduce una tasa común a todas las sucesiones $r_n$.

La variante de §2.4 también funciona. La terna ordenada de $S_0$ acierta a lo sumo una vez, por lo que la suma de $X(X-1)(X-2)$ es $\le s_0^3$. El mismo cálculo da factor $m(\log(1+\xi)/\xi)^3$ frente a $d^2 n^{2-3u}$. Al pasar a $h'=\lfloor n^{0{,}88}\rfloor$ el error de (4) es $O(n^{0{,}98})=o(n/L^2)$ y $h'=o(n^{2-3u})$. Las constantes posteriores se deben recalcular. Esta variante elemental de la estimación de incidencias sigue requiriendo resultados sobre primos para la transferencia y la distancia de (19).

## 2. Del reparto a (10) y a la rama positiva de (12)

En la mitad inferior $P<p\le n/2$ se usa una distribución por primo sobre clases completas. Para $n/2<p\le n$ hay opciones de un sitio, incluso si su clase contiene dos, y opciones de dos sitios con diferencia $p$. Si $n/2$ es primo, entra en los bajos. Si $n$ es primo, solo ofrece un sitio por opción. Para una elección entera se asigna a cada sitio libre tras los bajos y cubierto al final **exactamente un** testigo superior. Sean $J$ las diferencias de sus fibras dobles y $V$ los huecos finales. Si $V\le kR$, el número total de incidencias es $\le n\sum_{P<p\le n}1/p+\pi(n)=(1+o(1))n$. Restar la unión $n-V$ y usar monotonía del exceso da $W=o(n)$ uniformemente.

Sea $l_i$ el grado entero de todos los bajos. Se cumple
$$
 l_i+1_{\text{sitio asignado}}\ge 1+G(i)-1_{\text{hueco final}}.
$$
Para cada $p\in J$ pongo $1-b_p$ de error adicional en el segundo sitio y llamo $q_i$ a la suma de estos errores y el indicador de hueco. En el traslado $j$ se suman $j$ al residuo bajo y a los puntos asignados, manteniendo el segundo con probabilidad $b_p$. Las opciones que pierden ambos puntos y las vacías se completan con un sitio. Para $i>j$ la preimagen $i-j$ aporta la desigualdad anterior, ya descontado el segundo punto con su probabilidad de exclusión. Para $i\le j$ basta conceder una unidad de error. Sirve por tanto
$$
 e_i=\frac1h\sum_{j=0}^{h-1}
 \left(1_{i\le j}+1_{i>j}q_{i-j}\right),\qquad
 \sum e_i\le (h-1)/2+V+\sum_{p\in J}(1-b_p),
$$
extendiendo $q$ por cero fuera. No se pierde otro borde en (9). Las parejas solo se registran cuando sobreviven ambos sitios y su masa media es $\le b_p$.

Mezclo estos grados $A_i$ con reserva de grado bajo $U_i$ y masa $\lambda=t\nu<1$ por primo. Si $E$ es el conjunto exacto de carencias antes de gastar las opciones individuales libres, su suma $Z$ satisface
$$
 \begin{aligned}
 Z&\le(1-\lambda)\sum e_i+\lambda\sum_E(1-U_i)
                       -(1-\lambda)\sum_E\overline G(i)\\
  &\le(1-\lambda)\big(V+\sum_{p\in J}(1-b_p)\big)
    +\big(ta+tb_0d-Cd^2+o(1)\big)R .
 \end{aligned}
$$
He usado $h=o(R)$ y $\lambda Q=tR$. En el término negativo se aplica primero la **cota inferior** (2) y solo después se absorbe $\lambda Cd^2=o(1)$. No haría falta que $\lambda W=o(R)$. El peor término variable está acotado por $(tb_0)^2/(4C)$, con máximo en la semirrecta en $d=tb_0/(2C)$. Restringir a $0\le d\le1$ solo puede reducirlo. Hay $(t/2+o(1))R$ de opciones libres superiores. Cualquier masa de cada primo puede fraccionarse entre todos los sitios, así que para (1) y (11) se obtiene cobertura con topes $(1-t\nu)b_p$. Los dos conjuntos consultados en (2) y (8) son el mismo $E$ aunque se decidan después de fijar la reserva. El máximo del lado derecho de (11) en $t>0$ si $a<1/2$ está en $2C(1/2-a)/b_0^2$, con valor $C((1/2-a)/b_0)^2$. El criterio conserva la desigualdad estricta para $k$.

Ahora sean $\mathcal B\subset(n/2,n]\cap\mathbb P$, $M=|\mathcal B|$, $H$ el mínimo entero y $H^*$ el agregado fraccionario para los mismos bajos y $\mathcal B$. Se permiten clases superiores completas. Existen ambos mínimos por finitud o compacidad y continuidad. El plan uniforme en los bajos da $H^*\le H_0^*\le(\log2+o(1))Q$. Para $H=o(n)$ tomo un óptimo entero, uso $V=H$ y $b_p=1$ y promuevo cada opción superior a su clase completa. El grado solo aumenta. Después de repartir la reserva $\lambda M$,
$$
  H^*\le (Z-\lambda M)_+
   \le \left((1-\lambda)H+
            [ta+(tb_0)^2/(4C)+o(1)]R-\lambda M\right)_+ .
$$
Si $H^*>0$, el interior es positivo. Restar da (12) con **ambos** signos positivos en $\lambda(H+M)$. Borrar el factor $1-\lambda$ ante $H$ en este paso perdería $\lambda H$. Con $H^*=0$ no se puede descartar la rama nula, ni cuando el interior es estrictamente negativo.

Esta prueba es uniforme para $t$ y reserva fijos. Ante una sucesión que violase (12) con margen fijo en unidades de $R$, extraigo una subsucesión con límite de $H/n$. Si es cero sirve la prueba anterior, sin necesitar $H=O(Q)$. Si es positivo, $H^*=O(Q)$, $\lambda H=o(H)$ y $\lambda M=O(R)=o(H)$ lo impiden. Se cubren así los cambios de $\mathcal B$ con $n$ y defectos positivos arbitrariamente pequeños.

## 3. Minorantes y cambio de corte

Para los números usados aquí hay una vía directa a partir de [B-222, §§2–3](../../packets/paresfinales/informe.md) y su [contraste racional](../lectura_pares/informe.md). Para un perfil fijo $0\le f\le1$ de la tabla y $T_\alpha=(n/2,\alpha n]\cap\mathbb P$, el peso de todos los sitios menos la suma de los máximos $M_f(p/n)$ de los primos **fuera** de $T_\alpha$ es por lo menos
$$
             |T_\alpha|+(D_\alpha(f)-o(1))Q .
$$
Se completa cada clase a una progresión continua admisible. El error del máximo respecto del área dividida por el paso queda acotado por la variación total, y fuera de un entorno de cero solo hay finitos cortes. Esto permite el paso a la integral mediante el teorema de los números primos con resto clásico y suma parcial, conservando el extremo inferior estricto. Como la cota es lineal en los aciertos y el peso está en $[0,1]$, sigue valiendo para el defecto positivo tras promediar. En una cobertura fraccionaria completa cada primo de $T_\alpha$ proporciona como máximo uno más su masa de parejas en peso de sitio. Los minorantes certificados para $D_1$ y $D_{3/4}$ superan $0{,}0372820244$ y $0{,}0035738426$. Por tanto eventualmente
$$
 H_0^*>0{,}537282Q,\qquad P_n^*(T_1)>0{,}037282Q,\qquad
 P_n^*(T_{3/4})>0{,}0035738Q .
$$
La holgura antes de truncar absorbe los errores en unidades de $Q$. Así verifico las entradas de [B-224, (9)](../../packets/defecto_mitad/informe.md) utilizadas en B-229 sin necesitar su expansión de segundo orden.

Cada superior reduce el defecto a lo sumo en dos. Resulta $H+M\ge H^*+M\ge\max(M,H_0^*-M)\ge H_0^*/2$. Con $(a,b_0)=(0,\log2)$ y $t=0{,}346$ se obtiene (13). Para $M=0$ el plan 19 da (16) usando $H\ge H_0^*$ sin dividir por dos. Si el tramo entero termina en $\beta n$, $0<\beta\le1/2$ fijo, contiene $\mathcal A$ eventualmente, el defecto mínimo fraccionario solo aumenta y el plan uniforme tiene $b_0=\log(1/\beta)$. Elegir $t=2C\cdot0{,}537282/b_0^2$ da el límite inferior (14).

Para $P_\xi=e^\xi P$ de §4.3 se usan todas las clases disponibles al estimar capacidad y la reserva. En el exceso basta el subtramo desde $P'=e^{\xi_+}P$, $\xi_+=\max(\xi,0)$. El exponente interior $u'=u+\xi_+/L$ está eventualmente en $[1/e,0{,}37]$, conserva la separación de $0{,}43$ y permite (8) de B-218 a lo largo de la sucesión. El coeficiente continuo tiende a $C$ y $n^{(3-3u')/2}/\sqrt L=e^{-3\xi_+/2}R$. Por suma parcial la carencia uniforme por sitio es $(\log(1/\beta)+e\xi+o(1))/L$, incluso si cambia de signo. Tomar $b_\xi=\max(1,\log(1/\beta)+e\xi)$ da el mayorante anunciado y $H^*=O_{\beta,\xi}(Q)$. Sustituir en (12) con $M=0$, $H\ge H^*\ge zQ$, $t=2C_\xi z/b_\xi^2$ prueba el resultado. Para $\xi$ acotado variable se puede fijar una minoración común de $C_\xi$ y una mayoración común de $b_\xi$, o extraer una subsucesión convergente y optimizar en su límite. Esta observación conserva $\beta$ y $z>0$ fijos. No justifica un extremo superior que tienda a cero ni garantiza la premisa para todos los cortes.

## 4. Contraste de las tres reservas de §5

En una fila $(k,d_0,a_0,v,w)$, los dos extremos del término $j$ en unidades de malla son $l=a_0+jk$ y $r=a_0+v+j(k+d_0)$. El origen queda entre cero y el paso por interpolación de sus extremos. El paso es siempre positivo y los índices permitidos por $l<N$ y por $x_j\le1$ forman un prefijo. La velocidad efectiva antes del recorte es $(r-l)/N$. La parte depositada en cada celda atravesada es $wd_0/(2\cdot10^{14}|r-l|)$ y, por reflexión, lo mismo en la celda simétrica. Si $r>N$ la longitud se acorta, pero se sigue dividiendo por $|r-l|$. La reflexión se elige con probabilidad $1/2$, de modo que un solapamiento de los dos recorridos no invalida la suma de densidades.

El [control independiente](control.py) lee las tres tablas por huella y avanza ambas progresiones de extremos por separado. Descompone cada intervalo de paso y de depósito en bloques diádicos y suma de raíz a hojas. Refleja **después** de acumular las celdas directas. Comprueba también el área contra la suma de anchuras por alturas truncadas. Los datos se redondean a la baja por término en unidades de $10^{-24}$. Para acotar el otro redondeo sin emplear el algoritmo del autor uso $N=2^m(15/16)$ y
$$
 -\log(1-1/q)=\sum_{j=1}^{150}\frac1{jq^j}+\theta_q,\qquad
 0\le\theta_q\le\frac1{151(q-1)q^{150}}\qquad(q=2,16).
$$
El exceso de una de las cotas logarítmicas reducidas del autor sobre el valor exacto es
$$
 2\sum_{i\ge1} y^{49+2i}\left(\frac1{49}-\frac1{49+2i}\right)
 \le\frac{4 y^{51}}{49\cdot51(1-y^2)^2},\qquad 0\le y\le 1/3 .
$$
Hay $m$ sumandos reducidos contando repeticiones. Incluso añadiendo esa cota, ambos extremos del intervalo racional para $10^{24}(\log N-b_0)$ producen el mismo techo. Por tanto se reproduce exactamente el redondeo de $r$ indicado en §5.1.

| Plan | Filas | Términos | Decrecientes | Recortados arriba | Máximo gasto por $10^{14}$ |
|---|---:|---:|---:|---:|---:|
| 19 | 12 161 | 108 731 | 10 380 | 15 070 | 99 999 999 999 459 |
| 48 | 12 828 | 110 250 | 10 947 | 13 138 | 99 999 999 999 455 |
| 50 | 67 462 | 581 283 | 59 290 | 57 155 | 99 999 999 999 778 |

| Plan | $N$ | Numerador de (15) sobre $N\,10^{24}$ | Techo por $10^9$ | $10^9 a$ |
|---|---:|---:|---:|---:|
| 19 | 960 | 355918883626735578106121766 | 370748838 | 370750000 |
| 48 | 960 | 119481649829473164964079156 | 124460052 | 124461000 |
| 50 | 1920 | 208244411421789316536802538 | 108460631 | 108470000 |

**Transferencia.** Las clases uniformes hasta $n/N$ aportan $1-(\log N+o(1))/L$ en cada sitio. El apareamiento por orden de los primos restantes hasta $n/2$ con celdas de paso de longitud $\ell=(1+o(1))/Q$ da $\sup|p/n-t'|=o(1)$ por el teorema de los números primos en ese intervalo fijo. La conversión a enteros, incluida la reflexión $x\mapsto n+1-x$ en coordenadas discretas, tiene error normalizado a lo sumo $2/n+N\sup|p/n-t'|$. Amplío esta cantidad en $2/n$ y la llamo $\epsilon_n$. Puedo fijar $0<\eta<1/(4N)$ antes del límite para que $2\lfloor\eta n\rfloor<p$. Para $2\eta<i/n<1-2\eta$ sea $B_i$ el intervalo de centro $i/n$ y radio $\eta-\epsilon_n>0$. Cada término continuo en $B_i$ proporciona un desplazamiento válido del entero correspondiente. Dentro de una orientación los desplazamientos que aciertan son distintos. La contribución del plan al grado en $i$, multiplicada por $L$, es al menos
$$
 \frac{L}{\ell(2\lfloor\eta n\rfloor+1)}\int_{B_i}w_0(x)\,dx
   = \frac{1}{|B_i|}\int_{B_i}w_0(x)\,dx +o(1)
$$
uniformemente porque la tabla está fija. La convexidad de la parte positiva y la cota de $r$ dan para $(L(1-U_i)-b_0)_+$ el promedio de $(r-w_0)_+$ en $B_i$ como mayorante, salvo $o(1)$. Un $x$ aparece en a lo sumo $n|B_i|+1$ de esos intervalos. Los bordes cuestan $O_N(\eta)$ en la media usando solo los uniformes. La holgura de (15) permite fijar $\eta$ pequeño y después $n$ grande. Para cualquier $E$ se suma
$$
  L(1-U_i)\le b_0+(L(1-U_i)-b_0)_+
$$
usando la suma de partes positivas de todo $I$. Esto da (8) para un plan común, con error en escala $Q$ que llega a (10) multiplicado por $\lambda$.

## 5. Precio mínimo, extremo cerrado y distancia

Por [B-107](../../packets/fraccional/informe.md) y su [revisión](../plancontinuo/informe.md), al corte crítico se puede alcanzar grado fraccionario mínimo $1+0{,}14/L$ eventualmente. Su margen certificado es mayor que $0{,}148821703710$ en la escala $L$. Al convertir cada clase superior en todos sus sitios se preserva el grado. Esta es la única entrada de factibilidad que necesito. Los mínimos de precio existen por compacidad de un politopo finito no vacío. Como $H_0^*>0{,}537282Q$ y la banda superior solo tiene $(1/2+o(1))Q$ primos, toda cobertura fraccionaria completa usa al menos una pareja con masa positiva. El máximo $a_n$ de la **primera** diferencia relativa se toma sobre un conjunto finito de posibilidades, sin exigir continuidad del primer índice como función de la distribución.

Para $T$ arbitrario, con $V\le kR$, elijo $(1-b_p)$ en $J\cap T$ con suma $\min(kR-V,|J\cap T|)$ y cero fuera. Es posible incluso con presupuesto no entero. Si $P_n^*(T)>0$ la primera entrada del mínimo ha de ser estrictamente menor que la segunda, pues agotar todas esas diferencias produciría coste cero. El coste obtenido es a lo sumo $(1-t\nu)(|J\cap T|-kR+V)$. Esto da (17), incluido el caso de igualdad $V=kR$. El conjunto $T=(n/2,a_n n]\cap\mathbb P$ tiene precio **positivo** porque el mínimo cero daría una primera pareja mayor que el máximo alcanzable. Con el plan 50 se obtiene (18). Si $V>kR$ basta el propio $V$. No se necesita una cota cuantitativa del precio positivo.

Cotejé [Guth y Maynard, versión 2, corolario 1.3, pp. 2–3](https://arxiv.org/pdf/2405.20552v2#page=2), PDF con SHA-256 `915392cf7d0ecd108479814a9a1481e23423ef63415776471cec3975ae482cae`. Para $x^{17/30+\epsilon}\le y\le x^{0{,}99}$ da $\pi(x+y)-\pi(x)=y/\log x+O_\epsilon(y\exp(-(\log x)^{1/4}))$. Con $x=a_n n-c n\nu$, $y=c n\nu=cR L$, para $c>0$ fijo, se tiene $x\asymp n$, $\log x/L\to1$ y $y=x^{1-\delta+o(1)}$. Cabe $\epsilon=1/10$. En particular hay $(c+o(1))R$ primos en el intervalo cerrado de longitud $y$ porque añadir el extremo izquierdo cuesta a lo sumo uno. Esta cota es uniforme aunque $a_n$ cambie con $n$. El intervalo podría sobrepasar hacia abajo la mitad sin perjudicar la resta. Como hay a lo sumo una pareja por diferencia y $V=o(R)$, quedan estrictamente antes de $a_n n-0{,}1899 n\nu$ más de $0{,}00005R$ parejas por $0{,}18996-0{,}1899=0{,}00006$. Así se prueba (19) respecto a $a_n$ del **mismo tamaño** sin usar el valor límite $a_*$ o su corrección.

Para un vector $(b_p)$ dado, (20) se deduce de los topes coordenada a coordenada y $c_p\ge0$. Aunque crezcan los precios no se multiplica por ellos ningún término asintótico en esa comparación. Si se escoge $b$ para favorecer el precio de $T$ se obtiene una distribución auxiliar dependiente de $T$. El reparto entero de partida sí es el mismo en las dos filas de §7. Usando $1/(1-t\nu)\ge1+t\nu$, los coeficientes que se obtienen antes de redondear a la baja son $0{,}23799652$ y $0{,}193426586$.

### Implicación separada del §8

Para los pesos de §1 de este dictamen, $h(f_{i+1}-f_i)=1_E(i+h)-1_E(i)$ y $n^{-1}\sum f_i=d+O(h/n)$. Si se admite (21) con esta escala, (10) cambia $Cd^2$ por $Cd^{3/2}$. La variante con cociente descrita en la fuente basta cuando $d$ está separado de cero por $n^{-1}\sum f_i^2\le d+o(1)$. Si $d\to0$, la no negatividad basta para el error aditivo. En $z=\sqrt d$ la función $tb_0z^2-Cz^3$ tiene máximo sobre $z\ge0$ en $z=2tb_0/(3C)$, con valor $4(tb_0)^3/(27C^2)$. El mismo cálculo sirve en (12) con las mismas dos ramas. Los coeficientes de §7 pasarían a $0{,}25421578$ y $0{,}2176076636$. La diferencia $0{,}21467-0{,}2146=0{,}00007$ aporta la cuota estricta $0{,}00006R$.

El programa encierra $u$ mediante la serie alternada de $\exp(-1)$ hasta grados 22 y 23 y utiliza las cotas racionales de $\log 2$ de §4. Comprueba $0{,}30980826<C<0{,}30980827$. Sustituye por el extremo inferior redondeado y por $\log2<0{,}69314718056$ donde conviene al signo, y evalúa cada polinomio en su punto crítico y extremos. Estos son los pisos de los márgenes estrictos multiplicados por $10^{10}$.

| Casos en orden | Pisos |
|---|---|
| Base uniforme (11) sobre $0{,}161206$, (13), (11) planes 48, 50, 19, (16) | 3137, 356643, 175529, 91157, 57171, 22371 |
| Con (21), (13), (11) planes 48, 50, 19, (16) | 2591, 43451, 69190, 38803, 96603 |

## 6. Pruebas de esfuerzo

**Un tamaño crítico exacto.** Con $n=19$ el corte cumple $2<19^{1/e}<3$, por $27/10<e<3$ y $3^{27}>19^{10}$. Los primos son $3,5,7,11,13,17,19$. En este caso
$$
 P_{19}^*(\{11\})=2/3,\quad P_{19}^*(\{13\})=1/3,\quad
 P_{19}^*(\{11,13\})=4/3 .
$$
El programa incluye dos distribuciones completas con denominadores 21 y 9. La de denominador 21 alcanza la primera cota y la de 9 alcanza las otras dos. Se suman pesos en **cada** sitio y masas en **cada** primo. Para las cotas opuestas uso los siguientes pesos enteros de posición en unidades de un tercio.
$$
 w_i=\min(i,20-i,6),\qquad
 v=(2,3,3,3,5,5,5,4,5,5,5,4,5,5,5,3,3,3,2).
$$
A la suma de pesos le resto, para cada primo, el máximo sobre opciones del peso de sus sitios menos tres si es una pareja tarifada. Este saldo dividido por tres minora el precio de cualquier cobertura por linealidad y no negatividad. Con $w$ y tarifa en el 11 los máximos son $(28,17,12,6,7,6,6)$ frente a suma 84. Con $v$ y tarifa en el 13 son $(25,15,11,8,5,5,5)$ frente a 75. Cobrar también el 11 reemplaza el 8 por 5. Así se obtienen las tres igualdades. Los certificados se localizaron mediante programación lineal de exploración y se comprueban con enteros sin invocar ese optimizador.

Por tanto $a_{19}=11/19$ y abrir el extremo derecho de $T$ lo deja vacío, de precio cero. Las dos tarifas individuales no tienen un minimizador común, pues $2/3+1/3<4/3$. Para comprobar la necesidad del reparto, los residuos $2,4,2$ en $3,5,7$ dejan libres $1,12,18$. Tanto el 11 como el 17 pueden elegir el residuo uno. Contar ambas clases como parejas del mismo reparto usaría dos veces el sitio 1.

El mínimo entero de huecos para los bajos y para la familia completa vale 7 y 1, respectivamente, por enumeración de todas las uniones posibles, añadiendo un primo cada vez. Los defectos fraccionarios son $16/3$ y cero. Para el primero se incluyen distribuciones en tercios y pesos duales en novenos, en la caja $[0,1]$. Para el segundo bastan las coberturas fraccionarias anteriores promoviendo las opciones a clases completas. Con $n=5$ hay incluso $H=H^*=0$ con residuos $1,1,2$ en $2,3,5$. Estos tamaños ilustran los cuantificadores y las ramas de las fórmulas, sin aplicarles las cotas eventuales.

**Ventanas y traslados.** Para $n=119$ se ensayan 239 perfiles de los primos $7,11,13,17,19,23$ y $P=6$ con $P^3>n$. Se toman los dos primeros para $X$ y los cinco primeros para $Y$ y $D_0$. Con $h=1,37,119$ se comprueban 170 646 ventanas para (4) en su forma con $|E|/h$ antes de ampliar a $n/h$. Se comprueba cada $E$ unitario, lo que basta por suma para todos los subconjuntos de esos ensayos. También se ensayan la cancelación sin peso de (5), las retiradas y la contribución puntual de las marcas. Hay 118 sitios retirados y 38 marcas del par inicial tras recorte. Tres sitios con marcas alcanzan $Y>2$. Aquí se contrasta la aritmética finita sin imponer los exponentes de las bandas asintóticas.

En $n=12$ se reparte la intersección de las dos clases superiores tras quitar los bajos, conservando las restantes asignaciones forzadas. Se obtienen 1 251 repartos, 186 fibras dobles y 261 recortes parciales en los cuatro primeros traslados. Para cada $h=1,\ldots,12$ y retenciones $(0,0),(1,1),(1/3,1/3),(2/5,3/5)$ se comparan los topes de parejas y la suma de los **mínimos** errores puntuales $(1+\overline G(i)-A_i)_+$ con el presupuesto de (9). Se usan todos los grados bajos en $G$, incluidas repeticiones de $3,5$. Son 60 048 casos.

## 7. Procedencia, reproducción y límites

Leí el informe completo de B-229, la [búsqueda](../../packets/brecha_parejas/busqueda.md), el [verificador](../../packets/brecha_parejas/verificar.py), su recibo y las seis fuentes de la [ficha](../../../docs/research/priority-state.json), con el alcance de B-218 precisado en §1. Los dos textos de la ronda 6 son antecedentes. La cota usada para el tercer momento es la de B-218, con su revisión, sin transferir al corte inferior el exponente del extremo superior de una franja. Leí las pruebas de B-107, B-222 y B-224 y cotejé los dictámenes de B-107 y B-222. Para B-224 usé la fuente y el control primario. No emito un segundo dictamen global sobre esos trabajos. No repetí la búsqueda de planes del autor. La incertidumbre del optimizador no entra en el control de los certificados. Usé el teorema de los números primos con resto clásico y el corolario externo indicado en §5 como entradas externas.

Al inicio `main` coincidía con la copia. Al cotejarla de nuevo en `e482bd1812389fc12c0937c113c3b99630ca8bd6`, versiones 66/9/106, no habían cambiado ni la ficha, ni el relevo de B-229, ni los archivos que sustentan esta revisión. Se había añadido el alcance aceptado de B-224, que concuerda con las premisas usadas aquí. La revisión y las ejecuciones de este dictamen corresponden a la copia 65/9/104.

Las huellas de las entradas de la ficha y las siete evidencias del productor coinciden con el catálogo. Concatenando por orden de ruta las líneas de huella, dos espacios, ruta y salto LF obtuve, respectivamente, `4a31d0a16910fcb329b691d06ee7d1bbc9636eab4c7ec6a380ef789961ee9a9c` y `219dab1ce56a1db5852dfc181c2d395c1bb2ea4fbddeb8826ae9d03d1b473d59`.

| Fichero | SHA-256 |
|---|---|
| B-229 informe | `ebe9e6f295751374ca8c0e15def8889d3c91c46b92230a90c788487c5bdedaf3` |
| B-229 verificador | `74cf6e6481c067f5fbc5c689701cb938c0734e75d11ebd9ba09309a23f564bb8` |
| B-229 reserva 19 | `1186f37d3908528fd5cf0e2baef9a3fef8f148e96741f5f17956746a878a52f1` |
| B-229 reserva 48 | `d6cd27800089e8435dc12a4bdd7e2f3acca5f5f639ff382890643d8f3874361e` |
| B-229 reserva 50 | `2aec0eff8439dd1283b33266ed5a82545b7e165bc0524710311b424078b4d24b` |
| B-218 informe | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| B-218 revisión | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| B-107 informe | `ce39e406215285ddef1c0c98d027976006a675f8e3939b9649b9c4192ffac999` |
| B-222 informe | `a85272d3f3f121c7f8706cabf58872b051ac62a2c9300b659fc117a52ed802c9` |
| B-224 informe | `87e6e801e15e22590cb7848578abb53c1ef44e5af2d31151da1ffa57e1cb8290` |
| Control de este dictamen | `fe13f6acc2a8ac51111e28b62aad38882b1b1e21148d4bd7d137aa7c5ad51246` |

Desde la raíz, Python 3.12.14. Ejecuté cada línea también con `--self-test` al final. Las dos primeras se repitieron además con `-O`.

```sh
python3 research/reviews/lectura_brecha_parejas/control.py
python3 -B research/packets/brecha_parejas/verificar.py
python3 -B research/packets/defecto_mitad/verificar.py
python3 -B research/packets/fraccional/verificar.py
python3 -B research/packets/incidencias_altas/verificar.py
python3 -B research/reviews/lectura_incidencias/control.py
python3 -B research/packets/paresfinales/verificar.py
python3 -B research/reviews/lectura_pares/control.py
```

Todos dieron código 0 y `CONTROL_OK` en modo ordinario, 10 y `VIOLATION` en el alterado. Coinciden con los recibos las salidas normales de los cinco productores. El control de este dictamen tardó 2,59 y 2,80 segundos en modo ordinario y optimizado en la serie registrada. La huella de su salida normal en ambos es `c8efa9afc9bb958c8470ad111b366c17651b393579ba016c45f8bbf9f4da9f4a`. El negativo omite las contribuciones reflejadas sin alterar el presupuesto de pasos. Dio `VIOLATION: integral (15) 19 3523841061 370748838` con y sin optimización en menos de medio segundo.

`git diff --check` pasó. Para los dos ficheros nuevos se comprobó también `git diff --no-index --check /dev/null RUTA`, sin diagnósticos de blancos. `PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py` dio control local correcto con 2 194 archivos, 406 módulos, 219 lemas y objetivos, 87 investigaciones y 4 reservas. Sin ejecución de Lean ni cambios de estado.

**Límite y siguiente ensayo.** $R=o(Q/L^j)$ para cada $j$ fijo. Las separaciones comparan óptimos a igual tamaño y no cambian la cota $1/e$ para el exponente ni prueban la existencia de repartos con pocos huecos. Para valorar un refuerzo de (7) conviene medir las marcas por intervalo de índices y exigir en cada fila el control simultáneo de los pesos de posición y de las retiradas. Como primer contraste, una cota para la suma ponderada por $f_i$ con factor $\sqrt{n^{-1}\sum f_i^2}$ frente a (7), uniforme para las ventanas de §1, permitiría el cambio de potencia de la densidad necesario en (10). El lema (8) de B-218 por sí solo conserva únicamente el tope $f_i\le1$ en este paso.
