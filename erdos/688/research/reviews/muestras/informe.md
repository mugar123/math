# B-178 · Dictamen sobre las ofertas calculadas a partir de la unión o de muestras

Revisión de «lectura_muestras», independiente de «ofertas_prefijo». Encargo del 26 de diciembre de 2026. Alcance limitado a B-172 §§1–3 y 9.3, con el enunciado de §9 como contexto.

**Ensayo inicial.** Intento refutar la uniformidad de (6) y (30) haciendo que una palabra pierda una clase o que el perfil dependa de la palabra. Compruebo después si esos ejemplos entran en los cuantificadores del juego. Para $n^{37/100}<p\le n^{99/200}$ trato por separado las decisiones obligatorias a densidad fija y las omisiones a densidad $\alpha=n^{-1/300}$ con masa retenida $\le3\alpha/10$. En ambos casos las ofertas de cada lote preceden a sus respuestas. Terminaré al certificar para todos los jugadores permitidos (4), (5) y (29) o aislar el primer fallo. La cuestión para el #688 es si esas políticas suministran las listas fijas que requiere (13) de B-171.

**Dictamen favorable en ese alcance.** Reconstruí las pruebas de (1)–(8) y (29)–(30) del [informe de B-172](../../packets/ofertas_prefijo/informe.md). Se pueden usar con los cuantificadores de la tabla. La última columna corresponde a las cotas del autor. Los refinamientos del §6 de esta revisión quedan separados y pendientes de contraste.

| Juego | Garantía | Información suficiente |
|---|---|---|
| $0<\alpha<1$ fija, sin omisiones | (4) en cualquier partición. Si la mayor masa de lote tiende a cero, $w=G(s)+o(1)$ para toda respuesta | Unión al comienzo de cada lote |
| $\alpha=9/10$, sin omisiones | (5) en 1000 lotes. Se impide la ganancia $9/700$ con margen | $O(n^{0{,}149}\log^6 n)$ bits de un codificador de uniones, o $O(n^{0{,}149}\log^5 n)$ consultas privadas |
| $\alpha=n^{-1/300}$, con omisiones | (29) y por tanto (21) con $d_0=222$ para masa retenida $\le3\alpha/10$ | Unión antes de cada primo, o $n^{299/1200+o(1)}$ bits de un codificador de uniones, o $n^{101/400+o(1)}$ consultas privadas |

Con unión o codificación determinista la política funciona para todas las respuestas legales. Con consultas privadas la probabilidad de fracaso tiende uniformemente a cero **para cada jugador causal**. Sus monedas son independientes de las privadas del adversario. Los §§4–8 y 9.1, 9.2, 9.4 de B-172 están fuera del dictamen. No se usa un teorema sobre pocas tuplas ni se deduce una cota para las clases libres. La pérdida de Poisson se refiere al escalar $G(s)$, sin afirmar convergencia de la ley entera.

## 1. Dos normalizaciones y la criba

Escribo $u=37/100$, $v=99/200$, $P$ para los primos de la banda semiabierta de arriba, $N=|P|$, $s_A=\sum_{p\in A}1/p$, $s_n=s_P$ y $s=\log(v/u)$. Se elige una clase por cada primo retenido. En $I=\{1,\ldots,n\}$ sean $D$ el grado de ese perfil, $U=1_{D>0}$, $g=D-U$, $w=Eg$ y $G(t)=t-1+e^{-t}$. La media $E$ siempre divide por $n$. Así $n w$ es el exceso de incidencias y la densidad de huecos es $1-ED+w$. La media con peso de una clase es $T_{p,z}f=pE(X_{p,z}f)$, con $X_{p,z}(x)=1_{x\equiv z\bmod p}$. Su promedio en $z$ da $Ef$ exactamente, incluso si $p\nmid n$.

Para la masa, cada potencia prima $p^k\in(m,2m]$ aporta una unidad a la suma de diferencias de suelos en la valoración de $\binom{2m}m$. Las otras diferencias son no negativas. La suma diádica hasta la potencia de dos siguiente da $\sum_{p^k\le y}\log p=O(y)$, luego $\pi(y)\ll y/\log y$ separando en $\sqrt y$. Al desarrollar $\log(\lfloor y\rfloor!)=y\log y+O(y)$ se pueden sustituir los suelos por $y/p^k$ con coste $O(y)$. Tras dividir por $y$, las potencias de orden $\ge2$ cuestan $O(1)$ por comparación con $\sum_{j\ge2}\log j/(j(j-1))$. Resulta $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Por sumación parcial contra $1/\log y$, la masa entre $n^a$ y $n^b$ es $\log(b/a)+O(1/\log n)$ uniformemente para $u\le a\le b\le1$. En particular $s_n\to s<3/10$.

El resto chino y un redondeo por fila o pareja dan, con $r=s_A$ y $q\notin A$ primo de la banda,
$$
 |ED-r|\le N/n,\qquad
 |2E\binom D2-r^2|\le N(N-1)/n+n^{-u}s_n,\qquad
 |T_{q,z}D-r|\le qN/n .
$$
El término $n^{-u}s_n$ acota la diagonal. Por tanto $E D^2=O(1)$ y se pueden tomar los errores $O(\rho)$ de (1) con $\rho=n^{-1/100}/\log n+n^{-u}$. El factor logarítmico procede de $N\ll n^v/\log n$ y será indispensable al comparar $\rho$ con $\alpha^3$.

Para $\Delta_{p,z}f=T_{p,z}f-Ef$, la media $V_p(f)$ de sus cuadrados en $z$ es por Parseval la suma de $|E_xf(x)e(xj/p)|^2$ en $0<j<p$. Para $p\le Q$ las fracciones reducidas se separan al menos $1/H$ en el círculo, $H=Q^2$. En un intervalo de $l$ enteros mayoramos su indicador por la media de los $2H+1$ traslados por $[-H,H]$ del intervalo agrandado $H$ a ambos lados. La masa es $l+2H$. Dos sumas geométricas dan cota $1/(4(2H+1)\|y\|^2)$ para la transformada sin normalizar en $y\notin\mathbb Z$. Desde una fracción, enumerando las demás a cada lado hasta media vuelta, la suma fuera de la diagonal es a lo sumo
$$
 \frac{2H^2}{4(2H+1)}\sum_{k\ge1} k^{-2}<H .
