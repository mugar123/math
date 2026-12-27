# Cancelación digital en cualquier base lineal del modelo de ternas

Se conservan $q,L,i_j,r,b_r,\alpha_r$ de [cifras](cifras.md). Sea
$$
 \Phi(i)=\tfrac12\mathbf i^t B\mathbf i+\ell(\mathbf i)
$$
sobre $\mathbb F_q$, con $B$ simétrica y $\ell$ afín. Basta que haya una entrada no nula $B_{jk}$ con $j\le7$, $k\le11$ para tener
$$
 L^{-1}\sum_{q^{6.99}\le r\le q^7}
 \left|\sum_{\substack{0\le i<L\\ i\equiv b_r\bmod r}}
 e_q(\Phi(i))e(\alpha_r i)\right|\ll q^{-1/200}.\tag{1}
$$
En particular basta $\operatorname{rank} B\ge7$, pues de otro modo, si faltasen todas esas entradas, las primeras siete filas estarían apoyadas en la columna doce y las otras cinco añadirían a lo sumo cinco dimensiones. En [campoTernas](campoTernas.md) la relación tiene rango diez sobre la fila, así que se admite cualquier cambio afín invertible de las doce coordenadas antes de codificarlas en base $q$. Por ortogonalidad se excluye una masa positiva de encuentros en cualquiera de sus niveles, como en [cifras §1](cifras.md).

## 1. Selección de dos cifras del paso

Hay índices $1\le j,l\le7$ y $0\le b\le4$ para los que
$$
 A=B_{j,l+b}+B_{l,j+b}\ne0.
$$
Si el cuadrado superior izquierdo de siete filas tiene una entrada no nula, basta $b=0$ y tomar esa entrada, por simetría y paridad impar de $q$. En otro caso elijamos la menor columna $k\in[8,11]$ con entrada $B_{jk}\ne0$ en las siete primeras filas. Ponemos $l=7$, $b=k-7$. Si $j<7$ el segundo término es cero por minimalidad y si $j=7$ se duplica la entrada elegida.

Tomamos $H=\lfloor q^{1/40}\rfloor$. Como en [cifras (3)](cifras.md), para la media $U_r$ sobre la progresión,
$$
 |U_r|^2\ll H^{-1}+Hq^b/N_r+
 H^{-1}\sum_{a=1}^H |C_{a,r}|,
 \quad C_{a,r}=\mathbb E_s e_q(\Phi(i+q^b ar)-\Phi(i)),\quad i=b_r+rs .
$$
Se usan $0\le s<N_r$, $0\le i<L$, $N_r\ge q^5-1$ y se toma la segunda posición cíclicamente. Fijado $a$, al sumar $D=q^b ar$ se divide por patrones de llevadas como en [cifras §2](cifras.md). La fase resultante es lineal en cada caja de cifras, con vector de coeficientes
$$
 c=B(\mathbf D+\boldsymbol\epsilon),
$$
donde $\boldsymbol\epsilon$ designa las llevadas **entrantes**, fijas en cada patrón. Las constantes y los límites de los cortes de cifra pueden variar arbitrariamente.

## 2. Frecuencias parametrizadas por desplazamientos enteros

Usamos la aproximación de [cifras §3](cifras.md) para todas las cifras con $T=\lfloor q^{1.08}\rfloor$. La primera cifra se expande exactamente en Fourier sobre $\mathbb F_q$. Para las demás se excisa $\|i/q^{s-1}\|\le q^{-0.04}$ para la cifra de índice $s$. Se aplica allí el mismo argumento de discrepancia con corte $\lfloor q^{1/10}\rfloor$, incluyendo ahora $Q=q$ que da $O((\log q)/q)$ en la contribución de la resonancia exacta. La cola de Fejér a distancia $q^{-1.04}$ cuesta $O(q^{-0.04})$. Por ello el error total al promediar en $r$ con divisor $q^7$ es $O(q^{-0.04})$.

En cada frecuencia $m_s$ del desarrollo fijamos por separado
$$
 m_s=q z_s+[c_s+e_s]_q,\qquad
 |z_s|\le 2q^{0.08},\qquad |e_s|\le(q-1)/2 ,
