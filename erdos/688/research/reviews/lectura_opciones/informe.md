# B-284 · Revisión de la ley por opción y del segundo momento por centro

Codex, revisión matemática escrita de `lectura_opciones`, lote 160, 27 de diciembre de 2026 UTC. Base `650b9db686ab94cd97c427d58885f6f6481b9c38`, copia `62ddcf26bb59fe2fa2c06f65b8150e3805c3f7f6` en `r20/lectura_opciones`, versiones **104/13/206**. Clave `d20d9e9db8bfeeb7d769bbfc7a84a66d7226633bcb53c2ebbc185c7d14d47ca6`. Reviso el [informe de Codex, producción ley_opciones](../../packets/ley_opciones/informe.md), lote 151, versiones 100/13/197, SHA-256 `a695e37bdb3eb301a7b27312f73089dabc72649e436a97c2300c9a67ecd48030`.

**Dictamen favorable para (1)–(23) con las precisiones siguientes.** No encontré un paso inválido en las demostraciones. Son condiciones necesarias y exclusiones restringidas. La mejora estricta de $1/e$ queda abierta.

| Paso | Alcance que verifico |
|---|---|
| (5) | El error es uniforme para el ínfimo sobre leyes y borrados previos. Queda una distancia cuadrática positiva o nula. Que esa distancia pueda hacerse $o(\sigma^2)$ sería otra afirmación. |
| (7)–(11) | Con los borrados dados se elige una ley para todas las consultas. La mezcla de (8) conserva una cota **inferior** relativa por opción. La uniforme sola sirve bajo (9), en especial para listas unitarias. |
| (12)–(15) | Para cada $j$ hay una palabra común. La excepción en $q$ precede a la opción $z$. La de $p$ puede depender de ambas. Se suprime el propio $q$ al contar compañeros. La prueba trabaja con umbrales de grado y luego resta dos recuentos. |
| (16)–(23) | La desviación se mide primero por centro. En (17) se maximiza en los intervalos dentro de cada consulta, con la matriz de coeficientes común a todas. En (20)–(23) se paga la cobertura por centros o por parejas de centro y matriz. La altura es menor que la de [B-280 (20)](../../packets/ofertas_reales/informe.md). |
| Ensayo final de §5 | Para «exactamente un compañero» hay que mantener sus borrados $E_{r y_r}$. Al reponer sus sitios se puede exigir automáticamente «al menos uno». No se ha intercambiado el orden de las excepciones. |

El [control independiente](control.py) aporta casos finitos. El anexo A desarrolla tres observaciones nuevas, separadas de este dictamen y pendientes de revisión propia. Permiten anticipar la elección de la ley a los borrados y fijar el tamaño de un subconjunto de sitios dobles conservando la cuota por opción. Con una ley de precio óptimo sin mezcla se obtiene además la cuota por niveles (B) y el mínimo agregado (C) sobre todo $G$.

## 1. Pregunta, hipótesis y transferencia

Intenté romper primero (5) con una ley en el borde del símplex y con borrados que conociesen la ley. Después examiné la posibilidad de que una elección diferente por cada opción estuviera oculta en (13), y de que el coste en (17) omitiera un factor del denominador del centro. El criterio de cierre fue localizar un fallo con testigo o reconstruir cada paso, incluido el enlace al #688, y distinguir las extensiones que necesitan prueba adicional.

Sea $I=\{1,\ldots,n\}$, $\ell=\log n$, $\mathbb E f=n^{-1}\sum_I f$. Los exponentes decimales son exactos. Uso todos los primos de las bandas
$$
 S=(n^{0.368},n^{0.369}],\qquad P=(n^{0.4992},n^{0.4998}],
 \qquad Q=(n^a,n^b],\qquad (a,b)=(0.501,0.502).
$$
Para cada familia $C$ escribo $s_C=\sum_{p\in C}1/p$, $C_p=I\cap(a_p+p\mathbb Z)$ con una sola clase por primo, $D_C=\sum_{p\in C}1_{C_p}$, $U_C=1_{D_C>0}$ y $w_C=\mathbb E(D_C-U_C)$. Fijo las clases de $P,S$. Para $q\in Q$ y $1\le z\le q$ tomo $X_{qz}=I\cap(z+q\mathbb Z)$, con $q$ para cero, $K_q=n/q$ y $T_q f(z)=K_q^{-1}\sum_{x\in X_{qz}} f(x)$. En particular $1/(q K_q)=1/n$ exactamente, incluso si $q\nmid n$.

Las masas en $(n^u,n^v]$ para $0<u<v$ fijos son $\log(v/u)+O(1/\ell)$. En efecto, los primos de $(m,2m]$ dividen $\binom{2m}m\le4^m$. Sumando en potencias de dos da $\sum_{p\le t}\log p\ll t$, y separando en $\sqrt t$ resulta $\pi(t)\ll t/\log t$. En la factorización de $\log(\lfloor t\rfloor!)=t\log t+O(t)$ el redondeo de $t/p$ cuesta $O(t)$ y las potencias superiores cuestan a lo sumo $t\sum_{m\ge2}\log m/(m(m-1))=O(t)$. Así $\sum_{p\le t}(\log p)/p=\log t+O(1)$ y se concluye por Abel.

Para (5)–(15) se supone $\rho\to0$, $\rho\ge\ell^{-1/100}$, $w_{P\cup S}=o(\rho^{10})$. Se usan las listas completas de (1). Se exige $T_q U_P(z)\le\rho$ para $\mathcal A_q$ y además $T_q U_S(z)\le\rho^{10}$ para $\mathcal B_q$. En $M(x)$ se cuentan todos los $q\in Q$ con $x\bmod q\in\mathcal A_q$. Se exige $s_G=s-o(1)$ para $G=\{q:\mathcal B_q\ne\varnothing\}$ y $s=s_Q$. La variante con $S$ sola requiere $w_S=o(\rho^{10})$, las dos listas iguales a la de la prueba de $S$ y recalcular $M,G$ y el prefijo.

En cualquier intervalo $(n^a,n^{a+\theta}]$ con $0<\theta<b-a$ fijo queda masa separada de cero de $G$. El prefijo creciente $F$ hasta $\sigma=\sqrt{\rho s}$ satisface
$$
 \sigma\le s_F\le\sigma+n^{-a},\qquad n^a s_F\le |F|\le\max F=n^{a+o(1)} .
$$
En particular $|F|=n^{a+o(1)}$. Las pruebas de las listas preceden a la elección de $H\subset I$, $|H|\le n^{0.880}$, y de $E_{qz}\subset X_{qz}$, $|E_{qz}|\le n^{-0.061}K_q$. Con $I_{qz}=1_{X_{qz}\setminus E_{qz}}$ se fijan las probabilidades $\pi_{qz}$ de suma uno en cada $\mathcal B_q$ del prefijo. Pongo $Z_q=\sum_z\pi_{qz}I_{qz}$ y $Z=\sum_{q\in F}Z_q$. Se tiene $Z_q\le1$ por disjunción y $Z\le M$. Las clases se sortean independientemente por primo y la inclusión de cada etiqueta usa otra moneda independiente. Escribo $L=n^{0.064}$, $\alpha=n^{-0.249}$, $\gamma=\alpha\sigma$, $D=D_S$, $U=U_S$, $d=\rho^{-9}$,
$$
 B=\{x\notin H:M\le L,\ D\ge d\},\quad W=B\cap\{Z\ge d\},
 \qquad g_0=1_B(D-U)/s_S .
$$

**Implicación para el #688.** En una sucesión con $w=w_{P\cup S\cup Q}\to0$ tomo $\rho=\max(w^{1/11},\ell^{-1/100})$. Se cumple $w\le\rho^{11}$. Para $C=S,P$ se tiene punto a punto $D_Q U_C\le(D_{P\cup S\cup Q}-1)_+$. Por Markov la masa de altas cuyas clases originales faltan en (1) es $\le w/\rho+w/\rho^{10}=o(1)$. Así se cumplen también las hipótesis inferiores. Vale la deducción análoga para $S,Q$. En el corte $c_n\to1/e$ con $o(n)$ huecos la capacidad es $(1+o(1))n$ por la misma suma parcial y $O(\pi(n))$ de redondeos. El exceso es $o(n)$ y las tres bandas están incluidas eventualmente.

Excluir toda sucesión con $w\to0$ daría por extracción $w\ge\eta>0$ uniformemente para $n$ grande. En $\tau=\exp(-1-\eta/2)<1/e<0.368$ estarían las mismas bandas dentro de $n^\tau<p\le n$. El exceso total dominaría a $\eta n$, con $(1+\eta/2+o(1))n$ incidencias. Quedarían al menos $(\eta/2-o(1))n$ huecos. La monotonía daría $\limsup\varepsilon_n\le\tau$ sin exigir que el supremo se alcance. Falta la exclusión uniforme.

## 2. Reconstrucción de las entradas de (3)–(6)

### 2.1. Ternas truncadas

El único lema de paquetes usado sin prueba en el informe es [B-253 (1)](../../packets/copias_filas/informe.md), con su [alcance](../../packets/copias_filas/alcance.md) y [revisión](../lectura_copias/informe.md). Rehice el argumento para $m$ primos en $(R_1,2R_1]$, $R_1\ge2$, $n<R_1^3$, una clase por primo, grado local $d_x$, $k=\lceil n/R_1^2\rceil$, $b_1=\sqrt{mk}$. Se usa
$$
 \sum_{x\in I}d_x(d_x-1)\min((d_x-2)_+,2k)\le24m^2b_1 .
