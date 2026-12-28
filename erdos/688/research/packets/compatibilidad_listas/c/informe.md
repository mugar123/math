# C · Cuánto cuestan dos opciones relacionadas de la lista

**B-381, sesión 3, 28 de diciembre de 2026.** Base `b99d929d7d7b7311aa58db19475d794e4d03b882`, versiones 179/16/372. Reserva `217c7e88673d2677272378cbdd69d0415924cb1a`, catálogo 373. Prueba escrita. La incompatibilidad siguiente afecta a todas las opciones a la vez. **(L) sigue abierta.**

## 1. Dos clases desplazadas

Usamos las bandas de [B-380](../../visitas_aritmeticas/informe.md), $P=(n^{.368},n^{.369}]$, $T=(n^{.490},n^{.493}]$ y $S=(n^{.4975},2n^{.4975}]$ en primos. Fijada una clase por $p\in P$, en $I=[1,n]\cap\mathbb Z$ escribimos
$$
 d=D_P,\quad U=1_{d>0},\quad G=d-U,\quad
 a=\sum_{p\in P}1/p\to\log(369/368),\qquad w=E G
$$
con $E$ la media en $I$. Suponemos $w=o(1)$.

Para cualquier familia de listas $B=(B_q)_{q\in T\cup S}$, incluso con varias clases por primo, ponemos
$$
 \beta=\sum_q |B_q|/q,\quad M_B(x)=\sum_q 1_{x\bmod q\in B_q},\quad
 J_B=(M_B-1)_+,\quad u_B=E[U M_B].
