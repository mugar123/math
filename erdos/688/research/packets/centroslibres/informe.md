# B-96 · Centros libres por bloque y momentos mixtos

Codex-centroslibres, 26 de diciembre de 2026. Propuesta parcial para revisión escrita.

## Resultado y límite

Sean $2/3<\alpha<\beta<1$, $w=W/n$, y $m$ la masa recíproca de cualquier selección representada con a lo sumo $M$ centros por bloque diádico, con la elección libre para cada primo. Escribo
$$
 \rho=\min(1/5000,(1-\beta)/4),\qquad 1\le M\le n^{\rho/4}.
$$
Propongo, uniformemente en todas las clases, listas y selecciones,
$$
 m\ll_{\alpha,\beta} M\sqrt w+o(1),\qquad
 m\ll_{\alpha,\beta}\sqrt{Mw}+o(1)\quad\text{si }\alpha>0.74. \tag{1}
$$
La segunda estimación usa solo una criba elemental y la gran criba. La primera usa además la cota de Weil para sumas racionales sobre campos primos y la desigualdad de Erdős–Turán. Explicito las versiones que uso abajo. No supongo los resultados en revisión de B-95. Adapto su dilatación y el promedio de densidades locales, con una restricción nueva de los índices y una estimación de congruencias en el rango corto.

Así, dentro del límite polinómico indicado basta $M=o(w^{-1/2})$ en toda la banda y $M=o(w^{-1})$ por encima de $0.74$, interpretando la condición mediante $M^2w=o(1)$ y $Mw=o(1)$ respectivamente. La partición en $M$ grupos en la propuesta B-95 daría solo $M^3w=o(1)$. Por ejemplo, si $w$ tiene orden $(\log n)^{-5}$, se admiten $\lfloor\log^2 n\rfloor$ centros en toda la banda. **No obtengo un crecimiento independiente de la rapidez de $w\to0$**. El límite polinómico de uniformidad de (1) por sí solo no proporciona ese resultado.

## 1. Contactos retenidos

Asignar un centro admisible a cada primo representado y conservar el lado del punto medio con más masa. Una reflexión global $x\mapsto n+1-x$ si es necesaria deja todos los centros usados en $[1,(n+1)/2]$ y mantiene $W$. Un bloque es $(Q,2Q]$ con $Q$ potencia de dos, recortado al elegir primos. Escribo $T=n/Q$, así $n^{1-\beta}\le T\le 2n^{1-\alpha}\le n^{1/3}$ para $n$ suficientemente grande.

Para la primera cota tomo solo los primos bajos $n^{0.37}<p\le n^{0.371}$. Para la segunda cambio $0.371$ por cualquier $\gamma$ estrictamente entre $0.37$ y $\min(0.371,\alpha/2)$. Sea $D$ su número de aciertos, $a_p$ su clase y $t=\sum_p1/p$, con límite positivo por Mertens. Si para algún centro $C$ la masa baja con $a_p=C\bmod p$ supera $t/2$, ya $W\gg n$. En efecto, por el teorema chino sus parejas ordenadas distintas dan al menos $n(t^2/4-\sum p^{-2})-O(n^{0.742})$ incidencias. En $C$ caben $O(n^{0.742})$, y fuera de $C$ solo caben dos etiquetas simultáneas pues tres dividirían $0<|x-C|<n$. Cada pareja no ordenada exterior se cobra en $W$. En adelante excluyo este caso.

Para cada centro y bloque uso índices enteros $d\in[T/6,T/5]$. Para la segunda cota los uso todos. Para la primera impongo las siguientes condiciones.

* Si $T>n^{0.28}$, exijo $d=A b$ libre de cuadrados, con $A$ primo en $(n^{0.229},n^{0.231}]$. Hay $\gg T$ opciones antes del filtro siguiente. Para cada $A$ se cuentan los $b$ libres de cuadrados en $[T/(6A),T/(5A)]$ por inclusión y exclusión con error $O(\sqrt{T/A})$, y se suma por Mertens. Como $b<A$, el divisor $A$ es único.
* Para toda diferencia absoluta no nula $h$ de este centro con cualquier otro centro usado en cualquier bloque, exijo
$$
 d[h]:=\prod_{\ell\mid h}\ell^{v_\ell(d)}\le n^\rho .
