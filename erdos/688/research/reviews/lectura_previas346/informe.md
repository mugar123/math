# B-346 · Dictamen sobre las etiquetas elegidas de antemano

**Favorable como prueba escrita de los §§1–10, con las precisiones de alcance de esta lectura.** La cola exponencial se obtiene para un perfil fijado antes del sorteo. La simultaneidad de (19) permite una palabra distinta por perfil, formada con los restos de su representante. La lectura literal universal fracasaría si hubiese perfiles de pérdida decreciente. Los dos umbrales de (13) están bien aplicados y cambia cuál de los dos precios domina.

**Límite.** La condición (22) y sus variantes para $0.36$ siguen abiertas. La cota general verificada del #688 permanece en $1/e$. Los anexos A y B son aportaciones del lector, pendientes de contraste separado. El primero amplía el régimen de sucesos raros suficiente para el criterio y el segundo muestra por qué la existencia de una muestra aislada de la variante A es fácil.

## 1. Fuente y encargo

Relevo de Codex, lector independiente `cotejo_previas346` en la reserva `lectura_previas346` del lote 244, 28 de diciembre de 2026 UTC. Tras el reinicio técnico no encontré informe del lector anterior. Reconstruyo la prueba desde las fuentes. La autoría del paquete `etiquetas_previas` corresponde al orquestador, lote 242. Revisión de autor `cca53ab4f123f361269ab2370d2ceb0d8350b3a3`, base de la reserva de lectura `61b4d0abdf10fa42443f23d8ae4edd462df26415`, rama `r20/lectura_previas346` en `67c859f494238595d70567f269d051f39e477252`, versiones 143/15/306. La reserva solo añadió la ficha de lectura. Sin remoto configurado. Cotejé los dos ficheros de autor en la copia y con la revisión de origen. También coincidieron los nueve SHA-256 de las fuentes de la ficha B-346.

| Fuente | SHA-256 |
|---|---|
| [B-346, §§1–10](../../packets/etiquetas_previas/informe.md) | `fb0a9ba79268a44099650767059fcedd39232e7741ee4616274d6e69dc7acda0` |
| [Programa de autor](../../packets/etiquetas_previas/verificar.py) | `1358dcc1af4cd8ed66a8530a1c60febdbbb90d5ce9a486c60e8fb4d0419efff4` |
| [B-197](../../packets/penalizacion/informe.md) | `40e289824d774c18b8393d0caf386fe15dc535fe3f1cf02456d581c67f4aa71b` |
| [Alcance de B-197](../../packets/penalizacion/alcance.md) | `18471051003fbb4bd2087fe6bfec5b42cee03c86ca419698a74ed52054746277` |
| [Precisión del dictamen de B-197](../penalizacion/precision.md) | `f37bd34a2e82dbd997487dea1dc15785a21b6da0fd97bcea73a70a37822d196c` |
| [B-199](../../packets/comun_precio/informe.md) | `b24c465e3c84252ff6dc64d4c35ca1decc51d8972c6cf91bec87f2aff92bb4c0` |
| [Alcance de B-199](../../packets/comun_precio/alcance.md) | `cfb9b6231989808e632a3c4a0f685d860e40bca04c733a4e123e3a352bff63ab` |

La cuestión es si $O(n^{(3v-1)/2}L^3)$ etiquetas elegidas antes de las clases dan una representación para cada perfil en $(n^u,n^v]$ y qué se sigue de separar simultáneamente todas las palabras sobre un suceso raro. Intenté refutar primero la concentración juntando las clases en un solo sitio, reutilizando índices de las parejas y dejando al adversario suprimir datos muy rentables. Examino también el coste de condicionar por la historia, la mezcla de los dos certificados aditivos, la lectura literal con traslaciones y la comparación con el supremo estricto del #688. La revisión se cierra al justificar las implicaciones de (1)–(22) con sus hipótesis o localizar un fallo y acotar su alcance. Una cota sobre el mínimo de todas las palabras es el objetivo aritmético pendiente.

## 2. Datos, algoritmo y concentración de los §§1–3

Uso $E$ para media en $I=\{1,\ldots,n\}$. En la parte finita $P$ es un conjunto no vacío de $N$ primos, $\min P>n^{1/3}$, $Q=\max P\le\sqrt n$, $s=\sum_P1/q\le1$, $U=N^2/n$. Cada perfil fija una clase por primo. Pongo $g(a)=(a-1)_+$, $w_D=Eg(D)$, $L=\lceil\log_2 n\rceil$, $m=\lceil\sqrt{Q^3/n}\rceil$, $0<\rho\le1/8$ y $T=\lceil L/\rho^2\rceil$. Todas las etiquetas originales se extraen con reposición, con ley $\mu(q)=1/(sq)$, en dos listas de longitud $m$ por ronda. Una alteración puede cambiar **tanto la etiqueta como el resto** por un par válido. Las observaciones así modificadas pueden ser incoherentes.

### Estado y salida

Fijo un único perfil verdadero $D$ antes del sorteo. En cada ronda condiciono por la historia hasta la entrada en ella. Sean $z'_{q,j}$ las probabilidades normalizadas en ese estado, $f_q(x)=z'_{q,x\bmod q}$. Los precios y su redondeo hacia abajo están determinados ya. Para una pareja de etiquetas distintas $p,r$, el teorema chino del resto da $EF_\iota\le s^2(1+pr/n)\le2$ incluso tras cambiar ambos datos. Para $p=r$ el aporte es cero, también si se recibieron dos restos distintos. Como $0\le C_{q,j}\le 1+q/n+\lambda\le3$, el multiplicador del peso es al menos $5/8$. El estado se puede normalizar siempre. Al incluir una clase en el redondeo final, el incremento de $g$ es uno si ya había acierto y cero en los demás casos. Así, por independencia de los demás primos, la fórmula de §2.2 permite fijar una clase que no aumente la esperanza. Hay que elegir una ronda con esperanza mínima en B y C. En A se conserva la media de los excesos esperados.

El tiempo polinómico es por palabra y en $n,1/\rho$ y los bits de $\rho$ racional. Se dan $P$ y la banda de entrenamiento o se calculan en ese tiempo, por ejemplo con exponentes racionales fijos. En la tabla $a(y)$ basta llegar a $N+2$. Un denominador común para los pagos se obtiene con $nm^2$, el cuadrado de $\prod_P q$ y los denominadores de esa tabla. En la actualización de pesos solo intervienen precios redondeados a múltiplos de $\rho$. Los pesos son productos de $T$ factores de longitud polinómica independiente de la longitud de los cálculos intermedios. Para las probabilidades del grado se multiplican sucesivamente los polinomios lineales en una variable, cuyos denominadores se multiplican una vez por primo. No hace falta arrastrar esos denominadores a las próximas actualizaciones. Para las listas se entiende asimismo dada la tolerancia con comparaciones efectivas. Esto distingue la formulación para parámetros reales fijos del algoritmo finito.

### Por qué se puede usar un segundo momento

Conservo las listas **originales de esta ronda** al formar (3). Si una pareja tiene peso en un sitio de grado $d$, hay exactamente $d-2$ aciertos verdaderos entre las demás etiquetas. Con $a(y)=k_{2+\lfloor y\rfloor}$, $0\le ya(y)\le1$. Por tanto la suma de los pagos verdaderos recortados con pesos $1/q$ por pareja está en $[0,4]$ y la predicción en $[0,2]$. En las parejas recibidas la predicción sigue en ese intervalo por la misma cota para $ya(y)$, aunque falten ambas clases verdaderas. No aplico (4) a las parejas modificadas.