$$
con $[\,]_q$ representante en $[0,q)$. Para la primera cifra basta $z_1=0$. El coeficiente de cada factor queda mayorado en módulo por
$$
 C(1+|z_s|)^{-1}(1+|e_s|)^{-1}
$$
por la estimación de [cifras §3](cifras.md), o por la serie geométrica para el primero. Las envolventes de los productos suman $O(\log^{24}q)$ y no dependen de los coeficientes $c_s$. Por tanto basta fijar las dos listas $\mathbf z,\mathbf e$ y controlar las resonancias
$$
 \|r\lambda(r)\|\le q^{-2},\qquad
 \lambda(r)=\sum_{s=1}^{12}m_s(r)/q^s.\tag{2}
$$
Fuera de ellas la media geométrica es $O(q^{-3})$. Se permiten tuplas fuera del corte inicial al mayorar el recuento en (2).

## 3. Recuento de resonancias en dos cifras

Para contar (2) extendemos $r$ a $0\le r<q^7$, con el extremo $r=q^7$ tratado trivialmente. Dejamos fijas todas las cifras salvo la $j$ y la $l$. Si $j\ne l$ escribimos
$$
 r=r_0+q^{j-1}t+q^{l-1}u,\qquad 0\le t,u<q .
$$
Si $j=l$ solo usamos la cifra $t$, y en los cálculos de variación por $u$ se entenderá $u=t$, una sola variable sin repetir el sumando. Sean $d=2$ o $1$ respectivamente y $M$ el número de resonancias entre las $q^d$ elecciones.

Al multiplicar $r$ por $a$ en base $q$ fijamos las llevadas salientes de las cifras variables, con a lo sumo $a^d$ posibilidades. Esto fija las demás llevadas porque las otras cifras de $r$ ya están fijas y se multiplica de abajo arriba. Así, en cada grupo, las cifras de $D$ son constantes salvo en $j+b,l+b$, donde son afines en su variable con pendiente $a$ en $\mathbb F_q$. En particular la pendiente de $m_s$ módulo $q$ respecto de $t$ es $a B_{s,j+b}$ y respecto de $u$ es $a B_{s,l+b}$, con una sola pendiente si $j=l$.

Tomamos $J=\lfloor q^{0.65}\rfloor$. Contemos los pares resonantes del mismo grupo, con la misma cifra $u$ si $d=2$, y con $t$ y $t+h$ en un mismo bloque consecutivo de tamaño $J$, $1\le h\le J$. Por Cauchy sobre bloques, grupos y la cifra fija en su caso, su número es al menos
$$
 c_0 M^2 J/(a^d q^d)-M.\tag{3}
$$
Para acotarlo por arriba fijamos $h$, el grupo y las diferencias $\Delta m_s=m_s(r+q^{j-1}h)-m_s(r)$. Estas últimas están prescritas módulo $q$, y pertenecen a $(-q,q)$ pues $z_s$ es común. Hay a lo sumo $2^{12}$ vectores. Si $d=2$ también fijamos $t$, dejando libre $u$. Si $d=1$ dejamos libre $u=t$.

Escribamos $\Delta\lambda=\sum_s \Delta m_s/q^s$. Restando las dos resonancias resulta
$$
 \left\| h q^{j-1}\lambda(r)+(r+q^{j-1}h)\Delta\lambda\right\|\le 2q^{-2}.
$$
Módulo uno el primer sumando es $h m_j(r)/q+O(J q^{-1+0.08})$, una función afín de $u$ salvo ese error. El segundo es exactamente afín de $u$, con pendiente $q^{l-1}\Delta\lambda=\Delta m_l/q+O(1/q)$ módulo uno. En conjunto se obtiene
$$
 \|C+\beta u\|\ll q^{-0.27},\qquad
 \beta=haA/q+O(1/q)\pmod1 .\tag{4}
$$
Aquí $C,\beta$ son fijos al variar $u$. Para $j=l$ las dos pendientes principales son iguales y se suman, como requiere la definición de $A$.