$$
En todo el texto $\ell$ denota un primo. El número descartado por diferencia es a lo sumo
$$
 T n^{-\rho/2}\prod_{\ell\mid h}(1-\ell^{-1/2})^{-1}
 \le T n^{-\rho/2+o(1)}.
$$
Basta sumar $T/u$ sobre las partes $u>n^\rho$ soportadas en $h$. El producto es $n^{o(1)}$ uniformemente para $h\le n$, comparando cada factor para primos grandes con $\ell^\eta$ para cualquier $\eta>0$. Hay $O(M\log n)$ diferencias por centro. Se pierde $o(T)$.

El conjunto final tiene cardinal $J\asymp T$. Para $Q<q\le2Q$ todos los $x=C+dq$ están en $[1,n]$ y aciertan la clase original si $q$ fue asignado a $C$. Para $z$ entero en ese bloque promediamos $D(C+dz)$ sobre estos índices, omitiendo los $p$ con $a_p=C\bmod p$. Su masa restante es $t_C\ge t/2$. En cada período $p$ el sumando promediado ocupa $J$ residuos distintos con valor $1/J$, porque $0<d<p$ y $a_p-C$ es invertible. Su varianza es $\le 1/(Jp)$. Las frecuencias no constantes $j/p$ están separadas por $n^{-0.742}$. Por la gran criba aditiva dual, la media sobre $z$ del cuadrado del error respecto de $t_C$ es
$$
 \ll (1+n^{0.742}/Q)/J\ll n^{\beta-1}+n^{-0.258}.
$$
En detalle, para frecuencias separadas por $\lambda$ y un polinomio de frecuencias enteras en $[1,Q]$, la suma de módulos cuadrados en ellas se acota por $(\lambda^{-1}+4\pi Q)$ veces la energía de coeficientes. Se integra sobre arcos disjuntos de longitud $\lambda$ usando la media y la integral del valor absoluto de la derivada del cuadrado, luego Parseval y Cauchy. Trasladar los índices y tomar la adjunta da la forma utilizada.

Descarto primos con error superior a $t/4$, de masa total $o(1)$ al sumar sobre $O(M\log n)$ opciones. En los demás, los $p$ omitidos tampoco aciertan, pues $p\nmid dq$. Si $H$ cuenta las filas altas restantes solo en sus posiciones retenidas, resulta
$$
 m\ll n^{-1}\sum_x DH+o(1),\qquad \sum_x DH\ll n. \tag{2}
$$
En efecto cada fila aporta entre $Jt/4$ y $2Jt$, y $J\asymp n/q$. Por estar en los mismos enteros,
$$
 \sum_{H>0}D\le W,\qquad \sum_{D>0}H\le W. \tag{3}
$$

## 2. La banda superior

Si $\alpha>0.74$, afirmo $\sum D^2H\ll Mn$. Para el término diagonal basta (2). Fijemos dos primos bajos distintos $p,p'$, un bloque, un centro y un índice $d$. La variable $q$ satisface una clase módulo $pp'$, pues $d$ es invertible. Si la clase no es unidad no hay primo alto. En otro caso el intervalo del parámetro tiene longitud $Q/(pp')\gg n^{\alpha-2\gamma}$ y se excluye una clase por primo pequeño. La criba del §3 da $\ll Q/(pp'\log n)$ opciones. Al sumar sobre $d$, los pares y $O(M\log n)$ centros con bloque se obtiene la afirmación. Cauchy aplicado a $\sqrt H$ y $D\sqrt H$ en $D>0$, con (2) y (3), da la segunda parte de (1).

## 3. Una criba con coeficientes independientes de los índices

Fijo $R=n^{1/5000}$ para el argumento general. Se puede tomar cualquier potencia fija menor en el §2. Para uno o dos cocientes enteros $q_i$ construyo un mayorante de que ninguno tenga divisor primo $\le z=n^\epsilon$, con $\epsilon>0$ suficientemente pequeño. Es de la forma
$$
 \sum_{r,s\le R}\lambda_{r,s}1_{r\mid q_1}1_{s\mid q_2},\qquad |\lambda_{r,s}|\le1. \tag{4}
$$
Para un cociente se omite el segundo. En cualquier modelo independiente entre primos donde la probabilidad de que $\ell$ divida algún cociente sea $u_\ell\le 2/\ell$, su media es $\ll\prod_{\ell\le z}(1-u_\ell)$.