Fijo $q$ y llamo $H(p,r)$ a su pago recortado sin el factor $1/m^2$. Tres primos distintos tienen producto mayor que $n$, por lo que $H\le 2Q^3/n\le2m^2$. Para $p\ne q$,
$$
 E_rH(p,r)\le 2sqp\,E[X_qX_p\,1_{D\ge2}(D-2)/D]\le4,
$$
interpretando la fracción como cero donde no hay dos aciertos. Para $p=q$ es cero. Se obtiene la misma cota al fijar $r$. Escribo $\alpha=E_{p,r}H$, $\nu=E_p(E_rH)^2$, $\xi=E_{p,r}H^2$. La identidad de la segunda potencia del promedio es
$$
 \mathbb E_t(B_q^*)^2
 =\frac{(m-1)^2\alpha^2+2(m-1)\nu+\xi}{m^2}.
$$
Se clasifican dos pares de índices según compartan ninguno, uno o ambos. Una coincidencia de valores en índices diferentes no identifica las extracciones. Puesto que $\nu\le4\alpha$, $\xi\le2m^2\alpha$ y $\alpha\le4$, resulta (5), con cota 56. Tratar las $m^2$ parejas como independientes restaría indebidamente $2(m-1)(\nu-\alpha^2)/m^2$.

### De los pagos a la cola unilateral

Sea $l_c(b)=\rho^{-1}\log(1+\rho(b-c))$. Para $b\ge0$, $0\le c\le3$, su derivada está en $(0,8/5]$. La derivada de $\log(1+x)-x+x^2$ tiene el signo de $x$ en $[-3/8,\infty)$, así que $l_c(b)\ge b-c-\rho(b-c)^2$. El segundo momento del paréntesis con $b=B_q^*$ y $c=\widehat C_{q,z_q}$ no excede $56+9$ porque el cruzado es no positivo. Sumar con pesos $1/q$ cuesta a lo sumo $65\rho$. Al quitar los pisos se pierde a lo sumo $\rho s$ por el precio medio, y en el precio de la clase verdadera el signo favorece la cota. Se obtiene (6).

En una realización con $r_t$ datos sustituidos quedan a lo sumo $mr_t$ parejas tocadas. Al borrar esas parejas de la suma recortada se pierde a lo sumo $4r_t/m$ después de ponderar por $1/q$. Los pagos **sin recorte** que usa el algoritmo dominan lo que queda, ya que el estado de entrada es el mismo y las contribuciones nuevas son no negativas. La pérdida en los logaritmos es por tanto $\le8r_t/m$. La predicción recibida es a lo sumo la original más $2r_t/m$. Los precios son comunes. Para los pagos recibidos, el peso verdadero final de cada primo está acotado por la suma final de sus pesos, de valor inicial $q$. Tomando logaritmos y usando $\log(1+x)\le x$ en el factor de actualización de esta suma se obtiene
$$
 \sum_{t\le T}Z_t\le\sum_q\frac{\log q}{\rho q}+\frac{10}{m}\sum_t r_t .
$$
En efecto $\sum_{q,j}z'_{q,j} A_{q,j}/q$ es exactamente la predicción recibida. Como $\sum_q\log q/q\le L$ y $\tau=\sum_t r_t/(2mT)$ sale (7) trayectoria por trayectoria. Aquí no se promedia $\tau$.

Cambiar un dato original manteniendo la historia fija permite borrar y reponer a coste $\le16/m$ en los logaritmos recortados y $\le2/m$ en la predicción. Al exponer cada una de las $2m$ observaciones de la ronda, las medias sobre los sufijos comparten la misma ley de sufijo. Cada incremento centrado tiene recorrido de longitud $\le18/m$. La segunda derivada del logaritmo del momento exponencial es la varianza bajo inclinación, a lo sumo un cuarto del cuadrado del recorrido por comparación con el punto medio. Integrando dos veces y condicionando sucesivamente, para $\eta>0$ sale el coste $2m\eta^2(18/m)^2/8=81\eta^2/m$ por ronda. Al iterar en las rondas el coste logarítmico es $81T\eta^2/m$. Restando $\eta T\rho$ y tomando $\eta=m\rho/162$ se obtiene (1).

La filtración incluye las alteraciones previas. La estrategia puede observar el bloque corriente completo antes de modificarlo y usar azar ajeno a los bloques futuros. La única ley que se conserva al condicionar es la del siguiente bloque original. No hace falta continuidad de la estrategia. Para una estrategia prefijada el fallo de las desigualdades **con el término realizado $20\tau$** tiene la cota (1). Para afirmar un error determinista $o(1)$ con esa misma cola se supone una cota determinista evanescente sobre la fracción alterada. Que $\tau=o(1)$ solo en probabilidad no daría por sí mismo esa tasa de fallo para un error prefijado.

### Falsación de un atajo en la prueba de concentración

Una cota $18/m$ para la expresión que sustituye $B_q^*$ por el pago verdadero **sin recortar** sería falsa incluso en la primera ronda. Tomo $n=10^8$ y todos los primos entre la raíz cúbica estricta y la raíz cuadrada inclusiva. Hay $N=1139$ primos. Los dos mayores son $p=9967$ y $r=Q=9973$. Se tiene $m=100$, $L=27$, $\rho=1/L$. Sumando $\lfloor10^6/q\rfloor$ se obtiene $396106$, luego $0.39<s<0.4$. Todas las clases verdaderas pasan por 1. Comparo una primera lista $(p,r,\ldots,r)$ y una segunda constante $r$ con las mismas listas tras cambiar $p$ a $r$. Son originales posibles para el mismo perfil.

Para cada $q\ne p,r$ las tres clases se cortan únicamente en 1, pues $p r q>n$. En el estado uniforme $y<1$, luego el pago verdadero sin recortar pasa de $a_q=qk_2F/m$ a cero, $F=s^2pr/n>3/20$. Las otras dos etiquetas tenían pago cero. Para cualquier precio admisible,
$$
 l_c(a_q)-l_c(0)\ge a_q/(1+\rho a_q).
$$
La predicción varía a lo sumo $2/m$. El descenso de la expresión sin recorte, multiplicado por $m$, es por tanto al menos
$$
 (N-2)\frac{k_2F}{1+Qk_2F/(mL)}-2
 >\frac{2833954}{117973}>24,
$$
usando $k_2\ge1/6$ en las tres variantes. En (3) sí interviene $2/N$ en ese sitio. Esto explica por qué la dominación unilateral en (7) y la concentración bilateral del observable original recortado se deben justificar por separado.

## 3. Comparación común y distancia de los §§4–5.1

Las tres sucesiones de pendientes son decrecientes en sentido amplio a partir de dos y satisfacen $0\le k_d\le1/d$. Para B se comprueba el enlace $1/6>7/54$ y se deriva en $j=d-1\ge3$. Para C las primeras son $1/6,1/6,49/400,111/1000$, luego $1/(2d)+3/(10d(d-1))$ hasta diez y $1/(2(d-1))$ desde once. En particular $4/75>1/20$.

En (8) pongo $j=2+\lfloor y\rfloor$. Si $k_j\le2/d$ basta que $(d-2-y)(k_j-k_d)\ge0$, también en los saltos enteros de $y$. En caso contrario $d>2j$ y
$$
 (d-2)(2/d-k_d)\ge1-2/d>1-1/j>y k_j\ge y(k_j-k_d).