$$
Sea $B'$ el traslado de cada lista por el **mismo** entero $0<|h|\le n/1000$. Entonces, uniformemente,
$$
 \beta\ll w+u_B+u_{B'}. \tag{C1}
$$
También, para todo $H\to\infty$, con $w_H=E[G1_{d>H}]$, $e_{H,B}=E[d1_{d\le H}M_B]$, se tiene
$$
 \beta\ll w_H+e_{H,B}+e_{H,B'}. \tag{C2}
$$

Por ejemplo, dadas las listas $L_q$ se toma $B_q=L_q\cap(L_q-h)$. Cada **opción** de $B_q$ cuenta en $\beta$. Si en todas las columnas admitidas $q E[U1_{x\equiv b\bmod q}]=o(1)$, (C1) da $\beta\ll w$. Si se certifica $q E[d1_{d\le H}1_{x\equiv b\bmod q}]=o(1)$, (C2) da $\beta\ll w_H\ll\min(w,1/H)$, por $H w_H\le E[d(d-1)]=O(1)$. La primera condición sola no justifica la segunda cota.

## 2. Prueba del coste lineal

La idea de separar traslaciones del exceso y del indicador de unión aparece en [B-211, §§1–5.1](../../ecos_traslados/informe.md), en particular (20) para una primera elección que ya tiene pérdida pequeña. Aquí medimos directamente todas las columnas alternativas desde $P$, con un coste truncado que puede ser menor que $w$. Rehacemos las cuentas sin cerrar el intervalo en círculo.

**Comparación de excesos.** Como $\sum |B_q|\le 2n^{.4975}\beta$, el resto chino da
$$
 E G^2\le a^2+O(n^{-.262}),\qquad
 E J_B^2\le \beta^2+O(n^{-.005}\beta^2),\qquad
 E[d M_B]=a\beta+O(n^{-.1335}\beta).
$$
En los dos cuadrados usamos $(k-1)_+^2\le k(k-1)$ y las clases distintas de un mismo primo son disjuntas. La pérdida al pasar al producto de excesos es
$$
 dM_B-GJ_B=U M_B+G1_{M_B>0}.
$$
Su media es a lo sumo $u_B+w$. También es a lo sumo $e_{H,B}+E[dM_B]/H+w_H$, separando en $d\le H$ y $d>H$. Para $\beta>0$ concluimos
$$
 E(G-aJ_B/\beta)^2
 \le \frac{2a}\beta
 \min\{u_B+w,\ e_{H,B}+w_H+E[dM_B]/H\}
 +O(n^{-.005}). \tag{C3}
$$
Todos los errores tras dividir son uniformes incluso para $\beta$ pequeña.

**Separación de los traslados.** Para $h>0$ sea
$$
 R_h=n^{-1}\sum_{x=1}^{n-h}(G(x+h)-G(x))^2.
$$
Sostenemos que $R_h\gg1$ uniformemente para $h\le n/1000$. Si hubiera una sucesión con $R_h\to0$, tomar $x$ uniforme en $[1,\lfloor n/4\rfloor]$ y $x_j=x+jh$, $0\le j<700$. Todos los sitios caen en $I$. Por telescopado y Cauchy, $E_x(G(x_i)-G(x_j))^2\le 5(i-j)^2R_h$. Además $E_x G(x_i)\le5w$, y el resto chino en ese cuarto de intervalo da
$$
 E_x U(x_i)=a+o(1),\qquad
 E_x G(x_i)^2=a^2+o(1).
$$
En la segunda igualdad se usa $G^2=d(d-1)-G$. Para $i\ne j$ se tiene $E_x[d(x_i)d(x_j)]=a^2+o(1)$. Los términos con el mismo primo requieren $p\mid(i-j)h\ne0$, con a lo sumo dos primos de $P$ y contribución $o(1)$.

Por polarización $E_x[G(x_i)G(x_j)]=a^2+o(1)$. Así $E_x[U(x_i)U(x_j)]=o(1)$ por no negatividad. La unión de los 700 sucesos $U(x_j)=1$ tiene probabilidad al menos $700a-o(1)>1$, contradicción.

Por construcción $J_{B'}(x+h)=J_B(x)$ cuando ambos sitios pertenecen a $I$. Por tanto $R_h$ no supera dos veces la suma de las dos cotas (C3). Invertir $B,B'$ trata $h<0$. Usando la primera rama se obtiene (C1). La segunda da (C2) tras absorber $O(1/H)$ y los errores de redondeo. Si $\beta=0$ ambas son inmediatas.

## 3. Cómo producir el certificado más fuerte desde una muestra

Escribimos $\mu_{PS}$ para la ley del sitio en una visita uniforme $(p,r,x)$, $p\in P,r\in S$, de las clases auténticas. Si (L) falla, $d\to\infty$ en probabilidad $\mu_{PS}$. En efecto, por [B-380 D, (D1)](../../visitas_aritmeticas/d/informe.md), para todo $k$ fijo, las visitas con $d\le k$ son a lo sumo $k(F+\sum D_T D_S/(K_i+1))=o(n/\log n)$, con $K_i\to\infty$. Para $T$, $\sum_{d\le k} dD_T\le k W_{P\cup T}=o(n)$. En particular se puede tomar un $H$ creciente suficientemente lento para ambos recortes.

Para una familia $Q=T$ o $S$, supongamos dado $H\to\infty$ con $\sum_{d\le4H}dD_Q=o(n s_Q)$, $s_Q=\sum_{q\in Q}1/q$. Se puede usar cualquier $t=o(1)$ positivo con $tH\to\infty$. Muestrear las clases de $P$ con probabilidad $t$ independientemente. En la trayectoria de $p,q,b$ (clase verdadera de $p$ y columna $b$ de $q$) omitir $p$ en la muestra y contar el indicador de que el grado muestreado es $\le2tH$. En cada sitio el grado es binomial de parámetros $d-1,t$. La probabilidad del indicador es $\ge1-O(1/(tH))$ si $d\le H$ y $\le O(1/(tH))$ si $d>4H$, por Chebyshev.

Obtener $\widehat h_q(b)$ como en [B-380 B §2](../../visitas_aritmeticas/b/informe.md) con este indicador en vez de (B1). Promediar su suma multiplicada por $pq/n$ en $m=\lceil 64\log^3 n\rceil$ extracciones independientes adicionales de $p$ con pesos $1/(ap)$. Para $h_{q,H}(b)=(q/a)E[d1_{d\le H}1_{x\equiv b\bmod q}]$, con probabilidad $1-o(1)$ uniformemente en todas las columnas,

$$
 h_{q,H}(b)-O((tH)^{-1}+1/\log n)
 \le\widehat h_q(b)
 \le h_{q,4H}(b)+O((tH)^{-1}+1/\log n).
$$

En efecto, cada $p'\ne p$ aparece a lo sumo en un sitio de la trayectoria porque $pp'q>n$. Por tanto sus indicadores por sitio son independientes. En la trayectoria de longitud $Y+O(1)$, $Y=n/(pq)\gg n^{.1335}$, el error de la suma frente a su esperanza supera $Y/\log n$ con probabilidad $\le 2\exp(-cY/\log^2 n)$ por la cota exponencial de B-380 B. Tras unir sobre las trayectorias, aplicar la misma cota a las esperanzas normalizadas en $[0,2]$ al sortear $p$. Restar uno, usar error $m/\log n$ y unir el coste $2n^{-8}$ por columna. El peso de $p$ cancela el factor $p$ y se obtiene la afirmación con las dos estimaciones binomiales.

Tomar las columnas con $\widehat h_q(b)\le\eta_n$, donde $\eta_n\to0$ se elige de manera que los errores y la media recíproca normalizada de $h_{q,4H}$ en las clases auténticas sean $o(\eta_n)$. Esa media es $o(1)$ por hipótesis. Los ritmos pueden depender de la sucesión. Por Markov se retiene la clase auténtica salvo fracción $o(1)$ de la masa de $Q$. Además $h_{q,H}=o(1)$ en toda opción admitida y por tanto $e_{H,B}=o(\beta)$ para cualquier sublista. Si se desea, se intersectan las listas con las de [B-380](../../visitas_aritmeticas/listas.md) sin perder la captura asintótica ni el presupuesto de tamaño.

En $T$ queda prohibida una diferencia común $0<|h|\le n/1000$ en masa fija. En $S$ el presupuesto $\beta=o(1)$ solo es útil frente a $s_S\asymp1/\log n$ si mejora a esa escala. Si $d/\log n\to\infty$ en probabilidad $\mu_{PS}$, se puede escoger $H/\log n\to\infty$ suficientemente despacio y $t=(\log\log n)/\log n$. Entonces (C2) da $\beta=o(1/\log n)$, incluso sin tasa sobre $w$. El caso lento no permite esa elección en general.

## 4. Qué no excluye la prueba

La distinción entre el certificado y el mero tamaño de la lista es necesaria. En una relajación, para cada $q$ tomar dos opciones $b_q,b_q+n$ módulo $q$, con $n=5^j$. Para $0<|h|\le n/1000$, una coincidencia exige $q$ divisor de $h,n-h$ o $n+h$. Cada uno tiene a lo sumo dos divisores primos de $T\cup S$. Así $\beta=O(n^{-.490})$ para toda la familia de desplazamientos, aunque hay dos opciones por primo. Este ejemplo no afirma que tales opciones provengan del muestreo.

También hay una barrera al intento de construir las segundas clases de [B-380 C](../../visitas_aritmeticas/c/informe.md) con reglas algebraicas comunes. Supongamos que todas las parejas de clases de $P$, original $a_p$ y nueva $c_p$, cumplen $F(a_p,c_p)\equiv0\bmod p$ para un mismo polinomio entero no nulo $F$ de grado acotado y coeficientes de tamaño $n^{O(1)}$, elegido incluso tras ver los datos. Admitir un número acotado de reglas equivale a tomar su producto.

Tomar $|y|=|f_r(x)|\le n^{O(1)}$ en un intervalo común de diámetro $o(n)$ y conservar cualquier parte de las visitas con $y\equiv c_p\bmod p$, $y\equiv c_r\bmod r$. Donde $F(x,y)\ne0$, solo $O(1)$ primos de $P$ pueden dividirlo. Como $y$ es común a todo $(r,x)$, si $d\to\infty$ en probabilidad $\mu_{PS}$ eso deja masa $o(1)$ de visitas retenidas. En efecto, por encima de $d>A$ la proporción allí es $O(1/A)$ y basta dejar crecer $A$. Para los ceros, cada $y$ salvo los de $F(X,y)\equiv0$ admite a lo sumo $\deg F$ valores de $x$. Por pareja $p,r$ solo caben $1+o(n)/(pr)$ valores de $y$, despreciables frente a $n/(pr)$. Quedan solo las raíces horizontales, en número acotado. Dos de ellas pueden compartir la segunda clase de $p$ o de $r$ para apenas $O(1)$ primos, por divisibilidad de su diferencia. Fuera de estos primos, cada valor $y$ usa conjuntos de etiquetas disjuntos, de masas recíprocas normalizadas $u_y,v_y$ en $P,S$. Por resto chino su masa retenida $\rho_y$ es a lo sumo $(1+o(1))u_y v_y+o(1)$. Por Cauchy, $\sum_y\sqrt{u_y v_y}\le1$. Así la masa total $\rho$ cumple $\rho\le\sqrt{\max_y\rho_y}+o(1)$ incluso sin testigo de $T$. Estas reglas no producen la transformación buscada.

Queda pendiente excluir diferencias que cambian con el primo, o vincularlas a desplazamientos comunes. Por ejemplo, en $T$ basta cubrir las parejas de una masa positiva mediante $o(1/w)$ desplazamientos admisibles para obtener contradicción por (C1) en listas de ocupación pequeña. Tampoco se ha probado que haya dos opciones por primo en una masa positiva.

## 5. Otra relación entre las opciones

Las cotas (C1)–(C2) también valen si $B'_q$ es la imagen de $B_q$ por
$$
 \phi(x)=(u x+v)/z,\quad u,z\ \text{enteros fijos coprimos},
 \qquad z>0,\quad u\ne0,\quad |u|\ne z,
$$
reduciendo módulo $q$. Permitimos $v$ entero variable con punto fijo $\theta=v/(z-u)$ en $[\delta n,(1-\delta)n]$ para $\delta>0$ fijo. Las constantes pueden depender de estos parámetros fijos.

En efecto, sea $m=699$. Tomar $x$ en la clase $(z-u)x\equiv v\bmod z^m$ y con $|x-\theta|\le\delta n/(2\max(1,|u/z|^m))$. Hay $\gg n$ opciones y los $x_j=\phi^j(x)$, $0\le j\le m$, son enteros de $I$ en progresiones de paso firmado $u^j z^{m-j}$. La identidad $J_{B'}(x_{j+1})=J_B(x_j)$ y (C3) dan la misma prueba si $E_x(G(x_{j+1})-G(x_j))^2$ está separado de cero para algún $j$. Cada aplicación $x\mapsto x_j$ es inyectiva, por lo que los errores medios los controla (C3) multiplicada por una constante.

Para la separación, repetir el argumento de los 700 sucesos. Los pasos son invertibles módulo los primos para $n$ grande. En dos tiempos distintos, el mismo $p$ solo puede aportar si $(z-u)a_p\equiv v\bmod p$, porque $u^k-z^k$ es un entero fijo no nulo para $1\le k\le m$. Dichos $p$ tienen masa $o(1)$. Si $d_0$ es su grado, fuera del posible sitio $\theta$ se cumple $d_0\le2$ por divisibilidad de $(z-u)x-v=O(n)$. Así $E[d_0(d-1)]\le2w+(\#P)^2/n=o(1)$, mientras que por el resto chino es $a\sum_{p\ \mathrm{indicados}}1/p+o(1)$. Queda justificada la misma cuenta diagonal del §2 y la separación por contradicción. La reflexión, de orden dos, no queda cubierta.

## Comprobaciones

[El control](control.py) verifica con enteros la comparación finita con redondeos, la dirección del traslado y las esperanzas y varianzas del indicador muestreado en 300 trayectorias de un ejemplo fuera de las bandas. Con `python3 -I -B` y añadiendo `-O` se obtuvo `CONTROL_OK` y código 0. Con `--self-test` se invierte el desplazamiento y ambos modos dan `VIOLATION:` y código 10. Se reprodujeron los siete controles de [B-380](../../visitas_aritmeticas/comprobar.py), incluidas las alteraciones. Pasaron `git diff --check` y `python3 -B tools/check_public.py` en la reserva. Sin verificación Lean en este informe.