$$
Aplicar $2|a b|\le |a|^2+|b|^2$ en la forma cuadrática da (3). Con $l=n$, la dualidad euclídea y la división por $n^2$ dan $\sum_{p\le Q}V_p(f)\le(1+3Q^2/n)Ef^2$, es decir, (2). Esta cuenta vale para el perfil realizado en cada historia.

## 2. Qué permite la unión

Los menús de un lote se muestran juntos antes de contestar y las respuestas son irrevocables. Para $m_p=\lfloor\alpha p\rfloor\ge1$, escoger las $m_p$ menores desviaciones absolutas garantiza
$$
 |\Delta_{p,z}U|\le \sqrt{\frac{p V_p(U)}{p-m_p+1}}\le\sqrt{\frac{V_p(U)}{1-\alpha}}.
$$
Basta contar las clases con desviación al menos la del último elemento escogido. Para imponer solo una cota inferior, tomar los mayores $T_{p,z}U$ mejora o iguala el mínimo de choque ofrecido. En el sentido del jugador, el mínimo absoluto en cualquier menú permitido es $\le\sqrt{pV_p(U)/m_p}$.

Para acumular las desviaciones, cierro un grupo de lotes consecutivos cuando su masa total alcanza $\delta$ y dejo el resto final. Antes de cada lote la masa transcurrida en su grupo es $<\delta$, incluso si el propio lote es mayor. Si $U_0$ es la unión al empezar el grupo, $0\le U-U_0\le D_{\rm transcurrido}$. Así $|\Delta_{p,z}(U-U_0)|\le2\delta+O(\rho)$ por el recuento frente a un primo nuevo. La misma cota controla el cambio de $\sqrt{V_p}$ por desigualdad triangular. Sumando con pesos $1/p$, Cauchy y (2) cuestan en total
$$
 O\!\left(\delta+\rho+
 \sqrt{\sum_{p\in P}p^{-2}}\sqrt{1+s_n/\delta}\right)
 =O\!\left(\delta+\rho+\sqrt{n^{-u}/\delta}\right).
$$
El factor de cuantil del adversario se mantiene acotado en los dos juegos. Para el jugador uso únicamente densidad fija, con $m_p/p\ge\alpha/2$ eventualmente.

Con masa previa $r$ y nuevo lote de grado $D_j$ y masa $t_j$, el aumento de $w$ es
$$
 E(U D_j)+E((1-U)(D_j-1)_+).
$$
El primer término es $t_j(r-w)$ más las desviaciones ponderadas y $O(t_j N/n)$. El segundo está entre cero y $t_j^2/2+\binom{N_j}2/n$, contando las parejas del lote. Para $1-r+w$ el multiplicador es $1-t_j\in[0,1]$ eventualmente. La suma de los redondeos es $O(N^2/n+N/n)$, sin multiplicar $\rho$ por el número de lotes. Tomar $\delta=1/\log n$ prueba los dos lados de (4). Al comparar productos, $0\le e^{-t}-(1-t)\le t^2/2$ da el error $\frac12\sum_j t_j^2+o(1)$ frente a $G(s)$. Lotes casi iguales de masa son posibles por $1/p<n^{-u}$. El jugador puede ordenar dentro de cada lote los menús ya recibidos y actualizar su propia unión tras cada decisión. La versión unitaria le da $G(s)+o(1)$.

También se sostienen los dos costes directos. El número de bits para enviar las respuestas hasta $y$ en orden público es $O(\pi(y)\log y)=O(y)$. Con $y=n^v\exp(-\sqrt{\log n})$, la masa restante es $\log(v/(v-1/\sqrt{\log n}))+O(1/\log n)=o(1)$ y admite un último lote sin devolución.

## 3. Muestras con dos listas y densidad fija

### 3.1. Reconstrucción de la estimación simultánea

Trabajo con el prefijo elegido por el adversario, que puede terminar antes del último lote contestado. Si su masa $r$ es cero se omite la muestra. Si no, extraigo con reposición dos listas independientes de $m=\lceil n^\beta L^5\rceil$ etiquetas de ley $1/(rp)$, $\beta=149/1000$, $L=\lceil10\log(2n)\rceil$. Con $X_p$ la fila de la respuesta en $p$, la palabra determina
$$
 F=\frac{r^2}{m^2}\sum_{p,\ell:\ p\ne\ell}p\ell X_pX_\ell,\qquad H=F/2 ,
$$
donde cada par de índices de extracción cuenta. La media sobre palabras es $\mathbb EF=D(D-1)$. Así se obtienen $g$ y $Y=\binom D2 1_{D\le L}$ en esperanza al multiplicar por $c=1/D$ y $c=1_{D\le L}/2$ respectivamente, tomando $0/0=0$.

Para $p,\ell\le n^a$ y un futuro $q\le n^b$ en otro lote, fijo su clase $z$. La matriz para $T_{q,z}(Fc)$ tiene entrada $r^2p\ell q E(X_pX_\ell X_{q,z}c)$ fuera de la diagonal y cero en ella. Está entre cero y $B=n^{2a+b-1}$, ya que tres primos distintos tienen producto $>n$ y $r<1$. Sus medias por fila y por columna son $\le 2L$. En efecto, por ejemplo, al promediar en $\ell$ se cancela ese factor y queda a lo sumo $r p q E(X_p X_{q,z}Dc)\le2L$ por el recuento de parejas.

Para una variable $0\le X\le M$ de media $d$ y $0\le y\le1/2$, la cuerda de la exponencial y $e^{\pm y}-1\mp y\le y^2$ dan $\mathbb E e^{\pm y(X-d)/M}\le e^{d y^2/M}$. Markov con $y=h/(2(d+h))$ cuesta $2\exp(-mh^2/(4M(d+h)))$ para el error bilateral $>h$ de una media independiente de longitud $m$. Si $M=0$ no hay error. Se necesitan tres aplicaciones, ya que las $m^2$ entradas comparten índices.