En efecto, tratar 2 y 3 exactamente. En los grupos $z^{2^{-j-1}}<\ell\le z^{2^{-j}}$, $j\ge0$, de primos mayores que 3, truncar la inclusión y exclusión de los sucesos malos en grado par $2(j+1)$. Multiplicar los mayorantes no negativos. Cada monomio usa primos de producto $\le 6z^{\sum_j 2(j+1)2^{-j}}=6z^8$, que se toma $\le R$. Al expandir la unión en cada primo como $I_1+I_2-I_1I_2$ para sus dos indicadores, cada pareja de divisores determina su monomio. Por Mertens $\sum u_\ell$ en cada grupo está acotada por una constante $B$, y la supervivencia es $\gg_B1$. El exceso por Bonferroni está acotado por $B^{2j+3}/(2j+3)!$. El producto de errores relativos más uno queda acotado. Esto también vale si la supervivencia exacta en 2 o 3 es nula. En el §2 el recuento en un intervalo de longitud $N$ difiere de $N$ veces la media ideal a lo sumo en $O(R)$ para un cociente, por redondeo. Allí elijo $R=o(n^{\alpha-2\gamma}/\log n)$ y $z$ menor que todos los primos bajos.

## 4. Dos filas altas y un primo bajo

Voy a probar $\sum DH^2\ll M^2 n$. La diagonal está en (2). Dos primos altos distintos en el mismo centro no pueden coincidir, porque su producto excede $n$ y el desplazamiento es positivo. Fijemos dos bloques con sus centros distintos $C_1,C_2$ y un primo bajo $p$. Escribo $h=|C_1-C_2|$. Si $a_p=C_i\bmod p$ el contacto es imposible. Supongo por tanto $a_p\ne C_i\bmod p$ para ambos. Se busca la cota
$$
 \ll \frac{n}{p\log^2 n} \tag{5}
$$
por estos datos. Olvido la selección dentro de los dos bloques. En $x=C_2+d_2 q_2$ mantengo $Q_2<q_2\le2Q_2$, las congruencias $x=C_1\bmod d_1$, $x=a_p\bmod p$ y la criba (4) para $q_1=(x-C_1)/d_1,q_2$. Puedo olvidar el rango de $q_1$ por positividad del mayorante. Para cada par de índices y divisores $r,s$ el término ideal es
$$
 \frac{Q_2 d_2}{p\,\mathrm{mcm}(d_1r,d_2s)}
 1_{(d_1r,d_2s)\mid h}. \tag{6}
$$
Aquí $(a,b)$ es el máximo común divisor. Es la longitud en $x$ por la densidad de las congruencias, dado que $p$ no divide los demás módulos.

Si $T_1T_2\le n^{0.62}$, se mantienen todos los filtros. El error total de redondeo es $O(T_1T_2R^2)=o(n/(p\log^2 n))$. Si $T_1T_2>n^{0.62}$, ambos $T_i>n^{0.62-1/3}$. Mantengo los filtros de $d_1$ y para $d_2$ en su intervalo solo mantengo
$$
 (d_2,h)=(d_1,h)=f. \tag{6a}
$$
Impongo también (6a) en el caso largo. Es necesaria porque $(d_i q_i,h)$ coincide para ambos índices y ningún primo alto $q_i$ puede dividir $h$ sin dividir $d_{3-i}q_{3-i}$, imposible para filas distintas. En particular $A$ no divide $h$ pues $d_1[h]\le n^\rho$. Para $d_1,r,s$ fijos probaré que el error tras sumar en $d_2$ es $O(n^{0.29})$. Basta, pues
$$
 T_1R^2 n^{0.29}\le n^{1/3+0.0004+0.29}=o(n/(p\log^2 n)).
$$

### 4.1. La congruencia corta

Sea $m_0=pd_1r$ y $k_0$ la clase de $x-C_2$ impuesta por $p,d_1r$. Es unidad módulo $p$, y $(k_0,m_0)\le r(d_1,h)\le R n^\rho$. Poniendo $q_2=sv$ se exige $s d_2 v=k_0\bmod m_0$. Se cancela $(s,m_0)$ si divide a $k_0$ y en otro caso ambos recuentos son cero. Al invertir el factor restante queda $d_2v=k\bmod m$, con $m=m_0/(s,m_0)$ y $(k,m)\le R n^\rho$. Separamos
$$
 g=(d_2,m)\mid(k,m),\quad u=d_2/g,\quad L=m/g,\quad K=k/g.