$$
Esto prueba (8) para $d\ge2$ sin necesidad de interpolar. Para $d=0,1$ la comparación de parejas es vacía.

Al sumar sobre parejas activas originales se cancelan los factores $s^2pr$. A grado $d$ hay $d(d-1)$ parejas ordenadas. Cada acierto de $B$ que también es de $D$ se borra exactamente $2(d-1)$ veces de la suma de las predicciones. Así el pago de comparación menos la predicción tiene esperanza condicional al menos
$$
 E\mathbb E_z \left[g(d)k_d\{d(d-2-b)+2c\}\right],
$$
donde $b=B(x)$ y $c$ cuenta aciertos en la misma clase y etiqueta de los dos perfiles. No basta que ambos cubran el sitio.

Para la diferencia de precios, el producto se toma con el estado de entrada fijo. En un sitio el sumando de la etiqueta $q$ es $(f_q-X_q)\mathbb E_z h_{1+B_{-q}}$. Por independencia se puede sustituir $f_q$ por la indicadora de acierto de $B$ dentro de la esperanza. Los términos comunes se cancelan, quedan $(b-c)h_b-(d-c)h_{b+1}$. La parte cuadrática es exactamente $\lambda(V-t_0)$ con $V=\sum_{q,j}(z'_{q,j})^2/q$, $t_0=\sum_q z'_{q,z_q}/q$. La suma de los errores de (6), (7) y la desviación es $68\rho+20\tau$, dentro de $\epsilon=70\rho+20\tau$. Queda (9) como media de rondas. No se requiere que cada ronda por separado cumpla esa cota.

Las dos comparaciones de (10) tienen el mismo centro $\sum_{p\ne q}1/(pq)$ por contar parejas ordenadas. La igualdad $g(b)^2+g(b)=b(b-1)$ es puntual, y $db-c$ elimina toda diagonal activa, pues dos clases distintas del mismo primo son disjuntas. Cada error es a lo sumo $N(N-1)/n$. En A el integrando de (9) es al menos $g(d)^2-g(d)g(b)-2g(d)$, ya que $b\le g(b)+1$. Dos veces su media espacial es, por polarización, al menos
$$
 \|g_D-g_B\|_2^2+w_B-5w_D-2U .
$$
Se obtiene (11) tras promediar. Por convexidad $\|\operatorname{av}\mathbb E_z g_B-g_D\|_2^2\le\operatorname{av}\mathbb E_z\|g_B-g_D\|_2^2$, sin inferir que el perfil de menor pérdida individual esté próximo al original.

## 4. Certificados de los §§5.2–5.3

Añadir a (9) el término $(db-c-d(d-1))/2$ cuesta a lo sumo $U$ por (10). Llamo $J$ al integrando con ese término incluido, excluida la parte $\lambda(V-t_0)$. Reconstruí las dos pruebas para todos los grados. El muestreo y las condiciones de parada de B-197 y B-199 no se usan como premisas.

### B. Cota de B-197 §2

Sea $S=J-g(b)+(39/25)g(d)$, $u_b=bh_b-g(b)=1_{\{b=3\}}/100$. Si $d=0$, queda $u_b$. Para $d=1,c=0$ queda $b/2+u_b-h_{b+1}\ge0$, mirando $b=0,1$ antes de usar $h_{b+1}\le1$. Si $d=c=1$ queda $(b-1)(h_b-1/2)\ge0$, con igualdad en $(1,2,1)$ como en la precisión de la revisión. Para $d\ge2$ el coeficiente de $c$ es $2(d-1)k_d-1/2+h_{b+1}-h_b\ge0$. En particular $2(d-1)k_d=1-2/(d-1)^2$ desde cuatro. Basta fijar $c=0$.

Escribo $j=d-1$, $z=b+1$. Para $d=2,3$ el valor es
$$
 z/2+d/z-j/2+3d/50-39/25+u_b-(d/300)1_{\{b=2\}}.
$$
Los primeros dos términos suman al menos $2$ o $\sqrt6>12/5$, respectivamente. Ambos márgenes quedan positivos aun pagando $d/300$. Para $d\ge4$ obtengo
$$
 \frac{d(z-j)^2}{j^2z}+\frac1j+\frac{3j}{50}-\frac12
       +u_b-\frac d{300}1_{\{b=2\}} .
$$
El término independiente de $b$ tras el cuadrado vale $1/75,-1/100,0$ en $j=3,4,5$ y crece después. En $b=2,j=3$ el descuento lo agota exactamente. En $b=2,j\ge4$ el cuadrado aporta $\ge d/48$, suficiente para $1/100+d/300$. En $j=4,b=3$ compensa $u_b$, y en los demás enteros $z\ne4$ de esa fila el cuadrado vale al menos $1/16$. Así $S\ge0$ siempre. La selección por ronda y por esperanza condicional prueba (12), con el factor $39/25$ y el error $\epsilon+U$.

### C. Certificados puntuales de B-199 §§4.1 y 4.4

Pongo $x=d-c$, $M=4/45$, $(K_1,A_1)=(4/3,1/18)$, $(K_2,A_2)=(787/600,33/500)$ y
$$
 S_i=J-g(b)+K_i g(d)+A_i x(x-1).
$$
Con las pendientes C y $h_b=1-1/b$ para $b\ge1$, los grados cero y uno se resuelven como en B con $u_b=0$. En $d\ge2$, $a_d=d/2-d(d-1)k_d$ da la identidad
$$
 S_i=a_d(b-d+2-2c/d)+\frac{d}{b+1}
 +(K_i-3/2)d-K_i+A_i x(x-1)
 +\frac c2+\frac{c}{b(b+1)} ,
$$
con fracción final cero al ser $c=0$. Si $d\ge11$, se descartan las fracciones no negativas y $a_d=0$. Queda $(K_i-1)d-K_i + A_i x(x-1)-x/2$. El incremento en $x$ es $2A_i x-1/2$, con mínimo de la cuadrática en el entero 5 o 4 según el precio. En $d=11$ los márgenes son $1/18$ y $89/4500$ sobre $M(d-1)$, y ambas pendientes en $d$ superan $M$.

Para $2\le d\le10$ uso $T_j(b)=(b-j)/((j+1)(j+2))+1/(b+1)-1/(j+1)$, no negativa en los enteros por factorización. La tabla que hay que usar en ambos precios es la **modificada** en B-199 §4.4.

| $d$ | $\ell$ | $(r_1,r_2,r_3)$ |
|---|---|---|
| 2 | $M$ | $(0,0,0)$ |
| 3 | $0$ | $(9/4,0,0)$ |
| 4 | $0$ | $(158/75,41/25,0)$ |
| 5 | $9/50$ | $(0,1/2,4)$ |
| 6–10 | $(d-1)M$ | $(0,0,0)$ |

Un método independiente para cubrir $b$ arbitrario consiste en minimizar $S_i-\ell-\sum_j r_j T_j(b)$ a $d,c$ fijos sobre los enteros $b\ge c$. Su incremento entre $b$ y $b+1$ es
$$
 a_d-\sum_j\frac{r_j}{(j+1)(j+2)}
 -\frac{d-\sum_jr_j}{(b+1)(b+2)}
 -\frac{2c}{b(b+1)(b+2)} ,
$$
omitiendo el término nulo en $c=0$. La parte constante es estrictamente positiva y $d-\sum_jr_j\ge0$ en las nueve filas. El incremento es creciente, luego el primer entero en que es no negativo da el mínimo. El [control independiente](control.py) evalúa allí $J$ con su definición y coteja los vecinos, recorriendo las 63 parejas $(d,c)$ por precio. Los mínimos por grado son
$$
\begin{aligned}
 &(1/45,0,0,13/900,0,62/315,487/1260,359/630,1891/2520),\\
 &(193/9000,29/1500,0,3/50,353/9000,2351/10500,24541/63000,2923/5250,4999/7000).
\end{aligned}
$$
También se cumple $\ell+\sum_j j r_j/((j+1)^2(j+2))\ge M(d-1)$. Así se verifica el certificado entero completo. No se necesita el refinamiento multiplicativo de B-199 §5.

### C. Ley producto y los dos regímenes de (13)

En un sitio de una ronda fija, $b$ es suma de Bernoulli independientes, de parámetros $f_q$. Escribo $f=\sum_q f_q$, $v_0=\sum_q f_q^2$. Para $0\le y<1$ la serie de $\sum_q\log(1-y f_q)$ es al menos $-yf+v_0(\log(1-y)+y)$ porque $\sum_q f_q^j\le v_0$ para $j\ge2$. Al tomar la tangente de la exponencial en $j\log(1-y)$ e integrar, el primer miembro da $\mathbb E_z[1/(b+1)]$. En el segundo, los coeficientes de $f-j$ y $v_0-j$ son $-1/((j+1)(j+2))$ y $-1/((j+1)^2(j+2))$, por las integrales de $y(1-y)^j$ y $(1-y)^j\log(1-y)$. Se deduce
$$
 \mathbb E_z T_j(b)\ge
 \max\left(0,\frac{j-v_0}{(j+1)^2(j+2)}\right)
 \ge \frac{j(1-v_0)_+}{(j+1)^2(j+2)} .
$$
Con las tablas se obtiene $\mathbb E_z S_i\ge Mg(d)(1-v_0)_+$. Esta cuenta se hace en la ley producto de cada ronda. Si se mezcla primero, las marginales solas no bastan. Por ejemplo una mezcla que acierta siempre exactamente una de dos etiquetas equiprobables da $\mathbb E T_1(b)=0$ y $v_0=1/2$, violando esa desigualdad para $T_1$.

Para toda etiqueta $q$, $g(d)\le d-X_q$. Multiplicar por cada $X_{q,j}$ y contar solo los primos ajenos da $E[g(d)X_{q,j}]\le s/q+N/n$. Al ponderar por $(z'_{q,j})^2$ resulta $E[g(d)v_0]\le sV+U$ porque $\sum_j(z'_{q,j})^2\le1$. En $x(x-1)$ se cuentan pares de aciertos de $D$ cuyas dos clases no elige $B$. Sus probabilidades de omisión se multiplican antes de sumar por parejas, por lo que $E\mathbb E_z x(x-1)\le(s-t_0)^2+U$. Reemplazar la media de un cuadrado por el cuadrado de la media daría la dirección equivocada. Por Cauchy $t_0^2\le sV$ y $\lambda=Ms$ compensa el término $sV$. Así
$$
 E\mathbb E_z S_i+\lambda V\ge M\max(w_D,t_0^2)-MU .
$$

Escribo $t=t_0\in[0,s]$. Al despejar $\mathbb E_z w_B-E\mathbb E_z J-\lambda(V-t)$ queda, salvo $(A_i+M)U$,
$$
 K_iw_D+A_i(s-t)^2+Mst-M\max(w_D,t^2).
$$
Es creciente en $w_D$ porque $K_i>M$. Si $w_D\le w_0$ y $2s/5\le\sqrt{w_0}\le s$ puedo usar $w_0$. Con $t\le2s/5$ el exceso del primer precio sobre $(K_1-M)w_0+A_1s^2$ es $A_1t(t-2s/5)\le0$. Para $t\ge2s/5$, en el segundo precio la derivada a la izquierda de $\sqrt{w_0}$ es al menos $(M-6A_2/5)s>0$ y a la derecha es $(M-2A_2)s+2(A_2-M)t<0$. Esto incluye las fronteras por continuidad. El máximo de estas dos cotas es $F$ en (13). La pendiente $k_d$, los incrementos, $\lambda$ y el estado son comunes. Solo se elige un certificado por ronda, luego se promedia y se usa (9) una vez. El error es $\epsilon+(1+A_2+M)U$ ya que $A_2\ge A_1$.

## 5. Alteraciones posteriores y paso al intervalo completo

### Guiones de §5.4

Para $1/L\le\rho\le1/8$ se tiene $T\le L^3$. Hay a lo sumo $n$ símbolos válidos, pues $\sum_{q\in P}q\le NQ\le n$. Una instrucción guarda un puesto entre $2mT$ y un símbolo o se deja vacía. Toda modificación de $H=\lfloor m/5000\rfloor$ puestos o menos admite un guion de longitud $H$. Cada guion fijo es una estrategia permitida, independientemente de cuántas instrucciones dejen el dato original idéntico. Como $m\le1+n^{1/4}$, el logaritmo del número de guiones es a lo sumo $H\log(1+2mTn)\le4HL$ para $n$ grande. Se tiene $T\rho^2\ge L$ y $1/324-4/5000>1/500$. La cota de unión da una probabilidad de fallo a lo sumo $\exp(-mL/500)$ por perfil previo y por variante. Solo después de esta unión se puede elegir el guion observando incluso las listas futuras. El coste sigue siendo el de los cambios realizados.

### Entradas aritméticas de §6

Fijo $1/3<u<\alpha\le v\le1/2$, $P=(n^u,n^v]\cap\mathbb P$ y $A=(n^u,n^\alpha]\cap\mathbb P$. Sea $t=\sum_A1/q$, $r=s/t$. Para comprobar las escalas de B-199 §6, sea $\psi(Y)=\sum_{p^j\le Y}\log p$, con $j\ge1$. Los exponentes de cada potencia de primo en el desarrollo por pisos del logaritmo binomial aportan coeficientes cero o uno, iguales a uno en $(a,2a]$. Así
$$
 \psi(2a)-\psi(a)\le\log\binom{2a}a\le\psi(2a).
$$
Las cotas $4^a/(2a+1)\le\binom{2a}a\le4^a$ y la suma diádica dan $\psi(Y)\asymp Y$. Las potencias de orden $\ge2$ cuestan $O(\sqrt Y\log^2 Y)$. Por tanto $\sum_{p\le Y}\log p\asymp Y$, hay un primo en $(Y/C,Y]$ para cierta constante $C$ y todo $Y$ grande, y $\pi(Y)\ll Y/\log Y$ separando en $\sqrt Y$. Esto basta para $Q\asymp n^v$, $N\asymp n^v/L$ y las versiones en $A$.

Factorizar $\lfloor Y\rfloor!$ y retirar los pisos cuesta $O(\psi(Y))$ en el logaritmo, que por integración vale $Y\log Y+O(Y)$. Tras dividir por $Y$ las potencias de orden superior contribuyen $O(1)$ por comparación con $\sum_{j\ge2}\log(j)/(j(j-1))$. Así $\sum_{p\le Y}(\log p)/p=\log Y+O(1)$. Por sumación parcial contra $1/\log Y$ se obtiene $\sum_{X<p\le Y}1/p=\log(\log Y/\log X)+O(1/\log X)$ para $Y\ge X\ge2$. Luego $s=\log(v/u)+O(1/L)<1$ eventualmente, $t$ está separado de cero y $r=O_{u,\alpha,v}(1)$. Incluso en $v=1/2$,
$$
 R=U+\sum_P q^{-2}\ll L^{-2},\qquad QN/n\ll L^{-1}.
$$
No se requiere uniformidad al cerrar la banda.

### Puntuación y unión de perfiles de §6.1

Sea $h=w_D+1/L$ y $\rho=1/L$. Entreno la variante A en el conjunto $A$ y supongo (11) con $\tau=O(1/L)$. El recuento de parejas de $A$ con $P$ da $E[D_Ag_D]\ge ts-R$, porque donde $D_A>0$ vale $g_D=D-1$. Quitar $1_{\{D_A>0\}}$ en el primer factor cuesta a lo sumo $w_D$. Al expandir el cuadrado de la diferencia se obtiene incluso
$$
 \|g_D-rg_{D_A}\|_2^2\le (2r-1)w_D-r^2w_{D_A}+(1+r)^2R .
$$
Es la comparación del prefijo de B-190. Sea $G=r g_B$ bajo la media de rondas y de sus respectivas leyes producto, y $\Phi$ su media. Por (11) y $w_{D_A}\le w_D$, las medias de $\|G-g_D\|_2^2$ y de $EG$ son $O(h)$. La media de $\|G\|_2^2$ es $s^2-r^2\operatorname{av}\mathbb E_z w_B+O(r^2R)$ por (10). Para pasar a $\|\Phi\|_2^2$ se resta la varianza, acotada por la media de $\|G-g_D\|_2^2$. Esta resta conserva el error lineal. La polarización con $g_D$ da el último término de (14).

Para **todas** las clases de $q$, la cota $g_B\le\sum_{p\in A,\ p\ne q}X_p^B$ permite usar únicamente pares de primos distintos. Por ello $\beta_{q,j}=qE[X_{q,j}\Phi]\le s+rQN/n$. Al pasar de $s^2-\langle\Phi,D\rangle$ a la suma de déficits positivos $\Delta_D$ se añade a lo sumo $srQN/n$. Como $\Phi\ge0$, (14) da $\Delta_D=O(h)$. La elección preferente $C$ por máximo en cada primo cumple $\Delta_C\le\Delta_D$. Para cualquier perfil con ese orden de déficit, expandir con $g_C=C-1_{\{C>0\}}$ da (15), usando $E[C(C-1)]\le s^2+R$, $\langle\Phi,C\rangle\ge s^2-\Delta_C$ y $E\Phi=O(h)$. La desigualdad triangular cuadrada da $w_C+\|g_C-g_D\|_2^2=O(h)$.

Si en cada sitio $c$ cuenta aciertos compartidos de $C,D$, la pérdida de la unión **en su intersección** es $CD-c-g_Cg_D$. Su media, con cero fuera de la intersección, es
$$
 \frac{w_C+w_D+\|g_C-g_D\|_2^2}{2}+e,\qquad |e|\le2U .
$$
En efecto $E(CD-c)$ y los dos momentos factoriales están a distancia $\le U$ del mismo centro. Fuera de la intersección se pagan a lo sumo $w_C+w_D$. Esto prueba (16) y su inversa contando una sola vez cada clase compartida. No implica proximidad de los restos por primo.

### Presupuesto de listas de §6.2

Sean $w_D\le w_0=o(1)$, $h_0=w_0+1/L$ y $\theta=\sqrt{h_0}$. Al retirar los primos mayores que $\sqrt n/L$ se omite masa $O(\log L/L)=O(\theta)$ por la fórmula de sumación parcial. La condición $b_0\le2$ en §6.2 es una **hipótesis** sobre la familia examinada. No vale para una familia arbitraria sin límite de masa. Se cumple en las dos aplicaciones, antes y después de agregar las omisiones verdaderas.

Para una familia admisible de $J$ clases distintas con $k_q$ clases por etiqueta, denoto su grado por $V_0$ y pongo $d_0=\sum_q(k_q/q)^2$. Como $J\le b_0\sqrt n/L$, el error en $EV_0=b_0+O(J/n)$ es uniforme. Las clases distintas de un mismo primo no se cortan, de modo que
$$
 E[V_0(V_0-1)]\le b_0^2-d_0+J^2/n .
$$
Así $\operatorname{Var} V_0\le b_0+O(L^{-2})$. Cauchy aplicado a la covarianza con $\Phi$, junto a $E\Phi=O(h_0)$ y $\|\Phi\|_2^2\le s^2+O(R)$, da para $1\le b_0\le2$
$$
 b_0s-\Delta_{\mathcal B}\le E[V_0\Phi]\le s\sqrt{b_0}+O(h_0).
$$
Como $b_0-\sqrt{b_0}\ge(b_0-1)/2$ en ese rango se obtiene el presupuesto del autor. También se puede comprobar directamente (17) manteniendo la diagonal, como en B-345. Para $z=b_0/s$ el desarrollo de (15) da
$$
 E g(V_0)+\|g(V_0)-z\Phi\|_2^2+d_0
 \le J^2/n+z^2(\|\Phi\|_2^2-s^2)+2z(\Delta_{\mathcal B}+E\Phi).
$$
La lista final empieza con las preferentes, que caben por $s<1$. Cada otra clase admitida aporta a lo sumo $\theta/q$ de déficit, así que el total es $O(\theta)$. La pérdida de toda la lista tiene ese orden por (17). Las clases verdaderas bajo umbral pesan a lo sumo $\Delta_D/\theta$. Si se excluye alguna sobre umbral en un primo retenido, la primera exclusión dejó una masa $>1-n^{-u}$. Agregar para la prueba todas las omitidas sobre umbral da masa $\le1+s\le2$ y déficit todavía $O(\theta)$. La cota de covarianza deja masa agregada $O(\theta+n^{-u})=O(\theta)$. Todas las omisiones juntas añaden a la pérdida a lo sumo su masa más $N/n$. Las listas pueden estar vacías en el extremo retirado. La salida preferente sobre todo $P$ sigue eligiendo una clase por primo.

## 6. Simultaneidad y lectura literal de los §§7–8

Tomo $\alpha=(u+v)/2$, $\gamma=(3v-1)/2$ y $\gamma_A=(3\alpha-1)/2<\gamma$. Tanto en el prefijo como en $P$ se tiene $T=L^3$, y $m_A\asymp n^{\gamma_A}$, $m\asymp n^\gamma$. La colección $\mathcal D_n$ de salidas preferentes en toda la banda desde palabras coherentes del prefijo se fija sin mirar la muestra grande. Se tiene
$$
 \log|\mathcal D_n|\le 2m_A L^3\log n=o(mL).
$$
Para cada $D$ fijo alguna lectura de su restricción a $A$ cumple (11), porque el fallo de (1) es menor que uno. Esto basta en §6.1 para dar un representante $D'$ con (18). La selección de esta palabra auxiliar puede depender de $D$.

Ahora sí se puede unir el fallo de §5.4 sobre el repertorio, a coste a lo sumo $\exp(-mL/600)$ por la diferencia entre $1/500$ y $1/600$. El suceso bueno es una propiedad solo de las etiquetas y de la validez de (11) para cada $D'$ con sus propias respuestas y todas las alteraciones permitidas. En él se tiene
$$
 \forall D\quad\exists D'\in\mathcal D_n\quad
 \forall\text{ guion permitido sobre la lectura de }D'\text{ en }\omega .
$$
Para toda esa cadena de elecciones la media de $w_B+\|g_B-g_D\|_2^2$ es $O_{u,v}(w_D+1/L)$, por la desigualdad triangular al cuadrado y porque $20\tau=O(L^{-3})$. Ese orden, aunque no conserve la constante 5 de (11), basta en todo §6 con $r=1$. En particular se obtienen la distancia, la pérdida de la unión y las listas anunciadas. En ausencia de cambios se rellena $\omega$ coherentemente con $D'$. Si se pegan esos restos a $D$ solo en las etiquetas de $\omega$, el perfil resultante $D''$ difiere de $D$ en masa $\le2mTn^{-u}$. Sustituir clases en cualquier dirección aumenta la pérdida a lo sumo en las incidencias añadidas, de modo que $|w_{D''}-w_D|\le2mT(n^{-u}+1/n)=o(1)$ por $\gamma\le1/4<u$. Esta operación puede destruir una cobertura.

La representación admite una palabra por objetivo. Es un error deducir que basta leer en la misma muestra los restos de todo objetivo, o que una única palabra sirve a todos. Comprobé la separación condicional del §8 suponiendo que en una sucesión infinita existe $D$ con $w_D=o(1)$. Fijado el lector determinista, sea $S$ el conjunto de primos en su camino de respuestas cero, de masa $o(1)$. Los $D_j$ del autor dan ese camino por inducción, incluso con consultas repetidas adaptativas. Para $0\le j<Q$ el traslado añade como máximo $jN/n$ al comparar extremos del intervalo y la imposición de cero cuesta $\sum_{q\in S}1/q+N/n$. Las pérdidas son $o(1)$ uniformemente, incluso con $v=1/2$.

En cada primo no consultado una clase aparece a lo sumo $Q/q+1$ veces en los $Q$ traslados. De aquí (20) para el presupuesto $b$ de las listas, y la masa disponible en $q>n^\alpha$ fuera de $S$ es $\log(v/\alpha)+o(1)$. Si se pide retener todas esas sucesiones salvo masa $o(1)$, se puede escoger para cada tamaño el peor $j$ y el error máximo también tiende a cero. Esto fuerza $b\ge c_\alpha n^\alpha$ para cada $u<\alpha<v$ fijo y por ello $\liminf\log b/\log n\ge v$. La cota $N\le n^v$ para todas las clases confirma el exponente. Una garantía solo para cada $j$ constante no bastaría para este exponente. Para excluir un presupuesto acotado sí bastan traslados acotados, pues los primeros $\ell$ son distintos por primo fuera de $S$ y exigirían masa $\ge\ell\log(v/u)-o(1)$ para cada $\ell$ fijo. Si $b=o(n^u)$, promediar en todos los primos no consultados deja algún $D_j$ con masa acertada $o(1)$.

Si una salida común $C$ tuviera pérdida conjunta $o(1)$ con cada $D_j$, la inversa de (16) y la triangular harían pequeñas las distancias por pares entre los excesos. La directa de (16) haría pequeñas las pérdidas de todas las uniones por pares. Fijo $\ell$ con $\ell\log(v/u)>1$ y retiro $S$. En cada sitio con $a\ge1$ de esos perfiles activos, sus clases ya son distintas por primo, por lo que juntar los perfiles cuesta $a-1$ aciertos sobre las pérdidas individuales. Las $\binom a2$ uniones activas los pagan. La pérdida total sería $o(1)$, imposible por la masa de incidencias $\ell\log(v/u)+o(1)>1$. El argumento no excluye una salida de pérdida pequeña que no tenga que parecerse al objetivo. Tampoco construye el $D$ de partida.

## 7. Aplicación al #688 y las dos filas del §9

Para una muestra $\omega$ de etiquetas, $R_i(n,\omega)$ minimiza la pérdida de salida sobre todos los rellenos coherentes. En esta minimización sobre palabras cada salida elige una clase por primo. El número de palabras, aun variando etiquetas, es $\le n^{2mT}=\exp(O(n^\gamma L^4))$. Defino $R_i^+$ como el máximo de esos mínimos sobre muestras a distancia de Hamming $\le\lfloor m/5000\rfloor$ de $\omega$.

Para cada $n$ elijo **antes del sorteo** un minimizante libre $D$ de $w_*$, sin suponer unicidad. En toda muestra modificada $\omega'$ se puede usar su lectura literal, coherente incluso si se juntan repeticiones. Es una de las modificaciones de pares de datos cubiertas por §5.4. Para cada variante por separado, la cota superior correspondiente de (12) o (13) con ese $D$ vale entonces simultáneamente para la salida de esta lectura en toda la bola y por tanto para el máximo de los mínimos. Así se obtiene (21) con error $O(1/L)$ y su versión C en la región de (13). La comparación inferior $w_*\le R_i\le R_i^+$ vale siempre. El argumento de representación del §7 del autor no hace falta para esta aplicación. En concreto, aplicar (12) a un representante de (18) perdería la constante.

Si la probabilidad en (22) supera $\exp(-mL/500)$ para cada $n$ suficientemente grande, existe en cada tamaño una muestra de la intersección con (21). La condición $\exp(-o(n^\gamma\log n))$ basta porque $m\asymp n^\gamma$. Se deduce $\liminf w_*\ge25d/39$. A la inversa, $\liminf w_*>0$ da (22) para algún $d>0$ con probabilidad uno. En particular la hipótesis exige una obstrucción sobre **todos los rellenos** en alguna muestra cercana, que se puede elegir después de conocer las etiquetas iniciales. Exigirla ya sobre la muestra inicial también basta. No se asigna ninguna probabilidad a los residuos al tomar ese mínimo.

Para $0<c\le u$, los primos de $P$ pertenecen a $(n^c,n]$ con el extremo inferior estricto. El total de incidencias por sitio de cualquier asignación admisible en el #688 es $\le-\log c+O_c(1/L)$, incluyendo un error $1/n$ por primo. Con $H$ huecos se deduce por monotonía de la pérdida
$$
 H/n\ge 1+\log c+w_* - O_c(1/L).
$$
Si $\liminf w_*\ge a$ con $e^{-1-a}<u$, todo corte fijo $e^{-1-a}<c<u$ queda excluido eventualmente. Cualquier cobertura en un corte superior se extendería añadiendo clases hasta ese $c$. Por tanto $\limsup\varepsilon_n\le e^{-1-a}$ incluso si no se alcanza el supremo finito. En (22) con $u>1/e$ esto da la mejora estricta condicional de §9.1. El ejemplo usa $1/e<36288/98641<0.36788$ por la serie de $e$ hasta grado nueve y $\gamma=10367/200000$ para $v=0.36789$.

### Cotejo numérico independiente

Para $u=9/25$ pongo $w_0=\log(25/9)-1+2\cdot10^{-7}$, $s_\infty=\log(v/u)$. Para $x>1$ usé $r=1-1/x$ y la serie $\sum_{j=1}^{110}r^j/j$ con resto en $[0,r^{111}/(111(1-r))]$. Se encierra la raíz por cuadrados de racionales con denominador $10^{16}$. Resultan $0.1471443085273<\sqrt{w_0}<0.1471443085274$ y $2s_\infty/5<\sqrt{w_0}<s_\infty$ con holgura en ambas bandas. En la tabla, cada una de las dos expresiones de (13) está entre la cifra mostrada y esa cifra más $10^{-13}$.

| $v$ | $\gamma$ | Primer precio | Segundo precio | Umbral exigido |
|---|---|---|---|---|
| $0.48$ | $0.22$ | $0.0315418555292$ | $0.0315412018295$ | $0.031542$ |
| $0.4665$ | $0.19975$ | $0.0306751785914$ | $0.0306925590844$ | $0.030693$ |

Domina el primer precio en la primera fila y el segundo en la otra. La condición sobre la raíz persiste para $s$ por continuidad. Cada máximo es estrictamente inferior al umbral de su fila. Si en una subsucesión se tuviera $w_*\le w_0$, en ella el suceso análogo a (22) en C tendría probabilidad a lo sumo $\exp(-mL/500)$ para $n$ grande, por (13). Por eso basta la hipótesis de **una** fila para obtener $w_*>w_0$ eventualmente y
$$
 \limsup\varepsilon_n\le(9/25)e^{-2\cdot10^{-7}}
 \le (9/25)/(1+2\cdot10^{-7})<0.35999993 .
$$
En el propio corte $0.36$ se seguirían más de $an$ huecos para cada constante $0<a<2\cdot10^{-7}$ y todo $n$ suficientemente grande. Con clases uniformes independientes la pérdida esperada es $s-1+\prod_{q\in P}(1-1/q)$, que tiende a $s_\infty-1+u/v$ por $\sum_P q^{-2}=o(1)$. Esta referencia supera los dos umbrales en sus respectivas bandas y no controla los mínimos.

## 8. Novedad y límites de la revisión

La potencia de las muestras y el uso de una banda inferior para estimar excesos ya están en [B-102](../../packets/distancia/informe.md) y [B-190](../../packets/recuperacion/informe.md), en sus dominios. Los precios de B y C y el primer umbral aditivo proceden de B-197 y B-199. [B-345](../../packets/semilla_global/informe.md) emplea actualizaciones multiplicativas y una comparación mediante pagos ponderados de prueba, con otras salidas y garantías en esperanza. [B-189](../../packets/soporte_critico/alcance.md) explota sucesos raros en soportes de ternas con una ley distinta. [B-203](../../packets/etapas_potencia/alcance.md) trabaja con error aditivo y otro coste. No he usado sus conclusiones para sustituir un paso de B-346.

Frente a esos antecedentes, en B-346 se conserva la comparación lineal en la pérdida con bloques frescos y una cola exponencial, aun con sustituciones en el régimen indicado. Se consigue una representación simultánea mediante **el mismo algoritmo que procesa las clases** en la banda grande. La palabra buena puede ser la lectura de un representante del repertorio fijado sin conocer $\omega$. El §8 delimita la exigencia de lectura literal y la segunda fila de §9 cambia simultáneamente la banda y el umbral. No deduciría prioridad absoluta, optimalidad de la potencia, ni un orden de dificultad entre las dos bandas.

Hay una precaución al interpretar la novedad de la representación. Con un decodificador arbitrario bastaría recodificar una palabra del prefijo en etiquetas distintas prefijadas. Cada entrada de la palabra corta admite a lo sumo $n$ valores. Tres primos de $P$ tienen producto $>n$, así que los tres restos pueden guardar el índice de una entrada en bases mixtas. Se necesitan $6m_A L^3$ primos distintos, disponibles por las escalas anteriores. Al leer esos índices se ejecutaría directamente la construcción del prefijo de §6. Esta comparación solo utiliza la existencia de una palabra buena por objetivo. Es afín al uso de restos para codificar etiquetas en el anexo C de la lectura de B-345. No reproduce la propiedad de lectura de un perfil previo con el procedimiento del autor, su tolerancia a cambios ni los criterios de B y C.

Leí completos los §§1–10 y el control de B-346. Reconstruí las pruebas invocadas de B-197 y B-199, incluida la entrada de suma de primos, y cotejé los dos alcances y la precisión sobre la igualdad. Para la comparación leí los informes de B-102, B-190 y B-345 y los alcances de B-189 y B-203. La lectura del diario y de las discusiones conexas fue selectiva. El dictamen no extiende las certificaciones previas de los otros proyectos, ni usa Lean. Los anexos A y B son observaciones del revisor separadas de lo que afirma el original.

## 9. Controles, cotejo final y relevo

Python 3.12.14 y Git 2.56.1, sin remoto. El [control nuevo](control.py) usa solo la biblioteca estándar y aritmética entera o racional. SHA-256 `42359e8612f38b7ce85c53ace3a47b40e63ef045da0b1fc3f619d5aef9e43105`.

* En el centro común de §2 se comprueban las etiquetas y el descenso con una sustitución. La falsación solicitada con `--self-test` quita el recorte de los pagos verdaderos. La cota inferior del descenso de los logaritmos usa $\log(1+t)\ge t/(1+t)$ para $t\ge0$. El efecto del precio fijo en $l_c(a)-l_c(0)$ solo aumenta la diferencia respecto a $c=0$.
* Para (8) se toman ambos extremos de cada tramo afín, incluido el límite antes del salto. En los 40 grados y 40 tramos se activa el recorte en 361, 173 y 167 parejas. Para B se ensayan 3121 extremos de coincidencia. Para C el control cubre 126 mínimos sobre semirrectas enteras mediante la prueba convexa de §4.
* En $n=121$, $P=\{5,7,11\}$, se altera un bloque con dos sustituciones, una de ellas de etiqueta, incluyendo repeticiones incoherentes. Se conserva el estado que producen para estudiar la ronda siguiente, con $m=4$, $\rho=1/8$ y la variante C. Se recalculan precios por las leyes de acierto y por enumeración de los patrones, y se comprueba la actualización efectiva. Los 6561 bloques originales siguientes se comprimen en 225 pares de multiconjuntos, con pesos exactos. El segundo momento coincide con la fórmula de §2 y supera el que daría independencia ficticia. Para comprobar los recorridos al revelar cada dato se expande de nuevo todo el árbol ordenado. Con $h=b-c$ se encierra $l_c(b)$ entre $\max(h-\rho h^2,h/(1+\rho h))$ y $h$, con redondeo hacia fuera a múltiplos de $10^{-8}$ en las hojas. Se promedia hacia atrás con pesos enteros proporcionales a $1/q$. Los recorridos y (6) pasan con esos intervalos. Este control estudia dos rondas y no simula la cola asintótica.
* Se revisan las dos direcciones de (16) en 121 pares de traslados con una consulta impuesta a cero. La unión de las clases que habría que retener literalmente cuesta $11/5$. En 64 sublistas se prueba la forma finita de (17) con la diagonal y la media de (20). El anexo B se comprueba por conteo directo en tres tamaños, con y sin divisores del tamaño en la banda. Las últimas cifras de salida son los pisos de los dos precios por $10^{13}$ en cada fila de §7.
* En el [programa de autor](../../packets/etiquetas_previas/verificar.py) se reproducen los recortes $1520,732,708$, el contraste de los precios y la falla de holgura $-1/12$ al usar $1/D$ en A. El SHA-256 de su salida positiva coincide con el de su recibo, `3bad8927a9f80aabc373c3ace3a7b5e940642f2ff2006482b908e8051bf6bfa1`.

Ejecuté los seis controles de paquetes y tres controles de lector de la lista siguiente. Un envoltorio con `subprocess.run` limitó cada proceso a siete segundos de pared, siete de CPU y $2\,000\,000\,000$ bytes de espacio de direcciones. Comprobé los códigos 0 y 10, los prefijos de la salida estándar, el canal de error vacío y la identidad de las salidas entre modos. Pasaron las 36 ejecuciones. En esa serie la más larga del control propio tardó menos de medio segundo. Comandos equivalentes sin el envoltorio, verificando los códigos por separado.

~~~sh
for f in research/packets/{semilla_global,recuperacion,distancia,penalizacion,comun_precio,etiquetas_previas}/verificar.py research/reviews/{lectura_previas346,puntuacion,precios_comunes}/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_previas346/control.py
git diff --check
for f in research/reviews/lectura_previas346/{informe.md,control.py}
do
  git diff --no-index --check /dev/null "$f"
done
python3 -B tools/check_public.py
python3 -B -O tools/check_public.py
~~~

Las dos invocaciones del control de esta lectura producen las siguientes salidas, idénticas con y sin optimización.

~~~text
CONTROL_OK 1139 (361, 173, 167) (3121, 126) (6561, 225) (121, 64) [(289, 10, 15), (997, 59, 59), (4096, 232, 232)] [(315418555292, 315412018295), (306751785914, 306925590844)]
VIOLATION: sin recorte en A, m por la caída de Z supera 2977954/45973 > 18
~~~

Pasaron el control estático sin avisos, `git diff --check` y la comprobación pública en ambos modos con 3058 archivos y 522 módulos. Los dos cotejos de archivos nuevos con `/dev/null` no dieron diagnósticos y devolvieron 1 por la diferencia de contenido. Se conservaron las versiones 143/15/306 de la copia. La referencia local `main` pasó de `382d111035cf044388ca4353af89e9b687cfeb78` a `2ae41581f68540e83e7d325b0f3377cae7669978` (146/15/307) al cotejar. Las fuentes matemáticas y controles usados coinciden. En la historia posterior consulté el alcance añadido de B-345 y, en particular, su discusión de codificación de la lectura `21931e9748930b19436a53aa58c6d5a36a6c1730`, informe SHA-256 `a54720cc70bf9a2f9cb0782007923edc95b829e15dd9f9c637ee536bb2b0d392`. No se usa como premisa.

**Paso siguiente.** Intentaría localizar, en los puestos modificables, un conjunto de etiquetas cuyos productos obliguen a un déficit fijo en las puntuaciones de todas las palabras. Hay que conservar las restricciones de la regla concreta y el orden máximo de etiquetas, mínimo de restos. Una muestra constante puede generar pérdida positiva en A sin dar la probabilidad suficiente. Los anexos separan ambos aspectos.

## Anexo A. Separar la tolerancia de la desviación

La probabilidad de (22) se puede debilitar sin modificar el algoritmo ni los umbrales de §9. Mantengo $\rho=1/L$, $T=L^3$, y denoto por $R_i^{[H]}$ el máximo de los mínimos para un radio entero $0\le H\le2mT$. Propongo el siguiente alcance adicional para el criterio, sin afirmar su hipótesis aritmética. Basta exigir, para todo $n$ grande,
$$
 H=o(mL^2),\qquad
 p_n=\Pr_\omega\{R_i^{[H]}(n,\omega)\ge d\}>0,\qquad
 \log(1/p_n)=o(mL^3).
 \tag{A1}
$$
En B se mantiene $\liminf w_*\ge25d/39$. En C se mantienen los dos umbrales suficientes de la tabla y la conclusión $w_*>w_0$ eventual para la fila elegida.

En efecto, sea $\eta>0$. Al aplicar Markov en §3.3 con parámetro $m\eta/162$ y umbral $\eta$ en lugar de $\rho$ se obtiene fallo $\le\exp(-mT\eta^2/324)$ para cada guion fijo. En (9) se puede tomar
$$
 \epsilon=67/L+\eta+10H/(mT)
$$
por (6) y (7). El logaritmo del número de guiones sigue acotado por $4HL$. Aplicando la unión y eligiendo
$$
 \eta=18\sqrt{\frac{4HL+\log(2/p_n)}{mT}},
$$
queda fallo a lo sumo $p_n/2$ sobre todos ellos. Bajo (A1) se tiene $\eta=o(1)$ y $\epsilon=o(1)$. Esta elección solo se usa en la prueba. Para el perfil minimizante previo se intersecta con el suceso de probabilidad $p_n$ y se aplican (12) o (13). El efecto sobre los límites es el mismo que en §7 de este dictamen. No se conserva necesariamente el error $O(1/L)$ de (21).

En particular se podrían imponer $o(mL^2)$ etiquetas concretas después del sorteo y seguir pidiendo una cota sobre todos los residuos de la muestra resultante. Además se puede restringir el ensayo a un suceso de probabilidad $\exp(-o(mL^3))$ en las etiquetas originales, siempre que se logre la obstrucción en todo ese suceso. Falta encontrar una restricción que se traduzca en pérdida positiva incluso permitiendo esos residuos.

## Anexo B. Una muestra constante fuerza pérdida positiva en A

Para distinguir la mera existencia de una muestra de la probabilidad que se exige, considero en A la salida preferente del §6.1 con $A=P$. Pongo $R_{\rm A}$ igual al mínimo de su pérdida entre los rellenos coherentes. Si hubiese una cota $\Pr(R_{\rm A}\ge d)\ge\exp(-o(mL^3))$ para algún $d>0$ en todos los tamaños grandes, (11) y el argumento del anexo A con $H=0$ impedirían una subsucesión con $w_*\to0$. En efecto sobre la intersección se tendría una lectura literal del minimizante con media de pérdida y distancia cuadrática $o(1)$. Todo el paso de (14) a (15) se aplica entonces con error $o(1)$ y se obtendría $R_{\rm A}=o(1)$.

Ahora fijo $\omega$ constante, con sus $2mT$ etiquetas iguales a $Q$. Para **todo** relleno, $F_\iota=0$ por la diagonal y los precios de A son cero. El estado permanece uniforme. En cada sitio el exceso esperado es la misma constante positiva
$$
 \Phi=s-1+\prod_{q\in P}(1-1/q)>0
$$
para $N\ge2$, pues son posibles dos aciertos. En cada primo la puntuación de una clase es proporcional a su cardinal. Por desempate, la preferente de $q$ es 1 cuando $q\nmid n$ y 0 cuando $q\mid n$. Hay a lo sumo dos primos de este último tipo. Elimino esos primos con coste $O(n^{-u})$ en pérdida. En los $N'$ restantes cualquier terna se encuentra solo en el sitio 1, por el tamaño del producto. Fuera de ese sitio la pérdida es exactamente el número de parejas no ordenadas incidentes. Así la pérdida restringida es
$$
 \frac{N'-1}n+\frac1n
 \sum_{\substack{p<q\text{ en }P\\p\nmid n,\ q\nmid n}}
               \left\lfloor\frac{n-1}{pq}\right\rfloor
 =\frac12\log^2(v/u)+o(1).
$$
Por tanto el mínimo sobre todos los rellenos de esa muestra tiene un límite **positivo** incondicionalmente. Su probabilidad $(sQ)^{-2mT}=\exp(-\Theta(mL^4))$ queda por debajo de (A1). Esta muestra haría fallar la estimación del exceso si hubiese una sucesión de objetivos de pérdida decreciente. No es un contraejemplo a (19), ni determina el resultado de B o C, cuyos precios no se anulan de la misma manera. No se infiere que el orden $mL^3$ sea óptimo.