1. En la primera lista promedio las medias por fila con $M=2L$ y error $1/L$. El exponente en módulo es $\gg m/L^4$.
2. En la misma lista, para cada columna tomo $M=B$ y $h=2L+8BL/m\ge d$. El exponente es $\ge mh/(8B)\ge L$. Quedan todas las columnas promediadas bajo $4L+8BL/m$.
3. Condicionada en la primera lista con esos éxitos, la segunda promedia valores con ese tope y media $\le2L+1/L$. A precisión $1/L$ el exponente es $\gg\min(m/L^4,m^2/(BL^4))$. Supera $L$ eventualmente, pues $n^{3u-1}\le B\le n^{2\beta}$.

La suma de las probabilidades de fallo en las $O(n^3)$ pruebas de clases, columnas y núcleos es $o(1)$. Para $EH$, cada entrada ya promediada en posiciones está en $[0,1]$ por el recuento de parejas. Hay a lo sumo $2m^3$ pares ordenados de entradas que comparten algún índice de extracción. El resto tiene covarianza cero aun si el sorteo admite repeticiones. La varianza es $O(1/m)$ y a precisión $1/L$ basta Chebyshev. Su media es $E\binom D2=r^2/2+O(\rho)$. Esto prueba (6) con tasas uniformes.

### 3.2. Cómo se usa una palabra sin transmitir el grado

Como $Y^2\le L^2D^2/4$, por (2) solo $O(L^5)$ primos pueden gastar más de $L^{-3}$ en $V_q(Y)$. Su masa es $o(1)$. En los demás, salvo a lo sumo una fracción $1/L$ de las clases, $T_{q,z}(H1_{D\le L})\le\mu+3/L$ con $\mu=EY$. Si hay primos en el lote, promediar (6) sobre las clases de cualquiera de ellos da
$$
 E(H1_{D>L})\le r^2/2-\mu+o(1).
$$
Por Markov, una fracción $\ge\alpha+1/L$ tiene proyección de esa cola a lo sumo su media dividida por $1-\alpha-1/L$, positivo eventualmente. Si la media es cero todas las clases sirven. Quedan al menos $m_q$ clases que cumplen las dos cotas. Así se controla el último valor ofrecido al ordenar por **menor** $T_{q,z}H$, sin comunicar el recorte. En $F>0$ el grado es al menos dos, luego $F/D\le H$. Además $\mu\ge w-ED^2/L$. De (6) resulta para toda clase ofrecida no excepcional
$$
 T_{q,z}g\le\mu+\frac{r^2/2-\mu}{1-\alpha}+o(1)
 \le\frac{r^2}2+\frac{\alpha}{1-\alpha}\left(\frac{r^2}2-w\right)+o(1).
$$
Al restar de $T_{q,z}D=r+O(\rho)$ con $\alpha=9/10$, el choque garantizado es $r-5r^2+9w-o(1)$. El signo de $9w$ permite usar inductivamente una cota inferior.

### 3.3. Comprobación independiente de los mil lotes

Para $x_j=(2960+j)/8000$ el máximo prefijo admisible satisface $k<j$ y $2k+j\le1504$, equivalentes a la regla del autor. El prefijo se elige antes de las nuevas ofertas y puede retroceder. La unión real al iniciar el lote contiene a la del prefijo usado. La masa excepcional es despreciable y la parte interna del aumento de pérdida es no negativa. Con $r_j=\log(x_j/u)$ se obtiene por tanto $w_j\ge c_j-o(1)$, donde
$$
 c_0=0,\qquad
 c_j=c_{j-1}+(r_j-r_{j-1})(r_k-5r_k^2+9c_k).
$$
El número de lotes es fijo. En particular las aproximaciones de Mertens no se iteran un número creciente de veces.

El [control independiente](control.py) acumula los **incrementos** $\log(1+1/h)$, $h=2959+j$, encerrándolos entre las sumas alternadas hasta grados 8 y 9. Usa enteros de escala $10^{30}$ con redondeos exteriores, busca $k$ por la desigualdad de exponentes, contrasta sus mil valores y propaga ambos extremos, incluido el signo del factor multiplicado. Obtengo
$$
 \lfloor10^{18}c_{1000}\rfloor=25852823089329351.
$$
Esta cifra es compatible con la cota inferior conservadora $25852823089327943$ del autor. También resulta $G(s)-9/700=s-1+74/99-9/700<0{,}02575$. Se verifica el margen de (5), pues $c_{1000}>0{,}02585$.

En el caso determinista se guarda la unión en cada frontera. Un representante con esa unión tiene la misma $T_{q,z}U$ y su $w$ cambia a lo sumo $2N/n$ por el recuento de filas. La búsqueda de una palabra compatible con (6) puede hacerse por enumeración de las dos listas, con los tres errores respecto de sus medias exactas $\le2/L$ eventualmente. El coste incluye identidades y residuos de $2m$ ocurrencias por lote. En el caso privado las extracciones son frescas tras contestar el prefijo. La probabilidad condicional de error es $o(1)$ con una misma cota para todas las historias, luego basta sumar sobre los mil lotes. La regla de ofertas está definida incluso si la muestra falla.

## 4. Densidad decreciente y omisiones

Aquí $\alpha=n^{-1/300}$ y $A$ designa los primos retenidos. Se puede omitir irrevocablemente un primo entero. El límite es $t=s_A\le3\alpha/10$. Uso $B(d)=\binom d2-(d-1)_+$, $J_A=EB(D_A)$, de modo que $(1)$ da $J_A=t^2/2-w_A+O(\rho)$. Se cumple $\rho=o(\alpha^3)$ porque $2v-1=-3/300$ y se gana un logaritmo en $qN/n$. Reemplazar $N$ por la mera cota $n^v$ en este último término perdería esa conclusión.

**Unión antes de cada primo.** La agrupación del §2 con $\delta=n^{-1/50}$ cuesta $o(\alpha^3)$, pues $(u-1/50)/2=7/40>1/100$. Permitir omisiones conserva el control porque solo se suman los términos de las filas retenidas. La suma $\sum_{p\in A}p^{-2}$ también es $o(\alpha^3)$. De (4) con lotes unitarios y masa real $t$ resulta $w_A=G(t)+o(\alpha^3)$. Taylor con resto integral da
$$
 J_A=1-t+t^2/2-e^{-t}+o(\alpha^3)
 \le t^3/6+o(\alpha^3)
 \le(9/2000+o(1))\alpha^3.