Si en (4) hay más de $C_1 q^{0.8}$ elecciones de $u$ para $C_1$ suficientemente grande, existe $1\le m\le q^{0.2}$ con $\|m\beta\|\ll q^{-0.8}$. En efecto el núcleo de Fejér de orden $\lfloor q^{0.2}\rfloor$ es $\gg q^{0.2}$ en la ventana de (4). Su suma sobre todos los $u$ supera $2q$, por lo que algún término no constante de Fourier tiene suma geométrica de módulo $\gg q^{0.8}$. Resulta
$$
 \operatorname{dist}(mhaA,q\mathbb Z)\ll q^{0.2}.
$$
Cada $m$ permite $O(q^{0.2})$ valores de $h<q$ por invertibilidad. Así solo $O(q^{0.4})$ valores de $h$ pueden ser excepcionales, con un conjunto que no depende de $C$, del grupo o de $\Delta\mathbf m$.

En suma los pares están acotados por
$$
 O\big(a^d q^{d-1}(J q^{0.8}+q^{0.4}q)\big)
 \ll a^d q^d J q^{-0.2}.
$$
Comparando con (3) se obtiene
$$
 M/q^d\ll a^d/J+a^d q^{-0.1}\ll q^{-0.05}.
$$
Se suma sobre las cifras fijadas. Las resonancias representan como máximo la fracción $O(q^{-0.05})$ con divisor $q^7$.

## 4. Conclusión

Sumando las envolventes y los errores de aproximación,
$$
 q^{-7}\sum_r|C_{a,r}|\ll q^{-0.04}+q^{-0.05}\log^{24}q
 \ll q^{-0.04}.
$$
Por van der Corput, $q^{-7}\sum_r|U_r|^2\ll q^{-1/40}$. Finalmente Cauchy con $\sum_r r^{-2}\ll q^{-6.99}$ da una cota $O(q^{-0.0075})$ en (1). La demostración no presupone que los pasos sean primos ni que las fases lineales ordinarias o los residuos se hayan elegido de forma independiente.

## 5. Todas las cuadráticas frente al grado centrado

Sea $\mathcal R$ una subfamilia de los primos del intervalo de (1) y sean $|w_r|\le1$. Para **cualquier** $\Phi$ cuadrática o afín en las doce cifras y frecuencia ordinaria común $\alpha$ se cumple
$$
 \left|\mathbb E_{0\le i<L} e_q(\Phi(i))e(\alpha i)
 \sum_{r\in\mathcal R}w_r(1_{i\equiv b_r\bmod r}-1/r)\right|
 \ll q^{-1/200}.\tag{5}
$$
Para rango alto la parte de los indicadores es (1). La parte de las constantes se estima aplicando (1) a residuos uniformes independientes y tomando esperanza. Para rango $t\le9$ basta [cuadratica §1](cuadratica.md), que da $O(q^{-5}\log^2 q)$ para la discrepancia lineal en esta escala. La función $e_q(\Phi)$ sobre $\mathbb F_q^{12}$ tiene a lo sumo $q^t$ coeficientes de Fourier no nulos, pues trasladar por cualquier vector del núcleo de $B$ reproduce la función por una fase constante, fijando el carácter sobre ese núcleo. Por Parseval el coste en norma uno es a lo sumo $q^{t/2}$. Cada carácter digital cuesta $O(\log^{24}q)$ en frecuencias ordinarias por la expansión completa de [cifras §3](cifras.md), sin truncar ni suavizar. Esto da (5).

Tomando $\alpha=0$ y expandiendo la igualdad $\Phi(i)=a$ por ortogonalidad se obtiene la discrepancia $O(q^{-1/200})$ en cada nivel. Para $\Phi$ no constante la fracción de posiciones del nivel es a lo sumo $2/q$ por Schwartz–Zippel. Por tanto ningún nivel puede soportar una masa positiva de encuentros de la fila. Incluso la unión de $o(q^{1/200})$ niveles de polinomios diferentes tiene masa $o(1)$ por subaditividad para los pesos positivos. Por la misma expansión de caracteres, cualquier función acotada por uno de nueve formas lineales digitales tiene discrepancia $O(q^{-1/2}\log^{26}q)$.