$$
Ahora $(u,L)=1$ y $v=K\bar u\bmod L$ con la barra de inversa modular. Hay $n^{o(1)}$ elecciones de $g$ por la cota elemental de divisores. El término ideal por $u$ es $Q_2/(sL)$, exactamente (6) en los casos compatibles, por cancelación de la congruencia en $v$.

La desigualdad de discrepancia de Erdős–Turán aplicada a las fracciones $K\bar u/L$ en el círculo da para el error en contar $v$ en $(Q_2/s,2Q_2/s]$ la cota
$$
 \ll T_2/F+\sum_{j=1}^F |S_j|/j,\qquad
 S_j=\sum_{\substack{u\in I\\(u,L)=1}} e(jK\bar u/L),
 \quad F=\lfloor n^{0.05}\rfloor ,
$$
donde por el momento dejo implícito el filtro (6a) en $S_j$ y en el recuento de puntos del arco, $e(y)=\exp(2\pi i y)$ e $I=[T_2/(6g),T_2/(5g)]$. En efecto tras dividir por $L$ las vueltas completas no dan error y queda un arco semiabierto.

Para incluir (6a) escribo su indicador como
$\sum_{a\mid h/f}\mu(a)1_{fa\mid d_2}$. Así hay $n^{o(1)}$ sumas en las que $u$ es múltiplo de $b'=fa/(fa,g)$. Si $(b',L)>1$ no hay términos. En otro caso sustituyo $u=b'y$, cambio $I$ por $I/b'$ y multiplico $K$ por la inversa de $b'$ módulo $L$. Se conserva $(K,L)$ y solo se acorta el intervalo. En lo siguiente vuelvo a escribir $u,I,K$ para los datos transformados.

### 4.2. Diferencias usando el factor primo de $d_1$

Se tiene $L=A B$ con $(A,B)=1$ y $B\le n^{0.371+1/3+0.0002-0.229}$. En efecto $A$ no puede desaparecer en las cancelaciones por $s,g$ y no divide $r$ ni $b$ en $d_1=Ab$. El módulo $B$ contiene $p$. Descompongo $B=c B_0$ en factores coprimos, sacando en $c$ todas las potencias de primos que dividen $r$ o $K$. Como $b$ es libre de cuadrados, la parte apoyada en $r$ es a lo sumo $r^2$, y la parte adicional a lo sumo $(K,L)\le R n^\rho$. Así $c\le n^{0.0008}$ y $B_0$ es libre de cuadrados. Nótese que $p\nmid K$.

Pongo $U=n^{1/3}$. Por Cauchy agrupando $u$ módulo $A$, el cuadrado de $|S_j|$ es a lo sumo $A$ veces la suma de cuadrados de las sumas por clase. Al expandir, la diagonal cuesta $O(AU)$ y para cada desplazamiento $tA$, $1\le t\le U/A$, se cancela la fase módulo $A$. Queda la suma sobre $I\cap(I-tA)$ de
$$
 1_{A\nmid u}\,1_{(u(u+tA),B)=1}
 e\left(\frac{jK\bar A}{B}(\overline{u+tA}-\bar u)\right),
$$
con inversas módulo $B$. El factor $1_{A\nmid u}$ se trata como la diferencia entre toda la suma y la de múltiplos de $A$. En ambas, la variable recorre un intervalo tras sustituir $u=Ay$ en la segunda. La longitud es $\le U<B$ pues $p\mid B$.

Por compleción la cota de cada suma es
$$
 \ll n^{o(1)}c\sqrt{B_0}\,(jt,B_0)^{1/2}. \tag{7}
$$
Detallo el insumo externo. Uso la cota clásica de Weil para una suma aditiva completa sobre $\mathbb F_\ell$ de una función racional de grado acotado con un polo simple, omitiendo los polos, de módulo $O(\sqrt\ell)$. El polo simple excluye la forma de Artin–Schreier más constante. Al añadir cualquier frecuencia lineal de compleción, en cada $\ell\mid B_0$ que no divide $jt$ hay dos polos simples distintos con coeficientes no nulos, también después de la sustitución por $Ay$. Para $\ell\mid jt$ basta $\ell$, y para $c$ basta $c$. El teorema chino multiplica estas cotas, absorbiendo una constante por primo en $n^{o(1)}$. La transformada del intervalo, con normalización $1/B$, tiene norma de suma absoluta $O(\log(2B))$ por la serie geométrica. Esto prueba (7).