$$
Al multiplicar por $222$ la constante se convierte en $999/1000$. La diferencia con uno absorbe el error uniforme eventualmente. No se usa un error $O(1/\log n)$ como si fuese $o(\alpha^3)$.

**Palabras y consultas de §9.3.** Los lotes de masa disponible $\alpha^2/L$ salvo un salto $\le n^{-u}$ y el resto final son $O(L/\alpha^2)$. Para cada prefijo sea $r$ su masa retenida y $R$ la de la población que se muestrea con pesos $1/(Rp)$. El codificador determinista puede tomar un representante legal de masa máxima $r'\ge r$, con $R=r'$ y $R_*=\alpha$. En la prueba para esa muestra se sustituye $r$ por $r'$. En el caso privado entran todos los primos del prefijo, los omitidos con $X_p=0$, y $R_*=1$. Así $R\le R_*$ en ambos casos. Se ignora una población vacía. Con prefactor $R^2$ sigue valiendo $\mathbb EF=D(D-1)$ pues la suma de las filas no nulas da $D$.

Escribo $B_0=n^{3v-1}$, $k=\lceil \sqrt{B_0} L^5R_*/\alpha\rceil$. Al sumar sobre lotes el fallo de Chebyshev para $E(F/2)$ a precisión $\alpha^2/L$ cuesta
$$
 O(L^3/(k\alpha^6))=o(1),
$$
ya que $k\ge n^{97/400} L^5$ y $6/300<97/400$. La esperanza de $E(F/2)$ queda bajo $r^2/2+O(\rho)$ y el valor realizado bajo $r^2/2+O(\rho)+\alpha^2/L$ salvo ese fallo. Para el núcleo $1/D$ se tiene máximo $B_0R^2$, medias de fila y columna $\le2R$ y media $b=T_{q,z}g$. Repetir las tres aplicaciones del §3.1 con $h=(b+\alpha^2)/L$ para la primera y $h'=(b'+\alpha^2)/L$ para la última, con $b'$ la media condicional, da los exponentes anunciados. En detalle, $h^2/(b+h)\ge\alpha^2/(2L^2)$ y análogamente para $h'$. La prueba intermedia da tope $4R+8B_0 R^2 L/k$ por columna. Por tanto los dos exponentes de las pruebas de medias dominan, salvo constantes,
$$
 \min\left(\frac{k\alpha^2}{R L^2},\frac{k^2\alpha^2}{B_0R^2 L^3}\right)
 \ge \min(\sqrt{B_0}\,\alpha L^3,L^7).
$$
Superan $L$ eventualmente. La suma sobre $O(n^4)$ pruebas es $o(1)$. Si $b''=T_{q,z}(F/D)$, las dos cotas inferiores sucesivas dan $b''\ge (1-1/L)^2 b-2\alpha^2/L$. Invertirlas prueba (30).

