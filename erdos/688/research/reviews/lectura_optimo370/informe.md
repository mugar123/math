# B-370 · Revisión de las extensiones y los cocientes de un mismo intervalo

**Dictamen favorable como prueba escrita a (1)–(51) del [informe de autor](../../packets/optimo_anidado/informe.md), con la corrección de la prueba de (10) que doy en §3.** El paso de (5) a la dominación por $3r$ en la línea 161 excede el intervalo justificado por ese argumento. Basta separar el caso en que el segundo miembro de (10) ya supera uno. Se conserva la fórmula de (10). No uso la dominación intermedia para todo $a<1/4$.

* En §§3–5 del autor hay una cota para una extensión común, una ley en variación total para consultas y dos garantías separadas para el juego que elige extensiones según el sitio revelado. La divergencia en (15) solo afecta a ese juego.
* Los §§6–9 dan cotas inferiores para el peor divisor de ciertas listas y una obstrucción en clases genuinas a extender la conclusión a **toda** asignación casi óptima. El máximo sin restricción de las clases altas en (24) queda fuera del contraejemplo (33).
* En §§10–11, si $F_{0.582,1}=0$, para una sucesión de longitudes se puede pedir a un solo centro la ley (35) en la lista de primos fijos, el mínimo de (42), (43) con sus excepciones y los defectos ponderados ampliados de B-368. Con bases $d_p=1$ se añade (49). En particular, tomando $\mathcal B=\{2\}$ y $\sigma=0.66$ se supera $1.1612631$ simultáneamente en las potencias de dos hasta $M^{0.66}$, en cada primo hasta $M^{0.15675}$ y en todas las potencias hasta $M$ de los de ese intervalo mayores que $(\log M)\log\log M$. El coeficiente de (50) converge incondicionalmente a $K_*$ al bajar $s$ a cero.
* La mejora del corte en (34) y sus variantes dependen de cotas superiores aún abiertas. Los recuentos del §12 son válidos con sus hipótesis. La estrategia que sugiere ese apartado sigue pendiente. **La cota general del #688 permanece en $1/e$.**

## 1. Encargo, fuentes y criterio de cierre

Codex, revisión independiente `lectura_optimo370`, lote 293 del 28 de diciembre de 2026 UTC. Rama `r20/lectura_optimo370`, base `ca80f3501d232b93f783052dc219243aaa9edb52`, cabeza asignada `c9d7b3dca4a40373c0783b71c9410031b173ea67`, coincidente al comienzo con `main` local. Sin remoto configurado. [Estado](../../../docs/STATE.md), prioridad y [catálogo](../../../docs/research/priority-state.json) **170/15/357**. La diferencia respecto de la base se limita a la reserva. Clave `1d9dca9ce7fcdec42123f452ecea0b992767e76865090f91b553825266664933`.

La prueba es de Codex `optimo_anidado`, lote 287, base `2339e7583fbf7c134aa348e2aeb7ae4d54a813ea`, copia `9586bc076d0ab4583c94f1edeed67363d2949acb`, versiones 167/15/351. Revisé sus §§1–13 y el [control de autor](../../packets/optimo_anidado/verificar.py), las ocho fuentes fijadas, las instrucciones del proyecto, la ficha, los relevos y las referencias pertinentes en el diario y el archivo de intentos. El examen del historial y de otras investigaciones fue parcial. Los números de ecuación sin otra indicación remiten a B-370.

La pregunta que intenté falsar fue si el mismo centro que controla una lista creciente sigue sirviendo después de condicionar por divisores que comparten primos y de cambiar los dígitos de las potencias largas. Como primera prueba usé un primo ya presente en el divisor, cuya siguiente cifra se fija al condicionar en un múltiplo. Para el árbol busqué trayectorias que rebasaran ampliamente el nivel de parada en la última consulta. El criterio de cierre fue reconstruir las implicaciones hasta el #688, señalar los pasos que precisan corrección y contrastar las identidades finitas en casos adversos.

Uso las decisiones v157, v165, v167 y v168 del estado. Reconstruí las premisas de [B-356 §§1–2](../../packets/umbral_general_lean/informe.md), [B-366 §§3.1 y 11](../../packets/cola_logaritmica/informe.md), [B-367 §§2–4](../../packets/primos_cofactores/informe.md) y [B-368 §§1–2, 4–6, 8–9](../../packets/cocientes_simultaneos/informe.md), incluido el [dictamen sobre B-368](../lectura_cocientes368/informe.md). Para el supremo cotejé las definiciones y el inicio de [RealBridge](../../../RealBridge.lean). De [B-372](../../packets/cocientes_sin_excepciones/informe.md) usé únicamente los dominios y la definición de $P(s)$ de §§1–2 y 10 para contrastar la coincidencia del §11.8. Ninguna conclusión de B-372 es premisa de este dictamen.

## 2. Normalización y transferencia al corte

Sea $L=\log M$, $[M]=\{1,\ldots,M\}$, $P_y=\prod_{p\le y}p$ y $\Pi(y)=\varphi(P_y)/P_y$. Para $0<a<1$, $A\subseteq[M]$ omite una clase para cada primo $M^a<p\le M$. Denoto por $\alpha_M=|A|/M$ su densidad, por $S_M(a)$ el máximo de esa densidad y por $S(a)=\limsup_M S_M(a)=1-F_{a,1}$ su límite superior. Una sucesión óptima exige $\alpha_M\to S(a)$. Tomo siempre primero el límite en $M$ con exponentes fijos, aun para $b=b(a)>0$ muy pequeño.

Completar al azar la franja $\mathcal P=(M^b,M^a]$ de primos, con $0<b<a$, conserva en media la fracción $\pi_{\mathcal P}=\Pi(M^a)/\Pi(M^b)\to b/a$ de $A$. Esto da $K(b)\ge K(a)$ para $K(a)=e^{-\gamma_{\rm E}}S(a)/a$. Pongo $K_*=\lim_{a\downarrow0}K(a)$. Sortear todas las clases altas da $S(a)\ge a$. Completar las bajas hasta 2 da una tupla admisible de tamaño medio $M\alpha_M\Pi(M^a)$, acotado por $(2+o(1))M/L$ por el cuadrado de B-366 §3.1. La otra desigualdad de $1\le K_*\le2$ en (1) viene de B-366 (36). Allí el coste mínimo normalizado es asintótico a $t^2/(2K_*)$ al bajar $t$ a cero tras el límite inferior en $M$, y la construcción de su §4 tiene coeficiente límite $1/2$. Basta la positividad de $K_*$ para el argumento del árbol.