Como $\sum_{t\le X}(t,B_0)^{1/2}\le X\sum_{d\mid B_0}d^{-1/2}$ y análogamente $\sum_{j\le F}(j,B_0)^{1/4}/j\le (1+\log F)\sum_{d\mid B_0}d^{-3/4}$, se obtiene
$$
 |S_j|^2\ll n^{o(1)}(AU+U c\sqrt{B_0}(j,B_0)^{1/2}).
$$
El exponente de la suma ponderada de errores, salvo $o(1)$, está acotado por
$$
 \max\left(\frac{1/3+0.231}{2},
 \frac16+\frac{0.371+1/3+0.0002-0.229}{4}+0.0004\right)
 =0.28595<0.29.
$$
También $1/3-0.05<0.29$. Esto prueba la estimación del §4 incluyendo la suma sobre $g$.

## 5. Promedio de los términos ideales

Tras sumar (6) con los coeficientes de (4) se vuelve a la densidad ideal de $x$ condicionada por las congruencias base $x=C_i\bmod d_i$ y $x=a_p\bmod p$. En efecto (6) usa la longitud común $Q_2d_2$ para todos los términos de la criba. Por (6a) hay compatibilidad. Los cocientes son dos formas lineales enteras en el parámetro de la progresión. Para cada primo $\ell\le z$, si las valoraciones de los $d_i$ son iguales, ambas pendientes son unidades módulo $\ell$ pues $p>z$. Si son distintas, la menor coincide con $v_\ell(h)$ por (6a), y el cociente correspondiente es unidad en toda la progresión. El otro tiene pendiente unidad. Así la proporción prohibida es $\nu_\ell/\ell$ con $\nu_\ell\le2$. El teorema chino da independencia en el modelo ideal.