El último valor de $T_{q,z}(F/2)$ ofrecido es $\le E(F/2)/(1-\alpha)$ por ordenación. Como $r=O(\alpha)$, el factor $1+O(\alpha)$ cuesta $o(\alpha^2)$ de forma aditiva. De $F/D\le F/2$ resulta $T_{q,z}g\le r^2/2+o(\alpha^2)$ en todo el menú. El choque con la unión es $\ge f(r)-o(\alpha^2)$, $f(x)=x-x^2/2$. En la versión con representante, la unión coincide y $f(r')\ge f(r)$ por monotonía en $[0,1]$. El receptor solo debe ordenar, de manera que puede suprimir el factor común positivo $R^2$.

Si $t_j$ son las masas retenidas por lote, la pérdida domina la suma izquierda de $f$ sobre la partición de $[0,t]$, salvo $t\,o(\alpha^2)$. Al integrar se pierde a lo sumo $\sum t_j^2\le t(\alpha^2/L+n^{-u})=o(\alpha^3)$ porque $f$ es 1-Lipschitz. Esto da $w_A\ge t^2/2-t^3/6-o(\alpha^3)$ y prueba (29). Se emplean $O(k L/\alpha^2)$ símbolos. Contando $O(\log n)$ bits por símbolo la potencia es $97/400+2/300=299/1200$ en el caso determinista. Las consultas privadas, incluidas las repetidas y las que dan omisión, tienen potencia $97/400+3/300=101/400$.

## 5. Falsaciones y alcance en el problema

### 5.1. El orden de las consultas importa

Una muestra concreta puede acertar la media y fallar en una clase. En $n=599$ tomo el prefijo $11,13,17,19$ con respuestas $1,1$ y dos omisiones, y $q=23$. Si ambas listas repiten solo el 11, $F=0$. Aquí $L=71$, $E\binom D2\le5/599<2/L$, mientras $T_{23,1}g\ge23/599>2/L$. Es un ensayo del estimador con omisiones. Si se quieren respuestas obligatorias basta usar el prefijo $11,13$ sin omitir y dejar los dos primos intermedios sin consultar.

Hay un fallo asintótico más fuerte si se **revelan las consultas futuras**. En el juego de (5), sean conocidas las etiquetas que se consultarán para el lote 400 antes de responder el 399. Su prefijo termina precisamente en el 399. Cada lista contiene $\gg m$ etiquetas de ese último lote con probabilidad $1-o(1)$ por su fracción límite positiva de masa y Chebyshev. Con la misma probabilidad todas las $2m$ etiquetas son distintas, pues la colisión cuesta $O(m^2n^{-u})=o(1)$ cuando $2\beta<u$.

Fijados esos aciertos y los menús simultáneos del 399, para cada posición $x$ sumo el indicador de la unión hasta el 398 y las dos fracciones de etiquetas del 399 en las listas cuyos menús excluyen $x\bmod p$. La media es $\le r_{398}+2/10+o(1)<1/2$ por los tamaños mínimos y el redondeo por fila. Hay $x$ aún descubierto para el que cada fracción es menor que $1/2$. Hago que todas esas etiquetas que pueden cubrir $x$ lo cubran, y las demás filas del lote lo eviten. Esto es legal y deja $D(x)\le 2m$. Para todo primo $q$ del 400, con $a=x_{398}=0{,}41975$ y $z=x\bmod q$, la contribución de ese único punto da
$$
 T_{q,z}(F/D)\gg n^{3a-1}/m\gg n^{441/4000}/L^5\to\infty,
 \qquad T_{q,z}g\le T_{q,z}D=O(1).
$$
Falla (6) con probabilidad tendente a uno bajo esa revelación. El argumento refuta el intercambio de orden en la prueba de muestreo. No afirma que la política pierda necesariamente el juego ampliado.

En la versión privada de §9.3, basta revelar las etiquetas para una frontera prefijada con masa disponible anterior al menos $s/3$ y lote siguiente no vacío. La primera que alcanza $s/3$ sirve eventualmente. La población es pública e independiente de las omisiones. Omitir las $2k$ etiquetas consultadas cuesta en masa a lo sumo $2kn^{-u}=o(\alpha)$. Se puede retener entre las restantes hasta alcanzar $\alpha/10$ con salto $\le n^{-u}$ y omitir el resto. Para cada primo retenido elijo del menú una clase de máximo choque con mi unión previa, también dentro de un lote. Si la masa previa retenida es $y<\alpha/10$, el promedio de $T_{p,z}g$ en el menú es $\le (2/\alpha)w\le y^2/\alpha+O(\rho/\alpha)$ por (1). Como $T_{p,z}D=y+O(\rho)$, consigo choque $\ge0{,}9y-o(\alpha)$. Al sumar, $w\ge(0{,}0045-o(1))\alpha^2$ en esa frontera. Todas las filas consultadas dan cero, así que $F=0$, pero en cualquier primo siguiente alguna clase tiene $T_{q,z}g\ge w$. Falla (30) si se exige simultaneidad sobre jugadores que conocen esas etiquetas.

### 5.2. Por qué (13) sigue abierto

En [B-171 §7](../../packets/ofertas_fijas/informe.md) se pide para cada tamaño suficientemente grande **una familia fija** de listas de tamaño $\lfloor\alpha p\rfloor$ válida simultáneamente para todas las partes de masa $\le3\alpha/10$ y todas sus elecciones. Entonces la transferencia de B-171 (2), para el perfil libre minimizante y esa misma familia, da una parte trasladada de masa $(1+o(1))\alpha s_n<3\alpha/10$ con $J_A\ge\alpha^3(J_P-o(1))$. En efecto (1) de B-171 se cumple por $N^2/n\ll n^{-1/100}/\log^2n$. De (13) se concluiría $J_P\le1/d_0+o(1)$ y $\liminf w_*\ge s^2/2-1/d_0$. Con $d_0=24$ o $49$ la mejora sería estricta. Las familias de B-172 dependen del camino. La parte trasladada que suministra B-171 para los menús finales podría haber provocado menús posteriores diferentes. Este obstáculo afecta también a la garantía determinista de (5).

**Ensayo finito en la banda exacta.** Con $n=500$, $\alpha=500^{-1/300}$ y $d_0=222$, se tiene $P=\{11,13,17,19\}$, $m_p=p-1$, $s_P<3\alpha/10$ y $2d_0<n^{99/100}<3d_0$. Cualquier familia fija de esos tamaños excluye a lo sumo $46+39+30+27=142$ posiciones en total. En una posición restante se pueden alinear las cuatro clases y obtener $B(4)=3$, violando (13).

En contraste, tras tres respuestas basta vetar en 19 la clase de su eventual punto triple, único por el producto de los tres primos. Sin tal punto se veta una clase cualquiera. Sin punto cuádruple tampoco hay tres posiciones triples. Si las hubiera, los tres conjuntos de primos serían distintos y compartirían un primo $p$. Las dos diferencias consecutivas de las posiciones, divididas por $p$, serían múltiplos positivos de $q$ y $r$, y su suma un múltiplo del primo restante $s'$, con suma $\le499/p$. Para las permutaciones de $P$ solo hay 20 parejas que comprobar antes de probar la divisibilidad por $s'$, y ninguna sirve. El control también recorre las $60\,480$ respuestas con omisiones y verifica que todas las $57\,456$ permitidas al aplicar este veto tienen $\sum_x B(D_A(x))\le2$. Los tres primeros menús se pueden recortar sin invalidarlo. Es un contraejemplo a congelar ofertas en el mismo tamaño. No descarta familias fijas para todos los tamaños grandes.

## 6. Aportaciones adicionales de «lectura_muestras», pendientes de revisión independiente

Ninguno de los pasos siguientes es necesario para el dictamen sobre B-172. Mantengo los mismos dos juegos.

### 6.1. La unión identifica el perfil

Para cualquier perfil parcial y cualquier $p\in P$ la respuesta en $p$ es exactamente la clase $z$ con $T_{p,z}U>1/2$, si existe. De no existir, $p$ está ausente. En efecto una clase usada da $p E X_{p,z}=1+O(p/n)$. Sobre cualquier otra clase de $p$, $U$ está dominada por el grado de las filas de primos distintos de $p$, de modo que $T_{p,z}U\le s_n+O(\rho)<1/2$ eventualmente. Esto vale simultáneamente para todas las uniones. Por tanto las dos búsquedas de representantes del autor también pueden realizarse leyendo las proyecciones de $U$.

### 6.2. Más lotes a densidad fija

Con $\beta=148/1000$ y 5000 lotes de extremos $x_j=u+j/40000$, tomo el mayor $0\le k<j$ tal que $2x_k+x_j\le1+2\beta$. Incluso $k=0$ cumple la restricción de exponente en todo el recorrido. Se conservan las hipótesis de (6) y (7) porque $n^{2x_k+x_j-1}\le n^{2\beta}$. La misma inducción del §3.3, con un número fijo de lotes, da
$$
 \lfloor10^{18}c_{5000}\rfloor=25683578279255628,\qquad
 c_{5000}>G(s)-9/700+10^{-5}.
$$
Así basta el exponente $0{,}148$ en bits o en consultas privadas para impedir la ganancia $9/700$. Esta variante reduce el margen y usa más lotes que (5).

### 6.3. Renovar al acumular masa retenida

Para (29) propongo dos modificaciones sucesivas. En la primera se reutiliza la palabra anterior mientras haya pocas filas retenidas nuevas. En la segunda se estima en cada actualización solo el aumento del exceso.

| Método para (29) | Exponente de bits deterministas | Exponente de consultas privadas |
|---|---:|---:|
| Renovar por masa disponible, B-172 §9.3 | $299/1200$ | $303/1200$ |
| Renovar por masa retenida | $295/1200$ | $299/1200$ |
| Renovar por masa retenida y estimar incrementos | $293/1200$ | $297/1200$ |

En todos los casos se omiten factores $n^{o(1)}$. Las cifras de las dos últimas filas requieren revisión propia. El tope de (29) se mantiene con su coeficiente original, bajo los mismos cuantificadores y sin pasar a (13).

Conservo los lotes públicos de §9.3, de masa disponible a lo sumo $\tau+n^{-u}$, $\tau=\alpha^2/L$. Un bloque empieza después de cada renovación. En la versión determinista lo cierro al alcanzar al menos $\tau$ de masa retenida, que conozco por §6.1. En la privada hago la misma comparación con una estimación en cada frontera. Si el tramo pendiente tiene masa disponible $S>0$, cada extracción de ley $1/(Sp)$ en él aporta $S$ por una respuesta efectiva y cero por una omisión. Su media es la masa retenida pendiente y su valor está en $[0,1]$. Con $\lceil 512 L^3\alpha^{-4}\rceil$ extracciones frescas la probabilidad condicional de error mayor que $\tau/4$ es $\le2e^{-L}$ por la desigualdad del §3.1. Si $S=0$ uso cero. El coste total de estas pruebas es $O(L^4\alpha^{-6})$. Las consultas de las palabras usan azar fresco posterior a estas pruebas.

Corto las renovaciones al llegar a $\lceil2L/\alpha\rceil$ incluso en historias de fallo. Si todas las comparaciones tienen la precisión indicada, cada bloque cerrado ha retenido al menos $3\tau/4$ y el tope no se alcanza. Antes de un lote la masa retenida desde la última renovación es $\le5\tau/4$. La cota de choque $f(r)-o(\alpha^2)$ contra la unión de la última renovación, de masa retenida $r$, sigue siendo una cota contra la unión presente. Sustituirla por $f$ de la masa presente cuesta $\le5\tau/4=o(\alpha^2)$, incluido el caso de no haber renovado todavía. El argumento de integración del §4 conserva (29).

Para la primera modificación basta pedir la muestra de (30) para **todos** los primos aún sin jugar cada vez que se renueva. El número de pruebas de columnas y medias sigue bajo $O(n^4)$ y disminuye el número de aplicaciones de Chebyshev. Reutilizar la palabra solo requiere el acierto simultáneo en el momento de su creación, aunque las decisiones posteriores dependan de los menús. Hay $O(L/\alpha)$ renovaciones, cada una de igual coste máximo que antes. Se añaden $O(L/\alpha^2)$ bits en el caso determinista para indicar en qué fronteras se renueva. Esta cuenta da la segunda fila de la tabla.

### 6.4. Estimación de incrementos y control acumulado

Sea $A$ el conjunto de primos ya procesados en bloques cerrados antes de renovar y $C$ el bloque que acaba de cerrarse. Escribo $a=D_A$, $b=D_C$, con filas cero para omisiones. Defino en cada posición
$$
 h=(a+b-1)_+-(a-1)_+,\qquad
 V=ab+\binom b2,\qquad c=h/V
$$
con $0/0=0$. Si $a>0$ y $b>0$, $c=1/(a+(b-1)/2)$. Si $a=0$ y $b\ge2$, $c=2/b$. En los demás casos vale cero. En consecuencia
$$
 0\le c\le1,\qquad ac\le1,\qquad bc\le2,\qquad cV=h .
 \tag{M1}
$$
La suma de los $h$ telescopa al exceso $g$ de los bloques cerrados. El peso $c$ sirve para la prueba y se fija al cerrar el bloque. La regla de ofertas no necesita calcularlo.

**Muestreo por actualización.** Las poblaciones son los primos retenidos en cada conjunto para la versión determinista y todos los primos de cada conjunto para la privada. Denoto sus masas disponibles para muestrear por $R_A,R_C$. Ambas están acotadas por $R_*=\alpha$ o $1$, respectivamente. Para cada uno de los pares de poblaciones $(A,C)$ y $(C,C)$ sorteo dos listas independientes, con reposición y ley $1/(R_i p)$ en cada población $i$. Las cuatro listas son independientes dada la historia hasta el cierre. Los pares con una población vacía aportan cero sin sortear. Uso longitud común
$$
 k=\left\lceil L^5\left(\alpha^{-6}+
            \frac{\sqrt{B_0 R_* R_C}}{\alpha}\right)\right\rceil,\qquad
 B_0=n^{3v-1}.
$$
La media sobre las $k^2$ parejas de índices, para poblaciones $i,j$, de
$$
 \gamma R_i R_j\,p\ell X_pX_\ell 1_{p\ne\ell}
$$
usa $\gamma=1$ para $(A,C)$ y $\gamma=1/2$ para $(C,C)$. Llamo $Z$ a la suma de ambas medias. Entonces $\mathbb E Z=V$ y $\mathbb E(cZ)=h$ condicionalmente. La puntuación de cada nueva clase es la proyección por $T_{q,z}$ de la suma $Z_{\rm acum}$ de todas las actualizaciones. Se ofrecen las menores. A continuación justifico por separado las dos desigualdades necesarias,
$$
 E Z_{\rm acum}\le r^2/2+o(\alpha^2),\qquad
 (1-1/L) T_{q,z}g\le T_{q,z}Z_{\rm acum}+o(\alpha^2).
 \tag{M2}
$$
Aquí $r$ es la masa retenida cerrada hasta ese instante. En la segunda se incluyen todos los $q$ futuros y todas sus clases.

**Media espacial.** Fuera de la diagonal $p\ell E(X_pX_\ell)\le1+n^{2v-1}$ si ambas filas están presentes. En la versión determinista resulta para cada actualización, con $r_A,r_C$ las masas efectivamente retenidas,
$$
 EZ\le(1+n^{2v-1})(r_A r_C+r_C^2/2).
$$
El paréntesis es el aumento de $r^2/2$. En la privada se reemplaza en cada lista $r_i$ por el producto de $R_i$ y la fracción de índices efectivos. Cada estimación difiere de $r_i$ a lo sumo en $\alpha^3$ salvo probabilidad $\le2e^{-L}$, pues $k\alpha^6\ge L^5$. Para el término cuadrático se usan las dos listas independientes de $C$. El error de los productos es $O(\alpha^4)$ por renovación y $O(L\alpha^3)=o(\alpha^2)$ al sumar. En la versión determinista el codificador transmite cada coeficiente $\gamma R_iR_j$ redondeado hacia arriba al múltiplo siguiente de $1/n$, en $O(\log n)$ bits. Aumenta la media en $O(1/n)$ por renovación y solo ayuda a la segunda desigualdad. En la versión privada los coeficientes son públicos dadas las fronteras.

**Una prueba unilateral para el acumulado.** Para $q,z$ futuros, cada una de las dos medias que forman $T_{q,z}(cZ)$ procede de una matriz no negativa acotada por $M=B_0R_*R_C$ por el producto de tres primos. Sus medias de fila y columna son $\le4R_*$ por (M1). En efecto al promediar en una etiqueta se cancela su peso recíproco y la suma de las filas correspondientes por $c$ está bajo $ac$ o $bc$. La pareja de primos que queda cuesta un factor $\le2$. Sea $G$ el suceso de que, al extraer las primeras listas, cada columna promediada de las dos matrices para todas esas clases esté bajo
$$
 M'=8R_*+8 M L/k.
$$
Con $h_0=4R_*+8ML/k$ en la prueba de columnas del §3.1, se tiene $\mathbb P(G^c\mid\text{historia})=O(n^3e^{-L})=O(n^{-7})$. Las matrices nulas no requieren prueba.

Para una media $\bar X$ de $k$ copias independientes en $[0,H]$ de media $d$ y $\theta>0$ se tiene
$$
 \mathbb E e^{-\theta\bar X}
 \le \exp\left(-\theta(1-\theta H/(2k))d\right)
$$
por $e^{-x}\le1-x+x^2/2$ para $x\ge0$ y $X^2\le HX$. Tomo $\lambda=L^3/\alpha^2$. Entonces
$$
 \lambda M'/k=O(L^{-2}+L^{-6})\le1/L
$$
eventualmente, también para el tope $4R_*$. En $G$, condicionada en las primeras listas, la media de cada segunda lista tiene el tope $M'$ y el parámetro $\lambda$. Su media condicional es a su vez una media independiente de las medias de fila, con tope $4R_*$. Integro sobre las primeras listas suprimiendo el indicador de $G$ solo después de acotar la segunda extracción. En esa segunda integración uso $\theta=\lambda(1-1/(2L))$. Los dos pares se tratan conjuntamente por su independencia condicional, y $(1-1/(2L))^2\ge1-1/L$. Queda
$$
 \mathbb E\!\left[
 1_G \exp\Big(\lambda\big((1-1/L)T_{q,z}h-T_{q,z}(cZ)\big)\Big)
 \,\middle|\,\text{historia}\right]\le1 .
 \tag{M3}
$$
El historial aquí ya incluye las respuestas y la decisión de cerrar, pero aún no las cuatro listas.

Para cada clase de cada primo futuro acumulo los exponentes de (M3) y sumo las exponenciales sobre esas clases. Esta suma $W$ empieza por debajo de $n^2$. Retirar las coordenadas de los primos ya jugados solo la reduce. En fronteras sin renovación se conservan las demás coordenadas. De (M3) la esperanza condicional de $1_GW_{\rm nuevo}$ es a lo sumo $W_{\rm anterior}$.

* Con consultas privadas, se pone la suma a cero desde el primer fallo de $G$ para analizarla. La esperanza de esta versión es $\le n^2$ en cada frontera. Por Markov y unión sobre a lo sumo $n$ fronteras permanece $\le n^5$ salvo probabilidad $O(n^{-2})$. La probabilidad de algún fallo de $G$ también tiende a cero. Las pruebas sobre masas y listas efectivas se intersectan al final, sin condicionar las extracciones de (M3) en sus aciertos.
* Con codificación determinista elijo en $G$ unas listas con $W_{\rm nuevo}\le (1+n^{-2})W_{\rm anterior}$. Existen por (M3) y la cota de $\mathbb P(G^c)$, incluso con desigualdad estricta si quedan pruebas y $n$ es grande. El codificador conoce los grados por §6.1 y conserva el historial de sus palabras. Puede encontrar unas listas por búsqueda finita con aproximaciones de precisión creciente, aprovechando la holgura estricta. Si ya no quedan pruebas no necesita enviar nada. Se mantiene $W\le e n^2$.

Así cada exponente acumulado es $\le5\log n$ eventualmente. Se usa $cZ\le Z$ y $\sum h=g$ para deducir la segunda parte de (M2), pues $5\log n/\lambda=o(\alpha^2)$. Al ordenar por la suma sin $c$, cada puntuación ofrecida es a lo sumo $E Z_{\rm acum}/(1-\alpha)$. Se recupera $T_{q,z}g\le r^2/2+o(\alpha^2)$ y el §6.3 da la conclusión.

**Coste.** Si se han cerrado $m$ bloques, $m=O(L/\alpha)$ por el tope duro. La suma de los $R_C$ es $\le\alpha$ en el caso determinista y $\le1$ en el privado por disjunción. Sumando las longitudes y aplicando Cauchy se obtiene
$$
 O\left(L^5\left(m\alpha^{-6}+
 \frac{\sqrt{B_0 R_*}}{\alpha}\sqrt{m\sum_C R_C}\right)\right).
$$
Las cuatro listas solo multiplican por una constante. En determinista se cuentan $O(\log n)$ bits por símbolo, incluidos identidades, residuos y datos de longitud. El coste de marcar las fronteras y comunicar coeficientes es menor. En privado se suman también las consultas de masa de §6.3. Salvo factores logarítmicos los términos dominantes son $\sqrt{B_0}\alpha^{-1/2}$ y $\sqrt{B_0}\alpha^{-3/2}$, respectivamente. Sus exponentes son los de la última fila. La elección determinista exige cálculo local libre como en el modelo del autor.

## 7. Procedencia, comprobaciones y relevo

**Base y alcance de lectura.** B-178, rol revisor, trabajador `lectura_muestras`, clave `ddec1ec4aa44381653b4434ec91e338fd509a6e59cf841e626e9ec9086ff9ec0`. Base de reserva `70cf01041a6a6371af8dc516bce07b3ac6dbb4c6` y copia `r20/lectura_muestras` en `c64960401f3f4e6aa3dcc90f8dcacbbd9b5fd382`, versiones 23/6/39. Entre las dos revisiones solo cambió el registro de reserva. Sin remoto. La referencia `main` coincidía con la copia al inicio y se volvió a cotejar en `06b30a82447fa01cfe8e42e73ecaad834b0c4206`, versiones 24/6/42. Ninguna fuente matemática usada en el dictamen cambió.

Leí las secciones objeto de revisión de «ofertas_prefijo», el enunciado del §9, el contexto de la aplicación y su registro de pruebas. Del verificador de autor inspeccioné las rutinas relacionadas con este encargo. Cotejé los recuentos de B-166 §§1 y 6.1, la acumulación de §6.2 y el muestreo de §5.2, la revisión de prioridades §1, la construcción de (19) y la criba en la revisión de la inversa, B-102 §§1–2 y los recuentos de B-72 §1 y B-162 §1. De B-171 leí §§1–4 y 7, su alcance y dictamen. No uso la afirmación auxiliar sobre la ley del grado. Lectura parcial del resto del paquete, diario, catálogo e intentos. El muestreo, la recurrencia de mil lotes y las cotas objeto del dictamen corresponden al autor. Los ensayos de revelación, el ejemplo de 500 posiciones, los refinamientos de §6 y el control independiente de este directorio son del revisor.

**Huellas SHA-256.** Las cinco primeras se recalcularon y compararon además con la ficha B-178. El recibo de autor coincide con el relevo de B-172 y su salida se reprodujo localmente.

~~~text
892c6535fbe92447830f419cb9f72c9a8c961b0671f19d5b25de7d96512a845b  research/packets/ofertas_prefijo/informe.md
eacc11121c99ba58416cae2b46c5474af94a7a7e8da0b7a6395a19e9b7489053  research/packets/ofertas_prefijo/verificar.py
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c  research/packets/poisson_minimo/informe.md
8e4aabadb90f8edcb53cbeeb9f70c602caf4f8bf73603f99918ea4e864f133ec  research/reviews/prioridades/informe.md
94f99c09a11a12d9cc0b0b14a2dd0708cc63a96e4a6d281323010ab1765f0248  research/packets/ofertas_prefijo/gate0_receipt.json
dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0  research/packets/ofertas_fijas/alcance.md
0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3  research/reviews/listas_fijas/dictamen.md
b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9  research/packets/distancia/informe.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1  research/reviews/ley_grado/informe.md
13a643edb4e878f7f7bdeca87be660884ea7627bc69726cc9d4ea048fe5218b4  research/reviews/inversa/informe.md
89ba02d8809b47104cbc41b33905c1892a353fb1b82b0c1818c3625784758b5a  research/reviews/muestras/control.py
~~~

Con Python 3.12.14 ejecuté desde la raíz de la copia los siguientes pares, y los repetí con `-O` añadido tras `-B`. Se verificaron los códigos 0 y 10 respectivamente en cada par, sin salida por el canal de error y con líneas idénticas con y sin optimización.

~~~sh
python3 -B research/packets/ofertas_prefijo/verificar.py
python3 -B research/packets/ofertas_prefijo/verificar.py --self-test
python3 -B research/reviews/muestras/control.py
python3 -B research/reviews/muestras/control.py --self-test
~~~

~~~text
CONTROL_OK historias=2160 palabras=243 criba=256 sondas=100489 fallos_previstos=12793 prioridades=243 simulaciones=3362 marcas=192 ternas=36 cota_1e18=25852823089327943
VIOLATION: menú común para los 77 prefijos 0 6
CONTROL_OK elecciones=60480 legales=57456 relaciones=20 uniones=3024 palabras=1536 fallos_previstos=960 incrementos=1296 renovaciones=52920 laplace=108 c1000_1e18=25852823089329351 c5000_1e18=25683578279255628
VIOLATION: congelar los menús evitaría todo punto cuádruple 142 500
~~~

Las salidas positivas con salto de línea tienen SHA-256 `bc49aade3eb205a1da24dafb825edd3dd667a51e14f3d04d9beb8ca34b6abc4e` y `b32d347b2965239839bcb4adc40ea50ae5003666d1ad9d1d1d718bb35f87086b`. El fallo provocado en el control independiente exige que los vetos fijos cubran todo $[1,500]$. Las 960 desviaciones previstas corresponden a listas de longitud dos en ejemplos pequeños. No miden una probabilidad asintótica de fallo. Para §6 el control verifica los pesos e incrementos en muestras con omisiones, los pasos posibles de la renovación con error de un cuarto de malla y un caso finito de (M3) con 108 matrices de dos por dos. El cálculo con enteros y racionales solo certifica sus afirmaciones finitas. Las tasas proceden de las pruebas escritas.

Pasaron `git diff --check` y `python3 -B tools/check_public.py`, con salida `1707 archivos, 330 módulos, 161 lemas y objetivos, 37 investigaciones y 5 reservas. Control local OK.` Los dos ficheros nuevos también se comprobaron frente al fichero vacío. Sin cambios en las fuentes o el catálogo, sin ejecución de Lean y sin verificación global. Las decisiones de integración y promoción corresponden al orquestador.

**Siguiente ensayo.** Revisar por separado (M3) frente a una estrategia que elige las respuestas del siguiente bloque con conocimiento de todas las palabras anteriores. La primera posible pérdida es cambiar el peso $c$ de un bloque ya cerrado en función de ese futuro. El argumento requiere mantener el peso fijado al cierre. Incluso si se admiten las mejoras de §6, sigue pendiente construir una familia de listas por tamaño con el orden de cuantificadores de B-171 (13), o justificar otra transferencia al mínimo libre.