$$
Se permite cualquier $m$, sin requerir $m\le k^2$.

Cada pareja no ordenada tiene producto único $M_1$ y representante común $z\in[1,M_1]$. En cada visita $z+tM_1\in I$, $0\le t<k$, se marcan tantos otros primos como indica el mínimo. Un tercero $r$ no se repite en esa fila pues el producto triple es $>n$. El lado izquierdo duplica las marcas. El tope $m^3$ basta para $m=0$, $k\ge m$ o $b_1<5$. En lo restante $k<b_1<m\le R_1$, por la separación de impares.

1. De cada fila con más de $23b_1$ marcas se toman las $k$ copias $(M_1,z+jM_1)$, $0\le j<k$, de altura $\le R_1^5$. Para $r$ una copia marcada cae en $Y=a_r-(t-j)X\bmod r$. Hay $2k-1$ índices posibles. Con $l=\lfloor b_1/5\rfloor$ y $J=\binom{l+2}2$, un menor no nulo de orden $J$ de la evaluación en grado $\le l$ tendría módulo $\le R_1^{(5l+4)J}$ por expansión, pues $J\le R_1^4$. Si $v_r$ filas del menor llevan la marca $r$, el defecto de rango módulo $r$ es al menos $v_r-(2k-1)(l+1)$ restringiendo a las rectas. Restar combinaciones enteras de una base modular da un factor $r$ por unidad de defecto. La suma de los defectos dividida por $J$ supera $23b_1-4b_1^2/(l+2)>3b_1>5l+4$. Hay pues una relación $G_1\ne0$ de grado $\le l$ en todas las copias.
2. Con $T^j h(X,Y)=h(X,Y+jX)$ las bases anulan los $T^jG_1$. Salvo $l^2$ bases, anulan su máximo común divisor. Al dividir por él se puede combinar racionalmente los cocientes para obtener un polinomio coprimo con el primero, evitando un subespacio propio por cada factor irreducible. Dos polinomios coprimos de grados positivos $a',b'$ comparten a lo sumo $a'b'$ puntos racionales. Sobre cualquier selección finita de puntos, $X'=X+cY$ separa abscisas y hace constantes no nulos los dos coeficientes líderes en $Y$, evitando finitos enteros $c$. Gauss y la coprimalidad hacen no nulo el determinante de Sylvester. Se anula en las abscisas y su grado es $\le 2a'b'+\binom{a'}2+\binom{b'}2-\binom{a'+b'}2=a'b'$, sumando los grados por columnas como en [B-241 §3.1](../../packets/curvatura/informe.md). Un cociente constante no nulo excluye directamente esas excepciones. Los factores verticales cuestan hasta $l$ bases más.
3. En cada órbita de factores no verticales de $G_1$ bajo $T$ salvo escalares, el coeficiente líder en $Y$ y el siguiente excluyen períodos no nulos. Para un factor $T^b h$ **del máximo común divisor** se encuentran los $k$ índices $b-k+1,\ldots,b$ en $G_1$. Basta guardar por órbita la clase módulo $k$ menos ocupada por factores distintos. Su producto conjunto tiene grado $d'\le l/k$ y se anula en una copia por fila superviviente, la de $j=b-c$ para el índice guardado $c$ de ese bloque. Si hay filas, $d'\ge1$.
4. En grado $2d'$, con $J'=\binom{2d'+2}2$, los múltiplos de la relación anterior dan rango $m'$ con $m'/(J'-m')\le3d'/(d'+2)<3$. Los coeficientes enteros de cero a $N'=\lfloor R_1^{48d'}\rfloor$ dan a lo sumo $((N'+1)R_1^{16d'})^{m'}<(N'+1)^{J'}$ imágenes en las filas independientes, pues $3J'\le18R_1\le R_1^6$. La diferencia de dos entradas con igual imagen da una relación entera no nula de altura $\le N'$ y grado $1\le D'\le2d'$ sobre las copias seleccionadas.
5. Su forma principal en $(1,-u)$ es un polinomio no nulo en $u$ y sus valores para $|u|<k$ son de módulo $\le R_1^{52d'}$. Los ceros enteros cuestan a lo sumo $2d'\cdot2k$ marcas por fila y los divisores primos de los otros valores $52d'(2k-1)$. El total es $\le108l<23b_1$. En cada otra etiqueta $(r,u)$ la restricción a la recta tiene $\le2d'$ raíces módulo $r$. Cada raíz contiene a lo sumo $m/2$ parejas pues un extremo determina al otro en un intervalo de longitud $R_1<r$. Con una sola copia por fila estas marcas cuestan en total $\le2m^2l$. Las filas apartadas cuestan $\le(l^2+l)m\le2m^2b_1/25$. Sumando $23b_1\binom m2$ para las demás cuentas se llega a $\le11.98m^2b_1$ marcas, suficiente al duplicar.

### 2.2. Criba, masas y recortes

En (3) se traslada el intervalo de índices a $[1,N]$. Para la suma trigonométrica $f$, acoto $|f|^2$ en cada frecuencia por su media en el arco centrado de longitud $\Delta$ más $\int 2|ff'|$ en él. Los interiores son disjuntos y la suma de las integrales es $\le4\pi N\sum|c_j|^2$ por Parseval y Cauchy. Sale la constante cuadrática $\Delta^{-1}+13N$, también para la adjunta por dualidad.

La intersección de clases distintas de módulos primos $p,r$ tiene $n/(pr)+O(1)$ sitios. Así $T_q D=s_S+O(|S|/K_q)$ en cada opción, y
$$
 \mathbb E D_C(D_C-1)=s_C^2+O(|C|^2/n+\sum_{p\in C}p^{-2})
$$
para $C\subset P$ o $C\subset S$. En particular $\mathbb E U_P\ge s_P-s_P^2+o(1)$ queda separada de cero. Para una elección alta parcial de grado $Y$, la diagonal es $O(1)$ y las parejas distintas dan $\le |Q|^2/n$ por $qr>n$. De aquí $\mathbb E Y^2\ll n^{0.004}$ aun tras borrar o mezclar, por convexidad.

En cada módulo, Parseval en $z$ da para $T_q f-\mathbb E f$ la suma de cuadrados de las frecuencias $h/q$, $1\le h<q$, con los coeficientes normalizados por $n$. Están separadas en el círculo por $n^{-2b}$. La aplicación de (3) a $U_P$, dividiendo por $n^2$, da $v_0=\sum_q|\mathcal A_q|/q\ll n^{0.004}$ pues la desviación en cada opción supera una constante. En $M-v_0$ la suma de cuadrados de los coeficientes es $\le v_0$ por el Parseval de las listas. La adjunta de (3) da $\mathbb E|M-v_0|^2\le(n^{0.004}+13)v_0$. Así $\mathbb EM^2\ll n^{0.008}$ y $|\{M>L\}|\ll n^{0.880}$. Con $S$ sola sirve $U_S$ en vez de $U_P$.

Divido $S$ en intervalos diádicos desde $n^{0.368}$, con el último recortado. En cada uno $k\ge n^{0.262}$ y la cota del §2.1 es $O(n^{1/2}R_1^{3/2})\ll n^{1.0535}$. Para $D_*=D1_{D\le n^{0.0576}}$ el cubo de cada grado local bajo el corte se controla con el sumando truncado y el grado, salvo una constante. El cubo de una suma de $O(\ell)$ términos cuesta $O(\ell^2)$ veces la suma de cubos. Si $D>n^{0.0576}$ algún grado local es $\gg D/\ell$ y su término truncado es $\gg D^2n^{0.0576}/\ell^3$. Por tanto
$$
 \mathbb E D_*^3\le n^{0.0535+o(1)},\qquad
 \mathbb E(D-D_*)^2\le n^{-0.0041+o(1)} .
$$
Cauchy da para $\mathbb E(D-D_*)Y$ exponente $-1/20000+o(1)$. En $H\cup\{M>L\}$ los exponentes para $\mathbb E D_*Y$ y $\mathbb E D_*^2$ son respectivamente $-1/6000+o(1)$ y $-0.013/3+o(1)$ por Hölder de órdenes $3,2,6$ y $3/2,3$. El coste local normalizado de $D_*$ es $\le n^{0.0576-0.061}$. Son ahorros de potencia, pequeños frente a cualquier potencia fija de $\rho$. Al sumar máximos con los pesos $1/q$ basta escoger una opción maximizante por primo y usar el mismo control para ese $Y$.

## 3. Qué excluye la minimización

La identidad $(D-U)^2=D(D-1)-(D-U)$, (4) y $w_S\le w_{P\cup S}$ dan la norma del perfil. En $D<d$ se pierde $\le d w_S=o(\rho)$, y en $H\cup\{M>L\}$ se aplica §2.2. Así $\mathbb Eg_0^2=1+o(1)$. Además $\mathbb E U Z\le\rho^{10}s_F$ y quitar $D<d$ de la media de $DZ$ cuesta $\le d\,\mathbb E U Z\le\rho s_F$. La media de $D$ contra las filas antes de recortar era $(s_S+O(n^{-0.129}))s_F$ por (4). Del coste de los cortes de §2.2 resulta $\mathbb E g_0 Z=(1+o(1))\sigma$.

Si $A_W=1_W\sum_{q\ne r} Z_q Z_r$ con parejas **ordenadas**, la diferencia exacta es
$$
\begin{aligned}
\mathbb E A_W-\sigma^2-\mathbb E(1_B Z-\sigma g_0)^2
 &= 2\sigma(\mathbb E g_0 Z-\sigma)-\sigma^2(\mathbb E g_0^2-1)\\
 &\quad-\mathbb E1_{B\setminus W}Z^2-\mathbb E1_W\sum_q Z_q^2 .
\end{aligned}
$$
El penúltimo término en módulo es $\le d\,\mathbb E U Z\le\rho s_F=o(\sigma^2)$. El último es $\le\mathbb E U Z$ porque cada $Z_q$ está en $[0,1]$ y $W\subset\{U=1\}$. Esto prueba (5). Los errores sirven para **toda** ley y toda elección permitida de $H,E$ en la misma instancia. Por tanto también sirven para el ínfimo con $H,E$ elegidos en función de la ley. Igualar la cuota hasta $o(\sigma^2)$ equivale a distancia $o(\sigma)$ en norma. No se prueba que se pueda igualar. El perfil depende de $H$ y, al cambiar $H$, su diferencia de norma es $o(1)$ por el mismo recorte.

Para el coste auxiliar $\mathbb E1_B Z^2$ con $H,E$ fijos la derivada de mover probabilidad de $z$ a $z'$ en $q$ es $2/q$ veces la diferencia de los valores $T_q(1_B I_{qz} Z)(z)$, destino menos origen. El mínimo se alcanza por continuidad, la condición sobre el soporte es necesaria en todas las direcciones admisibles y basta por convexidad. El argumento para $A_W$ se obtiene de la identidad, sin derivar el indicador del corte móvil.

Esto precisa el ensayo pendiente de la [revisión de B-280, §8](../lectura_ofertas/informe.md). Una cota superior independiente que forzase un déficit fijo en (1d) bajo las hipótesis sería una contradicción útil. El mero hecho de optimizar entre las leyes disponibles no produce tal déficit. La minoración de B-280 (1d) usa menos que la identificación de la norma en (5).

Para la muestra con inclusión $\alpha$ las parejas no ordenadas en $W$ tienen media $m=\alpha^2 n\,\mathbb E A_W/2\ge(1-o(1))n\gamma^2/2$. Cada pareja cuenta a lo sumo uno. Dos parejas sin etiqueta común son independientes y dos distintas con etiqueta común requieren tres inclusiones. La varianza es $\le m+O((\alpha|F|)^3)=o(m^2)$ por $0.756<1.004$. Condicionadas las dos filas, la probabilidad de otra en su cruce es $\le\alpha L=o(1)$. Chebyshev para las parejas y Markov para las que tienen terceros dan $(1+o(1))m$ sitios distintos de grado dos con probabilidad $1-o(1)$. El cardinal de la palabra tiene varianza $\le\alpha|F|$ y la masa $\le n^{-a}\alpha s_F$ de varianza. Ambos concentran relativamente en sus medias. Aquí no se usa el paso adicional de B-280 (1b) sobre prohibiciones de parejas posteriores al sorteo.

## 4. Precio exacto y coste de los peores residuos

Sean $R\to\infty$, $R\le\rho^{-1/5}$, $c=\rho^{-10}/R\ge d$, $V=B\cap\{c\le D\le n^{0.0576}\}$, $g=1_V(D-U)/s_S$. Interseco $V$ con la unión de las filas $I_{qz}$ de **todas** las opciones del prefijo para formar $V_0$. Se incluyen ahí incluso las opciones de probabilidad cero. Si $I_{qz}=1$ dentro de $V$, ya se está en $V_0$. Descartar $D<c$ cuesta $\le c\rho^{10}K_q=K_q/R$ en cada opción. Sumando con los demás términos de §2.2 se obtiene
$$
\sum_{q\in F}\frac1q\max_{z\in\mathcal B_q}
 T_q\big(D(1-I_{qz}1_{V_0})\big)(z)=o(\sigma).
$$
Este es (6), uniforme también en los borrados simultáneos de las opciones.

En (7) la suma de máximos tiene coste al menos $h=\mathbb E1_{V_0}g^2\le1+o(1)$ porque cada máximo domina la media con la propia ley, y la suma de esas medias ponderadas por $1/q$ es exactamente $h$. Los cocientes se toman cero fuera de $V_0$ y se exige $Z>0$ en $V_0$. Para ver que se alcanza, la uniforme da valor finito a $\mathbb E1_{V_0}g^2\log Z$. Esta función es cóncava y semicontinua superiormente en el producto compacto de símplices, con valor $-\infty$ en la frontera donde se anula la carga en algún sitio de $V_0$, ya que $g>0$ allí. En cualquier máximo finito la derivada al pasar masa entre dos opciones es la diferencia entre precios $T_q(I_{qz}g^2/Z)(z)$ dividida por $q$. Al salir de una opción de probabilidad positiva la diferencia es $\le0$, de modo que el soporte alcanza el máximo por primo. Se da igualdad en la primera comparación. Si $V_0$ es vacío ambos funcionales son cero.

La mezcla (8) da $Z\ge R^{-1/2}Z^*$ y $\mathcal P(Z)\le R^{1/2}h=o(R)$. Tiene distancia de variación total por primo $\le R^{-1/2}$ respecto de la uniforme y cada probabilidad es $\ge(1-R^{-1/2})/m_q$ para $m_q=|\mathcal B_q|$. No se deduce una cota superior relativa $1+o(1)$ para opciones de listas largas. Para la uniforme, mayorando el máximo por la suma y poniendo $b_q=\sum_z I_{qz}\in\{0,1\}$, verifico (9) con el cociente **dentro** de la media,
$$
 \mathcal P(Z^{\rm u})\le
 \mathbb E\left[1_{V_0}g^2\frac{\sum_q b_q}{\sum_q b_q/m_q}\right].
$$
Es cero por convención fuera de $V_0$. En el sitio la razón no excede $\max m_q$ ni $2\sum_i N_i/\sum_i 2^{-i}N_i$ contando los cardinales incidentes en $[2^i,2^{i+1})$. Así sirve $\max m_q=o(\rho^{-1/5})$ con $R=\rho^{-1/5}$. Para una sola opción por primo el precio es $h$.

En $W'=V_0\cap\{Z\ge\sigma g/R\}$ se tiene $Z\gg\rho^{-9.5}/R^2\gg\rho^{-9.1}$ y $Z-Z_q\ge d$ para todo $q$ eventualmente. Esto justifica $W'\subset W$. En el resto de $V_0$ vale $D\le2s_Sg\le2s_S\sigma g^2/(RZ)$. El coste agregado adicional de pasar de $V_0$ a $W'$ es $\le 2s_S\sigma\mathcal P(Z)/R=o(\sigma)$. Es (11). La demostración del autor selecciona la ley **tras** fijar los borrados. En el anexo A.1 doy una variante del peso que permite invertir esas dos elecciones.

## 5. Excepciones, dependencia y cuotas

Sea $\epsilon_n>0$ decreciente a cero que mayore el coste en (11) dividido por $\sigma$. Salvo masa $\le\sqrt{\epsilon_n}\,\sigma$ de primos $q$, el coste normalizado es $\le\sqrt{\epsilon_n}$ en cada $z$ de su lista. En tal fila faltan a lo sumo $\sqrt{\epsilon_n} K_q$ incidencias de $D$. Si faltan $e_p$ de la clase $C_p$, la suma de $e_p/(K_q/p)$ con pesos $1/p$ es $\le\sqrt{\epsilon_n}$. Fuera de masa $\le\epsilon_n^{1/4}$ de $p$ queda entonces
$$
 |J_{pqz}|=\#\{x\in C_p\cap W':I_{qz}(x)=1\}
 =K_q/p+O(1)-e_p=(1+o(1))K_q/p.
$$
La escala mínima es $n^{0.129}$. El error es uniforme y las excepciones en $p$ son por consulta $(q,z)$. Intersectar todas sus partes buenas en $p$ podría perder toda la masa.

Escribo $t=n/(n^{0.369}\max F)=n^{0.130+o(1)}$ y $\beta_j=t^{-1/j}\ell^2$. Para $j=1,2$ por separado procedo como en §3 con inclusión $\beta_j$. Las medias de masa y cardinal son $\sim\beta_j\sigma$ y $\beta_j |F|$, con exponentes del cardinal $0.371$ y $0.436$. Las varianzas de §3 dan errores relativos $o(1)$ en probabilidad. Para cada sitio de $J_{pqz}$, al omitir $q$ las probabilidades de los compañeros independientes son $u_r=\beta_j Z_r(x)$ con suma $v$ entre $\beta_j d$ y $\beta_j L\le n^{-0.001+o(1)}$, y $\max u_r\le v/d$. La suma de los productos sobre subconjuntos de tamaño $j$ es $v$ o $(v^2-\sum u_r^2)/2$. Acota la probabilidad de grado $\ge j$ por arriba y, multiplicada por $1-v$, la de grado exacto $j$ por abajo. Para $j+1$ la cota superior de unión es $v^{j+1}/(j+1)!$. Esto prueba (14).

En una sola consulta, cada $r\ne q$ aporta a lo sumo un uno en todo el vector de sitios, ya que $rq>n$. Para funciones crecientes de grupos disjuntos, al restar a cada una su valor en el cero, quedan incrementos no negativos cuyo producto se anula. Su covarianza es no positiva. Al concatenar dos familias independientes con esta propiedad se condiciona en la primera y se aplica la propiedad en la segunda. Las dos esperanzas condicionales siguen siendo crecientes en grupos disjuntos de la primera, lo que prueba la propiedad conjunta. También se conserva por funciones crecientes en bloques disjuntos, por composición. Para funciones decrecientes se usa el cambio de signo. Esto vale para los indicadores de **umbral** por sitio, incluso cuando una clase elegida al azar puede visitar distintos sitios según el resultado. Para grado exacto la propiedad puede fallar, como comprueba §8.

Si $N_i$ cuenta sitios de grado $\ge i$ y $\mu_i$ es su esperanza de sorteo, por inducción con exponenciales del mismo signo en el parámetro,
$$
 \mathbb E_{\rm sorteo}\exp(uN_i)\le\exp((e^u-1)\mu_i),\qquad u\in\mathbb R.
$$
En (13) vale $\mu_j\gg\ell^{2j}$ y $\mu_{j+1}\ll\beta_j L\mu_j$. Para $\epsilon=\ell^{-1/4}$ dan $u=-\epsilon$ y $u=1$ probabilidades de fallo $\le e^{-\epsilon^2\mu_j/2}$ y $\le e^{-\epsilon\mu_j/2}$ para $N_j\ge(1-\epsilon)\mu_j$ y $N_{j+1}\le\epsilon\mu_j$, respectivamente. Se ha usado $e^{-\epsilon}\le1-\epsilon+\epsilon^2/2$. La unión sobre un número polinómico de triples cuesta $o(1)$. Restando, se obtiene la cuota $(1-o(1))(\beta_j d)^j n/(j!pq)$ de **exactamente** $j$ con la misma palabra para todos los triples buenos. El suceso permite consultar $q\in T$ omitiendo su propia etiqueta. No se requiere una única palabra de ambas longitudes.

Con probabilidad de inclusión $\alpha$ se usa en cambio la fila entera de (11). Sobre $W'$ vale $g^2\ge(1-o(1))cD/s_S^2$ y $Z-Z_q\ge(1-o(1))\sigma g/R$. Así, en cada opción de cada $q$ bueno,
$$
 \sum_{W'} I_{qz}g^2\ge(1-o(1))K_q c/s_S,\qquad
 \mu_2\ge(1-o(1))\frac{\alpha^2 K_q\sigma^2 c}{2R^2 s_S}.
$$
Aquí $\alpha^2K_q\ge n^{0.001-o(1)}$ y $\sigma^2 c/R^2=s\rho^{-9}/R^3\to\infty$. El mismo argumento de umbrales y unión prueba (15) junto con la conclusión global de §3. La escala $\alpha^2 n/(pq)$ por progresión puede tender a cero. Si $q\in T$ y la consulta coincide con su clase activa, dos compañeros dan grado total tres. Para $q\notin T$ dan grado total dos.

En [B-280 (1h)](../../packets/ofertas_reales/informe.md) se consulta casi todo $G$ tras cambiar de familia de compañeros a $F_*$ y aplicar monedas de sitio para un subconjunto $V_T$ de tamaño asintótico. La garantía allí precede a las prohibiciones posteriores. En (15) se conserva $F$ con el precio de §4 y se consultan todos los dobles pertinentes de la fila. El paso a un subconjunto requiere otro argumento. Lo doy en el anexo A.2.

## 6. Segundo momento, altura y coste por centro

Para estos pasos no se presupone que $G$ tenga casi toda la masa. Fijo $0.4992<v\le0.4998$, $P'=(n^{0.4992},n^v]\cap P$, $0\le\xi<1-2v$ y $C_0$ fijo. El centro es $-A/B_0$ en términos reducidos, $B_0>0$, $\max(|A|,nB_0)\le C_0 n^{1+\xi}$. Así $B_0<p,q$ eventualmente. Sean $P_A=\{p\in P':B_0a_p+A\equiv0\bmod p\}$, $P^-=P'\setminus P_A$, $s^-=s_{P^-}$ y $z_A(q)=-A/B_0\bmod q$. Los enteros
$$
 J_q=\{j:A+B_0\le qj\le A+nB_0,\ qj\equiv A\bmod B_0\}
$$
corresponden biyectivamente a $x\in X_{q z_A(q)}$ por $qj=B_0x+A$, incluidos cocientes negativos y cero. Así $|J_q|=K_q+O(1)$. Para $p\in P^-$ se necesita $jq\equiv b_p=B_0a_p+A\ne0\bmod p$. Por $pq>n$ hay a lo sumo un sitio por $p$. El número con multiplicidad de estos impactos es $B_A(q)$.

### 6.1. Comprobación del máximo de (17)

La matriz real $|c_{pj}|\le1$ queda fijada para todas las consultas. Para cada $q$ tomo el máximo de
$$
 K_q^{-1}\left|\sum_{p\in P^-}\sum_{j\in J}
 c_{pj}\big(1_{jq\equiv b_p\bmod p}-1/p\big)\right|
$$
sobre uniones $J$ de hasta $m\ge1$ intervalos en el orden de $J_q$. Es $\Delta_m(q)$.

* En $(Q_1,2Q_1]\cap Q$ con $Q_1\ge n^a/2$ sea $K=n/Q_1$. Se cumple $K_q\asymp K$ y $K+2<\min P'$ por el margen $0.0002$. Todos los enteros posibles $j$ están en un intervalo de $O(n^\xi K)$ enteros. Al partirlo módulo $B_0$ cada $J_q$ es consecutivo en un solo orden. Los bloques diádicos alineados maximales contenidos en cada componente de $J$ son a lo sumo dos por escala, pues un tercer bloque de la misma escala obligaría a una fusión con un hermano. Se usan $O(m\ell)$ bloques de longitud en términos $\le K+2$. En **todos** los órdenes juntos, a escala fija, la suma de las longitudes de todos los bloques posibles sigue siendo $O(n^\xi K)$.
* Fijado un bloque $J_0$, para todo entero $Q_1<y\le2Q_1$ tomo la suma centrada de sus términos para $p$ omitiendo $p\mid j$. Los $j$ incluidos son distintos módulo $p$ por longitud y $p\nmid B_0$. También los $b_p/j$ son distintos. La función tiene período $p$, media nula y varianza por período $\le\sum_{j\in J_0}|c_{pj}|^2/p\le |J_0|/p$. Parseval y la adjunta de (3) en las frecuencias $h/p\ne0$ módulo uno, separadas por $n^{-2v}$, dan para la suma de cuadrados sobre $y$ de la suma en $p$ la cota $(n^{2v}+O(Q_1))|J_0|s^-$. Este es (18). No se exige que el bloque sea elegible para ese $y$.
* El coste omitido es $\le s^-/K_q$ en el máximo normalizado porque en **todo** $J_q$ hay a lo sumo un $j$ divisible por $p$ y ese término solo aporta $-c_{pj}/p$. Aplico Cauchy a los bloques de una unión maximizante en $q$ y extiendo la suma de cuadrados a todos los bloques y enteros altos, usando (18) y $O(\ell)$ escalas. Resulta
$$
 \sum_{q\in Q\cap(Q_1,2Q_1]}\frac{\Delta_m(q)^2}q
 \ll \frac{m\ell^2(n^{2v}+Q_1)n^\xi K}{Q_1K^2}+K^{-2}
 \ll m\ell^2 n^{-d_v},\qquad d_v=1-2v-\xi .
$$
En efecto $Q_1K=n$, $b<2v$ y $2(1-b)>d_v$. Se pagan $O(\ell)$ bloques altos. Así se obtiene (17), y (16) al tomar $m=1$, $c_{pj}=1$, $J=J_q$ y ajustar la media por $O(s^-/K_q)$. La estimación no usa $w_P$. La dependencia en $q$ permitida en el máximo corresponde a los intervalos. Si se eligiera una matriz nueva en cada consulta, (18) dejaría de proceder de una función periódica común.

### 6.2. De incidencias a opciones

Supongo ahora $w_P=o(1)$, $\rho\to0$. Fuera de $B_0x+A=0$ pueden concurrir a lo sumo dos primos de $P_A$, pues tres dividirían un entero no nulo de módulo $\le2 C_0 n^{1+\xi}$ y $3\cdot0.4992>1+\xi$. Allí el segundo factorial de $D_{P_A}$ está dominado por $2(D_P-U_P)$. El sitio excepcional cuesta $\le |P'|^2/n$. Por (4), con diagonal recíproca $O(n^{-0.4992})$,
$$
 s_{P_A}^2\le2w_P+O(n^{2v-1}),\qquad s^-\to\log(v/0.4992)>0 .
$$
Es (19), uniforme en centro a parámetros fijos.

La masa donde $B_A(q)/K_q<s^-/2$ cuesta $O(\ell^3 n^{-d_v})$ por (16). En cada otra fila aceptada por $\mathcal A_q$ se tiene $T_q(D_{P^-}-U_{P^-})(z_A(q))\ge s^-/2-\rho$, separado de cero. El posible sitio excepcional no aporta nada por definición de $P^-$. Fuera de él dos filas altas del mismo centro no se cruzan, pues exigirían $qr\mid B_0x+A$ y $2a>1+\xi$. Al sumar con $1/q$ el coste queda acotado por $w_P$, sin pérdida por multiplicidad. Esto prueba para $G_A=\{q:z_A(q)\in\mathcal A_q\}$ que
$$
 s_{G_A}\ll w_P+\ell^3 n^{-d_v}.
$$
También se verifica para cualquier prueba que lo restrinja a una sublista.

En (21), para distribuciones $\lambda_{qA}$ soportadas en las incidencias anteriores y $q\in F_0$, al intercambiar sumas se obtiene $s_{F_0}\le\sum_A(\sup_{q\in F_0}\lambda_{qA})s_{G_A}$. Si $F_0$ es vacío se toma coste cero. En los demás casos esos supremos cubren fraccionariamente cada primo. A la inversa, con pesos de cobertura $c_A$ basta normalizar los de los centros disponibles en cada $q$, con suma antes de normalizar $\ge1$. Esto da $\lambda_{qA}\le c_A$ y la igualdad de mínimos. Se agregan pesos para recuperar la probabilidad de una misma clase. Los centros siguen pagando individualmente en la cobertura. Para excluir $F$ se necesita $C(w_P+\ell^3 n^{-d_v})=o(\sigma)$, con $C$ el coste total. Para excluir masa fija basta $o(1)$.

Para (22) tomo $0<\delta<1$ fija y uso el complemento en $J_q$ de los hasta $m$ intervalos que suman $\le(1-\delta)K_q$ índices. Quedan hasta $m+1$ intervalos con esperanza $\ge(\delta-O(1/K_q))K_q s^-$. Si la cuenta real es cero o incluso $\le\delta K_q s^-/2$ **con multiplicidad**, la desviación normalizada es $\gg_\delta1$ por (19). El segundo momento limita su masa por centro a $O_\delta((m+1)\ell^3 n^{-d_v})$. En (23) una máscara $0\le c_{pj}\le1$ con media total $\ge\delta K_q$ y cuenta $\le\delta K_q/2$ da desviación $\ge\delta/2$ ya con la fila entera. Se obtiene coste $O_\delta(\ell^3 n^{-d_v})$ por **pareja** de centro y máscara. En ambos casos sirve la cobertura fraccionaria correspondiente. Con $\xi=0$ y $v=0.49921$ queda $d_v=0.00158>0.0015$, suficiente para $C(m+1)\le n^{0.0015}$ en (22) sin hipótesis de tasa en $w_P$.

### 6.3. Comparación de los límites

En la [revisión de B-280, §8](../lectura_ofertas/informe.md) la cota de primer momento se refiere a centros enteros $|A|\le2n^{1.004}$ por tramos consecutivos en el orden **numérico** dentro de clases módulo $t$. Con $t\le n^{0.0025}$, $J$ tramos, $tJ\le n^{0.010}$ y $m_0w_P=o(1)$ para $m_0$ centros, sobre masa $s-o(1)$ se rechaza al menos $s_P s-o(1)$. Aquí un centro fijo admite solo $o(1)$ de masa. Se admite orden libre en la asignación y centros racionales de la altura indicada. La restricción es $\xi<0.0004$ para $P$ entera o $\xi<0.0016$ eligiendo $v>0.4992$ fijo según $\xi$. El extremo de igualdad no da ahorro. La altura $2n^{1.004}$ queda fuera tanto del ahorro de (17) como de la disjunción de sitios usada en (20). En esa altura pueden pagar dos filas por sitio.

## 7. Listas unitarias, adelgazamiento y ensayo final de §5

Con una clase admisible por primo, $Z$ es entero y los $d$ compañeros o más de cada punto de (12) tienen etiquetas realmente forzadas. Un mismo compañero no puede visitar dos sitios de una fila. Hacen falta por lo menos $(1-o(1))d\,n/(pq)$ etiquetas distintas antes del sorteo **por triple bueno**. Este recuento no se suma gratuitamente en los distintos $p$, pues un sitio puede llevar varias etiquetas bajas.

Para el contraste con [B-280 (2), (14), §§5 y 7.1](../../packets/ofertas_reales/informe.md) basta usar las dos cotas citadas. En el patrón hay $R_0=\lceil2000\ell\rceil$ centros pequeños. Se omiten a lo sumo dos por congruencia con el especial y no hay tres congruentes, dando $m_q\ge(R_0-2)/2$. Cada centro pequeño aporta a lo sumo un primo alto por sitio y el especial hasta dos por la altura de $x+A_0$. De ahí $M\le R_0+2$. Con la uniforme $Z\le2(R_0+2)/(R_0-2)$ y $W$ queda vacío. Las cotas de multiplicidad están en el §5 de B-280, antes de los borrados del §6. Se usan como comparación de parámetros, sin trasladar la construcción a bandas plenas. Allí $s_{P_0}\sim\rho$, $s_{S_0}\sim\rho^{12}$ y $w_{P_0}\sim\rho^2/2$. La pérdida permitida $1/R$ en (6) excede la masa pequeña de $S_0$ y tampoco se cumple $w_{P_0}=o(\rho^{10})$.

En el último ensayo del autor, fijados $T$ y los borrados, formo $Y_{qz}$ en $X_{qz}$ por grado de compañeros igual a uno usando **los mismos** $I_{r y_r}$, $r\in T\setminus\{q\}$. Se pueden quitar $W'$ y el corte $I_{qz}$ de la consulta. Si se restauran los borrados de los compañeros, solo se garantiza automáticamente grado al menos uno. El cálculo de $Y_{qz}$ con datos fijos no requiere nuevos ensayos de $S$, aunque la selección de los datos pudo depender de $S$. Como $q$ es invertible módulo $p$, la condición para $a_p$ se traslada a $u=(a_p-z)/q\bmod p$ sobre $y=(x-z)/q$. Por (13) debe pasar el umbral $\beta_1 d\,n/(2pq)$ en los triples buenos. El cardinal de la lista de residuos en esa coordenada es $\le\min(p,2|T|pq/(\beta_1 d n))$. El segundo término dividido por $p$ es $n^{0.002+o(1)}$ por $|T|\sim\beta_1|F|$. La cota es vacía. Esto tampoco da una restricción simultánea fuera del orden de excepciones del §5.

## 8. Comprobaciones finitas

Reproduje el [control del autor](../../packets/ley_opciones/verificar.py). Para $n=100$ sus dos listas unitarias coinciden en 51 y el tercer primo tiene tres opciones. La malla de 91 leyes usa como sitios de precios los de grado bajo $\ge2$ dentro de las opciones. Hay 25 leyes con alguna carga de sitio nula. El control del cuadrado usa un perfil artificial $(D-1)/3$. Ilustra la expansión algebraica. También se ensayan 256 palabras de ocupación, los cocientes y la retirada del centro. El fallo provocado cambia el signo del centro $A=-237$, $B_0=1$, $q=29$ y sustituye el sitio 5 por 92.

Mi [control](control.py) usa otros datos, enteros y fracciones de la biblioteca estándar. Se mide el alcance finito de los pasos, sin pretender verificar los límites ni producir una instancia asintótica de las hipótesis.

1. En $n=436$ uso las clases bajas $1,6,6,0$ en $5,7,11,13$ y las altas $23,29,31$. Con la prueba $q\#\{U=1\}\le145$ por fila quedan $(10,14)$, $(8,24,25)$ y $(7)$. Tras borrar 171 en $(23,10)$ y 83 en $(29,25)$ quedan, en grado bajo al menos dos, los soportes $\{286\},\{83,221,336\}$, luego $\{182,356\},\{111,314\},\{286\}$ y por último $\{286\}$. El peso $(D-1)^2$ es 4 en 286 y 1 en los otros. Quito las constantes de normalización comunes.
2. Con leyes $(1/7,6/7)$, $(1/2,1/2,0)$ y $(1)$, los precios máximos son $7/2,4,7/2$ y se alcanzan en todo el soporte. El inactivo en 29 da $7/2$. El total 11 es óptimo por (7) y la energía es $221/49$. Cambiar solo el primer par a $(1/2,1/2)$ da energía 4, mínima por las sumas de cargas en el soporte $3/2,1,3/2$ respectivamente y la suma inactiva $3/2\ge1$ en 29. Su precio es $38/3>11$. El control negativo introduce exactamente esta confusión. La malla en catorceavos recorre 1800 leyes, 526 singulares. Se ensayan también 18 mezclas y la cota armónica $270/11$.
3. En $n=522$ uso las clases $4,1,5,2$ en los mismos primos bajos y umbral 174. Con inclusión $1/8$ enumero las 30 palabras con ausencias. Verifico el resto exacto de (5) con cortes finitos, las probabilidades locales al retirar cada etiqueta, el valor de las parejas ponderadas y 16 desigualdades de momentos con monedas de sitio, cuatro estrictas. Para la retirada en A.1 se ensayan 1152 patrones de a lo sumo un borrado por opción, 976 con pérdida de algún umbral. En A.3 se ensaya el recorte de $a'_0$ y Hölder en 28 filas con parámetros distintos, diez desigualdades estrictas y ocho recortes mixtos.
4. En la consulta $(31,11)$, 104 y 197 pertenecen a la misma fila. Si los compañeros 23 y 29 eligen cada uno equiprobablemente la clase de uno u otro sitio, ambos sitios tienen grado uno con probabilidad $1/2$ frente al producto $1/4$. Es una prueba de fallo del argumento de dependencia para grado exacto aplicado sin monotonía. En otra prueba con opciones reales $(23,12)$ y $(29,17)$ se alcanza grado uno en 104 tras borrar ahí el impacto del segundo compañero. Al restaurarlo no queda ningún grado uno entre los sitios de grado bajo al menos dos de la consulta.
5. Con $n=247$, $P=\{11,13,17\}$ y los primos en $(29,58]$ calculo 168 filas con centros reducidos de denominador entre uno y cuatro, signos de cociente libres y dos máscaras, una con signos. Verifico las identidades de período y (18) en bloques, la partición de 23354 subconjuntos de hasta dos intervalos y el máximo agregado. En 209 comparaciones dos intervalos ganan estrictamente a uno. Se alcanzan alineaciones, sitios excepcionales y 15490 términos con $p\mid j$ contando repeticiones.
6. Con $n=157$ y clases 5,6 de 11,13 el catálogo de centros $157,152,150$ con aceptación de cero visitas cubre cada uno exactamente dos de los tres primos $31,37,41$, omitiendo primos diferentes. El coste óptimo es $3/2$ por doble cuenta, alcanzado con pesos medios. El integral es dos. Se comprueban 729 distribuciones en octavos. Con $A=31\cdot37-71=1076$ el sitio 71 recibe dos cargos de exceso, ejemplo de lo que se pierde si $qr$ cabe en el rango de $B_0x+A$.

## 9. Fuentes, reproducibilidad y relevo

Leí en la copia `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, el estado, el documento sobre el obstáculo, la ficha B-284 y los relevos pertinentes. Leí íntegros el informe objeto y su control, B-280, su precisión de alcance y su revisión, B-253 y su alcance. Reconstruí B-253 (1) y cotejé la revisión de ese paso y B-241 §3.1. Consulté B-276 §§1–7, B-271 §§1–8 y partes de B-268, B-96 y `concentracion/ronda3/treinta.md` como antecedentes. La consulta del diario, los intentos históricos y los restantes antecedentes fue parcial. No se usa un teorema de esas vías como caja negra. Esta revisión no valida las otras partes de aquellos trabajos.

Sin remoto Git. Comprobé `git status --short --branch --untracked-files=all`, `git remote -v`, `git rev-parse HEAD` y `git rev-parse main`. Al empezar, `main` coincidía con la copia y el cambio sobre la base era la reserva. En el cotejo de entrega `main` estaba en `1835c7200189522823a06de0828686c3b826e30f`, versiones **104/13/211**. Comparé los bytes de las 25 fuentes de la lista con `git show` sobre esa referencia y la ficha B-284 con la de la copia. No cambiaron. Las adiciones de producción `consultas_distintas`, `grado_frec` y `maximo_primos` y los cambios de coordinación no afectan a esas entradas. Leí parcialmente sus presentaciones en la referencia local. No las uso como premisas. No moví la base, no toqué coordinación ni consulté servicios externos.

### Huellas SHA-256 en la copia

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
a695e37bdb3eb301a7b27312f73089dabc72649e436a97c2300c9a67ecd48030  research/packets/ley_opciones/informe.md
aec9ecfb4a242830dda25921c1702fd06c7a351f61b700d2ef2b52ef37920ccd  research/packets/ley_opciones/verificar.py
4a1e30b28157466a7f1b7f5a93e762b0ea8695833591592fa7be0dab86076fd3  research/packets/ofertas_reales/informe.md
71c594da574b753bdccb0fac4c0d92a70f700d293af5ba698b05cbceee86c42c  research/packets/ofertas_reales/verificar.py
d5ba6d2e038cdd6253ddabbf02b3337b239639c1c8f3398464e341fff463c3c1  research/packets/muestra_comun/informe.md
89b30adbad11d70287267b011db341ff7607f8242f29cf20202cb626fb23fb00  research/packets/muestra_comun/verificar.py
d4cf918adff7de16d4c12544fc0793f8e22c27e2a797ac5a10764497da460072  research/packets/vecinos_altos/informe.md
aa16b6c0d20b287c11728c1b900313d3f00a1a21f14c390e8ece621e1c96759e  research/packets/vecinos_altos/verificar.py
dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb  research/packets/rectas_altas/informe.md
77ba9144bc83ef7ee5a07d387c81838be993063a8c8c20876176589f17c7853d  research/packets/rectas_altas/verificar.py
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
80c8dd4efd42c78e141c1247eed3a811d900bcf9c5cebabcc7e872beef8f0051  research/packets/centroslibres/informe.md
dc675b97d64d801ff5754e3ae9ea38441199807eab80f8cef85cca8ee6811c19  research/packets/centroslibres/verificar.py
fef3837ef57ee5bdf471eb861d49e40332a1a449db28c6aecb190b6a5f7c18fe  research/packets/momento_filas/verificar.py
e2686aea3e6e69f68ddbc584dac1fa37bccff910766b88d326124c904fb78cb6  research/packets/proceso_colores/verificar.py
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
99cfa1dbb14f9e1faf4b8cc80729bcbfb48007ce9e426e7a6e8cafe6d5b2ea41  research/packets/ofertas_reales/alcance.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
a278431a9c0f21179c69d836115ffa1c759d9ff431849969b674638b6d87cf48  research/reviews/lectura_copias/control.py
5a9dc9245f97bb35352547210e1a9ea540dc47a1258c083ec7ce67c27dd33dc4  research/reviews/lectura_ofertas/informe.md
a6b51a6c2e61900f80b86c311972e386ab21a65e1473921c515c58bc545aefd7  research/reviews/lectura_ofertas/control.py
a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6  research/packets/curvatura/informe.md
b0dbdf7071505c98e0d32d6aa744c0e29ffc7df1ff6dd6249fabdee215859a09  concentracion/ronda3/treinta.md
64ef8bd5bfa1d460b39bd6709081fd224b4ed6269064bd05c1639c2ecd1d8907  research/reviews/lectura_opciones/control.py
```

### Ejecuciones

Linux x86_64, Python 3.12.14 y Git 2.56.1. Para las primeras nueve filas se usa `research/packets/NOMBRE/verificar.py` y para las tres últimas `research/reviews/NOMBRE/control.py`. Repetí cada prueba con `PYTHONDONTWRITEBYTECODE=1`, `subprocess.run` con límite de 8 segundos por invocación y `RLIMIT_AS` de 2 000 000 000 bytes. En cada fichero usé estos cuatro modos.

```sh
python3 "$f"
python3 "$f" --self-test
python3 -O "$f"
python3 -O "$f" --self-test
```

Salieron los 48 modos como se esperaba. Exigí código 0 y `CONTROL_OK` en el positivo, código 10 y `VIOLATION:` en el negativo, error estándar vacío y la misma salida estándar byte a byte con y sin `-O`. En la última serie el mayor tiempo fue 2,41 s y el mayor máximo residente informado fue 44652 KiB. Los cuatro tiempos del nuevo control fueron 0,507, 0,032, 0,578 y 0,079 s. Registro los primeros 16 dígitos hexadecimales del SHA-256 de las salidas.

| Nombre | Positivo | Negativo |
|---|---|---|
| ley_opciones | 0fa19b8a63d30db6 | 378fc8eafcace513 |
| ofertas_reales | 8f3bf92667f8b441 | 6fecfd4ec61d79c2 |
| muestra_comun | 3f3fa5ab38abc546 | 9c070db951e07562 |
| vecinos_altos | b724c39d0b41a9df | 756ac80605335996 |
| rectas_altas | 77da50b8988e11fb | 105ebb75537f209b |
| copias_filas | 1254aac3751c27b0 | 227bf642a4298f74 |
| centroslibres | e5e3066cd1cbfe66 | 9e606b1c7b6bfcad |
| momento_filas | 87abd70c3645aec0 | 8aea3e170c58ef66 |
| proceso_colores | 1c3b147e3bcb0db9 | dc5457a945c4c0da |
| lectura_copias | 73cd97886c681e71 | 424d98d535cb5934 |
| lectura_ofertas | 0ee9d8a869e418ff | 517da2ae2913ae2f |
| lectura_opciones | 148f8c4b934657f1 | 48ad7597d58c4df7 |

Salidas completas de mi control

```text
CONTROL_OK precios (1800, 526, '4', '221/49', '38/3', 11, '270/11') sorteo (30, 27, 16, 4, '56853925/2308610304', '1/2', '1/4', 1152, 976, 28, 10, 8) centros (168, 14378, 23354, 209, 7, 24, 15490) catálogo (729, '3/2', '2', 2) holguras ((1, 10, 34, 20, 10, 2480, 2, 4, 4, 4960), (30, 5, 10, 2450))
VIOLATION: usar el mínimo cuadrático en (7) 38/3 11
```

`git diff --check` terminó sin diagnóstico. Para los dos ficheros nuevos comprobé también `git diff --no-index --check /dev/null RUTA`, sin mensajes de espacios y código 1 por diferencia de contenido. `PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py` dio un resultado positivo para 2621 archivos, 482 módulos, 276 lemas y objetivos, 147 investigaciones y cuatro reservas. No se ejecutó Lean. La entrega solo añade una revisión escrita y un control finito y no cambia declaraciones ni pruebas formales.

### Relevo

Admito el alcance de B-284 (1)–(23) con las precisiones de cabecera. La revisión independiente se limita al texto de autor de la huella indicada. El anexo A es una propuesta de este revisor que debe contrastarse por separado antes de incorporarla como revisada.

El primer obstáculo de (21) es que representar una clase por su propio centro puede gastar un centro nuevo por etiqueta. Tener $\le\rho K_q$ índices ocupados tampoco los agrupa en pocas componentes para (22). Por la vía de los grados, aun con las clases unitarias, el tope $L$ es mucho mayor que el miembro derecho de (C). Ninguna de estas dos estimaciones da el margen de §1.

**Siguiente ensayo concreto.** Verificar independientemente A.1–A.3 e intentar acotar el lado izquierdo de (C) usando la restricción de que $V_T$ son dobles de una palabra corta. Para cada $q\notin T$ separemos por pares $r,t\in T$ los cruces $x_{rt}\in V_T$ y contemos las parejas en que $q\mid x_{rt}-z$ para la opción menos visitada. Una primera prueba discriminante es apartar los cruces con un centro común, cobrando los centros de baja altura por (20) y comprobando por separado el coste de los de altura mayor. En las listas unitarias se debe acotar el número de terceros primos incidentes por cruce sin elegir otro residuo en la prueba. Si para cada sucesión hipotética se lograse escoger borrados previos que impusieran a **toda** palabra y conjunto del alcance de A.3 una cota $(1-\epsilon)s_G/(4\rho^{10})$ para (C) con $\epsilon>0$ fijo en una subsucesión, habría contradicción y se aplicaría §1. Falta esa cota superior.

## Anexo A. Tres extensiones del revisor

Pruebas escritas nuevas a partir de B-284 §§2–4 y de la selección de sitios de [B-280 §1.3](../../packets/ofertas_reales/informe.md). Quedan fuera del dictamen independiente. Uso las hipótesis del §1 incluso en la variante con $S$ sola. Sea $\mathcal J=F$ o $\mathcal J=G$, $\tau=s_{\mathcal J}\ge\sigma$ para $n$ grande. En $Z,V_0$ y en las sumas sobre etiquetas sustituyo $F$ por $\mathcal J$. Para los umbrales y normalizaciones de (5)–(11) sustituyo $\sigma$ por $\tau$. Mantengo $\gamma=\alpha\sigma$ como objetivo para A.2.

Las estimaciones de §2.2 valen para todo $Q$ y $s_{\mathcal J}\le s$. El resto de (5) sigue siendo $o(\tau^2)$ pues $d\rho^{10}\tau=\rho\tau=o(\tau^2)$, las potencias ahorradas siguen siendo $o(\tau)$ y $T_q D=s_S+O(n^{-0.129})$. También (6) tiene coste $o(\tau)$. En particular
$$
 M_0=\mathbb E A_W\ge(1-o(1))\tau^2
$$
para cualquier ley y borrados permitidos.

### A.1. Una ley elegida antes de los borrados

**Afirmación.** Se puede fijar una misma ley con la cota inferior por coordenada de (8), independiente de $H,E$, que para cada elección posterior de ambos da (11) con error $o(\tau)$ y umbral $\tau g/R$ tras borrar. Los $q$ buenos pueden depender de los borrados, que siguen precediendo al sorteo.

Primero pongo $H=E=\varnothing$ y denoto los objetos correspondientes por un superíndice cero. Uso en (7) el peso
$$
 1_{V_0^0}(g^0)^2\lambda,\qquad
 \lambda=1+D/n^{0.054}.
$$
Su media es $\le1+o(1)$ por $\mathbb E D_*^3\le n^{0.0535+o(1)}$. La prueba exacta de §4 sigue funcionando con este peso, que es positivo en $V_0^0$. Aplico la mezcla (8) al nuevo óptimo. La suma de máximos para el peso nuevo cuesta $O(\sqrt R)$. Reservo los puntos
$$
 U_0=\{x\in V_0^0: Z^0\ge 2\tau g^0\lambda/R\}.
$$
En su complemento dentro de $V_0^0$ se tiene $D\le4s_S\tau(g^0)^2\lambda/(RZ^0)$. El coste agregado de no estar en $U_0$ es $o(\tau)$ por el precio y (6) sin borrados.

Ahora fijo $H,E$ cualesquiera permitidos y uso la misma ley. La pérdida de carga $\Delta=Z^0-Z$ satisface $\Delta\ge0$ y $\mathbb E\Delta\le\tau n^{-0.061}$. Las consultas pagan estar en $H$ o en su propio $E_{qz}$ con los ahorros de §2.2. En un punto restante de $U_0$ de una fila consultada se tiene $x\in V_0$ y $g=g^0$. Si falla $Z\ge\tau g/R$, entonces
$$
 \Delta\ge\tau g^0\lambda/R
 \ge \tau D^2/(2s_S R n^{0.054}).
$$
En el conjunto de esta última desigualdad la media restringida de $D^2$ es $\le2s_S R n^{-0.007}$. Para escoger en cada primo la consulta de mayor pérdida se cruza con su grado $Y$. Cauchy y $\mathbb E Y^2\ll n^{0.004}$ dan $O(\sqrt R\,n^{-0.0015})=o(\tau)$. Se recupera (11).

De aquí se siguen (12)–(14) con masa excepcional de $q$ de orden $o(\tau)$ y $t=n/(n^{0.369}\max\mathcal J)$. En $G$ se cumple $\max G,|G|=n^{b+o(1)}$ por la masa en cada franja superior fija. Así $t=n^{0.129+o(1)}$, $\beta_2 L\le n^{-0.0005+o(1)}$ y las longitudes son $n^{0.373+o(1)}$ y $n^{0.4375+o(1)}$. Para (15) con $\alpha$ y $\tau$ se descartan además los $q>n^b/\ell^3$ de masa $O((\log\ell)/\ell)$, por la estimación de primos de §1 sumada en bloques de razón dos. Entonces $\alpha^2 K_q\ge\ell^3$. En $F$ este descarte adicional es vacío eventualmente.

La afirmación elige una ley, sin pretender que siga siendo óptima después de borrar. La conclusión en probabilidad es uniforme para cada borrado fijado antes del sorteo. Si una palabra de longitud $O(\alpha|Q|)$ ya estuviera revelada y el presupuesto siguiera entero, bastaría borrar de cada fila elegida todos los sitios compartidos con alguna otra. Son a lo sumo $|T|-1=O(n^{0.253})$ por fila, menos que $n^{-0.061} K_q\ge n^{0.437}$.

### A.2. Un subconjunto de tamaño exacto que retiene las cuotas

**Afirmación.** Para $\mathcal J=F,G$ se puede tomar una palabra $T$ con $|T|\sim\gamma|\mathcal J|/\tau$, $s_T\sim\gamma$, y un conjunto $V_T\subset W'$ de **exactamente** $\lfloor n\gamma^2/2\rfloor$ sitios de grado total dos en esa palabra, tales que, salvo masa $o(\tau)$ de $q\in\mathcal J$, simultáneamente para todo $z\in\mathcal B_q$,
$$
 \sum_{x\in V_T} I_{qz}(x)\ge
 (1-o(1))\,\frac{\alpha^2\sigma^2 K_q c}{2 R^2 s_S}.
 \tag{A}
$$
Para $q\notin T$ son dos compañeros ajenos. El sorteo ajusta ligeramente la probabilidad de inclusión, y la selección se hace antes de cualquier prohibición posterior. No se afirma (A) para un subconjunto arbitrario de ese tamaño.

Fijo los borrados, uso A.1 y pongo $W'=V_0\cap\{Z\ge\tau g/R\}$. Se puede usar $W'$ en vez de $W$ en la minoración global. En efecto, para cualquier $V_2\subset W'$ que cumpla (11) en lugar de $W'$, la media $\mathbb E1_{V_2}DZ$ es $(s_S+o(1))\tau$ al promediar en las propias leyes y usar (4). Quitar $U$ cuesta a lo sumo $\rho^{10}\tau$. Cauchy con $\mathbb E g_0^2=1+o(1)$ y el recorte de la diagonal de §3 dan $m_*(V_2)=\mathbb E1_{V_2} A_W\ge(1-o(1))\tau^2$. En lo que sigue sustituyo $M_0$ por $m_*(W')$. Tomo cero fuera de $W'$ en
$$
 a_0=1_{W'}\left(\frac{\tau g}{R Z}\right)^2\le1 .
$$
Como $A_W\le1_W Z^2$, se cumple $\mathbb E a_0 A_W\le\tau^2 h/R^2=o(\tau^2)$. Por interpolación lineal con $1_{W'}$ hay $a_0\le a_*\le1_{W'}$ tal que $\mathbb E a_* A_W=\min(\tau^2,M_0)$. Escribo
$$
 \delta_n=\max\{\ell^{-1/8},\sqrt{(1-M_0/\tau^2)_+}\},\qquad
 \theta=(1+4\delta_n)\gamma/\tau\le2\alpha .
$$
Se tiene $\delta_n\to0$. Elijo las clases según la ley dada y las etiquetas con probabilidad $\theta$ independientemente. El cardinal y la masa concentran como en §3. Dada la palabra uso uniformes independientes de sitio para aceptar los dobles exactos con probabilidad $a_*$ en $V_+$ y con $(1-12\delta_n)a_*$ en $V_-$, con la misma moneda para ambos, de modo que $V_-\subset V_+$.

Para $B_n=n\gamma^2/2$ las parejas ponderadas antes de eliminar triples o lanzar monedas tienen medias
$$
 (1+8\delta_n+O(\delta_n^2))B_n,\qquad
 (1-4\delta_n+O(\delta_n^2))B_n,
$$
respectivamente, porque $\min(1,M_0/\tau^2)\in[1-\delta_n^2,1]$. Para cada suma ponderada la varianza se acota por su media más $O((\theta|\mathcal J|)^3)$, de orden total $o(\delta_n^2 B_n^2)$ por $0.759<1.004$. Las parejas con tercero cuestan en esperanza una fracción $\le\theta L=o(\delta_n)$. La varianza condicional de la selección de sitios es a lo sumo su media condicional, que en promedio es $O(B_n)$. Por Chebyshev y Markov, con probabilidad $1-o(1)$ queda
$$
 |V_-|\le\lfloor B_n\rfloor\le|V_+|.
$$

Para verificar la cuota en $V_-$, en cada consulta buena uso solo los sitios de $W'$ con $I_{qz}=1$ y la condición más fuerte de moneda $\le(1-12\delta_n)a_0$. Cuento primero los que tienen dos compañeros ajenos a $q$. Por (14) y $Z-Z_q\ge(1-o(1))Z$ en $W'$, la media es al menos
$$
 (1-o(1))\frac{\theta^2 \tau^2}{2R^2}\sum_{W'}I_{qz}g^2
 \ge(1-o(1))\frac{\gamma^2 K_q c}{2R^2 s_S}.
$$
Cuento también en la misma consulta los sitios con esa moneda y **un** compañero ajeno. La media es incluso mayor, pues $v=\theta(Z-Z_q)=o(1)$ uniformemente y (14) permite comparar las dos probabilidades punto a punto. Se aplican las dos pruebas de umbrales de §5 con la moneda incluida. Los indicadores de éxito de la moneda son una familia independiente adicional y la conjunción con el umbral es creciente en el bloque de cada sitio. Sigue valiendo la cota de la media del umbral siguiente por $O(\theta L)$ veces la anterior. Tras el recorte en $q$ de A.1 la menor media es $\gg\ell^3$, suficiente para la unión exponencial sobre todas las opciones.

En una consulta con $q\notin T$ o con clase distinta de la elegida, el primer recuento pertenece a $V_-$. En la propia clase elegida, dentro de $I_{qz}=1$, se usa el segundo. Así $V_-$ alcanza (A) en todo caso. Basta completar desde $V_+$ hasta el cardinal pedido. Esto combina la selección de sitios con la variación de clase por primo y conserva el orden de las excepciones. En particular la escala de (A) en $G$ hace posible pasar a consultas de masa fija aun con la masa objetivo $\gamma$ de la palabra original.

En $G$, $|T|\sim\alpha(\sigma/s_G)|G|$ y (A) se escribe $(1-o(1))s n^b/(2q\,\rho^9 R^3 s_S)$. Por ejemplo $R=(\log(1/\rho))^{1/4}$ es admisible y la razón respecto a la cuota de B-280 (1h) es asintótica a $(s/s_S^2)(\log(1/\rho))^{1/4}$. Esta comparación atañe a la cuota y la longitud. No transfiere automáticamente las exclusiones polinómicas de B-280.

### A.3. Una cuota mayor en una proporción fija de consultas

Se puede elegir **antes de borrar** un número $C_q\ge1$ por primo con
$$
 \sum_{q\in\mathcal J}\frac{C_q}q\le (2+o(1))\tau
$$
y una ley tal que, tras cada borrado fijado antes del sorteo, una sola selección de tamaño y masa como en A.2 satisface, salvo masa $o(\tau)$ de primos, en todas sus opciones
$$
 \sum_{x\in V_T} I_{qz}(x)\ge
 (1-o(1))\frac{|V_T|}{q\,\rho^{10} C_q^2}.
 \tag{B}
$$
Se usa la ley óptima del peso de A.1 sin mezclar. Si se quiere conservar una proporción fija $1-\kappa$ de la uniforme en cada opción, con $0<\kappa\le1$ fijo, la constante $2$ pasa a $1+1/\kappa$. La variante (A) conserva una proporción $1-o(1)$ de la uniforme.

**Demostración.** En A.1 sustituyo el peso de la ley óptima en la mezcla por $\kappa$. Con $Z^0$ de esta ley antes de borrar, fijo
$$
 C_q=1+\tau\max_{z\in\mathcal B_q}T_q\left(
 1_{X_{qz}}1_{V_0^0}(g^0)^2\lambda/Z^0\right)(z).
$$
El cociente es cero fuera de $V_0^0$. (7) para el peso nuevo y la comparación $Z^0\ge\kappa Z^{0,*}$ dan la media anunciada. El coste de quedar fuera de $U_0$ de A.1 es $o(\tau)$ también ahora. En $U_0$ descarto todas las caídas $\Delta> n^{-0.001} Z^0$. El mismo cálculo de A.1 acota la media restringida de $D^2$ por $O(R n^{-0.006})$ y por Cauchy el coste con $Y$ es $o(\tau)$. Pongo
$$
 V_1=U_0\cap V_0\cap\{Z\ge (1-n^{-0.001})Z^0\}\subset W'.
$$
El coste de (11) con $V_1$ sigue siendo $o(\tau)$, incluyendo $H,E$. Quedan, fuera de masa $o(\tau)$ de primos, en cada consulta los sitios $J=\{x\in V_1:I_{qz}=1\}$ con $\sum_J D=(s_S+o(1))K_q$. Descarto además $C_q>R$, con masa $O(\tau/R)$.

En $J$ se cumple $\sum_J g=(1+o(1))K_q$ por $D\ge c$ y $|J|\le\rho^{10}K_q$ por la prueba de $S$. Defino $f=\min(1,Z/(\tau g))$ en $V_1$. Por $g=g^0$ en $J$, $\lambda\ge1$ y la definición de $C_q$,
$$
 \sum_J g/f\le\sum_J g+\tau\sum_J g^2/Z\le(1+o(1))C_q K_q .
$$
Hölder con exponentes $4,2,4$ da
$$
 \sum_J g\le
 \left(\sum_J g^2 f^2\right)^{1/4}
 \left(\sum_J g/f\right)^{1/2}|J|^{1/4},\qquad
 \sum_J g^2 f^2\ge(1-o(1))\frac{K_q}{\rho^{10} C_q^2}.
$$

Puedo tomar $V_T\subset V_1$ por la prueba de $m_*(V_2)$ en A.2 con $V_2=V_1$. Uso $M_0=m_*(V_1)$ en este paso y en el ajuste de $\theta$. En vez de la reserva de A.2 uso $a'_0=1_{V_1}\min(1,(\tau g/Z)^2)$, cero fuera de $V_1$. Su coste $\mathbb E a'_0 A_W$ es $\le\tau^2 h\le(1+o(1))\tau^2$. Si excede $\min(\tau^2,M_0)$ lo reduzco a ese valor multiplicando $a'_0$ por el cociente, que es $1-o(1)$. Interpolo luego con $1_{V_1}$ como en A.2. La identidad $a'_0 Z^2=\tau^2 g^2 f^2$ en $V_1$ antes de ese ajuste da para la media del recuento de dos compañeros con moneda la cota
$$
 (1-o(1))\frac{\gamma^2 K_q}{2\rho^{10}C_q^2}.
$$
Es $\gg\ell^3$ al conservar solo $q\le n^b/\ell^3$ y $C_q\le R$. Los demás pasos de A.2, incluido el caso de la clase propia, se aplican sin cambios y prueban (B). De hecho se puede reemplazar $\rho^{10}$ en (B) por $T_q U_S(z)$ o incluso por $|J|/K_q$ en cada opción, conservando el factor $|J|$ en Hölder. El conjunto $J$ es no vacío en esas filas por la estimación de $\sum_J D$.

Por ejemplo, con $\kappa=1$ una fracción de masa al menos $1/2-o(1)$ tiene $C_q\le4$ y la cuota en (B) lleva constante $1/16$ salvo $o(1)$. El mismo conjunto de sitios sirve para **cada nivel** $C_q\le u$, con masa relativa $\ge1-(2+o(1))/u-o(1)$ y constante $1/u^2$, para $u\ge1$ fijo. La pérdida de masa de este ejemplo no sirve para afirmar una constante positiva uniforme con excepción $o(\tau)$.

Hay una consecuencia escalar para $\mathcal J=G$. Sumando las cotas sobre los primos buenos ajenos a $T$ y aplicando Jensen a $u^{-2}$ con pesos $1/q$ se obtiene, con $\kappa=1$,
$$
 \frac1{|V_T|}\sum_{q\in G\setminus T}
 \min_{z\in\mathcal B_q}\sum_{x\in V_T} I_{qz}(x)
 \ \ge\ (1-o(1))\frac{s_G}{4\rho^{10}} .
 \tag{C}
$$
En efecto la masa de los primos usados en la suma inferior es $(1-o(1))s_G$ y su media de $C_q$ es $\le2+o(1)$. El extremo derecho fuerza también ese grado medio para la ley uniforme sobre las opciones ajenas a $T$ en $V_T$, aunque se haya producido $T$ usando otra ley.