Sea $v_i=v_\ell(d_i)$, $s'=v_1+v_2$, $r'=\max v_i$. Para $\ell\mid h$ defino en **todas** las parejas de valoraciones
$$
 b_\ell(v_1,v_2)=
 \frac{\ell^{s'}}{(1-1/\ell)^2}
 \Pr_{x\bmod\ell^{r'+1}}(v_\ell(x-C_i)=v_i\ \text{para ambos }i).
$$
Para parejas admisibles y $\ell\le z$ es $\ell^{s'-r'}(1-\nu_\ell/\ell)/(1-1/\ell)^2$ por los levantamientos de la clase común. Lo mismo define la proporción local si $\ell>z$ ignorando el módulo $p$, puesto que esta definición mira solo las dos congruencias de los centros. Por (6a) para $\ell>z$ se tiene $b_\ell\ge\ell^{s'-r'}(1-2/\ell)$. Hay $O_\epsilon(1)$ de tales divisores de $h$. Fuera de $h$ los índices no comparten primo y, si ninguno lo contiene, hay dos raíces distintas para $\ell\le z$. Por (4) y Mertens el término ideal cribado por pareja queda por tanto acotado por
$$
 \ll\frac{n}{p\,d_1d_2\log^2 n}\,
 F(d_1,d_2),\quad F=
 \prod_{\ell\mid h}b_\ell(v_1,v_2)
 \prod_{\ell\nmid h}\prod_{i:\ell\mid d_i}(1-1/\ell)^{-2}. \tag{8}
$$
El factor $\ell^{s'-r'}$ incorpora el cambio del mínimo común múltiplo al producto. Se usó $Q_2d_2\le n$.

Para completar (5) basta $\sum_{d_i\le T_i} F\ll T_1T_2$, quitando los filtros por positividad. Doy la justificación para no perder factores si $h$ tiene muchos divisores. Extiendo $b_\ell$ a $\ell\nmid h$ por los factores de (8), y por cero en coordenadas negativas. Sea
$$
 c_\ell(v)=\sum_{u\in\{0,1\}^2}(-1)^{u_1+u_2} b_\ell(v-u),
 \qquad c(e_1,e_2)=\prod_\ell c_\ell(v_\ell(e_1),v_\ell(e_2)).
$$
Se incluyen los primos de $h$ incluso en valoración doble cero. Por telescopaje $F(d)=\sum_{e_i\mid d_i}c(e)$. Se tiene
$$
 \sum_e |c(e)|\,\mathrm{mcm}(e_1,e_2)^{1/2}/(e_1e_2)\le n^{o(1)}.
$$
Para $\ell\nmid h$ solo aparecen exponentes cero o uno y cada uno aporta una diferencia $O(1/\ell)$, dando factor $1+O(\ell^{-3/2})$. Para $\ell\mid h$ la probabilidad es $\le\ell^{-r'}$, por lo que $|c_\ell|\le16\ell^{s'-r'}$ por monotonía de $s'-r'$. En cero vale a lo sumo $(1-1/\ell)^{-2}$ y el resto suma $O(\sum_{r'\ge1}(r'+1)^2\ell^{-r'/2})=O(\ell^{-1/2})$. Se concluye como en el filtro del §1.

Sin valores absolutos, $\sum_e c(e)/(e_1e_2)\ll1$. En cada primo la suma local es la esperanza de $b_\ell$ con dos valoraciones independientes de ley $(1-1/\ell)\ell^{-j}$, por la diferencia finita. Para $\ell\mid h$ se cancelan los factores y se suman las probabilidades de las valoraciones exactas de un mismo $x$, que dan uno ya que la cola de máximo $\ge k$ es $\le2\ell^{-k}$. Para los demás basta la convergencia absoluta anterior. Finalmente la diferencia entre $\prod_i\lfloor T_i/e_i\rfloor/T_i$ y $1/(e_1e_2)$ en valor absoluto es
$$
 \le \frac{2}{e_1e_2}
 \left(\frac{\mathrm{mcm}(e_1,e_2)}{\min T_i}\right)^{1/2},
$$
por redondeo o por la cota trivial. Su suma ponderada es $o(1)$, como se quería.

Sumar (5) sobre $p$ y $O(M^2\log^2 n)$ parejas de centros con sus bloques prueba $\sum DH^2\ll M^2n$. Cauchy con $\sqrt D$ y $H\sqrt D$ sobre $H>0$ da por (2) y (3) la primera cota de (1).

## 6. Qué falta

El coste se ha cobrado en los aciertos originales. La pérdida de $M^2$ en el momento mixto procede de olvidar qué primos se asignan a cada centro al aplicar (5). En la banda superior la pérdida de $M$ tiene el mismo origen. Las cotas permiten que la asignación seleccione una fracción pequeña de los primos de cada centro justamente donde hay muchas coincidencias. No prueban el enunciado independiente de $w$ ni ofrecen un contraejemplo. Tampoco resuelven I o II de Erdős 688.


## 7. Control finito

En este directorio se ejecutaron con Python 3 los dos modos de verificar.py. El control normal dio código 0 y CONTROL_OK. El recibo gate0_receipt.json registra 0,62 segundos con límites de diez segundos y 2 GB. Con la opción --self-test se omiten los divisores comunes mayores que uno en la reducción de la congruencia. El mismo caso restaurado pasa en modo normal. El control alterado dio código 10 y la línea siguiente.

    VIOLATION: inversa 6 2 6 6 2 6

Se comparan 4920 congruencias para módulos de 1 a 40, todos sus residuos, tres longitudes de índice y dos de cociente. Se cotejan 4752 reducciones por el teorema chino para $p=11$, con diferencias entre −5 y 5 y divisores de criba en $\{1,2,3,6\}$. Se verifica la expansión de (6a) para $1\le h,d\le50$ y cada $f\mid h$, y su necesidad para tres pares de primos con cofactores de 1 a 10. Se comprueban las medias locales truncando las valoraciones a 3 para 2, 3, 5 y 7 y diferencias de 1 a 14. Se prueban las dos transferencias por Cauchy en tres posiciones con grados de 0 a 3, la expansión de la energía por desplazamientos, el mayorante de Bonferroni en dos grupos de cuatro sucesos y los márgenes de exponentes por aritmética racional. El mayor exponente calculado para la suma ponderada es $5719/20000$.

Son controles finitos del autor. No verifican las estimaciones asintóticas ni sustituyen la revisión independiente. No se realizó auditoría del proyecto, Lean, lean_gate ni revisión entre familias.

