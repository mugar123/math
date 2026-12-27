# B-239 · Revisión de las listas dobles

Codex, agente independiente `lectura_dobles`. Autor revisado, Codex `listas_dobles`. Reserva `12829dfe76d025e929e1244ab49d1129d50bcaac`, copia `r20/lectura_dobles` en `09652407b0575ac70b056698ff380872c3a88e9f`, versiones **73/10/122**. Las líneas y ecuaciones sin prefijo corresponden al [informe de B-239](../../packets/listas_dobles/informe.md).

**Pregunta inicial.** ¿Una única clase por primo y (2) fuerzan, después de una traslación típica, las seis cotas de altura y una selección sin repetir **ninguna de las cuatro** parejas cruzadas de productos, incluso entre direcciones distintas? Intenté romper la implicación concentrando marcas en un sitio y después repitiendo solo los productos de las dos marcas que no se usan como raíces. Sería decisivo que el control del auxiliar exigiera escoger la población tras conocer la traslación, que (10) gastara una poda en cada anclaje o que una sola coincidencia de filas con tercero fijo pagara varios descartes en el intervalo. Cierro con dictamen por pasos, control exacto y el alcance para el exceso de Erdős 688.

## Dictamen

**Se sostienen los cuatro apartados del teorema**, bajo el teorema 3 de Rudnev y con el recorte de B-218. No he encontrado una ganancia incondicional en la potencia de $W_S$. La línea 356 requiere una justificación adicional si se quiere conservar el número 24 de B-232 (7). La doy en §5 sin retirar más marcas. Ninguna conclusión del teorema depende de ese 24.

| Afirmación | Veredicto y alcance |
|---|---|
| (4)–(5) | Válidas. La media celda justifica la igualdad entera. La mera congruencia no basta. Se controla la multiplicidad del sitio antes de fijar el índice. |
| (6)–(12) | Válidas. (10) controla simultáneamente las marcas retenidas para todos los anclajes. La pérdida para (11) sí se puede elegir después de conocer $\tau$. |
| Apartado 1, (13)–(17) | Válido. Se evita también el auxiliar inactivo dentro de la lista. Ambas orientaciones se cuentan en $R_{3\beta}(1,1)$ de las clases trasladadas, con las multiplicidades de partida de ese recuento. |
| Apartado 2 | Válido. Las listas y raíces son previas al intervalo. Se suman los costes sobre los primos para obtener direcciones comunes. |
| Apartado 3, (18)–(22) | Válido para las cuatro parejas cruzadas no ordenadas, en una selección para todo el intervalo. Se puede reutilizar una lista. La conclusión no exige unicidad de cada producto por separado. |
| Apartado 4, (3) | Válido para las dos comparaciones interiores y las cuatro cruzadas de cada par seleccionado. Se acota la altura del cociente reducido, sin acotar inferiormente cada coordenada por separado. |
| §8 | Correcta la condición suficiente de mejora. Sigue abierta la cota superior para las configuraciones supervivientes. |

Leí completos el [informe](../../packets/listas_dobles/informe.md) y el [programa](../../packets/listas_dobles/verificar.py) de B-239, los dos informes previos B-218 y B-232, sus alcances y sus dictámenes. B-228 solo sirve de contexto. Contrasté el argumento de valoración con [pendientes §2](../../../concentracion/ronda5/pendientes.md) y [B-104 §2](../../packets/recortefila/informe.md). Para las curvas usé la prueba del apéndice de B-218. La valoración y ese apéndice contienen lo necesario sin invocar como cajas negras los resultados de Xu ni de Binyamini, Cluckers y Novikov. Para Rudnev comprobé el enunciado original, la interpretación dual y la conexión del lema 9 y el teorema 12 con el teorema 3. Se usa el teorema externo, sin certificar desde cero su teoría de superficies regladas.

## 1. Escalas y orden de las elecciones

Fijos $1/e\le u\le37/100$, $1<b<2$, $\delta=(3u-1)/2$ y $0<\beta\le\delta/1000$, sean $P=n^u$, $S=(P,bP]\cap\mathbb P$, $s=|S|$, $N=\binom s2$, $K=\lceil n/P^2\rceil$. Uso
$$
 D=\sqrt{s/K},\quad B=KD,\quad BD=s,\quad M_*=NB,\quad A=Dn^\beta,\quad Q=\lceil D^{6/5}\rceil .
$$
Por el teorema de los números primos, con $\mathcal L=\log n$,
$$
 s\sim (b-1)P/(u\mathcal L),\quad NK\asymp n/\mathcal L^2,\quad
 D\asymp n^\delta/\sqrt{\mathcal L},\quad B\asymp n^{u-\delta}/\sqrt{\mathcal L}.
$$
En particular $A=o(\sqrt{P/Q})$, $A=o(\sqrt s)$, $\sqrt s=o(K)$, $Q=o(K)$ y $2K<P$ eventualmente. Los márgenes en potencias se pueden verificar en $11/30\le u\le37/100$. Para las expresiones afines en $(u,\beta)$ bastan los vértices con $\beta=0,\delta/1000$. Los márgenes proporcionales a $\beta$ se usan solo para $\beta>0$ fija.

Una clase $a_p$ por primo define $L_y=\{p\in S:y\equiv a_p\bmod p\}$, $d(y)=|L_y|$, $W_S=\sum_{y=1}^n(d(y)-1)_+$. Supongo (2), $W_S\le n^{1-\delta+\beta}$, en las clases de partida, sin exigir cobertura. En una marca $(e,r,y)$ los dos primos de $e=\{p,q\}$ y el tercero $r$ son distintos y pertenecen a $L_y$. Como $P^3>n$, $(e,r)$ determina a lo sumo un $y$. Por unicidad de la factorización $M_e=pq$ determina $e$. El origen $z_e$ es el representante en $[1,M_e]$ del resto chino. Pongo $t_e(r)=\lfloor(y-1)/M_e\rfloor$ para el índice de la marca. Para $n/2\le y\le3n/4$ y $0\le\tau\le\lfloor n/4\rfloor$ enteros se tiene $L^\tau_{y+\tau}=L_y$ en las clases $a_p+\tau$ y
$$
 j_e=\left\lfloor\frac{z_e+\tau-1}{M_e}\right\rfloor,\quad
 z_e^\tau=z_e+\tau-j_e M_e,\quad
 t^\tau=\left\lfloor\frac{y+\tau-1}{M_e}\right\rfloor=t_e(r)+j_e\in[0,K).
$$
El $-1$ preserva el representante positivo en el residuo cero. La población $\mathcal M$ de §4 se fija antes de $\tau$. Para todos salvo $O(n^{1-\beta})$ traslados se eligen listas y raíces antes de conocer $\Theta$. Para **cada** intervalo de $\lfloor P\rfloor$ enteros consecutivos, las agrupaciones y la selección global de pares se eligen de nuevo, con $O(Pn^{-\beta})$ direcciones excepcionales. No se garantiza $\tau=0$ ni se traslada la hipótesis (2).

## 2. Productos muy repetidos y teorema de Rudnev

Tomo $A_0\subseteq S$ de tamaño $d\le2\sqrt s$ y $\eta=1/50$. Para $r\in A_0$ los residuos de $A_0\setminus\{r\}$ son no nulos y distintos, pues $(b-1)P<r$. Las parejas con un mismo producto módulo $r$ forman un emparejamiento. Sea $Y_r$ el conjunto de residuos no nulos con al menos $d^{1-\eta}$ parejas no ordenadas de elementos distintos de $A_0\setminus\{r\}$, y $X_r$ el de sus productos enteros. Entonces $|Y_r|\le d^{1+\eta}$ y cada fibra tiene a lo sumo $d$ productos. La suma de (4) es $\sum_r|X_r|$.

Si la suma alcanza $d^{3-\eta}$ y $f(x)=\sum_r1_{X_r}(x)$, Hölder sobre a lo sumo $d^2$ productos da
$$
 \sum_{r_0,r,s'}|X_{r_0}\cap X_r\cap X_{s'}|=\sum_x f(x)^3\ge d^{5-3\eta}.
$$
Las ternas de índices con repetición cuestan $O(d^4)$. Fijamos $r_0$ que deja $\gg d^{4-3\eta}$ con índices distintos. Para cada par ordenado $r,s'$ se retiene una celda de máxima población entre las de $\lfloor2x/P^2\rfloor$, en número acotado. Si esa población es $z$, sus productos inyectan en $Y_r\times Y_{s'}$ por $rs'>P^2$. En este grafo bipartito la suma de los grados comunes de pares ordenados de filas es al menos $z^2/|Y_{s'}|$ por Cauchy. Elevar al cuadrado y dividir por $|Y_r|^2$ da al menos $z^4/d^{4+4\eta}$ rectángulos con degeneraciones. Se omiten grafos vacíos. Repetir fila o columna cuesta $O(zd^{1+\eta})$. Como $\sum z^4\ge(\sum z)^4/d^6$, quedan
$$
 \gg d^{6-16\eta}-O(d^{5+\eta})