Sea $a_0=0.582$, $u=1/e$, $v=a_0/(1+a_0)>u$, $E=\limsup_n\varepsilon_n$. Al corte fijo $0<g\le u$, el exceso $W$ cobra en cada sitio todos los primos acertados salvo el mayor. La fila $r_p+p(i-1)$, $1\le r_p\le p$, de cada $n^u<p\le n^v$ se prolonga hasta $M=\lfloor n/p\rfloor+1$. Como $p\le M^{a_0}$, los primos $M^{a_0}<q\le M$ pertenecen a la familia, superan a $p$ y cada uno induce una clase de índices por inversión de $p$. Se pierde a lo sumo el índice final **en la unión**. Con $0<\delta\le F_{a_0,1}$, cada fila cobra al menos $(\delta-o(1))M-1$ sitios, uniformemente porque $M\ge n^{1-v}$. Se suman filas distintas, sin volver a cobrar a $p$ por varios socios mayores en el mismo sitio. Por Mertens y $\pi(n)=o(n)$ se obtiene
$$
 \frac Wn\ge \delta\log(v/u)-o(1),\qquad
 \frac{\#\text{huecos}}n=1+\log g+W/n+o(1).
$$
Todo $g$ fijo entre $\exp(-1-\delta\log(v/u))$ y $u$, con el extremo inferior excluido, queda descartado eventualmente. La monotonía en el corte permite tomar el ínfimo de esos $g$, aun si el supremo finito no se alcanza. En particular $E=1/e$ implica $S(a_0)=1$.

Para $H=8/3$, $c=(1-a_0)/H=0.15675$, en los sitios libres altos se retienen los $x$ con $x+h=dq$, $M\le h<2M$, $d\le M^{1-a_0}$ liso hasta $M^c$ y $q$ primo. Se tiene $q>M^{a_0}$, puede exceder $M$ y es único. Para cada $x$, la probabilidad de selección con $h$ uniforme, por el teorema de los números primos en extremos entre $M/d$ y $3M/d$, es
$$
 (1+o(1))\sum_d \frac1{d\log(M/d)}
 \longrightarrow c\int_0^H\frac{\rho(y)}{1-cy}\,dy
 =c e^{\gamma_{\rm E}}D_H(a_0).
$$
El error es uniforme por $M/d\ge M^{a_0}$. En la suma armónica normalizada por $cL$ se quitan los múltiplos de primos mayores que $M^c$ y se reponen los de parejas distintas. Tres factores así rebasan el corte. Por Mertens se obtiene la densidad de Dickman de B-367 §3, con $\rho(y)=1-\log y+\int_2^y\log(w-1)\,dw/w$ entre 2 y $H$. Algún $h$ alcanza la media y sus sitios omiten $-h$ en la franja intermedia, conservando las omisiones altas. Esto da **antes de la criba inferior**
$$
 K(c)\ge S(a_0)D_H(a_0),\qquad D_H(a_0)>1.1612631 .
$$
Así queda (2), con la precisión racional del §10 de esta revisión.

## 3. Extensiones y árboles de consultas

Para una familia de primos $D$ pongo $\pi_D=\prod_{p\in D}(1-1/p)$. Para $A\ne\varnothing$ escribo $r_M=S_M(b)/(\alpha_M\pi_{\mathcal P})$. Completar al azar cualquier prefijo da el techo $r_M\ge1$. En una sucesión óptima $\limsup r_M\le r=K(b)/K(a)\le K_*/K(a)$. Esa última cota tiende a uno independientemente de $b$ después del primer límite.

**(3)–(4).** Para bloques disjuntos, si $J_i$ indica supervivencia a una elección óptima, $h_i$ es su media en $A$ y $q_i=\pi_{D_i}$, mezclar esa elección con la uniforme en proporción $t_i=(h_i-q_i)/(1-q_i)$ da el factor normalizado $1-t_i+t_i J_i/q_i$. Vale $h_i/q_i$ cuando $J_i=1$ y $(1-h_i)/(1-q_i)$ en otro caso. La independencia entre bloques y el techo de la media del producto dan (3) por Jensen, también si $h_i=1$ por límite. La segunda derivada respecto de $t$ de la divergencia binaria $d(t\Vert1/p)$ es $1/(t(1-t))\ge p$ para $0<t\le1/p$, lo que justifica ambos corolarios sobre mínimos.

Escribo $R_j=|A_j|/(|A|\pi_{D_j})$ para los supervivientes $A_j$ y los primos ya usados $D_j$. Si $m_j^0$ corresponde a una oferta uniforme dada la historia y el primo, su media condicional es $1/p_j$. Por tanto la deriva de $R_j$ es la esperanza condicional de $R_{j-1}(m_j^0-m_j)/(1-1/p_j)$. Es no negativa. Si ya no quedan sitios se toma contribución cero. La suma telescópica y la parada acotada al primer descenso hasta $1-\epsilon$ dan las dos líneas de (4), pues $1\le(1-\epsilon)\Pr(\text{descenso})+r_M\Pr(\text{sin descenso})$. Para dos ofertas bastan medias condicionales iguales para reemplazar la parte positiva por la mitad del valor absoluto dentro de la esperanza. La regla mínima da $R_j\ge1$ determinísticamente. Ningún argumento condiciona en la clase ganadora.

**(5)–(9).** Para un árbol fijo con un solo uso por primo en cada trayectoria, denoto por $T,F,C,U$ los aciertos, fallos, eliminaciones y primos pendientes. Se puede fijar la aleatoriedad auxiliar antes de empezar. En un prefijo vivo, $d=\prod_{p\in T}p$, $u'=\log d/L$, el producto de las probabilidades ideales es $\pi_F/d$ y la masa real ponderada es $|A_v|/(|A|\pi_C)$. Cuando $u'\le1-a$, en la progresión de $H'=M/d+O(1)$ índices las clases de $F,C$ y las altas se inducen por inversión. Hay que **reponer también los primos de $T$** en los índices. Tras sortear $U\cup T$, la media es $|A_v|\pi_{U\cup T}$ y toda realización deja a lo sumo $H'S_{H'}(bL/\log H')$ sitios. Esto da (5). Los módulos mayores que $H'$ pueden sortearse aunque no sean necesarios. El redondeo hacia arriba del exponente en una malla fija permite usar el límite superior en cada nodo de la malla, ya que $H'\ge M^a-1$ y $b/a<1$. Se afina después. No se supone optimalidad a varias longitudes.

En la ley ideal se preparan aciertos independientes de parámetros $1/p$. La suma $V$ de sus exponentes domina $u'$ incluso en una parada adaptativa. Para los momentos de órdenes dos y tres se obtienen los coeficientes $1+1/2$ y $1+3/2+1/3$ al agrupar las diagonales, por Mertens y sumación parcial. Así,
$$
 \mathbb E_Q[1_{u'\le1-a}\,u'/(1-u')]
 \le\mathbb E(V+V^2+V^3/a)\le a-b+13a^2/3+o(1).
$$
Para $a<1/4$ defino $\Delta=r-1+r(a-b+13a^2/3)$. La suma de los excesos positivos en esas hojas queda acotada por $\Delta+o(1)$ como en (7). No se multiplica el error por el número de hojas. Para $a<1/4$, al cortar en el primer $u'\ge1/2$ se tiene $u'\le1/2+a\le1-a$. En consultas puras, abrir otra vez un nodo cortado cuesta a lo sumo su masa ideal adicional, porque la masa real de los descendientes suma la del nodo. Por el segundo momento la masa ideal cortada es $\le6a^2+o(1)$. Esto da (8) para las historias completas. Para eliminaciones de coste relativo $\le1/p$, la masa total nunca decrece. Por telescopía se obtiene (9) en el árbol cortado, y sumando los dos signos de la discrepancia en la primera salida de la banda de tolerancia se obtiene la cota superior $2(\Delta+o(1))/\epsilon$ para la probabilidad ideal hasta la parada.

**Corrección en (10).** Al distinguir $k$ clases de un mismo primo, la consulta binaria aleatoria y la elección con signo inducen sobre un sitio de la clase $i$ la media $(k-1)f_0/k+(k f_i-(k-1)f_0)/k=f_i$. Fuera de todas las clases se obtiene $f_0$. Es válido incluso para $k=p$ si se especifica la continuación de la rama imposible. Se cuentan todas las trayectorias de la expansión en la restricción de coste. Las monedas externas no revelan información adicional sobre el sitio. Al cortar en las **consultas binarias** queda una función de continuación verdadera acotada entre cero y uno por rama.

En la [línea 161](../../packets/optimo_anidado/informe.md#L161), (5) solo da directamente $P/Q\le(r+o(1))/(1/2-a)$ para los prefijos cortados. Por ejemplo, $M=2^{30}$, $a=1/5$, $b=1/10$ permiten los primos $23,31,43,53$. El producto de los tres primeros es $30659<\sqrt M$ y el de los cuatro es $1624927>M^{2/3}$. El coeficiente $1/(1-u')$ puede superar 3. La misma geometría se da asintóticamente con exponentes cercanos a $0.15,0.16,0.18,0.19$. El ejemplo discrimina la inferencia a partir del tamaño del producto, sin afirmar que el cociente real exceda $3r$.

Para **$0<a\le1/6$**, sí se obtiene $P\le(3r+o(1))Q$. Para **$1/6<a<1/4$**, el lado derecho de (10) es al menos $4\sqrt6\,a>1$, que basta por la convención de variación total. En el primer caso, bajo $Q$ el segundo momento condicional del factor de peso es $1+4k(k-1)/p$. Dividiendo el cuadrado acumulado por el producto de esos factores se obtiene una martingala, por lo que $\mathbb E_Q W^2\le e^{4B}$. En las hojas sin corte, Cauchy con $\sum|P-Q|\le2\Delta+o(1)$ y $|P-Q|\le(1+3r+o(1))Q$ da el primer sumando de (10). En las cortadas se mayoran ambas continuaciones por uno y se aplica Cauchy sobre la masa ideal $\le6a^2+o(1)$. Sigue el segundo sumando, con el mismo factor $e^{2B}$. Esto justifica (10) en todo el rango anunciado.

## 4. La cola del juego con información del sitio

**(11)–(12).** Sea $G_M$ la máxima suma de las masas reales finales en las hojas vivas de un árbol con consultas binarias y eliminaciones. Vale $G_M\ge1$ por el árbol trivial. Para las trayectorias que por primera vez superan $u'=1-a$ se tiene todavía $d\le M$. Sus progresiones tienen a lo sumo $2M/d$ sitios. Cada sitio sigue una sola trayectoria y, aun permitiendo todas las eliminaciones restantes, su factor es a lo sumo $\pi_{T\cup F}/\pi_{\mathcal P}$. La masa final que desciende del prefijo es por tanto $\le2Q(v)/(\alpha_M\pi_{\mathcal P})$. La probabilidad ideal de la unión de estos prefijos disjuntos se controla con $V$. Para $b/a$ fijo, la suma de logaritmos de las funciones características de los Bernoulli de $V/a$ difiere de $\sum_{p\in\mathcal P}(e^{it\log p/(aL)}-1)/p$ en $O(\sum_{p>M^b}p^{-2})$. Por Mertens y la continuidad de Lévy se obtiene la suma de puntos de Poisson de intensidad $dv/v$ en $(b/a,1]$. Su único átomo posible es cero. El umbral $s=1/a-1$ es positivo, y (7) en el resto de las hojas da (11) a lo largo de la sucesión óptima.

Escribo $\Lambda=\log(a/b)$ y $H(\xi)=\int_0^1(e^{\xi v}-1)\,dv/v$. Para $s$ grande y $\xi>0$ con $e^\xi=1+s\xi$, pongo $I(s)=s\xi-H(\xi)$. Los aciertos en la ventana de (12) reducen la lista a lo sumo a $1+M^{a(1-1/\xi)}$ sitios. Los primos reservados tienen exponente superior a $a(1-1/(s\xi))>a(1-1/\xi)$ y, por el teorema de los números primos, hay suficientes para usar uno distinto por candidato. Al no dividir el paso, cada uno distingue la clase de su candidato entre todos los índices. Conocido el sitio, se evitan sus clases en $M^b<p\le M^{a/\xi}$ si $b<a/\xi$. El factor tiende a $a/(b\xi)=e^\Lambda/\xi$. Para cada sitio las primeras consultas uniformes dan exactamente la ley independiente. Promediar suministra una primera lista determinista, lo que prueba la minoración incluso para $A$ no vacío arbitrario. La decisión final sí depende del sitio.

**(13)–(15).** Para la cota superior se puede añadir un proceso independiente por debajo de $l$ hasta que $l\le1/\xi$. Tomo $1-1/(s\xi)\le h\le1$. Con el cambio exponencial por $\exp(\xi T-H_{l,h})$ la intensidad pasa a $e^{\xi v}dv/v$. El coste omitido en $H$ es $O(1)$ porque la parte baja está acotada por $H(1)$ y la alta por $O(e^\xi/(s\xi))$. Integrar la intensidad contra $v,v^2,v^3$ da media $s+O(1)$, varianza $\sim s$ y tercer cumulante $O(s)$, uniformes en esos extremos.

En $|t|\le1$ la parte real del exponente característico está acotada por $-c_1st^2$ para algún $c_1>0$. Para $|t|>1$ basta integrar en $[1-2/\xi,1-1/\xi]$, dentro del soporte para $s$ grande. La densidad allí es $\gg s\xi$ y la media de $1-\cos(tv)$ domina una constante positiva por $\min(t^2/\xi^2,1)$, por la cota del seno cardinal. El cambio $t=w/\sqrt s$ en la parte central da la transformada gaussiana por el resto cúbico. En las otras dos zonas de inversión los errores antes del factor $1/\xi$ son $O_g(\xi e^{-c_2s/\xi^2}+\xi e^{-c_2s})$ con $c_2>0$. El decaimiento de la transformada de la función de prueba permite integrar incluso si la ley tiene átomo. Esto prueba (14), y con centros arbitrarios sus estimaciones en módulo dan $O_g(1/(\xi\sqrt s))$.

Una función suave menor que el indicador de $(1,2)$, no negativa y de integral positiva, da la minoración tras pagar un factor $\gg e^{-I(s)}$ en la vuelta. Una mayorante de $[0,1]$ trasladada a ventanas sucesivas de anchura $1/\xi$ cuesta $\le e^{-I(s)-j}$ en la ventana $j$. Sumando se obtiene (13). Como $S(a)\ge a=1/(s+1)$, el término adicional de (11) es $O(e^{\Lambda-I(s)}\sqrt s/\xi)$. En el régimen de la segunda línea de (15), (12) es $\gg e^{\Lambda-I(s)}/(\xi^2\sqrt s)$. La separación de las dos garantías es $\log s+\log\xi$ en $\Lambda$, con $\xi=\log s+\log\log s+o(1)$ y $H(\xi)\sim e^\xi/\xi$. No se identifica la transición dentro de esa brecha ni se deduce una extensión común de la ganancia adaptativa.

## 5. Dividir antes de cribar

Sea $Y=M^a$. Se impone $-z$ en las clases omitidas altas y se sortean independientemente las coordenadas de $z$ para $p\le Y$ módulo $p^{1+\lfloor L/\log p\rfloor}$. El teorema chino de los restos da un entero $z\ge0$. Escribo
$$
 R_z(d)=\#\{x\in[M]: d\mid x+z,\ ((x+z)/d,P_M)=1\},\qquad b_z(d)=dLR_z(d)/M .
$$
Si $U_z(d)$ restringe la cuenta a $A$, para $d$ liso hasta $Y$ basta cribar el cociente por los primos $\le Y$. Con $Z_z(d)=dU_z(d)/(M\Pi(Y))$ vale $b_z(d)\ge L\Pi(Y)Z_z(d)$, con igualdad si $A$ es el conjunto completo de libres. El factor $L\Pi(Y)$ tiende a $e^{-\gamma_{\rm E}}/a$.

**(16)–(19).** Para $B=P_K$, $2\le K<Y$, el recorte $g_d^B$ es la media de $f_{dB}(z-dv)$ en las unidades $v\bmod B$, donde $f_m(z)=m|A\cap(-z+m\mathbb Z)|/M$. Son $\varphi(B)$ restos distintos por cancelación de $d$ módulo $dB$. Dado $z\bmod dB$, el cociente cambia en $Bt$ al levantar por $dBt$. Para $K<p\le Y$ hay un dígito libre aun si $p\mid d$. En una fila de $N\le M/d+1$ posiciones, normalizada por $P=\Pi(Y)/\Pi(K)$, la varianza condicional cuesta a lo sumo
$$
 N/P+N^2\sum_{\substack{r>1,\ r\mid P_Y/B}}\frac1{r\varphi(r)} .
$$
El segundo sumando resulta al descartar los factores de correlación $\le1$ y contar a lo sumo $N^2/r$ pares ordenados distintos de distancia múltiplo de $r$. Es $O(N^2/K)$. Multiplicar por $(d/(M\Pi(K)))^2$ da (17), también para $K$ variable.

Para $0<w<1-a$, $d\le M^w$ y $K<p\le Y$, después de cribar todos los primos menores que $p$ queda en una clase de índices módulo $p$ una lista en un intervalo de $N'=M/(dp)+O(1)$ índices reenumerados. Por inversión del paso $p$ omite una clase para cada $q<p$. El cuadrado de B-366 con $T=\min(p-1,\lfloor(N')^{1/4}\rfloor)$ da
$$
 \frac{N'}{\sum_{j\le T}\mu^2(j)/\varphi(j)} +O(T^2(1+\log T)^2).
$$
En efecto la inversión de los coeficientes $c_i/i$ de §6.2 del autor da $y_j$ y la identidad $\gcd(i,k)=\sum_{j\mid i,k}\varphi(j)$ convierte la forma principal en $\sum_j\varphi(j)y_j^2$. El resto por cruce es de una unidad con $|c_i|\le\tau(i)$. Agrupar la serie armónica por radical da denominador $\ge\log T$. Como $N'\gg M^{1-a-w}$ se tiene $\log T\gg_{a,w}\log p$, y el error del cuadrado es absorbible. Esto justifica (19) con clases impuestas, no necesariamente aleatorias.

Cada incremento normalizado al revelar $p$ cuesta $O_{a,w}(1/p)$, por (19) y Mertens. Los de media condicional cero tienen suma de cuadrados de las cotas $O_{a,w}(1/(K\log K))$. En la versión condicionada en $z\bmod DB$ para $d\mid D\le M^w$, se pueden prefijar todas las demás cifras de los $p>K$ que dividen $D$. Su coste total es $O_{a,w}(L/(K\log K))$. El resto sigue uniforme e independiente, pues $(D/d)B$ es invertible en esos primos. Si $K=\lfloor L/\sqrt{\log L}\rfloor$ y $\epsilon=(\log L)^{-1/8}$, la cota exponencial por convexidad y Markov cuesta $2\exp(-c_{a,w}\epsilon^2 K\log K)$ por divisor. Aquí $\epsilon^2K\log K\asymp L(\log L)^{1/4}$. Se puede sumar sobre $M$ candidatos. En la primera versión de (18) se retira antes el condicionamiento individual en $dB$. La segunda permite fijar **cualquier** residuo en $DB$.

**(20)–(27).** En una progresión de paso $m\le M^{w+o(1)}$, se reponen las omisiones altas de los primos que dividen $m$ con pérdida $O_a(M^{-a})$ relativa. El exponente efectivo es $\le a/(1-w)+o(1)$. Estimar primero en un punto mayor fijo y usar $S(t')\le(t'/t)S(t)$ para $t'>t$ da (20), incluido $w=0$.

Para una cadena de extremo $D$, al quitar de $B$ los primos de $D/d_1$ se obtiene $B'$ coprimo con los saltos. En (21) basta promediar $f_{d'B'}$ sobre las fibras del módulo $dB'$ y permutar las unidades por $d'/d$. El argumento admite factores comunes entre $d$ y $B'$. Usarlo con $B$ entero sería incorrecto en general. Por ejemplo para $M=2,A=\{1\},B=2,d=1,d'=2$ se tiene $g_1^2(0)=1$ y $g_2^2(0)=g_2^2(2)=0$. Si se pide también la escala de (18), el mismo $A$ en $M=16,a=1/2,K=2,w=1/4$ divide esas tres cifras por ocho.

Se elige por medias un residuo en $DB'$ con todos los $g_d^{B'}\ge\alpha_M$. En cualquier levantamiento a $DB$, una proporción $\omega$ de los términos forma la media de $g_d^B$, y los restantes se acotan por (20) puesto que $B=M^{o(1)}$. Despejar da (22). Para $\omega=1$ no hay términos restantes. Con la versión condicionada de (18), el factor de Mertens y $\omega\ge\omega_0>0$ se obtiene (23). La lista de (24) se fija antes de maximizar en $z$. Se mide por $C(\mathcal D)=\limsup_M\max_{z\ge0}\min_{d\in\mathcal D_M}b_z(d)$. El máximo existe por periodicidad, y la sucesión óptima da (25).

Para (26)–(27), con $K=\lfloor L^2\rfloor$ ya no se usa un techo en $DB$. Los saltos tienen factores $>L^2$, por lo que funciona (21) con $B$ entero. Tras fijar $z_0\bmod DB$, para cada $d$ se comparan las cifras de los $p>K$ divisores de $D$ con otras independientes. El coste determinista por cambiar dos clases por primo en los índices es
$$
 O_a\left(L^2/(K\log K)+dL^2/(M\log K)\right)=o(1)
$$
por $d\le M/L^2$. La ley auxiliar para ese divisor es la de (17). La cadena sin repeticiones tiene $O(L)$ niveles y $\sum_i d_i\le2D$, de modo que la suma de varianzas es $O_a((\log L)^2/L)=o(1)$. La unión de las cotas de fallo en el sorteo común permite el máximo simultáneo de (27), sin suponer independencia entre niveles.

## 6. Máximos y contraejemplo con clases de restos

**(28)–(32).** Fijo $r_0$ cadenas en divisores de enteros $D_i$ coprimos dos a dos, $D=\prod D_i$, y una lista de productos $d$ de sus niveles. En el grupo uniforme módulo $DB$, $B$ libre de cuadrados, $E_m$ proyecta a las frecuencias de denominador reducido $q\mid m$. Como $q\mid d\ell$ equivale a $q/(q,d)\mid\ell$, la combinación $\sum_{\ell\mid k}\mu(k/\ell)E_{d\ell}$ retiene exactamente $q/(q,d)=k$. La media del carácter desplazado por $dv$ en las unidades de $B$ multiplica por $\mu(k)/\varphi(k)$ para $k\mid B$, un factor $-1/(p-1)$ por primo. Queda (29), válido también para una entrada general si se proyecta primero en $dB$.

Sea $F_k$ la parte de la entrada $F$ en la unión de los soportes para $k$. En cada grupo de primos de $D_i$, los residuos de orden posibles de una frecuencia dada forman una cadena decreciente bajo divisibilidad, con cociente al menos dos entre valores distintos. La parte exterior es fija. Sumando por frecuencias, **sin multiplicidad de niveles**, se tiene
$$
 \sum_{k\mid B}k^{-1/2}\|F_k\|_2^2\le(1-2^{-1/2})^{-r_0}\|F\|_2^2.
$$
Para $\ell$ fijo, la esperanza $E_{d\ell}$ actúa por grupos independientes, con exponentes de $d$ y $\ell$ sumados, y una esperanza fija en las restantes coordenadas. Por positividad se domina el máximo en módulo mediante las maximales sucesivas sobre $|F_k|$. En una cadena, la primera entrada en $[\lambda,\infty)$ da $\lambda\Pr(Z\ge\lambda)\le\mathbb E(|F_k|1_{Z\ge\lambda})$ para la maximal $Z$ de las esperanzas de $|F_k|$. Integrar y usar Cauchy da norma a lo sumo dos. Así cada proyección de (29) con máximo en $d$ cuesta a lo sumo $2^{r_0}\tau(k)\|F_k\|_2$. Cauchy en $k$ usa la suma convergente de $\tau(k)^2\sqrt k/\varphi(k)^2$ sobre los libres de cuadrados. Para todas las aplicaciones tomo $C_{r_0}$ igual a la raíz del extremo derecho explícito de (28). No hace falta su valor óptimo.

Para (31) el extremo $D\le M^w$ es liso hasta $Y$ y $0<w<1-a$. Con $F=f_{DB}-\alpha_M$, el techo de (20) y la media dan $\|F\|_2^2\le S(a)^2w/(1-w)+o(1)$ en una sucesión óptima. Existe un residuo con máximo a lo sumo la norma, y (18) condicionada da (31). Si $D=M^{o(1)}$, se puede hacer $w\downarrow0$ y luego $a\downarrow0$ para la cota de $C(\mathcal D)$. Con $a$ fijo, (20) con $w=0$ da directamente $\|F\|_2\to0$, y para $A$ completo la igualdad de las cuentas da (32) en probabilidad. Para los grupos ponderados basta sumar la cota cuadrática uniforme para $g$, aplicar Markov e intersectar con el suceso único (18). Los pesos se eligen antes de $z$.

**(33).** En cada bloque de $k=2^m-1\asymp L^{2/3}$ bits, las columnas de la aplicación de síndrome son todos los vectores no nulos de $\mathbb F_2^m$. Tiene rango $m$. El síndrome se puede anular liberando la coordenada con su etiqueta si es no nulo, y una coordenada cualquiera en caso contrario. Fijadas las otras, **exactamente un** valor de ese bit anula la suma. En los $j=\lceil4\log L/\log2\rceil$ bloques se usan $jk$ primos distintos de $(L^2,2L^2]$, disponibles por el teorema de los números primos. Su producto $D$ tiene $\log D=o(L)$ y $\sum_{p\mid D}1/p=o(1)$. Por tanto la ley de las paridades de los representantes en $[0,p-1]$ sobre un período cuesta un factor relativo $\le1+o(1)$ frente a los bits justos, también en las coordenadas restantes tras fijar otras.

Los sitios $U$ con dos o más síndromes cero son a lo sumo $(1+o(1))M\binom j2/(k+1)^2+D=o(M/L)$. Destinar a cada uno un primo distinto de $(M/2,M]$ es posible y cambia a lo sumo dos sitios libres por primo. Se parte de una asignación óptima y se conserva la proporción $S_M(a)-o(1/L)$ como minorante. La lista se fija tomando todas las $k^j$ maneras de suprimir una coordenada por bloque de $D$. Dado $z$, se usan los síndromes de los representantes de $-z$ para escoger una de ellas. En la progresión módulo el divisor $d$ restante, a lo sumo $j+1$ de las $2^j$ configuraciones de los bits libres evitan $U$. El último período parcial cuesta $D/d$ en la cuenta y por tanto $DL/M=o(1)$ en $b_z(d)$. Los $d$ son lisos hasta $Y$ y el centro debe realizar las nuevas clases altas. Así $b_z(d)\le(1+o(1))L(j+1)2^{-j}+DL/M=o(1)$. Es compatible con (32) para cada $d$ escogido antes de $z$. La lista completa tiene $k^j=\exp(\Theta((\log L)^2))$ elementos, más que los $O_{r_0}(L^{r_0})$ posibles en un producto de un número fijo de cadenas de §7 del autor.

**(34).** Para saltos de potencias de dos sirve $\omega_0=1/2$. En (28) los factores para 2 y 3 son $<7$ y $<3$. Para $p\ge5$ se tiene $4\sqrt p/(p-1)^2\le(25/4)p^{-3/2}$ y la suma de $n^{-3/2}$ desde 5 es $\le1$. Resulta $C_1^2<14\cdot21\cdot3^7=642978$. Por tanto $C_1^2/(10^{16}-1)<1/99999^2$. Los tres dominios del §9 del autor dan $C(\mathcal D)\ge B_0 K(c)$ con $B_0=1-1/99999$. Si el máximo optimizado de una de esas listas se acotara por $1.16125$ en límite superior, se deduciría
$$
 F_{a_0,1}\ge1-\frac{1.16125}{1.1612631 B_0}
 =\frac{247873}{193539979123}>10^{-6}.
$$
Como $v/u>1+1/50000$, el §2 da la cota condicional de (34), incluido el exponente $-1-10^{-6}/50001$.

## 7. Caracteres y módulos de radical pequeño

**(36).** Para $m\le M$ con $\operatorname{rad}(m)\le M^{o(1)}$ prefijado, $T\ge M^\eta$, $0<\eta<1$, sea $\chi$ no principal, de conductor $q=\prod p^{j_p}$. Si $q\le M^{\eta/4}$, el período $\operatorname{mcm}(q,\operatorname{rad}(m))$ tiene media cero, también para los caracteres inducidos al excluir los no invertibles de los primos adicionales. Su longitud es $M^{\eta/4+o(1)}$ a lo sumo.

En el otro caso, para $k>10/\eta$ entero fijo, $\ell_p=\lceil2j_p/(2k+1)\rceil+2$, $W=\prod_{p\mid m}p^{\ell_p}$, queda $W\le M^{2/(2k+1)+o(1)}$. Las progresiones $r+Wv$ no coprimas aportan cero. En cada componente con $j=j_p>\ell=\ell_p$, el logaritmo en $1+p^\ell\mathbb Z$ tiene término lineal de valuación estrictamente menor que los demás si la entrada difiere de uno módulo $p^j$. Esto vale también en 2 por $\ell\ge2$. Para $i>k$,
$$
 i\ell-v_p(i)\ge \frac{2i}{2k+1}j+2i-\log_2 i\ge j .
$$
Al sustituir en la identidad formal del producto se puede truncar a cualquier precisión porque la valuación de los denominadores en grado total $h$ es $\le\log_2 h$. Factorizar la diferencia de potencias comprueba la independencia de los representantes. El homomorfismo al grupo aditivo $p^\ell\mathbb Z/p^j\mathbb Z$ es inyectivo y ambos grupos tienen el mismo orden. La minimalidad de $j$ impide trivialidad en $1+p^{j-1}\mathbb Z$, de modo que el coeficiente multiplicador del logaritmo es unidad módulo $p$.

En grado $k$ la división por $k$ **añade** $v_p(k)$ al exponente del denominador. Las componentes de denominadores coprimos no se cancelan al sumarlas. Por tanto
$$
 Q=\prod_{p\mid m}p^{(j_p-k\ell_p+v_p(k))_+},\qquad
 q^{1/(2k+1)}\operatorname{rad}(m)^{-3k}\le Q\le kq^{1/(2k+1)} .
$$
Los $j_p\le\ell_p$ solo contribuyen una fase constante. Se obtiene $Q\ge M^{\eta/(8(2k+1))}$ eventualmente y la longitud $N=T/W+O(1)\gg M^{\eta/2}$. Se puede tomar, por ejemplo, $\theta=\eta/(16k(2k+1))$ en $H'=\lfloor M^\theta\rfloor$. Tras $k-1$ diferencias el numerador original, coprimo con $Q$, se multiplica por $k!\prod h_i\le k!(H')^{k-1}<Q$. La pendiente no es entera. La suma geométrica cuesta $O(Q)$ incluso en las intersecciones de intervalos. La desigualdad por traslaciones, con el normalizador $N$ original, da en cada paso un término $O(1/H')$ más el máximo de la correlación dividida por $N$. Como $Q/N$ ahorra una potencia, las $k-1$ raíces y la suma de las $W$ progresiones dan (36) con exponente positivo dependiente de $\eta$. No se pide uniformidad al variar la función que acota el radical.

**(37).** Para el carácter primitivo, si $p\mid(h,q)$ hay una unidad $1\bmod q/p$ donde el carácter no vale uno, por minimalidad del conductor. La frecuencia aditiva $h$ queda fija al multiplicar por ella. Las demás frecuencias, coprimas con $q$, tienen un mismo módulo $\sqrt q$ por permutación y Parseval. La inversión sobre el intervalo cuesta $O(\sqrt q\log(2q))$, y excluir los primos del módulo ajenos al conductor multiplica a lo sumo por $\tau(m)$. No interviene distribución de primos en progresiones.

**(38)–(39).** En $(M,2M]$, $f$ indica ausencia de factores primos en $(M^c,M^{a_0}]$. En su expansión por Möbius, los divisores relevantes son coprimos con $m$ y hay $O_c(1)$ por entero incluso hasta $3M$. Los pesos recíprocos de las tuplas distintas de primos convergen a productos de $dv/v$, descontando repeticiones por $\sum_{p>M^c}p^{-2}=o(1)$. Se divide por el factorial de cada orden. El borde de suma de exponentes uno es nulo, lo que da $J=J(a_0,c)$ de B-368 (5). Los $d>M^{1-\eta}$ cuestan $O_c(\eta)+o(1)$ en peso recíproco y en la media del módulo del error normalizado, pues hay $\le2M/d$ múltiplos. También en la media de su cuadrado por el tope puntual $O_c(1)$.

Para cada resto sea $g=(r,m)$, $n=m/g$, $r'=r/g$. Los $g>M^{\eta/4}$ cuestan a lo sumo $\tau(m)M^{-\eta/4}$ en proporción. En el resto, escribir $y=gdt$ y dividir por $g$ deja $dt\equiv r'\bmod n$ con $r'$ unidad. En bloques $D\le d<(1+1/L)D$ se toma $T=M/(gD)\ge M^{3\eta/4}$. Los productos en disputa al sustituir los extremos por $(T,2T]$ caben en dos intervalos de longitud $O(M/L)$, con multiplicidad acotada en la suma de **todos** los bloques. El coste por resto normalizado es $O_c(1/L+m/M)$.

El principal da $\sum \mu(d)/D$ por bloque con error $O(gM^{-1+o(1)})$ por divisor. Se suma sobre $\le M^{1-\eta}$ divisores y se sustituye $D$ por $d$ con error global $O_c(1/L)$. Para los demás caracteres, la media de cuadrados en las unidades usa $1/\varphi(n)^2$ sobre la suma de $|A_\chi B_\chi|^2$. Si $n=1,2$ no hay tales términos. Por ortogonalidad, $\sum_\chi |A_\chi|^2\ll\varphi(n)D(1+D/n)$. Tras normalizar por $m/M$ resulta el factor
$$
 \sqrt{n/\varphi(n)}\,\sqrt{1+n/D}\,
             \max_{\chi\ne\chi_0}|B_\chi|/T .
$$
Si $D\ge n$ basta (36) con $\eta/2$. Si $D<n$, (37) da $M^{o(1)}m\sqrt D/M\le M^{o(1)}m^{3/2}/M$. Aquí se necesita $\sigma<2/3$ con margen fijo. Se suman normas en $O(L^2)$ bloques antes de promediar por $g$. Pasar a $M\to\infty$ y después $\eta\downarrow0$ da (38). No se concluye una cota para cada resto.

**(35), (40)–(41).** En una sucesión con ocupación alta $\delta+o(1)$, $\delta=F_{a_0,1}$, se impone el centro $M$ en la franja intermedia. Los libres completos se obtienen quitando a lo sumo $(\delta+o(1))M$ sitios de $f(x+M)=1$. La pérdida normalizada por resto está entre 0 y $1+o(1)$ y tiene media $\le\delta+o(1)$. Por (38) queda (40). La constante $K_0=e^{-\gamma_{\rm E}}J/c$ supera $1.1612631$ incluso sin $\delta=0$, por los cofactores de §2 aplicados en $(M,2M]$.

Para un producto de un número fijo de cadenas con $D\le M^\sigma$, $\operatorname{rad}(D)=M^{o(1)}$, la norma de (28) centrada en $J$ se aplica a $DB$ con $B=P_K=M^{o(1)}$ de (18). La frecuencia constante también está incluida. Para factores en un conjunto fijo $\mathcal B$ de $r_0$ primos se agrupan los exponentes normalizados por intervalos de longitud $h$ con $\sigma+r_0h<\sigma'<2/3$. Las cajas que tocan la región permitida tienen producto de extremos $\le M^{\sigma+r_0h}$ y su número es $\le N=(1+\lceil\sigma/h\rceil)^{r_0}$. Esto evita usar el producto, potencialmente demasiado grande, de los máximos globales. La suma de los cuadrados de los máximos, (40) y (18) dan (35) en probabilidad si $\delta=0$. En general se restringe la media del cuadrado al suceso de probabilidad $1-o(1)$ de (18) y se elige un punto con valor no mayor que esa media condicionada. Así se obtiene (41), con pérdida $(e^{-\gamma_{\rm E}}/c)\sqrt N C_{r_0}\sqrt\delta$. Para una sola familia de cadenas sirve $N=1$. La consecuencia con $\delta_1=(0.0000131\,c)^2/(NC_{r_0}^2)$ usa $e^{-\gamma_{\rm E}}<1$.

## 8. Todos los primos, corrección de cifras y compatibilidad

En §§11.1–11.6 mantengo $Y=M^c$, $K=\lfloor L/\sqrt{\log L}\rfloor$, $B=P_K$, $\mathcal L$ formada por los productos de primos de la familia fija $\mathcal B$ hasta $M^\sigma$, $0<\sigma<2/3$. Las bases $d_p\in\mathcal L$ para $K<p\le Y$ se eligen antes de $z$. El conjunto $\mathcal A_M$ de (42) incluye $\mathcal L$, todos los $dp$ con $d\in\mathcal L$ y $p\le K$ primo, y por cada primo mayor hasta $Y$ la cadena $d_p p^i\le W_p$, $i\ge1$. Se usa $W_p=M/\exp((\log L)^{3/4})$ hasta $L\log L$ inclusive y $W_p=M$ por encima.

**(44).** En cada caja se pueden ampliar en uno los exponentes terminales de los primos de $\mathcal B$ y usar sus cadenas completas. El coste fijo cabe en el margen hasta $\sigma'$. Para los demás primos $p\mid B$ se añade la opción $v=p$ junto a $v=1$. En el espacio de restos de $DB^2$ todas las proyecciones $E_{dv\ell}$, $\ell\mid B$, están definidas. Para el orden exterior $q'$ de una frecuencia, con $j$ factores distintos, las partes $q'/(q',v)$ toman a lo sumo $j+1$ valores, cada uno $\ge2^{j-1}$ si $j\ge1$. La suma de los inversos de sus raíces cuadradas es $\le3$. Esto multiplica por tres la cota cuadrática de (30).

Fijado $\ell$, la diferencia $E_{dp\ell}-E_{d\ell}$ requiere en las coordenadas externas $q'/(q',\ell')=p$, donde $\ell'$ es la parte exterior de $\ell$. Los soportes son disjuntos al variar $p$, incluso si $p\mid\ell$. Se aplica la maximal de las cadenas internas a cada proyección exterior y se domina el cuadrado del máximo por la suma de cuadrados, con norma $\le2^{r_0}$ por ortogonalidad. Sumando la parte $E_{d\ell}$ se paga otro factor dos. Queda exactamente $2\sqrt3\,C_{r_0}$ en (44). La suma por cajas y (40) dan $2\sqrt{3N}C_{r_0}\sqrt\delta+o(1)$ en norma. Los módulos $DB^2$ siguen bajo $M^{\sigma'}$ con radical $M^{o(1)}$ y caben en las potencias sorteadas.

**(45)–(47).** Vuelvo a $m=DB$. Para $1<q\le Y$ con factores $>K$, la inversión $\sum_{v\mid q}\mu(q/v)f_{mv}$ proyecta a las frecuencias de denominador reducido $n$ con $n/(n,m)=q$. No se repiten entre $q$ distintos. La separación circular de dos de ellas es $\ge1/(mY^2)>1/M$ porque $\sigma'+2c<1$. Si $T(\theta)=\sum_{x\in A}e^{2\pi i x\theta}$, cada coeficiente es $T(\theta)/M$. En arcos disjuntos de longitud $1/M$ se mayoran los valores centrales de $|T|^2$ por sus medias más sus variaciones. Parseval y Cauchy dan el total $\le M|A|+2\|T\|_2\|T'\|_2\le(1+4\pi)M|A|$. Esto prueba (45).

Como $(q,m)=1$ y $d\mid D$, se tiene $\gcd(mv,dqB)=dvB$ para $v\mid q$. La proyección de $f_{mv}$ al módulo $dqB$ es $f_{dvB}$. Promediar los desplazamientos por $dq$ en las unidades de $B$ equivale a hacerlo por $dv$, pues $q/v$ permuta esas unidades. Así $V_{d,q}$ es la aplicación del operador de (29) para $dq$ a $F_q$. El factor común $q$ puede incluirse en la primera cadena de la caja sin romper la coprimalidad entre grupos. Con (28) y (45) se obtiene (46) para la suma de cuadrados de los máximos. Todos los módulos $mq$ dividen la misma familia de potencias sorteadas.

Para $H=\lfloor(\log L)^{1/8}\rfloor$, por Markov la suma es $\le\sqrt H$ con probabilidad $1-o(1)$. Hay a lo sumo $H$ valores de $q$ con máximo $>H^{-1/4}$. Tomo un factor primo de cada uno para formar $\mathcal E$. Si $t\le Y$ es libre de cuadrados con a lo sumo $k$ factores, todos $>K$ y fuera de $\mathcal E$, ninguno de los $q$ malos lo divide. Invertir de nuevo da (47) con $2^kH^{-1/4}$. Se mantiene $k$ fijo.

**Primera cifra.** Para $w=\sigma+c<1-c$, (18) resiste cambiar hasta $H$ coordenadas primas $>K$ y $\le Y$. Para cada conjunto de reemplazos fijos se condiciona en el nuevo $z\bmod dB$. Las cifras de los primos restantes tienen la misma uniformidad y los fijados cuestan $O(H/K)$ por (19). La unión sobre reemplazos cuesta $\exp(O(HL))$ y sobre divisores a lo sumo $M$, absorbidos por el exponente $L(\log L)^{1/4}$ de §5. Esta uniformidad es necesaria porque $\mathcal E$ depende del sorteo.

Se intersectan los sucesos de probabilidad tendente a uno y se aplica la elección por media restringida de §7. Para cada $p\in\mathcal E$, el salto de $d_p$ a $d_p p$ es coprimo con $B$. Por (21) se puede escoger $z\bmod p$ de modo que $g_{d_p p}^B\ge g_{d_p}^B$. Son coordenadas distintas, ajenas a las bases fijas y a los términos de (47) que se conservan. La versión reforzada de (18) permite pasar al centro corregido. Las cuentas son completas y $dtB=o(M)$ da $g_{dt}^B=O(1)$ por (16), por lo que sustituir $L\Pi(Y)$ por su límite cuesta $o(1)$ uniformemente. Para los primos exceptuados solo se exige la base elegida. Así se llega a las primeras potencias de (42) y, para $\delta=0$, a (43) antes de ajustar cifras superiores.

**(48) y las últimas potencias.** Para $a_i=d_p p^i$ sea $U_i$ la cuenta normalizada por $a_iL/M$ que omite la criba del primo $p$ en el cociente. Depende de la coordenada $p$ hasta la cifra $i$ porque $p\nmid d_p$. Los candidatos de $U_i$ se reparten por la cifra siguiente, y pasar de $a_i$ a $a_{i+1}$ multiplica la normalización por $p$. Por tanto la media de $U_{i+1}$ es $U_i$ y
$$
 b_z(a_i)=U_i-U_{i+1}/p .
$$
Se parte de $U_1\ge b_z(a_1)$ con la primera cifra ya fijada. Hasta el corte se escoge $U_{i+1}\ge U_i$. En el último nivel se elige $U_{i+1}\le U_i$, posible aun si $a_{i+1}>M$ por el dígito extra. Para $p>L\log L$, $U_j\le2L$ dentro del corte. Para $K<p\le L\log L$ se aplica el cuadrado en la progresión, excluyendo $p$. Al quitar los divisores múltiplos de $p$, la suma de $1/\varphi(j)$ pierde a lo sumo el factor $1+1/(p-1)$. Se obtiene $U_j\ll L/\log(M/a_j)\ll L/(\log L)^{3/4}$. En ambos casos $U_j/p=o(1)$ uniformemente y en el último paso se usa $U_{i+1}/p\le U_i/p$. La pérdida se descuenta una sola vez en cada nivel, sin multiplicarla por la longitud de la cadena.

Las cifras desde la segunda de $p$ no intervienen en una cadena de otro primo, pues su base solo contiene primos fijos. En (43) se pueden afectar a lo sumo $k$ factores por $t$. Cuando se cambia una clase en la progresión, cribar por los demás primos sobre ella cuesta $O(1/p)$ en unidades de $b_z(dt)$ por el mismo cuadrado, ya que $dtp\le M^{\sigma+2c}$ con margen. Así perduran (43) y (35) en el centro elegido. En general resulta
$$
 C(\mathcal A)\ge K_0-(e^{-\gamma_{\rm E}}/c)\,2\sqrt{3N}\,C_{r_0}\sqrt{F_{a_0,1}},
$$
con la condición suficiente de (34) usando $\delta_1/12$ si se obtuviera la cota superior correspondiente. La conclusión en probabilidad de (35) se refiere al sorteo inicial. Después de corregir las cifras se afirma existencia de un mismo centro con los errores indicados.

**Compatibilidad con B-368.** Para $0<s<c$ fijo, $D_s=\lfloor M^s\rfloor$, $H_{D_s}=\sum_{i\le D_s}1/i$, los pesos usados aquí son
$$
 \nu_M(t)=1_{t\le D_s}\left(\frac1{t^2}+\frac1{tH_{D_s}}+
 \frac1{D_s}+\frac{1_{t\text{ primo}}}{\pi(D_s)}\right)
 +\frac{1_{t\le M/L^2,\ t\text{ liso hasta }M^s}}{tL}.
$$
Cuando $\delta=0$, (40) para módulos fijos da equidistribución de $A$ con densidad límite $J$. En el primer sorteo se aplica B-368 (11). Para precisar la compatibilidad, en esa prueba se fija primero un recorte $B'=P_{K'}$ independiente de $M$. En el soporte corto, las frecuencias de denominador fijo distinto de uno se anulan en el límite por equidistribución. Las de denominador grande $q$ pesan a lo sumo la masa de múltiplos de $q/(q,B')$, uniformemente pequeña por los cuatro pesos. La suma sin pesos se controla por los arcos de longitud $1/M$ ya que $s<1/2$. En el soporte ampliado, para $Q<q\le2Q$ el peso es $O(B'/Q)$ y los arcos de longitud $\min(1/M,1/(4Q^2))$ dan coste $O_{B'}(1/Q+Q/M)$ en la varianza normalizada. La suma diádica hasta $B'M/L^2$ deja cola despreciable. Jensen da la misma cota para el primer recorte y la varianza de (17) cuesta $O_{K'}(1/L)+O((\log K')^2/K')$ al usar $t\le M/L^2$. Se hace crecer $M$ antes de $K'$. La esperanza del error cuadrático ponderado tiende a cero **en la misma ley de $z$**. Se puede intersectar el suceso correspondiente con los anteriores.

Tras los cambios se garantiza $\sum_t \nu_M(t)(K_0-b_z(t))_+^2\to0$. Los defectos son acotados por $K_0$. Se descartan los múltiplos de $p\in\mathcal E$ o de $p^2$ para $p>K$, de masa $O(H/K+\sum_{p>K}p^{-2}+H/\pi(D_s))=o(1)$, y la cola $t>M^{1-\eta}$, de masa $O(\eta)+o(1)$ para $\eta>0$ fijo pequeño. En lo restante, $z\bmod t$ no cambia. Solo pueden afectar la criba los $p\in\mathcal E$ y los $p>K$ divisores de $t$ a exponente uno. Si $p\le M^{\eta/2}$ el coste por clase es $O_\eta(1/p)$ por Selberg aplicado con $tp\le M^{1-\eta/2}$. Se suma $O_\eta(H/K+L/(K\log K))$. Para $p>M^{\eta/2}$ se usa $L(1/p+t/M)$ por clase y a lo sumo $O(H+L)$ cambios. El coste es $o(1)$ y se hace $\eta\downarrow0$ al final. No se controla por este descarte el exceso cuadrático sin truncar.

**(49).** Para $\delta=0$ y $d_p=1$ se puede imponer antes de los cambios la conclusión (35) para los primos fijos hasta $u$, para cada $u$ fijo en la misma sucesión. Por diagonalización se deja crecer $u_M<K$ suficientemente despacio, incluyendo $\mathcal B$. Los $g$ correspondientes quedan intactos al corregir $\mathcal E$, (18) reforzada protege sus $b$ y las potencias largas de otros primos no intervienen. Para $u_M<p\le K$ se parte de $b_z(p)\ge K_0-o(1)$ y se aplica (48) hasta $M^\sigma$. El cuadrado de criba da $U_i=O_\sigma(1)$ antes del último descuento, y el cambio en cada $b_z(dp)$ es $O_\sigma(1/u_M)$ por $dp^2\le M^\sigma K^2$. Los demás pasos de (43) y las cadenas ajenas no cambian. Para los pesos se quitan también los múltiplos de los cuadrados de estos primos con coste $O(1/u_M)$. Por cada primo, el coste $O_\eta(1/p)$ en los múltiplos de $p$ se paga **en media**, dando $O_\eta(\sum_{p>u_M}p^{-2}+K/\pi(D_s))=o(1)$. Los $p>K$ ya tienen todas las potencias requeridas porque $M^\sigma<W_p$ eventualmente. Esto confirma la simultaneidad de (49).

## 9. Límite, solapamiento y horizonte de la prueba

**(50).** Para $0<s<1/2$, $\mathcal P_s$ contiene el 1, todos los primos hasta $M^s$ y sus potencias hasta $W_p$ cuando $p>K$. El coeficiente $T_s$ exige en una misma sucesión el mínimo $\lambda-o(1)$ y los cinco pesos anteriores con defecto respecto de $\lambda$. Para la cota inferior se fija $s<a<1/2$ y una sucesión óptima a corte $a$ con libres completos. Por (20) para $w=0$, los módulos fijos están equidistribuidos y $\|f_{B^2}-S(a)\|_2=o(1)$ por la media y el techo. En §8 se usa solo la cadena $D=1$ con constante $S(a)$, $Y=M^a$, $d_p=1$. Para (45) basta $BM^{2a}<M$, y para (18) reforzada $w=a<1-a$. Por (44), (46) en los $q$ primos, la corrección y (48), se obtiene el mínimo de $K(a)-o(1)$ en la lista. El argumento ponderado se aplica porque $s<a$, con los mismos ajustes. Hacer $a\downarrow s$ da $T_s\ge K(s)$ por $(s/a)K(s)\le K(a)\le K(s)$.

Para la otra dirección basta el peso armónico. Los sitios contados para $t\le D_s$ lisos hasta $M^v$, $0<v<s$, son disjuntos por la parte exacta de factores hasta $M$ y evitan $-z$ en los primos de $(M^v,M]$. Su suma normalizada $\sum b_z(t)/(tL)$ está acotada por $S_M(v)$. Cauchy permite sustituir $b_z(t)$ por $\lambda$ al minorar con pérdida $o(1)$. La suma de $1/(tL)$ sobre esos $t$ se minora extendiendo a todos los lisos con factor $1-\log(t)/(sL)$, no positivo fuera del corte. Las series geométricas de exponentes dan masa recíproca $\Pi(M^v)^{-1}$ y media logarítmica $\sum_{p\le M^v}\log p/(p-1)=vL+O(1)$. Así $K(v)\ge\lambda(1-v/s)$. Hacer $v\downarrow0$ prueba $T_s\le\widehat C_s\le K_*$. El encaje implica el límite de (50), sin presuponer monotonía de $T_s$. En particular $C(\mathcal P_c)\ge T_c\ge K(c)$ y el valor de $\delta_2=1-1.16125/1.1612631$ supera $10^{-5}$.

**(51).** La igualdad con el mínimo optimizado sobre primos se prueba directamente para las listas indicadas del §11.8. Se requiere que sean subconjuntos de $[1,M^s]$, contengan todos esos primos y para $p>K$ incluyan cada potencia positiva hasta la valuación de $p$ en cualquier elemento de la lista. Si $i_p$ es el último exponente presente, iniciar (48) en $U_{i_p}\ge b_z(p^{i_p})$ y elegir cifras desde la de orden $p^{i_p}$ completa sin huecos las potencias hasta $W_p$. Un elemento original $t$ es invariante en esa coordenada si $v_p(t)<i_p$. En caso de igualdad, el coste es $O_s(1/p)$ por $tp\le M^{2s}$, de suma $o(1)$ en los primos de $t$. Para conservar los defectos ponderados se aplica la misma estimación de §8. La lista de solo primos cumple las condiciones y la inclusión da la desigualdad contraria. La igualdad es para los óptimos, no para cada centro. Los dominios anunciados de B-372 §2 tienen ese cierre por potencias para $p>K$ eventualmente, al quedar su lista fija de primos pequeños bajo $K$. Esto permite la comparación del §13 sin adoptar el resultado pendiente de B-372 ni identificar las dos construcciones de centros.

**§12 del autor.** En $V_j$, los pares se dividen por dos sin afectar la coprimalidad con $P_M/2$. Los impares dan $R_z(2^j)$, luego $V_j=R_z(2^j)+V_{j+1}$. Para $J=\lfloor0.66L/\log2\rfloor$ y $2^j\le M^{0.65}$, sumar desde $j$ hasta $J$ da pesos $2^{j-i}$ de suma $2-o(1)$ y resto $O(LM^{-0.01})$ en unidades de $2^jL/M$. Sobre $p2^j$, $K<p\le M^c$ fuera de $\mathcal E$, vale la misma identidad pues $p$ es impar. Por (43) con $k=1$ y el error de una unidad del último intervalo el resto es $O(L(M^{-0.01}+M^{0.65+c-1}))$. Las aproximaciones dan $2K_0+o(1)$ en ambos casos.

**Primer paso siguiente.** Al usar (42) y (43) con $\mathcal B=\{2\}$, $\sigma=0.66$ y $d_p=1$, contrastaría la compatibilidad de las cuentas de las dos mitades de §12 en niveles adyacentes para un mismo $z$, conservando explícitamente la lista $\mathcal E$. La restricción que falta es una cota superior uniforme para al menos una de las listas prefijadas. El argumento de (33) descarta sustituirla por uniformidad de cualquier familia de divisores en toda asignación casi óptima.

## 10. Cálculo independiente y reproducción

El [control](control.py) usa enteros y fracciones. Para el certificado de B-367 vuelvo a calcular $D_{8/3}(a_0)$ sin importar programas del autor. Con $n=2048$ se tiene $\gamma_{\rm E}<H_n-\log n-1/(2(n+1))$ por la comparación de la cola armónica con la integral de $1/x$. Usar 60 términos de $\log2=\sum_{j\ge1}2^{-j}/j$ da $\gamma_{\rm E}<0.577216$. El truncamiento de grado 13 de la exponencial en $-0.577216$ supera $0.561459$. Para $\log x$ uso $u=1-1/x$ y la cota superior $\sum_{j=1}^{79}u^j/j+u^{80}/(80(1-u))$.

En $\rho(8/3)$ cambio a $t=w-2$ en la última integral. En $0\le t\le2/3$, la suma de los primeros 60 términos de la serie alternada de $\log(1+t)$ y la de los primeros 30 de $1/(2+t)$ son no negativas y minoran sus respectivas funciones. Integro su producto polinómico exactamente. Para $H=8/3$, $v=H-1$ y $J_k=\int_0^H y^k\rho(y)\,dy$, la identidad $y\rho'(y)=-\rho(y-1)$ a partir de uno da por partes
$$
 (k+1)J_k=H^{k+1}\rho(H)
 +\sum_{j=0}^k\binom{k}{j}
 \frac{v^{j+1}(1-\log v)+(v^{j+1}-1)/(j+1)}{j+1}.
$$
Así $0.561459\sum_{k=0}^{11}c^kJ_k$ queda minorado por $1.1612631014$ tras redondeo hacia abajo. El test negativo trunca un grado antes y pierde el margen deseado. El cálculo con $\sum_{j=0}^8 1/j!$ confirma $v_{\rm fila}/u_{\rm fila}>1+1/50000$ en §2.

Los otros ensayos separan afirmaciones que podrían confundirse al extrapolar las medias.

* Enumeré 210 vectores de ofertas orientadas, con orden de primos adaptativo. Cuatro trayectorias alcanzan o cruzan $1-1/8$. En 189 prefijos vivos, 27 con al menos dos aciertos, se prueban 4293 completaciones para (5). En la expansión de menús, sobre los 105 restos de un período se recupera el suceso punto a punto tras la parada y se verifica la media del cuadrado compensado. El ejemplo de §3 detecta el sobrepaso de $2/3$.
* Para $D=12,B=70$ se prueban 12 960 proyecciones en el espacio de $DB^2$ y se detectan 540 diferencias de coordenadas externas no vacías. Hay 2112 comprobaciones de los multiplicadores de (46) para $q=11,13,121,143$, incluidos factores repetidos. En el ensayo binario se ponderan por su número de restos chinos los 16 384 patrones de dos bloques de siete bits. La regla de elección recorre las 49 opciones de divisor. En $[2048]$, el borrado de 46 sitios por primos mayores que 1024 toca 82 posiciones. El recuento por período y el borrado en un intervalo se contrastan por separado.
* Para $M=1049$, $d=10$, $D=50$, $B=6$ se prueban 2100 levantamientos. En 255 de los 300 residuos módulo $DB$ la media condicional difiere de la condicionada solo en $dB$. Es el motivo para separar los primos de $D$ en (18). El ejemplo $M=2$ de §5 detecta el fallo de (21) con un salto que comparte un primo con $B$.
* Hay 101 comparaciones de la fase local con la evaluación por potencias $((1+z)^{p^j}-1)/p^j\bmod p^j$ en precisión doble, y 28 pasos de diferencias en grados $2,3,5,7,11$. Se incluye el primo 2 con $j=1196$. Para $m=120$ se reconstruyen los 120 restos agrupados por su máximo común divisor y se evalúan las energías de caracteres en 224 bloques, con 1680 pares de bloque y carácter. Las raíces cuartas de la unidad se calculan con pares de enteros.
* Con $M=511$ se cambian cifras de un solo entero, manteniendo el período $P_M\operatorname{mcm}(1,\ldots,M)$. Se comprueban 12 niveles, 118 hijos, cinco decisiones finales y 16 recuentos conservados. En 699 comprobaciones de la clase cambiada, 86 recuentos varían. Al ensayar inicialmente un período que solo levantaba las potencias de las cadenas elegidas, se alteraba también $z\bmod t$ para otros $t$. El control negativo `período` reproduce ese fallo. El control de paridad recorre diez niveles para seis pasos iniciales.

Ejecuté desde la raíz de la copia con Python 3.12.14, únicamente biblioteca estándar, cada una de las cuatro modalidades siguientes para el control propio y para los nueve programas de §13 de B-370. En el bloque, `archivo` recorre las diez rutas de Python de la tabla de huellas.

~~~bash
python3 -B "$archivo"
python3 -B -O "$archivo"
python3 -B "$archivo" --self-test || test "$?" -eq 10
python3 -B -O "$archivo" --self-test || test "$?" -eq 10
~~~

El comprobador de ejecución exigió explícitamente los códigos 0 y 10 respectivos, los prefijos correspondientes, salida de error vacía y salida estándar idéntica byte a byte entre modos. Se impusieron siete segundos reales y 2 000 000 000 bytes de espacio de direcciones por proceso. Los 36 procesos anteriores pasaron con un máximo observado inferior a 2.05 segundos y 29 532 KiB de memoria residente. Las cuatro ejecuciones del control propio pasaron en menos de 1.10 segundos por proceso y hasta 15 052 KiB en la tanda final. Se detectaron las 16 alteraciones previstas. Las dos salidas propias fueron

~~~text
CONTROL_OK (11612631014, '247873/193539979123') (210, 4, '41/132') (189, 27, 4293) (208, 114, 1624927) (12960, 540, 2112) (16384, 49, 46, 82) (2100, 255) (101, 28) (120, 224, 1680) (12, 118, 5, 16, 699, 86)
VIOLATION: perfil, deriva, reponer, signo, cuadrado, sobrepaso, potencia, residual, síndrome, condicionar, fase, mcd, Parseval, terminal, período, promedios
~~~

SHA-256 de las salidas positiva y negativa, con salto de línea final

~~~text
c4892a57f9bac0760468dd5e6f3806316ef4716d5652c8682d895edd0480bd19  revisión positiva
cecf99eb1f5139fdfad4b96e23b204ad52de15f99c053ce9f7b55fbc3dc105a1  revisión negativa
8bf1bd29ef8409442352c66080d2e226f4f994c1572cd079037c7758a1c715ce  autor positivo
e66633451cedbad729192b76793bb1e6435566d1f5a2af623ececc0d32c65091  autor negativo
~~~

Las huellas de la evidencia de autor coinciden con el relevo y con el recibo de ejecución en su alcance. Las ocho fuentes de la ficha y las demás entradas citadas del §13 coinciden con los archivos de la copia. En el cotejo con `main` local `740358332fa2ace269e9e1e510b9126ea64d8f9a`, versiones 170/16/361, la ficha, reserva y relevo de B-370 seguían idénticos y no había cambios en las fuentes ni en los controles de este dictamen. Conservé la rama y versiones asignadas.

~~~text
65e4a7c32c0ad6d8954129c85d16c2ca2b0c631a0a4a7152a8f4311e9a213f42  research/packets/optimo_anidado/informe.md
5c7213cc3ae9742d6add18e90c0bc182e7c2d03d92cbf84004b317dce5325496  research/packets/optimo_anidado/gate0_receipt.json
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
99c4d2b209f6000e6b7974cb5d32ed64882d04234b594903712254c1585df2d0  research/packets/cocientes_simultaneos/informe.md
a1e386f278ca845237a1c317fe8a79e6974448d9206cdaad8695e84e1fb36052  research/reviews/lectura_cocientes368/informe.md
d5aee19452b6f84ab06650268ccf6cb45cbb627d293ffb17931a139c47db7d9a  research/packets/cola_logaritmica/alcance.md
77cfa1636031b49c120a0b6b36430dc046ab986db8b065874f670939823527fc  research/packets/cola_logaritmica/informe.md
8b1004efa1e5018c8d96f5d26928978358e20dc3f75e95ef5d95bf520177a8e3  research/packets/primos_cofactores/alcance.md
a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7  research/packets/primos_cofactores/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc  RealBridge.lean
7b21165a98a6b1837def264e2daa8b265a17adf5c96e69f0d70d5ac216ec3f5f  research/packets/cocientes_simultaneos/alcance.md
a98e42c83a8438d3fb62dbe3545795dd0b4d852be10ab73fb36a95781b5e8c48  research/packets/cocientes_sin_excepciones/informe.md
5896681655c50ee7a2357b15bd187dd15b11c02cd1ba4c951eb4bb9238a0164e  research/packets/optimo_anidado/verificar.py
12dad0d3bd88af78b4c35d1add838ca8332b6ee5547fbb190d697fca823ea140  research/packets/cocientes_simultaneos/verificar.py
9fc73a424070613164dc0e649f6488f4f18dc93755b07b87a3832a05af1401ba  research/packets/cola_logaritmica/verificar.py
5cca51f99643bf671ea6cdd9cc921e58b40226c54b337b5449adc3e2fd06bb11  research/packets/primos_cofactores/verificar.py
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
d5bcb28ef7eb6ccba3c7ccb84e365464e9492624536a340acf253c4dd2a6c0f1  research/reviews/lectura_cocientes368/control.py
52bc58004ea32a9c3744c2b25ededefa3000a48cc1832fdf1f8d714ff1f66492  research/reviews/lectura_tuplas367/control.py
1c0bdf40ad32c3697dfedd343fa910456bbc8d870c64fcca7735672430e6290c  research/reviews/lectura_coste366/control.py
ea08a64ca8f15b015834c16f4b1e9d9fb6ef8f209d80430a231fa1eaae5ef29c  research/reviews/lectura_fraccion356/control.py
13b976e2ad9aeade3ff4430250691aad9d2b3cc59b42b11bc9f76437df02db89  research/reviews/lectura_optimo370/control.py
~~~

En la copia asignada, `git diff --check` terminó sin diagnóstico. Para incluir los ficheros nuevos comprobé también `git diff --no-index --check /dev/null` contra cada uno, sin diagnósticos de espacios. `python3 tools/check_public.py` informó «3253 archivos, 540 módulos, 342 lemas y objetivos, 232 investigaciones y 6 reservas. Control local OK.».

Los ensayos finitos sirven para detectar errores de las identidades y los márgenes. Las afirmaciones de límite han sido revisadas por escrito, usando Mertens, el teorema de los números primos, la continuidad de Lévy, la inversión de Fourier para funciones suaves y la ortogonalidad de caracteres finitos en sus formas clásicas. No audité las demostraciones externas de estas herramientas. La parte de B-368 sobre ceros excepcionales no interviene. No ejecuté Lean ni Lake y no consulté servicios externos. La revisión se limita a B-370 y no modifica el estado matemático.