$$
rectángulos no degenerados. En orden por filas, $rs'\mid x+w-y-z$ y $|x+w-y-z|<P^2$ porque cada diferencia dentro de la media celda es de módulo $<P^2/2$. Así $x+w=y+z$ en $\mathbb Z$. Las diferencias $x-y,x-z$ no nulas recuperan respectivamente $r,s'$ como únicos divisores primos mayores que $P$. Fijado $r_0$ ninguna cuaterna se cobra dos veces. Para elevar una solución modular se eligen tres productos enteros entre a lo sumo $d$ opciones cada uno y el cuarto es forzoso. Si $E^+$ cuenta las soluciones ordenadas de $x+w=y+z$ y $Y=Y_{r_0}$, se obtiene
$$
 d^{6-16\eta}\ll E^+_{\mathbb Z}(X_{r_0})\le d^3 E^+_{\mathbb F_{r_0}}(Y)
$$
para $d$ grande. El caso acotado se absorbe en la constante de (4).

**Entrada externa.** [Misha Rudnev, *On the number of incidences between points and planes in three dimensions*, arXiv:1407.0426v5, 4 de diciembre de 2015, teorema 3, p. 4, ecuación (5)](https://arxiv.org/pdf/1407.0426v5#page=4). Para conjuntos de $m$ puntos y $l$ planos en $\mathbb P^3$ con $m\ge l$, en característica positiva $p\ne2$ y $l=O(p^2)$, las incidencias son $O(m\sqrt l+km)$, con $k$ el máximo número de **planos** que contienen una recta común. En la carta dual son puntos colineales. No se usa un teorema de incidencias con pesos.

El [lema 9, p. 12](https://arxiv.org/pdf/1407.0426v5#page=12) permite pasar a la clausura algebraica y a dos familias disjuntas de rectas en una cuádrica, conservando las incidencias. Las de una misma familia son mutuamente alabeadas. El parámetro de la segunda familia en las secciones por hiperplanos es precisamente el de los planos colineales. Es el $k$ del [teorema 12, pp. 14–15](https://arxiv.org/pdf/1407.0426v5#page=14), que allí usa $l\le c p^2$ con $c$ absoluta. En esta aplicación hay margen incluso para esa versión.

Sea $C=(A_0\setminus\{r_0\})\bmod r_0$. Cada solución $x+y=x'+y'$ en $Y$ origina al menos $d^{2-2\eta}$ soluciones de $pq+y=p'q'+y'$ con $p,q,p',q'\in C$. Basta una orientación fija de cada pareja. El nuevo dato recupera $x,x'$ y las dos parejas, incluso cuando $x=x'$ o se comparten extremos. Admitir además todas las orientaciones y extremos repetidos solo amplía la cuenta. Las soluciones ampliadas se corresponden biyectivamente con las incidencias de
$$
 (q,p',y,1),\qquad pX-q'Y_1+Z-y'T=0
$$
en coordenadas $(X,Y_1,Z,T)$. Los puntos son distintos y el coeficiente $1$ de $Z$ normaliza los planos. Hay $m=l=(d-1)^2|Y|\le d^{3+\eta}$ y
$$
 \frac l{r_0^2}\ll \frac{s^{(3+\eta)/2}}{P^2}=o(1).
$$
Esto cubre incluso una restricción por una constante absoluta pequeña. La característica $r_0$ es impar. Una recta del dual o no corta la carta de normalización o en ella tiene una coordenada afín no constante. Por inyectividad de esa coordenada sobre la recta, $k\le\max(|C|,|Y|)\le d^{1+\eta}$ para la caja $C\times(-C)\times(-Y)$. Se admite también una recta en una extensión del cuerpo. Resulta
$$
 E^+_{\mathbb F_{r_0}}(Y)
 \ll d^{-2+2\eta}\left(d^{(9+3\eta)/2}+d^{4+2\eta}\right)
 \ll d^{5/2+7\eta/2}.
$$
La potencia inferior de (5) es $5{,}68$ frente a $5{,}57$ arriba y $5{,}02$ en las degeneraciones. Esto prueba (4).

## 3. Qué se toma de B-218

### El determinante con marcas parciales

Reconstruyo [B-218, §§1–4 y apéndice](../../packets/incidencias_altas/informe.md) en la forma necesaria. Se usan el resto chino, Bézout para componentes sin factor común, la función implícita analítica y la continuidad local de las raíces con multiplicidad. Las filas son distintas y los puntos enteros $(M_e,Y_e,1)$, también distintos, tienen altura $\le n^a$ para $a=1$ o $2$. En un bloque con determinante de evaluación $\Delta\ne0$ de monomios homogéneos de grado $R$, el orden es $J=h(R)$. Con $j(v)=\binom{v+2}2$ para $v\ge0$, cero en otro caso, se usa $h(v)=j(v)$ en el plano o $h(v)=j(v)-j(v-d_0)$ en una curva de ecuación entera primitiva $G$ de grado fijo $d_0$. Esta dimensión del cociente vale también módulo $r$, porque la forma homogénea reducida sigue siendo no nula.

Solo se usan marcas de sitios de grado $\le H_0=2\sqrt s$. En las clases originales, la etiqueta de una marca es $(r,\lambda)$ con $\lambda=(a_r-Y_e)/M_e\bmod r$. Para un $r$ cada fila marcada entra en una sola recta $T=Y+\lambda X-a_r Z$. Si se trabaja en la curva, se requiere $T\nmid G\bmod r$. Entonces $G\mid T^i A'$ implica $G\mid A'$ aun con factores múltiples de $G$ reducido. Los múltiplos de $T^i$ en el espacio de grado $R$ tienen dimensión $h(R-i)$. Cada nivel de la filtración pierde a lo sumo $D'=R+1$ dimensiones en el plano o $D'=d_0$ en la curva. Se levanta una base adaptada por múltiplos enteros de las potencias de $T$ y se completa con múltiplos del mismo $G$. El cambio es invertible sobre $\mathbb Z_{(r)}$. Las últimas columnas desaparecen al evaluar. En las $v$ filas de ese grupo, cualquier menor de orden $v$ gana por Cauchy–Binet al menos
$$
 \sum_{i=0}^{v-1}\lfloor i/D'\rfloor\ge v^2/(2D')-v
$$
factores $r$. No hace falta una base simultánea para todos los grupos. Laplace en las filas disjuntas suma los exponentes para un mismo $r$, y se suman los logaritmos para primos distintos. Por $|\Delta|\le J!\,n^{aRJ}$ y $D'/J\le(2+o(1))/R$, para los tamaños $v=v_{r,\lambda}$ y $\bar m_J=\sum v/J$,
$$
 \sum_{r,\lambda}(v/J)^2\le 4a/u+o(1)+O(\bar m_J/R).             \tag{A}
$$
Se usan $\log_n r\ge u$ en el término cuadrático y $\log_n r\le u+O_b(1/\log n)$ en el lineal. Esto exige una potencia positiva para $R$, como se tiene en las dos aplicaciones.

### Restos de rango y uniformidad

Al agotar bloques completos del plano, el resto está en una curva de grado $\le R$. Se asigna cada punto a un solo factor irreducible complejo. Un factor de grado $d_0$ no asociado a su conjugado aporta a lo sumo $d_0^2$ puntos reales. Para los demás verifico las dos cotas del apéndice.

* Fijado $k\ge2$, para $d_0>k$ en la caja $[-T_0,T_0]^2$, $T_0=n^a$, se usan los $\mu=j(k)$ monomios de grado $\le k$. Fuera de $G_Y=0$ se escribe localmente $Y=f(X)$. Derivar sobre la gráfica con $\partial_X-(G_X/G_Y)\partial_Y$ muestra que los numeradores de las primeras $\mu$ derivadas y de los wronskianos iniciales tienen grado $O_k(d_0)$. Ningún wronskiano inicial se anula idénticamente en un arco. Una dependencia de monomios contradiría Bézout, y escalonar los gérmenes analíticos produce órdenes iniciales distintos con determinante de Vandermonde no nulo. Se corta por el borde de la caja, los ceros de los wronskianos iniciales, los de $G_Y$ y los ceros de aquellas derivadas cuyos numeradores no son múltiplos de $G$. Son $O_k(d_0^2)$ cortes. En un corte de multiplicidad vertical $m$ llegan a lo sumo $m$ ramas por lado por aislamiento local de la raíz. La suma de $m-1$ se acota por el grado $O(d_0^2)$ del resultante no nulo en $Y$ de $G,G_Y$. En cada fibra la imagen de Sylvester está contenida en los múltiplos del divisor común especializado, aun si desciende el grado. El orden de anulación del determinante domina ese defecto de rango. Cada arco maximal es gráfico por $G_Y\ne0$ y termina en cortes por monotonía y compacidad. Así se conservan $O_k(d_0^2)$ arcos incluso en singularidades.
* En un arco los wronskianos iniciales no nulos dan a lo sumo $\mu-1$ ceros por combinación no trivial. Se divide por la primera función, se derivan los cocientes y se aplica Rolle inductivamente. A distancia al menos $h$ de los extremos, $|f^{(j)}|\ll_k T_0 h^{-j}$ para $1\le j<\mu$. La diferencia de orden $j$ con paso de módulo $h/(2j)$ hacia el lado de módulo creciente de la derivada está acotada por $2^j T_0$ y domina $(h/(2j))^j |f^{(j)}|$ por signo constante. En tramos de longitud $l\le h$ el determinante de $\mu$ evaluaciones se acota por $O_k(T_0^{k\mu}(l/h)^{\mu(\mu-1)/2})$ mediante diferencias divididas. Incluso limpiando dos denominadores por fila de coste $T_0^{2k}$, tomar $l/h$ una constante pequeña por $T_0^{-6k/(\mu-1)}$ forzaría determinante nulo. En cada punta de longitud $T_0^{-2}$ hay $O(1)$ abscisas por separación. Las escalas diádicas restantes dan en total $O_k(d_0^2 T_0^{12/(k+3)}\log(2T_0))$ puntos. Para $12a/(k+3)<\xi$ basta $O(d_0^2 n^\xi)$.
* Para grado fijo $d_0\ge2$ y coordenadas **enteras** en caja de escalas $n^\alpha,n^v$ con pesos en un compacto positivo, se normaliza a caja fija. Si el monomio principal de peso máximo $w$ es $X^iY^j$ en un orden multiplicativo, los monomios de peso hasta $T$ no divisibles por él son independientes en cada arco por división y Bézout. Las tiras de anchuras $i,j$ dan $\mu=(w/(\alpha v))T+O(1)$ y suma de pesos $\Sigma=(w/(\alpha v))T^2/2+O(T)$. En el mismo argumento las puntas tienen longitud $n^{-\alpha}$ y las columnas cuestan $n^\Sigma$ para recuperar el determinante entero. Sale la potencia $2\Sigma/(\mu(\mu-1))=\alpha v/w+O(1/T)$. Para $T$ fijo grande en función del margen, las listas posibles son finitas. Absorbiendo el logaritmo queda $O(n^{\alpha v/w+\xi})$ uniformemente, incluso si hay empates de pesos.

Los grados grandes juntos cuestan $O(R^2n^\xi)$, por $\sum d_0^2\le R^2$. En grado $d_0\le k$ con más de $d_0 R$ puntos, Bézout da una ecuación primitiva entera por los menores de evaluación en grado $d_0$, de altura $\le l!n^{a d_0l}$ con $l=j(d_0)-1$. También da rango $h(R)$ en grado $R$ porque las únicas relaciones son los múltiplos de esa ecuación. Se extraen bloques sobre la componente hasta dejar $\le d_0R$ puntos. Por tanto el coste total sigue siendo $O(R^2 n^\xi)$.

### Excepciones y media antes del reintegro

En una componente de grado fijo $\ge2$ rehice el control de factores lineales. Los coeficientes de $G(T,c+a'T,1)$ incluyen los polinomios no nulos $F_0(c)=G(0,c,1)$ y $F_{d_0}(a')=G(1,a',0)$ por irreducibilidad y grado afín. Si alguno es constante sirven sus divisores grandes. En otro caso una combinación entera $U$ de los coeficientes con multiplicadores entre $0$ y $d_0^2$ evita simultáneamente las a lo sumo $d_0^2$ parejas de raíces de esos dos polinomios. Cada pareja excluye a lo sumo la fracción $1/(d_0^2+1)$ de la caja, pues no existe tal recta sobre $\mathbb C$. Por la fórmula del producto,
$$
 \operatorname{Res}_c(F_0,\operatorname{Res}_{a'}(F_{d_0},U))
$$
es entero no nulo de altura polinómica. Una raíz común modular lo anula por especialización de Sylvester, excluyendo también si hace falta los divisores de los coeficientes principales. Solo hay $O(1)$ tales primos por componente y por ello $O(1)$ marcas de este tipo por fila.

En una recta vertical la reducción primitiva no puede ser $T$ de (A). En $Y=c+a'X$ los divisores de denominadores cuestan $O(1)$ por fila. Una excepción restante impone $a_r\equiv c$ y $\lambda\equiv-a'$. Si el sitio real $y$ difiere de $c$, solo sirven los $O(1)$ divisores primos grandes del numerador de $y-c$. Si $y=c$, se aparta temporalmente el término completo, de grado $\le H_0=2\sqrt s$. Esto cuesta a lo sumo $O(K+H_0)=O(K)$ por fila. Cada tercero $r$ es coprimo con $M_e$.

Para $F$ filas distintas con $F\ge n^{1-u+\zeta}$ y $0<\xi<\min(1/100,\zeta/2)$, sobre $F_i>n^{0{,}39}$ filas restantes se toma $R_i=\lfloor\sqrt{F_i}\,n^{-\xi}\rfloor$, entre $n^{0{,}16}$ y $P$. Entonces $F_{i+1}\ll F_i n^{-\xi}$, $\sum F_i/F=1+o(1)$ y $\sum F_i/(F R_i)\ll n^\xi/\sqrt F$. La última parte aporta en norma normalizada a lo sumo $n^{0{,}39}\sqrt s/F=o(1)$. Se promedia (A) en cada etapa con pesos $J/F_i$ completados por cero. Aquí $\bar m$ es la media inicial de marcas por fila tras el recorte de grado y $V$ el vector de las frecuencias válidas en $(r,\lambda)$ dividido por $F$, antes del reintegro. Si $m_i$ es la masa de marcas, antes de retirarlas, **solo en las filas agrupadas en la etapa $i$**, el término de error en norma es $O(\sqrt{F_i m_i/(F^2 R_i)})$. Cauchy al sumar y $\sum m_i\le F\bar m$ dan la cota de B-218 (7)
$$
 \|V\|_2\le\sqrt{4a/u}+o(1)+O(\sqrt{\bar m\,n^\xi/\sqrt F}).     \tag{B}
$$

En las coordenadas ordinarias $Y_e=z_e$ y $a=1$, las $sK$ etiquetas posibles recuperan el índice entero. Por la poda **temporal**, $\bar m\le B\|V\|_2+O(K)$ para la media original de marcas de grado $\le H_0$. Como $Bn^\xi/\sqrt F=o(1)$, resulta $\bar m/B\le O(1)+o(1)\sqrt{\bar m/B}$ y así $\bar m=O(B)$. El coste de devolver las marcas ya está en $O(K)$. Esta forma de orden basta para B-239. En la versión por término de B-218 (2) el cuadrado de la norma euclídea de lo devuelto por $y=c$ es $\le2+H_0^3/F$ tras normalizar, porque sitios distintos comparten a lo sumo dos primos, y en el mismo sitio hay $\le H_0^2$ filas y $\le H_0$ coincidencias por pareja. Para el anclaje repetido de (18) se precisa conservar todavía más marcas, como en §4.

## 4. Población común y prueba de (10)

Si $j$ sitios de grado $>H_0$ suman $v$ incidencias, por Cauchy en los primos y la unicidad de la terna,
$$
 v^2/s\le v+2j(j-1)\le v+v^2/(2s),\qquad \sum_{d>H_0}d^2\le sv\le2s^2.
$$
Para el resto, $2\sum_e m_e=\sum_{d\le H_0}d(d-1)(d-2)\ll M_*$ por §3 con $F=N$, donde $m_e$ cuenta las marcas de la fila. Así se obtiene (7) de B-239. Si todas las clases se centran en un sitio de la zona de partida, allí coinciden $s$ primos y fuera hay a lo sumo dos. Sin recorte, incluso tras $O(NK)$ supresiones, quedarían $\asymp Ns$ marcas y la energía por $r,t$ dividida por $N^2$ sería $\gg s/K$ por Cauchy. El [alcance de B-232](../../packets/cinco_primos/alcance.md) descarta expresamente esta extensión.

Cada fila tiene al menos $K/(4b^2)-O(1)$ términos en $[n/2,3n/4]$. Frente a $NK$, los costes en incidencias de parejas son
$$
 \frac{D n^{-2\beta} W_S}{NK}\ll\mathcal L^{3/2} n^{-\beta},\qquad
 \frac{s^2+M_*/A}{NK}\ll 1/K+n^{-\beta},\qquad
 \frac{s P A^2}{NK}\ll n^{2u+2\delta+2\beta-1}.
$$
Se usan sucesivamente los grados $<D n^{-2\beta}$, los $>A$ y, solo tras acotar el grado, los sitios con dos primos a distancia $\le8b^4P/K$. En el último coste hay $O(sP/K)$ parejas próximas, cada una con a lo sumo $K$ encuentros, cada sitio con $O(A^2)$ parejas. Quedan $\gg NK$ incidencias y cada una da al menos $D n^{-2\beta}-2$ marcas. Así $M_*n^{-2\beta}\ll m_0\ll M_*$. Por (4) se pierden $O(m_0(Dn^{-2\beta})^{-1/50})$ marcas. En cada sitio quedan a lo sumo $V=A^{49/50}$ por $(r,M\bmod r)$ **sumando todos los índices**.

### Centros globales y locales

Se fija el corte $k_*$ de grado antes de las elecciones de orígenes, suficientemente grande para §3 con $a=2$, $\xi=\beta$. Los menores allí acotados, las rectas determinadas por dos puntos y la resta de $\tau\le n/4$ caben en la altura $n^{C_0}$ con $C_0=100(k_*+1)^3$ para $n$ grande. Para centros racionales de esa altura, $S_c$ incluye solo primos con reducción definida igual a $a_p$. Dos centros distintos tienen a lo sumo $C_1=3(2C_0+1)$ primos en común al considerar el numerador de su diferencia.

Para $U=S$ o un elemento de la partición de anchura $P/Q$ iniciada en $P$, los umbrales de las líneas 149–152 son respectivamente $C_2\sqrt s$ y $C_2\sqrt{2P/Q}$ con $C_2>2+\sqrt{2C_1}$. Ambos dominan $C_2\sqrt{|U|}$. Para los intervalos se usa $|U|\le P/Q+1\le2P/Q$. Si $j$ centros superan el umbral y $v=\sum_c|S_c\cap U|$, entonces en $U$ no vacío
$$
 v^2/|U|\le v+C_1 j^2\le v+v^2/(2|U|).
$$
Por eso $v\le2|U|$ **para cada $U$**, y al sumar por toda la partición y además $S$ el coste sigue siendo $O(s)$. Los umbrales, también el local en el último intervalo incompleto, superan $A$. En un sitio usado $y\ne c$ y $|L_y\cap S_c|=O(1)$ por el numerador de $y-c$. Las marcas en filas con los dos extremos en $S_c$ y uno en $U$ cuestan a lo sumo una constante multiplicada por
$$
 \sum_y |L_y\cap S_c\cap U|(d(y)-1)_+\le |S_c\cap U|sK.
$$
Se retiran esas filas completas. En conjunto se pierden $O(s^2K)=o(m_0)$ marcas, sin depender de representantes posteriores.

Finalmente hay $O(sP)$ grupos $\gamma=(r,M\bmod r,\lfloor M/P^2\rfloor)$. Los de tamaño $<Bn^{-3\beta}$ cuestan $O(sPBn^{-3\beta})=o(m_0)$. Queda la población fija $\mathcal M$ de tamaño $m_*=(1-o(1))m_0$, con tamaños $L_\gamma$ medidos aquí. En un $\gamma$ cada extremo de fila determina al otro y $e,r$ determinan el sitio. Hay un emparejamiento incluso antes de fijar el índice.

### Energía sin repetir una retirada

Tomo cualquier subfamilia de $F\ge F_0=\lceil B^2n^{12\beta}\rceil$ filas de $\mathcal M$ y $Y_e=z_e+j'_eM_e$ entero de módulo $\le2n$. Cada fila tiene $\le KA=Bn^\beta$ marcas reales. Vale (B) con $\zeta=11\beta$, $\xi=\beta$ porque $F_0\gg n^{1-u+12\beta}/\mathcal L$ y $(B n^\beta)n^\beta/\sqrt F\le n^{-4\beta}$. La parte válida tiene norma $O(F)$ sin normalizar. Las excepciones no lineales y los divisores de denominadores aportan $O(1)$ por fila, luego norma $O(F)$ por desigualdad triangular.

Para incluir el resto de las excepciones lineales, se reúnen las filas de todos los bloques asignadas a una misma recta $Y=c+a'X$. Fuera de los divisores de los denominadores, reducir por cada extremo de $e$ obliga a que pertenezca a $S_c$, pues $Y_e\equiv z_e\bmod M_e$. Si $|S_c|>C_2\sqrt s$ esas parejas ya se quitaron. En otro caso hay $O(s)$, y también $O(s)$ con un extremo excepcional. En cada fila se cuentan $O(K)$ etiquetas excepcionales por el numerador de $y-c$ y el posible término $y=c$ de grado $\le A=o(K)$. Dos rectas diferentes comparten solo $O(1)$ etiquetas excepcionales, pues una de las dos diferencias de pendiente u ordenada es un racional no nulo de altura polinómica. Por parejas de filas, incluida la diagonal, el cuadrado de la norma de estas excepciones es
$$
 O(F^2+FsK)=O(F^2).
$$
Sumar las normas prueba (10), sin eliminar marcas para una consulta particular. Por no negatividad, $\sum_{r,\lambda}f_{r,\lambda}^2\ll F^2$ también si $f_{r,\lambda}$ son las multiplicidades de cualquier subconjunto de las marcas de esas filas. Para $F<F_0$ hay al menos $m_* /(B n^\beta)\gg Nn^{-3\beta}\gg F_0$ filas disponibles. Completar con filas sin marcas da $O(F^2+F_0^2)$. El signo de $j'_e$ queda libre.

## 5. Celdas estrechas, (11)–(12) y la constante de B-232

Fijado $\tau$, se agrupan filas por $\lfloor QM_e/P^2\rfloor$ con puntos $(M_e,z_e^\tau)$. Para una curva irreducible de grado fijo $d_0\le k_*$ en una celda hay dos argumentos.

* Si el grado en $Y$ es al menos dos, tras restar a $M_e$ el suelo del extremo izquierdo se tiene caja de escalas $n^\alpha=P^2/Q$, $n^v=P^2$. Los pesos $\alpha,v$ permanecen en un compacto positivo y $w\ge2v$. El recuento entero de §3 da $O(n^{\alpha v/w+\beta})=O((P/\sqrt Q)n^\beta)$. Sirve trasladar la primera coordenada aquí porque solo se necesita contar puntos en la caja.
* En grado en $Y$ a lo sumo uno se mantiene el producto **sin restar nada**. Con más de $d_0^2$ puntos hay ecuación primitiva entera por los menores de grado $d_0$. Salvo la vertical vacía $X=0$, $G(0,Y)$ es no nulo y $G(0,a_p+\tau)=0\bmod p$ para cada extremo. Si es constante solo sirven $O(1)$ primos. Si es lineal, los $O(1)$ divisores grandes del coeficiente principal cuestan $O(P/Q)$ filas por el intervalo del otro extremo. En las demás filas los dos primos están en $S_c$ para la raíz menos $\tau$. Por la poda global hay $O(\sqrt s)$ opciones para el primero en filas supervivientes. Fijado este, el segundo vive en un intervalo de longitud $\le P/Q$ que toca un número acotado de los $U$ del §4. La poda local da $O(\sqrt{P/Q})$ opciones, porque si se superó su umbral ya se borraron todas las parejas pertinentes con un extremo allí. Así hay $O(P/\sqrt Q)$ filas.

Para $R=\lfloor(P/\sqrt Q)n^{-8\beta}\rfloor$, agotar bloques completos del plano deja por celda $O((RP/\sqrt Q+R^2)n^\beta)$ filas. En las $O(Q)$ celdas se descartan $O(P^2n^{-7\beta})$ filas, de coste relativo frente a $m_0$ a lo sumo $O(\mathcal L^2n^{-4\beta})$ multiplicando por $Bn^\beta$.

En cada bloque de $J=\binom{R+2}2$, para $h$ puntos de la misma reducción módulo $r$, trasladar los monomios a ese punto da niveles $i+j$. El nivel de la columna número $l$ en orden creciente es $\ge\sqrt{2l}-2$. Como en (A), se gana en cada menor de esas filas al menos $(2\sqrt2/3)h^{3/2}-2h$. Para un mismo $r$ los grupos son disjuntos. Al comparar con $\log_n|\Delta|=O(RJ)$, el término lineal $O(JBn^\beta)$ es $o(RJ)$ porque $R/(Bn^\beta)\gg D^{2/5}n^{-9\beta}$. Queda $\sum h^{3/2}\ll J^{3/2}$. La etiqueta de punto reducido equivale a $(r,t^\tau,M\bmod r)$ por $z^\tau+t^\tau M\equiv a_r+\tau$ y $K<r$.

Sumando por desigualdad triangular en $\ell^{3/2}$ dentro de cada celda y usando $F_j\ll P^2/Q$ por productos enteros distintos, se obtiene $\sum g^{3/2}\ll\sum F_j^{3/2}\ll NP/\sqrt Q$. Borrar grupos de tamaño $\ge Dn^{-5\beta}$ cuesta
$$
 O\!\left(\frac{NPn^{5\beta/2}}{\sqrt{DQ}}\right)
 =O(M_*\mathcal L D^{-1/10}n^{5\beta/2})=o(m_0).
$$
La ventana cerrada de radio $P^2/Q$ solo alcanza la celda propia y dos vecinas por la fórmula de los suelos. Sale el límite $3Dn^{-5\beta}$ en (11). Esta poda dependiente de $\tau$ se usa al formar listas. Las estimaciones por traslaciones se hacen sobre la población previa.

**Precisión para la línea 356.** (10) por sí sola da $O(N^2)$ para la energía, sin el 24 literal de [B-232 (7)](../../packets/cinco_primos/informe.md). Para recuperarlo en las listas basta usar (A) en estos mismos bloques planos, con $a=1$ y clases trasladadas, pues $1\le z_e^\tau\le M_e<n$. Ahora $\lambda=t^\tau$ y $\bar m_J/R\le Bn^\beta/R=o(1)$. Por la desigualdad triangular en $\ell^2$, la suma de las normas de los bloques disjuntos es $\le(\sqrt{4/u}+o(1))N$. El cuadrado es $<24N^2$ para $n$ grande, y pasar a las listas solo reduce las frecuencias. Incluso para toda $\mathcal M$ se pueden devolver las $o(N)$ filas sobrantes de rango con norma $o(N)$, por (10) y $F_0=o(N)$ usando $Y_e=z_e-j_eM_e$. No se extiende esta conclusión a la población sin recorte de grado.

## 6. Traslación, auxiliares y alturas interiores

Para $\tau$ uniforme en los enteros permitidos, imponer $j_f-j_e=d$ con $M_e\ne M_f$ restringe una función afín de pendiente $1/M_f-1/M_e$ a un intervalo de longitud dos. Hay a lo sumo $2M_eM_f/|M_e-M_f|+1$ enteros posibles. Al dividir por $1+\lfloor n/4\rfloor$ sale (13), $O(\min(1,P^2/(K|\Delta M|)))$. Pedir uno de $z$ índices prefijados a una sola marca cuesta $O(\min(1,z/K))$, pues cada índice cubre $\le b^2P^2$ traslaciones. No se multiplican los costes de estas dos condiciones.

Para (14) considero $l$ rectas con al menos $j\ge2$ de los $L$ puntos. Uniendo consecutivos se obtiene un grafo simple de $E\ge lj/2$ aristas y $\le l^2$ pares de aristas con cruce interior. Si $E\ge4L$, retener vértices con probabilidad $p=4L/E$ y eliminar una arista por cruce da $p^2E\le3pL+p^4 l^2$ porque cada cruce necesita cuatro vértices. Así $E^3\le64L^2l^2$. Si $E<4L$ basta $l\le8L/j$. De ahí $l\ll L^2/j^3+L/j$. Para $R_*>0$ pendientes, con $j_0=\max(2,\sqrt{L/R_*})$, las rectas con menos de $j_0$ puntos cuestan $O(L^{3/2}\sqrt{R_*})$ parejas al sumar por pendiente, cero si $j_0=2$. El resto cuesta $O(\sum_{j}(L^2/j+Lj))$ para niveles diádicos desde $j_0$ hasta el máximo $U_*$. Es $O(L^{3/2}\sqrt{R_*}+LU_*)$. Con cero pendientes no hay parejas.

### Comparación de dos marcas

Si los índices trasladados coinciden en $t$, la diferencia de sitios originales es $t\Delta M+\Delta z^\tau=r\nu$. Dentro de una lista $\epsilon=r$ divide también $\Delta M,\Delta z^\tau$. Entre listas del grupo $\epsilon=1$ y $r\nmid\Delta M$ por los residuos originales distintos. En ambos casos $h=\Delta M/\epsilon$, $k=\Delta z^\tau/\epsilon$ satisfacen
$$
 \epsilon(th+k)=r\nu,\qquad
 g=\gcd(|h|,|\nu|)=\gcd(|h|,|k|).
$$
En efecto $r/\epsilon$ es coprimo con $h$. Para la pendiente reducida $v/w=\Delta y/\Delta M$ con $w>0$ se obtiene exactamente
$$
 w=|h|/g,\qquad v-tw=\operatorname{sgn}(h)k/g.
$$
Esta identidad incluye $k=0$. En el caso cruzado con sitios diferentes $v\ne0$ es múltiplo de $r$. La altura de (3) es por tanto $\max(w,|v-tw|)$. Al final $|h|,|k|\ll P^2/\epsilon$, por lo que las dos cotas inferiores de altura dan respectivamente $g\ll P D^{-1/2}n^{8\beta}$ y $g\ll P D^{-1/2}n^{24\beta}$.

### (15) y el papel de la multiplicidad del sitio

En un $\gamma$ de tamaño $L=L_\gamma\ge Bn^{-3\beta}$, para cada auxiliar $s'\ne r$ sea $E_{s'}$ el conjunto de marcas cuyos sitios llevan $s'$. Se incluyen todos los primos de cada sitio. Si $s',s''$ son distintos, la terna $r,s',s''$ fija **un sitio**, que puede aportar varias marcas. Por (9), $|E_{s'}\cap E_{s''}|\le V$. La suma de tamaños es $\le AL$. Para los que superan $\sqrt{2VL}$, el argumento de Cauchy del §4 con universo de $L$ marcas y tope de intersección $V$ da suma de tamaños $\le2L$.

Se cuentan pares con $|\Delta M|>P^2/Q$ en escalas $P^2/(2J)<|\Delta M|\le P^2/J$, $J$ diádico $\le Q$. La celda de $\gamma$ da $|\Delta M|<P^2$. Si pueden coincidir en algún $t$, se cumple $|\Delta y|\le KP^2/J+b^2P^2\ll n/J$. Para una primera marca y un auxiliar compartido quedan $O(K/J)$ sitios por el paso real $rs'>P^2$ y $Q=o(K)$. Esta es una restricción de candidatas independiente de $\tau$. Cada sitio tiene $\le V$ marcas. Las candidatas con auxiliar de conjunto grande suman $O(LKV/J)$ y las de conjunto pequeño se acotan por $\sum_{s'\,\text{pequeño}}|E_{s'}|^2\le AL\sqrt{2VL}$. Cada candidata sobrevive con probabilidad $O(J/K)$. Para $B_\gamma^{(1)}$ de (15), usando $\sum J=O(Q)$,
$$
 \frac K{L^2}\mathbb E B_\gamma^{(1)}
 \ll \frac{KV\mathcal L}{L}+\frac{QA\sqrt V}{\sqrt L}
 \ll D^{-1/50}n^{3{,}98\beta}\mathcal L
     +D^{2{,}19}K^{-1/2}n^{2{,}99\beta}
 \ll n^{-8\beta}.
$$
En el primer término el margen después de reservar $8\beta$ es $\delta/50-11{,}98\beta>0$. En el segundo es $(1-2u)/2-2{,}19\delta-10{,}99\beta>0$. Usar solo la cota trivial de tamaño $A$ por sitio en el primero perdería el ahorro.

### (16) y elección de listas

Para $m$ un representante del residuo común $M_e\bmod r$, los puntos $((M_e-m)/r,(y-a_r)/r)$ tienen abscisas distintas. Toda recta por dos de ellos se traduce en $y=c+a'M$ con altura polinómica cubierta por §4. Como en la prueba de (10), los extremos pertenecen a $S_c$ salvo $O(1)$ primos. El emparejamiento dentro de $\gamma$ reduce a $O(1)$ las parejas con esos primos y a $O(\sqrt s)$ el total sobre la recta.

Sea $H=\sqrt D n^{-8\beta}<K$. En $U\le w<2U$, $U$ diádico $\le H$, la condición de altura $\le H$ da $|v|\le2KU+H$ y por ello $O(KU^2)$ direcciones. Para una pendiente dada hay $\le1+2H/w=O(H/U)$ índices. Multiplicando (14) por $O(H/(KU))$, normalizando y sumando escalas sale
$$
 \frac K{L^2}\mathbb E B_\gamma^{(2)}
 \ll \left(H\sqrt{K/L}+H\sqrt s/L\right)\mathcal L
 \le \left(n^{-13\beta/2}+\sqrt{D/K}\,n^{-5\beta}\right)O(\mathcal L)
 \ll n^{-6\beta}.
$$
El margen del primer término es solo $\beta/2$ después de reservar $6\beta$. Al sumar con peso $K/L_\gamma$ los costes (15) y (16), Markov da (17), de coste $O(m_*n^{-5\beta})$ salvo una fracción $O(n^{-\beta})$ de los traslados.

**Filtro de B-218 §6.5.** Después de fijar $\tau$ se puede descartar según (11), pero se consulta la multiplicidad **sin esa ni las demás retiradas de B-239**. El universo de $R_{3\beta}(1,1)$ usa las clases trasladadas, $[n/2,n]$, $Dn^{-3\beta}\le d\le Dn^{3\beta/2}<H_0$ y el mismo espaciado estricto. Contiene los sitios usados y su segunda coordenada de celda es cero, pues $1\le z_e^\tau\le M_e<b^2P^2$. Con $V_0=(s-1)D/(2P)$ se cumple $1\le V_0n^{-3\beta}$ eventualmente. Los grupos de multiplicidad $<V_0n^{-3\beta}$ pierden $O(sPK V_0n^{-3\beta})=O(M_*n^{-3\beta})$ marcas. Los de multiplicidad $>D^2n^{6\beta}$ se cobran en la unión de ternas sin celda, de multiplicidad al menos igual sobre el recorte de B-218 (1).

Para esta última cuenta comprobé B-218 (16) con exponente $6\beta$ e $Y_e=z_e^\tau$ en las clases trasladadas, sin suponer (2) allí. En B-218 §6.2 se quitan las filas de centros globales, de coste total $O(NK)$ por el argumento del §4 anterior con $H_0$ en vez de $A$. Con los dos pesos iguales a $2u$, cada componente fija de grado $\ge2$ da $O(Pn^\xi)$ puntos por el recuento entero y las rectas dan $O(s)$ después de esa poda. Para $0<\epsilon<1/200$ fijo y pérdida $\xi=\epsilon/4$ en las componentes, los grados $\lfloor Pn^{-\epsilon}\rfloor$ y $\lfloor Bn^{-\epsilon/2}\rfloor$ dejan sucesivamente $\le Nn^{-2\epsilon/3}$ y $\le sBn^{-\epsilon/8}$ filas por el coste $O((RP+R^2)n^\xi)$. Ambos topes permiten completar con filas hasta el techo y aplicar la media de §3 con $\zeta=1/100$. El segundo resto cuesta $O(sB^2n^{-\epsilon/8})=o(NK)$. Por la valoración puntual del §5, en cada bloque $\sum(h/J)^{3/2}\ll1+\bar m_J/R$. Promediar con pesos $J/N$ por convexidad cuesta $O(1+B/(Pn^{-\epsilon}))$ en la primera etapa y $O(n^{-2\epsilon/3}(1+n^{\epsilon/2}))$ en la segunda. Así las multiplicidades supervivientes $g$ satisfacen $\sum g^{3/2}\ll N^{3/2}$. Se paga dos veces la poda en las ternas que pierden al menos la mitad, y en las demás se divide por $Dn^{3\beta}/\sqrt2$. Resulta
$$
 O(NK+N^{3/2}/(Dn^{3\beta}))=O(NK+M_*n^{-3\beta})=o(m_*).
$$
Esta poda de B-218 se utiliza para acotar un coste, sin volver a definir las multiplicidades de $R_{3\beta}$.

Dentro de cada $\gamma,t$ se toma un emparejamiento maximal de las marcas todavía permitidas con $|\Delta M|>P^2/Q$, altura interior $>H$ y sin auxiliar común. Si quedan $h_t$ vértices, cada uno tiene $\le3Dn^{-5\beta}$ vecinos próximos y toda otra pareja restante se cobró en (15) o (16). Poniendo $H_\gamma=\sum h_t$,
$$
 H_\gamma^2/K\le\sum h_t^2\le(1+3Dn^{-5\beta})H_\gamma+
             2(B_\gamma^{(1)}+B_\gamma^{(2)}).
$$
La raíz positiva se acota por $O(K(1+Dn^{-5\beta})+\sqrt{K(B_\gamma^{(1)}+B_\gamma^{(2)})})$. El primer sumando es $O(L_\gamma n^{-2\beta})$ y el segundo suma $O(m_*n^{-5\beta/2})$ por Cauchy y (17). Se obtienen $\gg M_*n^{-2\beta}$ listas disjuntas en marcas. Un sitio repetido compartiría otros primos. Tampoco hay extremos activos cruzados. Las dos orientaciones de cada lista satisfacen todas las condiciones de $R_{3\beta}$ y las propiedades 1 y 2 de B-232, donde $\ell=2$, $J=1$, $4\le D n^{-12\beta}$ para $n$ grande.

## 7. Las cuatro comparaciones cruzadas

### (18) y coste de las repeticiones

Vuelvo a $\mathcal M$ anterior a la elección de listas y a (11). Sean $R_e$ sus terceros por fila, $y_e(r)$ el sitio original de la marca con fila $e$ y tercero $r$, $N_r$ el número de filas con $r$ y $C_d(e,f)$ el número de $r\in R_e\cap R_f$ con $t_e(r)-t_f(r)=d$. Se tiene $\sum N_r=m_*\ll NB$. Por (10) con $Y_e=z_e$ y Cauchy en los $K$ índices, $\sum N_r^2\ll KN^2$. Para cada $r$ las $N_r$ filas que lo llevan admiten $Y_e=y_e(r)$ en (10). Para $s'\in R_e$,
$$
 (a_{s'}-Y_e)/M_e\equiv t_e(s')-t_e(r)\pmod{s'}.
$$
Esta diferencia en $(-K,K)$ se reconoce como entero porque $2K<P$. Si $F_{r,s',v}$ cuenta las filas con esa diferencia $v$, expandir da
$$
 \sum_{e,f,d}C_d(e,f)^2
 =\sum_{r,s',v}F_{r,s',v}^2\ll\sum_r(N_r^2+F_0^2)\ll KN^2.
$$
A ambos lados figuran exactamente los mismos $(e,f,r,s')$ con $t_e(r)-t_f(r)=t_e(s')-t_f(s')$, incluidas $e=f$ y $r=s'$. Se usó $sF_0^2/(KN^2)\ll D^{-2}n^{24\beta}=o(1)$. Esta igualdad no admitiría que una poda distinta para cada $r$ cambiase las filas que llevan $s'$.

Escribo $C^\tau(e,f)=C_{j_f-j_e}(e,f)$ y $L_0=P^2n^{-20\beta}$. Para $|\Delta M|\ge L_0$ cada diferencia prefijada de los $j$ ocurre con probabilidad $O(n^{20\beta}/K)$. Por (18) la esperanza de $\sum(C^\tau)^2$ en estas filas es $O(N^2n^{20\beta})$. Dividir por $n^{40\beta}$ y aplicar Markov muestra que las de multiplicidad $>n^{40\beta}$ cuestan en $\sum C^\tau$ a lo sumo $O(N^2n^{-19\beta})$ salvo una fracción $O(n^{-\beta})$ de los $\tau$.

Para $|\Delta M|<L_0$ se usa en (10) el origen $Y_e=z_e-j_eM_e=z_e^\tau-\tau$ con las clases **originales**. El signo menos permite registrar $t_e(r)+j_e$ y $|Y_e|\le2n$. Hay $O(n^{20\beta})$ intervalos de anchura $L_0$. Con $F_i$ filas en el intervalo $i$, su vector de frecuencias tiene cuadrado de norma $O(F_i^2+F_0^2)$. Los productos escalares entre intervalos vecinos se acotan por la semisuma de los cuadrados de sus normas. Por $F_i\le L_0+1$ y $F_0/N\ll n^{12\beta}/D^2$, para todo $\tau$ se obtiene
$$
 \sum_{|\Delta M|<L_0}C^\tau(e,f)
 \ll NL_0+n^{20\beta}F_0^2
 \ll N^2(\mathcal L^2n^{-20\beta}+D^{-4}n^{44\beta})
 \ll N^2 n^{-19\beta}.
$$

### Altura entre listas

Para cada $r$, cualquier recta contiene $O(s)$ de los $N_r$ puntos $(M_e,y_e(r))$ por el argumento del §4. Se cuentan sitios diferentes con $r\nmid\Delta M$ e índice trasladado común. Para $H=P\sqrt D n^{-24\beta}$, en $U\le w<2U$ con $U\le H$, se requieren $|v|\le2KU+H$ y $v$ múltiplo **no nulo** de $r$. Hay $O(U(KU+H)/P)$ pendientes, sin término extra $O(U)$ incluso si $KU+H<P$. Una pendiente permite $O(H/U)$ índices. Para $x=KU/H>0$,
$$
 \min(1,H/(KU))\sqrt{U(KU+H)/P}
 =\frac{H}{\sqrt{PK}}\min(1,1/x)\sqrt{x(x+1)}
 \le\sqrt2\,\frac H{\sqrt{PK}}.
$$
Usando (14), $\sum N_r^{3/2}\le\sqrt{m_*\sum N_r^2}$ y $BD=s$, la esperanza de la cuenta de altura baja dividida por $N^2$ queda acotada por
$$
 O\!\left(\mathcal L\left(n^{-24\beta}\sqrt{Ps/N}+1/D\right)\right)
 \ll n^{-23\beta}.
$$
Markov da el coste $O(N^2n^{-22\beta})$ salvo una fracción $O(n^{-\beta})$. Se unen estas excepciones de $\tau$ a las de (17) y (19). Ninguna consulta requiere reservar ya una dirección.

## 8. Proyección y selección sobre un intervalo entero

Se fija un traslado fuera de las excepciones de los §§6–7 y se construyen las listas. Elegida una raíz por lista, sean $T\gg M_*n^{-2\beta}$ el número de listas y $G$ sus tamaños por clase $(r,t,\text{celda})$. Las clases con $G<PDn^{-4\beta}/2$ cuestan $O(sKPDn^{-4\beta})=O(T\mathcal L n^{-2\beta})$. Se pueden omitir definitivamente. En una clase las raíces son filas distintas. Si dos coinciden en suma y producto módulo $r$, las raíces del mismo polinomio cuadrático mónico y la inyectividad de $S\bmod r$ identifican las parejas. Por ello dos filas distintas coinciden en $M+\theta S_e$ a lo sumo una vez en el cuerpo, con $S_e=p+q$.

Para las frecuencias $g_{\theta,x}$ de esos valores y $u_a$ de las sumas $S_e\bmod r$, contando pares ordenados se obtiene exactamente
$$
 \sum_{\theta,x\bmod r}(g_{\theta,x}-G/r)^2
 =(r-1)G-\sum_a u_a(u_a-1).
$$
Añadir $\theta^2$ desplaza la fibra. El segundo dato es $z_e^\tau-t\theta S_e\equiv a_r+\tau-t(M_e+\theta S_e)$, determinado por el primero en la misma clase. No se supone otra proyección para las segundas marcas.

En $\Theta$ no se repite residuo módulo ningún $r$. Sumando la varianza no negativa de todas las clases, la suma supera $Tn^\beta$ a lo sumo $O(Pn^{-\beta})$ veces. Si $g<\mu/2$, $\mu=G/r$, se cumple $g\mu\le2(g-\mu)^2$. El coste es $O(T n^{5\beta}/D)$ listas por dirección buena. Cada lista ve $r\mid\theta$ a lo sumo una vez. Por tanto hay solo $O(n^\beta)=O(Pn^{-\beta})$ direcciones en que habría que retirar más de $Tn^{-\beta}$ listas por este motivo. No se descartan globalmente todos los múltiplos de todos los primos. En las fibras retenidas $\theta\ne0\bmod r$, luego productos originales iguales implicarían sumas iguales, imposible. Las segundas marcas tienen el residuo original de su raíz.

Para cada lista se comprueban los dos sitios y todos sus primos auxiliares posibles, distintos de $r$. Elegido uno, se tienen $\le K$ sitios para la segunda lista en la progresión conjunta. Fijados un sitio trasladado $z\in[n/2,n]$ y $t\ge K/(2b^2)-O_b(1)>0$, los productos posibles están en
$$
 ((z-1)/(t+1),(z-1)/t],\qquad
 (z-1)/(t(t+1))\le8b^4P^2/K .
$$
Al dividir por un extremo $>P$, el espaciado estricto deja a lo sumo una posibilidad para el otro. Se tienen $O(A)$ marcas por sitio y $r,t$ fijados, aun sin fijar producto reducido. El número de conflictos por lista es $O(A^2K)=O(sn^{2\beta})$. Esto incluye sitios repetidos. En todo $\Theta$ un conflicto sobrevive dentro de una fibra a lo sumo una vez por la unicidad lineal de la proyección de las raíces. Salvo $O(Pn^{-\beta})$ direcciones quedan $O(Tn^{3\beta})$ conflictos. Cuesta $O(Tn^{-\beta})$ listas bajar a grado máximo $\le2n^{4\beta}$ y bastan $\le4n^{4\beta}$ colores por fibra. Los colores de tamaño $<D n^{-10\beta}/4$ cuestan en total por fibra $\le Dn^{-6\beta}$, una fracción $O(n^{-2\beta})$ de su tamaño **antes** de eliminar grados altos, que era $\ge Dn^{-4\beta}/(4b)$. Esto prueba el apartado 2.

### De las marcas a las parejas de productos

Los tamaños de grupo tienden a infinito. Por dirección buena sus pares no ordenados suman $\gg TDn^{-10\beta}\gg Ns n^{-12\beta}$ como en (22). Un par de listas aporta cuatro parejas cruzadas diferentes por la disjunción de etiquetas fuera de $r$. Una de esas parejas de productos **y $r$** recupera las dos filas, las marcas por unicidad de la terna, sus listas por no reutilizar marcas y sus dos raíces por la designación previa. Estas raíces fijan a lo sumo una dirección del intervalo, aunque los productos dados sean los dos de las segundas marcas. Para un mismo $r$ el par no se repite. Si se olvida $r$, su multiplicidad queda acotada por $C^\tau(e,f)$, que puede superar uno.

Si cualquiera de las cuatro comparaciones está en las excepciones de (19), (20) o (21), se descarta ese par de listas. Al sumar sobre **todo** $\Theta$ la recuperación precedente acota el coste por $O(N^2 n^{-19\beta})$. Solo $O((N/s)n^{-7\beta})=O(Pn^{-7\beta})$ direcciones pueden perder más de la mitad de la garantía de (22). Se incluyen también entre las excepcionales del apartado 2. Cada pareja de productos restante aparece a lo sumo $n^{40\beta}$ veces en el intervalo y todas cumplen $|\Delta M|\ge L_0$ y la altura cruzada. Las alturas interiores ya se impusieron al elegir listas.

Se forma un único grafo para todo el intervalo. Sus vértices son los pares de listas en sus direcciones y hay arista si se comparte alguna de las cuatro parejas de productos. Su grado máximo es $\Delta\le4n^{40\beta}$. Prioridades continuas independientes dan un conjunto independiente al conservar los mínimos de vecindad cerrada. En una dirección con $J_\theta\gg Ns n^{-12\beta}$ vértices, la media de retenidos es $\ge J_\theta/(1+\Delta)$. Cada indicador depende solo de su vecindad cerrada y es independiente de los de distancia mayor que dos. Hay a lo sumo $1+\Delta^2$ vértices a distancia $\le2$ por vértice, incluido él, luego la varianza es $\le J_\theta(1+\Delta^2)$. Por Chebyshev y unión, la probabilidad de no alcanzar la mitad de la cota inferior de la media en alguna dirección es
$$
 O\!\left(P(1+\Delta)^4/(Ns n^{-12\beta})\right)
 \le n^{-2u+172\beta+o(1)}=o(1).
$$
Existe una selección con $\gg Ns n^{-52\beta}$ pares en **cada** dirección buena. Esta última selección es indispensable para la afirmación de no repetición. Una cota sobre el total agregado no garantizaría la distribución por direcciones.

## 9. Controles de falsación y reproducción

### Lectura y reproducción del programa del autor

Reproduje el resultado normal y la mutación, en los dos modos de Python especificados abajo. En el normal coinciden los márgenes $401/10^6,4411/10^7$, seis rectángulos en el ensayo de 23 primos, las 63 036 incidencias y la energía modular 683 del ensayo de 15 primos. También las 899 partes del barrido con multiplicidad máxima dos, la terna con auxiliar $(h,k,\nu,g)=(-2258,-9088,-1092928,2)$, las 452 171 728 364 alineaciones del caso de diez marcas y los totales 3 991 y 2 275 248 de anclajes. La mutación suprime la media celda y deja la diferencia entera $41374=2\cdot137\cdot151$. Este recuento confirma que la mera congruencia no basta.

Los dos ensayos del autor con $P=128$ usan umbral dos y conjuntos de tamaño 23 y 15 que superan $2\sqrt s$ para $s\le23$. Comprueban identidades combinatorias y aritméticas. La hipótesis de cardinalidad para la aplicación asintótica de Rudnev se justifica en §2. En la repetición heredada de B-232 hay sitios de la segunda configuración por encima de $3n/4$. El programa recorta el barrido a $\min(\lfloor n/4\rfloor,n-\max y)$. Es una prueba local de repetición, sin suponer que toda la configuración esté ya en la población de partida de B-239.

### Control independiente

El [control](control.py) usa solo Python estándar y no importa código de las fuentes. Se fija $n=4^{19}$, $P=4^7$, $u=7/19$, $b=3/2$, $s=825$, $K=1024$ y separación estricta $>648$. Los ejemplos de clases completan cada asignación con un residuo por primo que evita los sitios indicados, y recomputan todos los aciertos en ellos. Solo se ensayan condiciones locales. En particular, aquí $D<1$. Los ejemplos no realizan todas las hipótesis asintóticas de (2), tamaños y separación de productos. Las potencias se verifican por fracciones en los cuatro vértices del dominio ampliado, con una cota por serie para $1/e$.

* En un subconjunto de quince primos de esta banda, de grado admisible, se toma **umbral de ensayo dos** y $r_0=16421$. El rectángulo $(315351203,308950913,340272209,333871919)$ se recupera con $r=16411$, $s'=16417$. Se hallan ocho cuaternas ordenadas, energía entera 198 y modular 53. Hay 980 planos y 980 puntos distintos. La enumeración de direcciones normalizadas entre puntos duales da máximo 14 planos en un haz. Hay 2 570 incidencias, por producto cartesiano directo y por frecuencias.
* Dos sitios $137603067677,180481416668$ comparten $r=16411$ y $s'=17077$. Para la celda uno y $M\bmod r=886$, el primero tiene tres marcas en índices 422, 308 y 261, el segundo dos en 422 y 372. Cada índice de cada sitio tiene una sola marca. Sin embargo, dos conjuntos auxiliares pueden intersecarse en **tres** marcas. Se cuentan 483 253 815 alineaciones por intervalos de índices comunes. Esto distingue la unicidad del sitio de la unicidad de la marca en (15).
* Para los grupos de tres listas de `GRUPOS` adapté el [ejemplo del revisor de B-232, §6](../lectura_grupos/informe.md). Cambié las raíces, subí en $r$ los sitios de las raíces nuevas de las dos primeras listas de cada grupo y añadí una tercera lista en cada uno. Los sitios tabulados son los de llegada. Les resté $\tau_0=10^{10}$ al fijar las clases originales, de modo que **todos** están inicialmente entre $n/2$ y $3n/4$. Añadí dos sitios con el tercero 16421 en las filas de productos $364291379,428606089$. En los catorce sitios la energía de (18) da 144 por las dos cuentas, incluidas las diagonales. Los dos productos señalados comparten tres terceros pero las diferencias de índices son $-55$ una vez y $-4$ dos veces. En $\tau_0$ solo estos dos últimos se alinean. Se encontraron 1 222 intervalos de índice común para filas diferentes con tercero y se sumó $\sum_\tau\sum_{\{e,f\},e\ne f}C^\tau(e,f)^2=273565384141$ por las ventanas de cada índice y por los puntos de cambio de los suelos.
* Para $r=16411$ y $16603$, en cada grupo se recorrieron las quince comparaciones entre sus seis marcas, que incluyen las seis de cada par de listas. Se contrastaron alturas y cocientes en 472 y 572 intervalos de alineación, incluidos cortes finitos de altura 900 en las listas y $2^{21}$ entre ellas. Los mínimos de altura interior y cruzada en $\tau_0$ fueron $(162,820003)$ y $(816,1001493)$ respectivamente. Las direcciones de coincidencia de las tres raíces son 1140 y 4276 en $[0,P)$, para índices respectivos 480 y 500. Los tres productos desplazados de las segundas marcas son distintos en ambas. Se recorrió también un intervalo muy alejado con múltiplos de los dos primos en las posiciones 2 y 7 desde cero.
* Los seis pares de listas, tres por dirección, aportan 24 parejas cruzadas pero solo 23 distintas. La única repetición es **entre las dos segundas marcas** en ambas direcciones. Las raíces solas no la detectan. Con todas las comparaciones el grafo tiene una arista. En los $6!=720$ órdenes de prioridades se conservan $(2,3)$ pares por dirección en 360 casos y $(3,2)$ en los otros 360. La mutación construye las aristas con las raíces solas y luego se controlan las cuatro parejas. Da `VIOLATION: pareja cruzada repetida (364291379, 428606089) 1140 4276`, código 10. Esto refuta la simplificación y es compatible con la selección del teorema.
* En **otro ensayo** de las ventanas de §10 elegí como raíces las segundas marcas de las dos primeras listas de cada grupo, antes de consultar direcciones. La pareja de raíces fija $(364291379,428606089)$ coincide ahora en las direcciones 411 y 10568, con terceros 16411 y 16603 respectivamente. Cada aparición tiene doce índices de alineación de los cuatro sitios. Los conjuntos de traslaciones tienen tamaños 2 442 038 357 y 2 442 038 165. El segundo está contenido en el primero. Incluso exigiendo en **ambas** apariciones las dos alturas interiores $>900$ y las cuatro cruzadas $>2^{21}$, quedan 42 718 309 traslaciones comunes, las del intervalo $[7814235796,7856954104]$ con índices 474 y 494. Se verificó por intersección de las ventanas y por los puntos de cambio de los ocho índices, usando pendientes y cocientes respectivamente. Esto mide la repetición antes de seleccionar, bajo filtros finitos.

### Fuentes y huellas SHA-256

| Archivo | SHA-256 |
|---|---|
| [B-239, informe](../../packets/listas_dobles/informe.md) | `556bdcf67986fdf1578a074bc0ad7f6f9d0959193126a7d6db7fc3d40d5bf1b8` |
| [B-239, programa](../../packets/listas_dobles/verificar.py) | `10435f59604c6c16d588d2a82138f60f7972504cbbfd53ec131cae94a2f89091` |
| [B-239, recibo](../../packets/listas_dobles/gate0_receipt.json) | `390c52c599e34f4c0786cee35bb4366b610e7771c5dd76e3227f7d0d4e076240` |
| [Rudnev, documento v5](https://arxiv.org/pdf/1407.0426v5) | `4b979249ef851d95e8c4dc45418ffaec8f6437e13e1518ebfdfbd063db624d70` |
| [B-218, informe](../../packets/incidencias_altas/informe.md) | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| [B-218, alcance](../../packets/incidencias_altas/alcance.md) | `696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4` |
| [B-218, dictamen](../lectura_incidencias/informe.md) | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| [B-232, informe](../../packets/cinco_primos/informe.md) | `a5637dc77b3974987423157b3b75556abb27d86c94b8be6c0701144c2e414419` |
| [B-232, alcance](../../packets/cinco_primos/alcance.md) | `3fb1c503f3f6b895bf05e2836280e9f631f1ad1acdabb504c33d9dbf4284f538` |
| [B-232, dictamen](../lectura_grupos/informe.md) | `c3e5a2fa77e3b20426aa008744efcd89b97d1c7648e2c7c2b9be15cef73a9854` |
| [B-228, alcance](../../packets/brecha_entera/alcance.md) | `9302eaba012ea6bde7c2f29eb5bf404c852864096bf27af34ea5897fbc45eea0` |
| [Control de esta revisión](control.py) | `bb02259cc4bd376b034e7247977a5d6408712b44a4c2f69cafd4c50e8bb5ae92` |

Contrasté en la reserva, la copia, los archivos de trabajo y `main` los SHA-256 de las listas de fuentes y evidencias de B-218, B-232 y B-239. Ordenando por ruta y concatenando por línea la huella, dos espacios, ruta y LF, las seis fuentes de B-239 dan `e6a87f61ac15fe21be1961897bf6fe8770d7fe55795f03cd032265d2233083fd` y los tres archivos de producción `96b1469d649d44757fb7f1613c6c6246bbf441e06a0259f1088112583f57f70d`.

### Ejecuciones

Python 3.12.14 desde la raíz de la copia. Repetí cada comando de programa también con `-O` detrás de `-B`, comparando código y salidas byte a byte. Los positivos terminaron con `CONTROL_OK` y código 0, los negativos con `VIOLATION:` y código 10, sin errores en la salida de diagnóstico.

```sh
python3 -B research/packets/listas_dobles/verificar.py
python3 -B research/packets/listas_dobles/verificar.py --self-test
python3 -B research/reviews/lectura_dobles/control.py
python3 -B research/reviews/lectura_dobles/control.py --self-test
```

| Salida con LF final | SHA-256 |
|---|---|
| Autor, normal | `0d1a580a2e5376e299690a78d25d2a5567b2dd7219808cd69ab5846559a0375c` |
| Autor, mutación | `80760f8e34748bf7c8168184af54c6697c2d76642054c50e48a63ae0b56ffd3f` |
| Revisor, normal | `2674ada4a5dfec5e85b096117f77b4681eaccd80b09bc4115b79476b6df882c4` |
| Revisor, mutación | `6aa02f90418c4266770066481bb2bc4a8b6ee727bff5e8755d81b52d9a3919a5` |

Ejecuté el mismo esquema, con y sin `--self-test` y en ambos modos de Python, para `research/packets/incidencias_altas/verificar.py`, `research/reviews/lectura_incidencias/control.py`, `research/packets/cinco_primos/verificar.py` y `research/reviews/lectura_grupos/control.py`. Se reprodujeron los positivos ordinarios y los negativos de pendiente, factor doble, varianza y multiplicidad. Las ocho huellas de salida coinciden con las de los dictámenes respectivos en B-218 §9 y B-232 §7. No usé el recorrido extenso de B-218.

```sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/listas_dobles --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_dobles --allow-no-receipt --strict-warnings
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_dobles/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_dobles/control.py
python3 tools/check_public.py
```

Ambas comprobaciones de paquete dieron `PASS`, cero errores y cero avisos. El recibo de autor coincidió y el control del revisor se hizo sin recibo. `git diff --check` terminó con código 0. Para los dos archivos nuevos, `--no-index --check` contra `/dev/null` devolvió 1 por la diferencia, sin diagnósticos. El control público de la copia dio `Control local OK` con 2305 archivos, 436 módulos, 236 lemas y objetivos, 99 investigaciones y 5 reservas. En los cotejos con `main` en `e3185e7e8f7abae14e83b37783eaa5243cb3858a`, versiones 73/11/124, y en `ffce79974d67c56d9e9e7dd274b0ce2966d4a310`, versiones 75/11/124, coinciden las fichas, los relevos y las fuentes contrastadas en §9. Los avances de estado relativos a B-240 y B-237 son independientes de esta prueba. No hay remoto configurado.

## 10. Alcance y siguiente ensayo

La selección da $\gg PNs n^{-52\beta}=n^{4u-52\beta+o(1)}$ parejas distintas de productos a lo largo de un intervalo, incluso contando únicamente las comparaciones de raíces. La novedad es conservar las otras tres comparaciones sin colisión en la misma selección y exigir las seis alturas y las seis intersecciones de etiquetas reducidas al primo $r$. Bajo $W_S\le n^{1-\delta+o(1)}$, se puede exigir $n^{4u-o(1)}$ tomando primero pérdidas fijas decrecientes y aumentando los umbrales de $n$ hasta absorber las constantes y hacer despreciables las excepciones. El máximo trivial $\binom N2=n^{4u+o(1)}$ sigue siendo compatible.

El criterio de la línea 394 respeta el orden de los cuantificadores. Una fracción fija positiva de traslaciones contendría al menos una buena para $n$ grande, y en esa traslación se puede consultar el intervalo que dé la obstrucción. Incluso si el intervalo depende de las listas, se eligieron antes. La garantía de parejas supera $n^{4u-53\beta}$ porque $n^\beta/(\log n)^3$ tiende a infinito. El criterio requiere una cota que afecte a **toda** selección admisible en el intervalo obstructivo.

**Primer ensayo pendiente.** Fijar $\Theta=[0,\lfloor P\rfloor)\cap\mathbb Z$. Para cada pareja no ordenada de filas raíz $\{e,g\}$ tomar la unión $\mathcal T_{e,g}$ de ventanas **enteras** en $\tau$. Para formarla se recorren los terceros comunes $r$, las dos filas compañeras $f,h$ y $0\le t<K$ de modo que las cuatro marcas originales cumplan (6), los residuos internos y cruzados, la celda común, las separaciones de productos, las seis intersecciones de etiquetas reducidas a $\{r\}$ y la proyección de raíces en alguna dirección del intervalo. Con $y_i$ el sitio original de la fila $i$ y $r$, cada ventana posible es
$$
 [0,\lfloor n/4\rfloor]\cap\mathbb Z\ \cap
 \bigcap_{i\in\{e,f,g,h\}}
 [tM_i+1-y_i,(t+1)M_i-y_i].
$$
En esa ventana $\Delta z^\tau=\Delta y-t\Delta M$ para cada comparación. Se comprueban así las seis alturas de una vez. Se puede omitir el filtro de multiplicidad para ampliar la unión en este ensayo. Por la unicidad de las parejas de raíces **en toda la selección**, (2) exigiría
$$
 \sum_{\{e,g\}}|\mathcal T_{e,g}|\gg n PNs n^{-52\beta}.
$$
Probar un tope uniforme $O(n^{1+4u-53\beta})$ para esa suma lo contradiría. El primer obstáculo es acotar la disponibilidad simultánea de los dos compañeros al intersectar las cuatro ventanas. Sumar cada presentación con multiplicidad olvida la ventaja de tomar la unión. En el último ensayo de §9 hay solapamiento para una pareja de raíces fija al variar el tercero. Esto impide presuponer disjunción por las identidades de alineación y altura, sin decidir el orden de magnitud asintótico. El paso $rs'$ de (15) ya no está disponible en los sitios supervivientes. Este criterio queda abierto.

Si el corte del problema 688 es $c\le u$, el exceso total domina $W_S$ para todo $n$ grande, por inclusión de las bandas y monotonía del exceso. Una obstrucción como la anterior daría $W>n^{1-\delta+\beta}$ en ese dominio. Incluso esa escala es $o(n/\log n)$ para los parámetros fijos. B-239 aporta una condición necesaria, mantiene la potencia incondicional anterior y no mejora aquí la separación de B-228 ni la cota general $1/e$. Las dos preguntas originales siguen abiertas. El dictamen es de prueba escrita con cálculos finitos independientes. No se ejecutó Lean, no se cambió ninguna fuente revisada y la integración y cualquier decisión de estado corresponden al orquestador.
