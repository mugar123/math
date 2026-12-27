# B-280 · Lectura independiente de las listas genuinas

Codex, revisión matemática escrita por `lectura_ofertas`, lote 154 del 27 de diciembre de 2026 UTC. Base de reserva `7cee50954024c6d7ff1ff976b1b5998e8852e354`, copia `a248c0351afa789d114842d479b5f975de3ae1b0`, versiones 101/13/198. Clave de revisión `bbc95a85721a206a8a7c893c84d6300e4e6dcfacc080644eb8f0728c99592b92`. El [informe de producción](../../packets/ofertas_reales/informe.md) corresponde a Codex, `ofertas_reales`, lote 145, versiones 97/13/188.

**Dictamen favorable con alcance delimitado.** Reconstruí (1)–(20), incluidas las variantes con letras. En bandas plenas son condiciones necesarias. En las franjas adelgazadas son construcciones que separan dos recuentos. La distinción entre las dos pruebas de §1 del autor afecta a qué se podría refutar para avanzar.

| Paso | Lo que se puede usar |
|---|---|
| (1a)–(1d) | Para cada ley por primo fijada de antemano, el prefijo da en probabilidad muchos sitios con exactamente dos filas, incluso tras prohibiciones posteriores de parejas. Se puede fijar una masa puntual por primo. |
| (1e)–(1h) | Un intercambio previo produce una elección común de compañeros. Otra palabra alcanza la cuota en todas las opciones de cada primo bueno, con una sola excepción de masa pequeña para la palabra. La cuota se comprueba **antes** de las prohibiciones polinómicas. |
| (2)–(4b), (11)–(19b) | Hay listas íntegras de dos bandas inferiores de masas decrecientes que sobreviven a los borrados. En (19b) se fija antes de la palabra el conjunto de prueba. La función roja sigue dependiendo de la muestra. Estas listas fallan tanto la ley uniforme de (1d) como la cuota para cada opción de B-276. |
| (5)–(10d), (20) | Admito la distribución de inversos y el déficit para los centros descritos. Los tramos de (20) son consecutivos **en el orden numérico** de los primos dentro de cada clase módulo $t$. La partición en intervalos de la línea 626 requiere esta precisión. Una permutación arbitraria previa queda fuera de esta prueba. |

**Lo pendiente.** La construcción pierde $w_{P_0}\sim\rho^2/2$ y tiene $s_{S_0}\sim\rho^{12}$. En [B-276 (24a)](../../packets/muestra_comun/informe.md) se requiere $P$ plena con $w_P=o(\rho^{10})$. La variante con ambas listas añade $S$ plena, pérdida conjunta inferior $o(\rho^{10})$ y disponibilidad de opciones. No se ha refutado ese criterio ni probado su cota superior. Tampoco se ha excluido el pago de B-276 (7)–(9). Siguen abiertos el margen constante bajo $1/e$ y las dos preguntas del #688.

**Ensayo y parada.** Busqué primero errores al pasar de una hipótesis sobre una opción elegida a una conclusión sobre todas y al pasar de masa de parejas a sitios distintos. Intenté invalidar el coste de los cortes de grado, la independencia entre sitios de una fila, el redondeo de los cupos y las cotas uniformes en progresiones desplazadas. Exigí o bien un primer paso inválido con testigo, o bien la reconstrucción de cada paso bajo sus propios cuantificadores y un ejemplo discriminante para las extensiones problemáticas. Separé la reproducción del [control del autor](../../packets/ofertas_reales/verificar.py) del [control independiente](control.py).

## 1. Dominio y efecto sobre el #688

Salvo en la construcción expresamente adelgazada, con $I=\{1,\ldots,n\}$ se usan todos los primos de
$$
 S=(n^{0.368},n^{0.369}],\qquad P=(n^{0.4992},n^{0.4998}],\qquad
 Q=(n^a,n^b],\qquad a=0.501,\quad b=0.502.
$$
Los decimales en las fórmulas son racionales exactos. Escribo $\ell=\log n$, $s_F=\sum_{q\in F}1/q$, $s=s_Q$, $N=|Q|$, $K_q=n/q$, $K_0=n^{1-b}$, $\alpha=n^{-0.249}$, $L=n^{0.064}$ y $\kappa=2b-1=0.004$. La media $\mathbb E$ es sobre $I$ salvo que se especifique azar. Para una sola clase por primo de $F$ denoto por $D_F$ su grado, por $U_F$ el indicador de grado positivo y por $w_F=\mathbb E(D_F-U_F)$ la pérdida normalizada. Se permite $n\to\infty$ por sucesiones. Siempre $\rho\to0$, $\rho\ge\ell^{-1/100}$, $\sigma=\sqrt{\rho s}$ y $\gamma=\alpha\sigma$. En particular $n\gamma^2=\rho s n^b$.

Sea $X_{qz}$ la clase completa en $I$, con $1\le z\le q$ y representante $q$ para cero. Se normaliza $T_qf(z)=K_q^{-1}\sum_{x\in X_{qz}} f(x)$ incluso si $|X_{qz}|\ne K_q$. Con los residuos inferiores fijos, (1) toma **todos** los $z$ con $T_qU_P\le\rho$ para $\mathcal A_q$. De ellos, $\mathcal B_q$ conserva todos los de $T_qU_S\le\rho^{10}$. Se cuenta $M(x)$ con todas las $\mathcal A_q$, antes de cualquier borrado y sin condicionar a $q\in G=\{q:\mathcal B_q\ne\varnothing\}$. En §§1.1–1.3 del autor se fija después un conjunto $H$ de hasta $n^{0.880}$ sitios y, por cada fila, $E_{qz}\subset X_{qz}$ de tamaño $\le n^{-0.061}K_q$. Sus indicadores restantes son $I_{qz}$. El supuesto es $s_G=s-o(1)$. En la versión con $S$ sola se recalculan **ambas** listas con la prueba de $S$ y se vuelve a calcular $M$.

Para justificar la entrada sobre primos, la valuación de $\binom{2m}m$ paga $\log p$ por cada potencia $p^j\in(m,2m]$, con coste $\le m\log4$. Sumar diádicamente da $\sum_{p^j\le Y}\log p=O(Y)$ y separando en $\sqrt Y$, $\pi(Y)\ll Y/\log Y$. La identidad de $\log(\lfloor Y\rfloor!)$ por factores primos permite sustituir los pisos por $Y/p^j$ a coste $O(Y)$. Para $j\ge2$ basta la convergencia de $\sum_{r\ge2}\log r/(r(r-1))$. Por integración de $\log$ queda $\sum_{p\le Y}\log p/p=\log Y+O(1)$. Por Abel, en $(n^u,n^v]$ de exponentes positivos fijos la masa vale $\log(v/u)+O(1/\ell)$. El mismo cálculo entre $n^b/\ell^3$ y $n^b$ da $O(\log\ell/\ell)$. Restando la fórmula ponderada en $Y$ y $Y/C$ con $C$ fijo suficientemente grande se obtienen $\asymp Y/\log Y$ primos en ese intervalo. En particular $N\asymp n^b/\ell$.

Si $w=w_{P\cup S\cup Q}\to0$, tomo $\rho=\max(w^{1/11},\ell^{-1/100})$. Se cumple $w\le\rho^{11}$. Puntualmente $D_QU_C\le(D_{P\cup S\cup Q}-1)_+$ para $C=P,S$. La masa de clases altas originales que faltan es por tanto $\le w/\rho + w/\rho^{10}=o(1)$, pues $1/(qK_q)=1/n$. Esto prueba la hipótesis de $G$ sin una tasa dada. Vale con $S,Q$ solamente usando ese $w$ y suprimiendo el primer coste.

En una casi cobertura de $[1,n]$ con $n^{c_n}<p\le n$, $c_n\to1/e$ y $o(n)$ huecos, las incidencias totales son $(1+o(1))n$ por la misma suma parcial y un redondeo de $O(\pi(n))$. Restar el número de sitios cubiertos deja $o(n)$ de exceso, también en las tres bandas contenidas eventualmente en el corte. Excluir toda sucesión con $w\to0$ daría por extracción $w\ge\eta>0$ en todos los tamaños grandes para toda elección. A $\tau=\exp(-1-\eta/2)<1/e<0.368$, el total sería $(1+\eta/2+o(1))n$ y el exceso al menos $\eta n$. Por ello quedarían $(\eta/2-o(1))n$ huecos como mínimo. La monotonía en el corte daría $\limsup\varepsilon_n\le\tau$ aun cuando el supremo no se alcance. Solo la implicación se ha demostrado.

## 2. Reconstrucción de las entradas comunes

### 2.1. Ternas truncadas de B-253

Rehice [B-253 (1)](../../packets/copias_filas/informe.md) en el [alcance adoptado](../../packets/copias_filas/alcance.md) con la [precisión de su lector](../lectura_copias/informe.md). Para $m$ primos en $(R,2R]$, $R\ge2$, $n<R^3$, una clase por primo y grado local $d$, se pone $k=\lceil n/R^2\rceil$, $B=\sqrt{mk}$. Se necesita
$$
 \sum_{x\in I}d(x)(d(x)-1)\min((d(x)-2)_+,2k)\le24m^2 B.
$$
No se requiere $m\le k^2$.

Cada pareja no ordenada tiene producto distinto $M$ y representante $z\in[1,M]$. En cada $z+tM\in I$, $0\le t<k$, se marcan tantos otros primos como indica el mínimo. Un tercero no se repite en una fila, pues el producto triple excede $n$. El lado izquierdo cuenta dos veces las marcas. El tope trivial $m^3$ basta si $k\ge m$ o $B<5$. En lo sucesivo $k<B<m\le R$, usando que los primos son impares.

* En las filas de más de $23B$ marcas tomo las $k$ copias $(M,z+jM)$, $0\le j<k$. Ambas coordenadas son $\le4R^2 k\le R^5$. Para el tercer primo $r$ y $\tau=t-j$, cada copia marcada satisface $Y+\tau X=a_r\bmod r$. Hay $2k-1$ pendientes posibles.
* Para $l=\lfloor B/5\rfloor$, $J=\binom{l+2}2$, un menor no nulo de orden $J$ de la evaluación en grado $\le l$ tendría módulo $\le R^{(5l+4)J}$ por expansión, pues $J\le R^4$. Si $v_r$ filas del menor llevan la marca $r$, su rango módulo $r$ es $\le J-v_r+(2k-1)(l+1)$ restringiendo a las rectas. Restar combinaciones enteras de una base modular aporta un factor $r$ por unidad de defecto de rango. Sumando sobre los primos, el logaritmo en base $R$ dividido por $J$ sería $>23B-4B^2/(l+2)>3B>5l+4$. Por tanto hay una relación $G_0\ne0$ de grado $\le l$ en todas las copias.
* Con $T^jh(X,Y)=h(X,Y+jX)$, las bases anulan los $T^jG_0$. Salvo $l^2$ bases, anulan su máximo común divisor. Para verlo, divido por él y combino racionalmente los cocientes para obtener un polinomio coprimo con el primero. Basta evitar un número finito de subespacios propios, uno por factor irreducible. Dos polinomios coprimos de grados $a',b'$ comparten a lo sumo $a'b'$ puntos racionales. En efecto, sobre cualquier selección finita de puntos un cambio $X'=X+cY$ separa abscisas y hace constantes no nulos los coeficientes principales en $Y$ evitando finitos $c$. El determinante de Sylvester es no nulo por Gauss y coprimalidad, se anula en las abscisas y tiene grado $\le 2a'b'+\binom{a'}2+\binom{b'}2-\binom{a'+b'}2=a'b'$, sumando los grados por columnas como en [B-241 §3.1](../../packets/curvatura/informe.md). Un cociente constante no nulo elimina directamente las excepciones. Descarto hasta $l$ bases más por los factores verticales.
* Los factores irreducibles no verticales de $G_0$ se agrupan por órbitas de $T$ salvo escalares. El coeficiente líder en $Y$ y el siguiente excluyen períodos no nulos en característica cero. Solo para un factor $T^b h$ **del máximo común divisor** se exige que todos los índices $b-k+1,\ldots,b$ aparezcan en $G_0$. En cada órbita guardo la clase módulo $k$ de menor cardinal entre los índices de factores distintos. Su producto conjunto tiene grado $d'\le l/k$ y anula una copia por fila superviviente, la de $j=b-c$ para el índice guardado $c$ de ese bloque. Si hay filas, $d'\ge1$.
* Para las copias así seleccionadas el rango $m'$ en grado $2d'$ con $J'=\binom{2d'+2}2$ columnas cumple $m'/(J'-m')\le3d'/(d'+2)<3$ por los múltiplos de la relación anterior. La caja de coeficientes entre cero y $N'=\lfloor R^{48d'}\rfloor$ da en $m'$ filas independientes a lo sumo $((N'+1)R^{16d'})^{m'}<(N'+1)^{J'}$ imágenes, por $3J'\le18R\le R^6$. La diferencia de dos entradas con igual imagen da una relación entera no nula de altura $\le N'$ y grado $1\le D'\le2d'$.
* Su forma principal en $(1,-\tau)$ es un polinomio no nulo en $\tau$ de altura evaluada $\le R^{52d'}$ para $|\tau|<k$. Sus ceros enteros cuestan como máximo $2d'\cdot2k$ marcas por fila y los divisores primos de los demás valores a lo sumo $52d'(2k-1)$. El total es $\le108l<23B$. En cada otra etiqueta $(r,\tau)$ la restricción a la recta tiene $\le2d'$ raíces módulo $r$. Cada raíz contiene a lo sumo $m/2$ parejas de productos porque un extremo determina al otro en un intervalo de longitud $R<r$. Solo se conserva una copia por fila. Estas marcas cuestan en total $\le 2m^2l$. Las filas descartadas cuestan $\le(l^2+l)m\le2m^2B/25$. Sumando $23B\binom m2$ para las demás cuentas se llega a $\le11.98m^2B$ marcas. Duplicar prueba la cota.

### 2.2. Momentos, criba y cortes

El resto chino da $n/(pr)+O(1)$ por pareja de primos distintos. Por ello, para $C=S,P$,
$$
 \mathbb E D_C=s_C+O(|C|/n),\quad
 \mathbb E D_C(D_C-1)=s_C^2+O(n^{-0.0004}),\quad
 \mathbb E D_SD_P=s_Ss_P+O(n^{-0.0004}).
$$
Incluí la diagonal recíproca $\sum p^{-2}$. Además $T_qD_S(z)=s_S+O(|S|/K_q)$ en cada clase. Para cualquier elección alta parcial de grado $Y$, la diagonal es $O(1)$ y las parejas distintas dan $\le N^2/n$, pues $qr>n$. Así $\mathbb E Y^2\ll n^\kappa$. Por convexidad esto cubre también sumas de filas con pesos de suma $\le1$ por primo y borrados, sorteando una o ninguna clase.

En (18) las fracciones $j/q$ no nulas están separadas en el círculo por $n^{-2b}$ como mínimo. Con $F(t)=\sum_{x\in I}g(x)e^{2\pi ixt}$, $|F|^2$ en cada punto se acota por su media en el arco centrado de esa longitud más $\int 2|FF'|$ en él. La disjunción de interiores y Parseval dan $\sum |F(j/q)|^2\le(n^{2b}+4\pi n)\sum |g|^2$. Dividir por $n^2$ y aplicar Parseval en cada módulo da (18) con $13>4\pi$. La norma cuadrática dual usa la media en $I$, por lo que su constante al cuadrado es $\le n^\kappa+13$.

Para $U_P$, la media es $\ge s_P-s_P^2+o(1)$, separada de cero. Las opciones de $\mathcal A$ se apartan de esa media en una constante y (18) da $v=\sum_q|\mathcal A_q|/q\ll n^\kappa$. La suma de cuadrados de coeficientes de $M-v$ en las frecuencias no nulas es $\le v$ por Parseval en cada módulo. La cota dual y el término constante dan $\mathbb E M^2\ll n^{2\kappa}$, luego $|\{M>L\}|\ll n^{0.880}$. Con $S$ sola se aplica la misma cuenta a $U_S$ y a las listas recalculadas.

En cada banda diádica de $S$ iniciada en $R\ge n^{0.368}$, con la última recortada, se cumplen $n<R^3$, $k\ge n^{0.262}$. El segundo miembro de B-253 es $O(n^{1/2}R^{3/2})\ll n^{1.0535}$. Para $D=D_S$, $D_*=D1_{D\le n^{0.0576}}$,
$$
 \mathbb E D_*^3\le n^{0.0535+o(1)},\qquad
 \mathbb E(D-D_*)^2\le n^{-0.0041+o(1)}.
$$
En la parte baja el cubo de cada grado local se domina por una constante por el sumando truncado más el grado. El cubo de la suma pierde a lo sumo el cuadrado del número de bandas. En la alta algún grado local es $\gg D/\ell$ y su término truncado es $\gg D^2n^{0.0576}/\ell^3$. Basta sumar y dividir por $n$.

Quedan tres costes uniformes en la media de $DY$. Por Cauchy, la cola cuesta $n^{-1/20000+o(1)}$. Por Hölder de órdenes $3,2,6$, $D_*Y$ sobre $H\cup\{M>L\}$ cuesta $n^{(2\cdot0.0535+3\cdot0.004-0.120)/6+o(1)}=n^{-1/6000+o(1)}$. Los borrados locales cuestan $\le s n^{0.0576-0.061}$. Son pequeños frente a cualquier potencia fija de $\rho$. Al sumar máximos por primo se elige una opción que maximice el coste en cada primo y se aplica la misma estimación a esa selección. No hace falta sumar el coste de todas las opciones.
## 3. Qué aporta B-276 y dónde cesa el argumento

Rehice el antecedente de las líneas 32–40 de B-280. En esta sección los números de fórmulas se refieren a [B-276](../../packets/muestra_comun/informe.md). Para su teorema con repetición se empieza con $|H|\le n^{0.880}/4$, $|E_{qz}|\le n^{-0.061}K_q/2$ y se permite un suplemento común $\le n^{-0.100}K_q$ por fila. Estas reservas no se presuponen en los resultados propios de B-280.

### 3.1. El equilibrio y la palabra inicial

En $W_0=\{x\notin H:1/\rho\le M\le L,\ D>0\}$, para $Z=\sum v_{qz} I_{qz}$ con pesos no negativos sobre $\mathcal B_q$ y $u_q=\sum_z v_{qz}\le1$, se obtiene
$$
 \mathbb E 1_{W_0}DZ=s_S\sum_{q\in G}u_q/q+o(\sqrt\rho).
$$
A los costes anteriores se añade $\mathbb E U_SZ^2 1_{M<1/\rho}\le s\rho^9$, ya que $Z\le M$ y $\mathbb E U_SZ\le s\rho^{10}$. Cauchy da el error de (12).

Pongo $R=n^{0.05775}$, $h(y)=\min(y,R)$. En (13) se minimiza la media sobre $I$ de $1_{W_0}2\int_0^Z h(y)\,dy$ menos $2\rho\sum_q(\log u_q)/q$. La barrera excluye las caras $u_q=0$ para cada $n$ fijo y la compactación por esas caras garantiza existencia. Con $P_{qz}=T_q(1_{W_0}h(Z)I_{qz})(z)$, la derivada es $2(P_{qz}-\rho/u_q)/q$. En $u_q<1$ se puede aumentar cualquier coordenada, incluso nula, y se deduce $u_qP_{qz}\ge\rho$. En las positivas se puede disminuir, lo que da la desigualdad contraria aun en los saturados. Para $F_1=\{q:u_q=1\}$,
$$
 \rho(s_G-s_{F_1})\le B=\mathbb E1_{W_0}Zh(Z)
   =\sum_{q,z}v_{qz}P_{qz}/q\le\rho s_G.
$$
Sustraigo $U_S$ en (12) a coste $\le s\rho^{10}$. En $Z\le R$ uso $\mathbb E(D-U_S)^2\le s_S^2+o(1)$ y Cauchy para obtener $(s_S+o(1))\sqrt B$. En $Z>R$ retiro la cola de $D$, y queda a lo sumo $n^{0.0576}B/R$. Así $s_{F_1}\le\sum u_q/q\le(1+o(1))\sqrt{\rho s}$ y $B\sim\rho s$.

Se congela una sola opción $z_q$ por primo redondeando independientemente con probabilidades $v_{qz}/u_q$. Para $Z_0=\sum u_q I_{qz_q}$ y $a_0=1_{W_0}\min(1,R/Z)$ con mínimo uno en $Z=0$, se puede exigir $a_0 Z_0\le 2R$ y error absoluto $\le\rho^2$ en todos los $P_{qz}$ al usar $a_0 Z_0$ en lugar de $1_{W_0}h(Z)$. En efecto, para una suma independiente de variables en $[0,1]$ de media total $m$, el logaritmo del momento exponencial centrado es $\le mt^2$ si $|t|\le1$, por convexidad, $e^t\le1+t+t^2$ y $\log(1+y)\le y$. Por sitio el fallo es $\le e^{-cR}$. Por fila la contribución propia fluctúa a lo sumo $\rho^{10}K_q$ al restringir a $U_S$. Las demás etiquetas aportan cada una a lo sumo uno antes de dividir por $K_q$, por unicidad del encuentro. El fallo es $\le2\exp(-c\rho^4 K_q^2/N)$ y $K_q^2/N\ge n^{0.494}$. Una unión polinómica basta.

Si se quitan después $O(n^{0.880})$ sitios globales y hasta $n^{-0.100}K_q$ incidencias por fila, escribo $a',I',Z',P'$ para los datos restantes. Para una opción de máxima disminución por primo, con grado de prueba $Y$, la pérdida ponderada de precios en (17) se controla por
$$
 O(R n^{-0.060+\kappa/2}+R n^{-0.100}+n^{(0.064-0.100+\kappa)/2}).
$$
El primer coste usa $2R$ y Cauchy sobre los sitios globales. El segundo es por la propia fila. Para el tercero, $Z_0-Z'\ge0$ tiene media $\le s n^{-0.100}$ y vale a lo sumo $L$ en $W_0$. Cauchy contra $Y$ basta. El primer exponente es $-0.00025$. Por Markov la disminución por primo es $\le\rho^2$ salvo masa $o(1)$. Fuera también de los saturados queda $u_qP'_{qz}\ge\rho-2\rho^2$ para toda opción. Al sumar en $z_q$ se tiene la cota superior por haber elegido en el soporte positivo y se obtiene $B'=\mathbb E a'(Z')^2\sim\rho s$.

Se muestrea cada primo con probabilidad $\alpha u_q$ y se acepta cada sitio de exactamente dos filas mediante moneda independiente de probabilidad $a'(x)$. La esperanza de la masa es $\le(1+o(1))\gamma$, con varianza $\le n^{-a}\mathbb E_{\rm azar}s_T=o(\gamma^2)$. El tamaño medio es $\le\alpha N$. Para la suma ponderada de parejas antes de las monedas la media es $\sim \alpha^2 nB'/2$, descontando una diagonal de hasta $n s\rho^{10}$ antes del factor $\alpha^2/2$. La varianza es a lo sumo la media más $O((\alpha N)^3)$, pues cada pareja contribuye a lo sumo uno y dos parejas distintas dependientes requieren tres etiquetas. Vale $3(b-0.249)=0.759<2b$. Una tercera fila cuesta en esperanza a lo sumo la fracción $\alpha L=o(1)$ de la media. La varianza condicional de las monedas no excede su media. Se obtiene $|V|\sim n\gamma^2/2$ con probabilidad $1-o(1)$.

El precio $\lambda=1/Z'$ en $Z'\ge\rho^{-8}$ y cero fuera satisface $\lambda Z'\le1$ y $\lambda\le\rho^8$. En una opción de $q$, condicionado solo a que $q$ esté ausente, pongo $Z_-=Z'-u_qI'_{qz_q}$. La probabilidad de dos filas ajenas y aceptación es al menos
$$
  a'\alpha^2(1-\alpha)^L(Z_-^2-Z_-)/2.
$$
En precios positivos $\lambda(Z_-^2-Z_-)\ge Z'-3$. Omitir los sitios de precio cero en la suma de carga cuesta $\le\rho^{-8}\rho^{10}K_q$ y descontar el tres cuesta $\le3\rho^{10}K_q$. La media del pago de la fila es al menos $\alpha^2 K_q(\rho-O(\rho^2))/2$. Congeladas las clases, cada otro primo solo puede intervenir en un sitio de la fila. Al dividir por $\rho^8$, la cola relativa $\rho$ cuesta $\le\exp(-c\rho^{-5} n^b/q)$. Se suman los fallos conjuntos con la ausencia del correspondiente $q$ para $q\le n^b/\ell^3$ y todas sus opciones. El extremo omitido y $T$ tienen masa $o(1)$. Esto da (6).

Para obtener la necesidad que contrasta con (24a), basta sumar (6) **en la opción elegida** para los primos buenos. La suma es $\ge(1-o(1))|V|$, cada sitio paga $\le1$ y en $M<\rho^{-8}$ paga cero. Por tanto hay al menos $(1/2-o(1))n\gamma^2$ sitios con los dos cortes y grado por lo menos dos ya antes de suplementar los borrados. La suma de déficits de la marginal normalizada respecto de $1/(sq)$ es $o(1)$ por (6). Al no exceder uno el pago total normalizado, su exceso positivo tampoco supera ese déficit. Es (8) sin exclusiones. Sumando sobre una familia y quitando $J\subset V$ a coste $\le|J|$ se obtiene (9). La cuota (7) por sí sola permitiría cobrar varias veces la misma capacidad.

El cuantificador preciso de (24a) es el siguiente. Para cada sucesión de elecciones de $P$ plena con $w_P=o(\rho^{10})$ y $\rho$ como en §1, se buscarían borrados iniciales de los tamaños de B-276 §1 y una subsucesión con $0<\epsilon<1/2$ fijo en la que **toda** palabra $T\subset Q$ de longitud $\le\lceil4\alpha N\rceil$, masa $\le(1+\epsilon)\gamma$ y opciones $y_r\in\mathcal A_r$ tenga
$$
 \#\{x\notin H:\rho^{-8}\le M(x)\le L,\ \sum_{r\in T}I_{r y_r}(x)\ge2\}
 \le(1/2-\epsilon)n\gamma^2.
$$
Para la variante de las $\mathcal B_r$ hay que añadir las premisas de ambas bandas inferiores indicadas al comienzo. Con $w\to0$ de las tres bandas y la elección de $\rho$ del §1, la palabra anterior contradice cualquiera de estas cotas en su dominio respectivo. La necesidad de B-280 (1b) da también la contradicción directamente porque la palabra muestreada en el prefijo tiene longitud $n^{0.252+o(1)}=o(\alpha N)$, su masa es $\sim\gamma$ y $M\ge Z\ge\rho^{-9}$ en $W$.

### 3.2. Prohibiciones y repetición en B-276

Para polinomios enteros primitivos irreducibles distintos salvo signo de grado positivo $\le d_0$ y altura $\le n^{h_0}$ con $d_0,h_0$ fijos, hay un número polinómico de candidatos. Los conjuntos $G_f=\{q:q\mid f(z_q)\}$ se intersectan dos a dos en $\le C$ primos. En efecto, el determinante de $(U,V)\mapsto Uf+Vg$ en grados menores que $\deg g,\deg f$ con salida de grado $<\deg f+\deg g$ es entero, no nulo por coprimalidad, y de módulo $\le(2d_0)!\,n^{2d_0h_0}$. Si hay raíz común módulo $q$, la evaluación anula la imagen pero no la constante uno. Por tanto $q$ divide el determinante incluso con descenso de grado. Es el uso preciso de [B-262 §2](../../packets/momento_filas/informe.md). Si $f(x)\ne0$, solo $O_{d_0,h_0}(1)$ primos incidentes en $x$ pueden pertenecer a $G_f$ por la altura de $f(x)$.

En cada bloque diádico $J$ marco como grande la pertenencia a $G_f$ cuando $|J\cap G_f|>2\sqrt{C|J|}$, con $C\ge1$. Si hay $k$ polinomios grandes y $m_q$ marcas grandes de $q$,
$$
 2k\sqrt{C|J|}\le \sum_{q\in J}m_q
 \le |J|+\sqrt{|J|\sum_{q\in J}m_q(m_q-1)}
 \le |J|+k\sqrt{C|J|}.
$$
Así $\sum m_q/q\le4s$, hay $O(\sqrt{|J|})$ grandes por bloque y cada polinomio tiene $O(\sum_J\sqrt{|J|})$ incidencias pequeñas. La última suma es $\ll n^{b/2}/\sqrt\ell$ por la cota de primos y progresión geométrica. Tomo $D_0=C' n^{b/2}/\sqrt\ell$ que domine las dos cuentas globales.

Las raíces enteras de polinomios con marcas grandes quitan $O(D_0)$ sitios. Las demás parejas que comparten un polinomio con una marca grande en uno de los extremos cuestan $\ll\sum m_q\rho^{10}K_q\ll n\rho^{10}$ encuentros en $W_0$. Cada pareja entra con probabilidad $\le\alpha^2$. Para parejas de un tercero y un compañero se exige otro compañero. Se usa $\alpha^2 u_r Z'$ para esa probabilidad y $\lambda Z'\le1$ para el pago. El coste esperado de las dos operaciones es $O(\alpha^2 n\rho^{10})=o(n\gamma^2)$ sobre **todo** el universo de marcas grandes.

Para los conjuntos $R_f$ de incidencias pequeñas, $|R_f\cap T|\le3\alpha D_0$ simultáneamente salvo probabilidad $o(1)$ porque $\alpha D_0\gg n^{0.002}/\sqrt\ell$. Para una fila $r$ y $f$ la suma de los pagos posibles de terceros en $R_f\setminus\{r\}$ sobre los sitios con algún otro compañero tiene sumandos acotados por uno e independientes por sitio. Su media es $\le\alpha D_0$ por $\lambda Z'\le1$ y la unicidad del encuentro de cada tercero con $r$. La misma cola da la segunda desigualdad de (24) para todos $r,f$. El coste tras elegir a posteriori hasta $n^{1-b}$ polinomios es $\le2n^{1-b}(3\alpha D_0)^2\ll n^b/\ell=o(|V|)$. Así (8) sobrevive en la opción escogida y se vuelve a (6) en esa opción por Markov. Esto no extiende las tres exclusiones a todas las opciones.

Para repetir se quitan globalmente los $V$ ya obtenidos. En cada sitio con dos o más filas de la nueva palabra fuera de los anteriores y fuera del nuevo $V$ se quitan sus incidencias de la palabra. Incluir aquí los de grado mayor evita que un borrado posterior genere dobles no previstos. Ningún $V$ elegido se modifica en pasos siguientes. Por fila usada el coste es $\le|T|-1$. Hasta $\sum|V|\ge n^{0.880}/2$ bastan $J_*=\lceil4 n^{0.880-b}/(\rho s)\rceil$ pasos. Condicionando cada paso al éxito, de probabilidad $\ge1/2$ por Markov en la longitud y las demás estimaciones uniformes, cada primo se usa con probabilidad condicional $\le2\alpha$. Se congela también al llegar a $l=\lceil n^{0.140}\rceil$ usos. La unión de las alarmas cuesta $\le N(2\alpha J_*)^l/l!=o(1)$ porque $\alpha J_*\ll n^{0.129}/\rho$. El coste local es $O(n^{0.393}/\ell)=o(n^{-0.100}K_q)$. Esto explica el suplemento común y por qué las excepciones de primos pueden variar entre palabras. El criterio de una palabra usado en B-280 no necesita repetir el muestreo.
## 4. Las dos construcciones de masa fija de B-280

### 4.1. Ley dada, (1a)–(1d)

Tomo el prefijo $F$ de $G$ hasta masa $\sigma$. El exceso es $\le n^{-a}$. Para todo $\theta\in(0,b-a)$ fijo, $G\cap(n^a,n^{a+\theta}]$ conserva masa separada de cero porque $s_{Q\setminus G}=o(1)$. Así $\max F=n^{a+o(1)}$ y $|F|=n^{a+o(1)}$ por $|F|\ge n^a s_F$. Primero se fija $\theta$, sin imponer una tasa al término ausente. El prefijo no necesita agotar $G$.

Para cada $q\in F$ fijo una distribución $\pi_{qz}$ en $\mathcal B_q$ y escribo $Z_q=\sum_z\pi_{qz}I_{qz}$, $Z=\sum Z_q\le M$. Las leyes, $H,E$ y
$$
 W=\{x\notin H:M\le L,\ \min(D_S,Z)\ge\rho^{-9}\}
$$
se fijan antes del sorteo. Se tiene $0\le Z_q\le1$ y $\mathbb E U_SZ\le\rho^{10}s_F$. El recuento en toda fila da la media de $D_SZ$ antes de recortar y el §2 paga los costes de potencia. Quitar $D_S<\rho^{-9}$ cuesta $\le\rho s_F$. En $Z<\rho^{-9}$ la media de $U_SZ^2$ restringida a esa zona es $\le\rho s_F$ y Cauchy da coste $O(\sqrt{\rho s_F})=O(\rho^{3/4})=o(\sigma)$. En consecuencia
$$
 \mathbb E1_W D_SZ=(s_S+o(1))\sigma.
$$
Esta es (1c). Retirar $U_S$ cuesta como máximo $\rho^{10}s_F$. Como $(D_S-U_S)^2\le D_S(D_S-1)$, Cauchy da $\mathbb E1_W Z^2\ge(1-o(1))\sigma^2$. La diagonal por primo es $\mathbb E1_W\sum_q Z_q^2\le\mathbb E U_S Z=o(\sigma^2)$. Resulta (1d),
$$
 \mathbb E1_W\sum_{q\ne r} Z_q Z_r\ge(1-o(1))\rho s.
$$

Se sortean independientemente las clases en $F$ y además se retiene cada primo independientemente con probabilidad $\alpha$. El tamaño de $T$ tiene media $\alpha|F|=n^{0.252+o(1)}$ y varianza a lo sumo la media. La masa tiene media $\alpha s_F\sim\gamma$ y varianza $\le n^{-a}\alpha s_F=o(\gamma^2)$. Para las parejas no ordenadas en $W$ la media es
$$
 m_0=\frac{\alpha^2 n}2\mathbb E1_W\sum_{q\ne r}Z_q Z_r
 \ge(1-o(1))n\gamma^2/2.
$$
Las aportaciones por pareja son cero o uno. No se necesita independencia entre sitios de una fila de prueba en este sorteo. Pares disjuntos son independientes y pares distintos con una etiqueta común exigen tres inclusiones. La varianza es $\le m_0+O((\alpha|F|)^3)=o(m_0^2)$ por $3\cdot0.252<2b$. Fijada la presencia de una pareja en $x$, el riesgo de recibir otra fila es $\le\alpha Z(x)\le\alpha L=o(1)$. Markov quita $o(m_0)$ parejas con probabilidad $1-o(1)$. Las supervivientes son sitios distintos.

Para las prohibiciones fijo las clases sorteadas de todo $F$ y dejo pendientes las inclusiones. Repito el §3.2 con $F$ en vez de $G$. Ahora $\sum_J\sqrt{|J|}\le n^{a/2+o(1)}$. Las raíces enteras grandes se descuentan por sitio **una vez retiradas las parejas con una tercera fila**. Las demás parejas con marca grande cuestan en esperanza $O(\alpha^2 n\rho^{10}s_F)=o(n\gamma^2)$ usando $W\subset\{U_S=1\}$. Si $0<\delta\le0.001$, las incidencias pequeñas por polinomio son eventualmente $\le D_*=n^{a/2+\delta/4}$. A lo sumo $3\alpha D_*$ de ellas quedan en la muestra simultáneamente para todo el universo salvo probabilidad $o(1)$, por la cola exponencial y $\alpha D_*=n^{0.0015+\delta/4}$. El adversario puede elegir entonces hasta $n^{1-a-\delta}$ polinomios. Las parejas que pierde por los dos extremos pequeños son
$$
 \le n^{1-a-\delta}(3\alpha D_*)^2=9 n^{b-\delta/2}=o(n\gamma^2).
$$
Mayores $\delta$ reducen el presupuesto. La estimación condicional es uniforme en las clases congeladas y se puede descondicionar. Queda (1b) incluso para $n^{1-b}$ prohibiciones. La conclusión es uniforme para cada ley dada bajo las hipótesis, sin afirmar un mismo sorteo bueno para todas las leyes.

**Versión ponderada.** Si además $w_{P\cup S}=o(\rho^{10})$, tomo $\omega=1$ cuando $D_P\ge\rho^{-9}$ y $\omega=\rho$ en los demás sitios. Para $g_C=(D_C-U_C)/s_C$,
$$
 \mathbb E g_S^2\le1+o(1),\qquad
 \mathbb E(g_P-g_S)^2=O(w_{P\cup S}+n^{-0.0004}).
$$
En una banda el exceso al cuadrado es el segundo factorial menos el exceso. En el producto cruzado se quita precisamente $D_P+D_S-1$ cuando aciertan ambas, y cero en los demás sitios. Se aplican los recuentos del §2.2, como en [B-271 §3.1](../../packets/vecinos_altos/informe.md). Así
$$
 \mathbb E g_S^2 1_{D_P<\rho^{-9}}
 \le 2\mathbb E(g_P-g_S)^2+2\rho^{-9} w_P/s_P^2=o(\rho).
$$
Se obtiene $\mathbb E(g_S^2/\omega)\le1+o(1)$. Cauchy con $g_S/\sqrt\omega$ y $1_W Z\sqrt\omega$ prueba (1d) ponderada. La diagonal y los costes de prohibiciones no crecen y la varianza se estima con la media ponderada porque $0\le\omega\le1$. El control de triples es relativo a esa media. Esto da (1b) ponderada y no autoriza sustituir $\rho$ por cero.

### 4.2. Intercambio entero, (1e)–(1g)

Parto $Q$ en $O(\ell/\rho)$ bloques de razón $1+\rho$. Para $\beta=\sigma/s_G$ elijo $m_J=\lfloor\beta |J\cap G|\rfloor$ por bloque. Cualquier familia $F_*$ así obtenida tiene $|F_*|\le\beta N$ y masa entre $\beta s_G/(1+\rho)-O(n^{-a}\ell/\rho)$ y $(1+\rho)\beta s_G$, luego $s_{F_*}\sim\sigma$. Los bloques con $m_J=0$ aportan a $G$ como máximo $O(n^{-a}\ell/(\rho\beta))=o(1)$.

Con $R_0=\log(1/\rho)$, $c_D=\rho^{-10}/R_0$, $c_Y=\rho^{-9}/R_0$, sea
$$
 V=\{x\notin H:M\le L,\ c_D\le D_S\le n^{0.0576}\},\qquad
 k(x)=\left\lceil\max(\rho^{-9},\sqrt{c_Y D_S(x)})\right\rceil .
$$
Elijo simultáneamente $F_*$ y sus opciones $y_r$ maximizando $\sum_V D_S\min(Y,k)$ para $Y=\sum_{r\in F_*}I_{r y_r}$. Basta un máximo respecto de intercambios individuales, incluidas las sustituciones de opción de un mismo primo. En el mismo bloque, para $q$ no elegido cambio cualquier $r$ elegido por $q$ en la mejor opción. Para $q$ elegido tomo $r=q$. Quitar $r$ cuesta exactamente $\sum_{V,Y\le k} I_{r y_r}D_S$, incluyendo la igualdad. Añadir la opción siguiente gana como mínimo su suma en $V\cap\{Y<k\}$ evaluada antes de quitar. En los sitios compartidos la reducción previa del grado solo puede aumentar el beneficio. Esta es (1g).

Al promediar en los posibles $r$ para los no elegidos y usar el propio para cada elegido, cada $r$ cuesta $|J\cap G|/m_J\le 2/\beta$. Por tanto la suma de los máximos dividida por $n$ es
$$
 \le(2/\beta)\mathbb E1_{V,Y\le k}D_SY.
$$
Las opciones de los compañeros satisfacen $\mathbb E U_S Y\le\rho^{10}s_{F_*}$. En $Y\le2\rho^{-9}$ la esperanza sin $2/\beta$ es $O(\sqrt{\rho s_{F_*}})$ por Cauchy. En $Y\le2\sqrt{c_YD_S}$ uso $(D_SY)^3\le4c_Y D_S^4 U_SY$. Por Hölder el coste es $O((c_Y\rho^{10}s_{F_*})^{1/3})=O(\rho^{1/2}R_0^{-1/3})$. Estos casos cubren el techo entero para $n$ grande. Ambas cantidades son $o(\sigma)$, luego con $2/\beta$ dan $o(1)$.

En $D_S<c_D$ cada opción cuesta $\le K_q/R_0$ y el resto de recortes se paga por el §2.2 eligiendo una opción de coste máximo por primo. Por Markov respecto de $1/q$, el error normalizado por $K_q$ es $o(1)$ en **todas** las opciones a la vez salvo primos de masa $o(1)$. En efecto, si la suma de máximos normalizados ponderados es $\epsilon_n\to0$, basta umbral $\sqrt{\epsilon_n}$ cuando es positiva. Queda (1e) en $W_*=V\cap\{Y\ge k\}$ por la cuenta de $T_qD_S$. La cota superior de $D_S$ da al menos $(s_S-o(1))K_q n^{-0.0576}$ sitios distintos por opción.

### 4.3. Monedas de sitio, (1h)

Para las propias filas seleccionadas se necesita un error $o(\sigma)$ aunque la excepción de (1e) solo se expresó en masa $o(1)$. Se vuelve a las dos estimaciones **sin** $2/\beta$, al coste $s_{F_*}/R_0$ y a los de potencia. Así
$$
 \mathbb E1_{W_*}D_SY=(s_S+o(1))\sigma,\qquad
 B_1=\mathbb E1_{W_*}Y(Y-1)\ge(1-o(1))\sigma^2.
$$
La segunda desigualdad sigue del mismo Cauchy de (1c), descontando $U_S$ y luego la diagonal de los elegidos.

Se reserva en $W_*$ la probabilidad $a_0=c_YD_S/Y^2\le1$ y cero fuera. Su coste es
$$
 \mathbb E a_0Y(Y-1)\le\frac{c_Y}{c_D-1}\mathbb E D_S(D_S-1)
 \le(s_S^2+o(1))\rho<\rho s/2,
$$
por $2/368^2<1/502$, $\lim s_S\le1/368$ y $\lim s\ge1/502$. Interpolar entre $a_0$ y $1_{W_*}$ permite alcanzar exactamente $\min(B_1,\sigma^2)\sim\sigma^2$ con $a_*\ge a_0$. También está cubierto $B_1<\sigma^2$ tomando el extremo superior.

Muestreo cada compañero con probabilidad $\alpha$ y acepto los sitios de grado dos con monedas independientes de parámetros $a_*(x)$. La longitud es $(1+o(1))\alpha|F_*|\le(1+o(1))\alpha\beta N$ y la masa $(1+o(1))\gamma$ salvo probabilidad $o(1)$, dado que $|F_*|\ge n^a s_{F_*}$. La cuenta ponderada de parejas tiene media $\sim n\gamma^2/2$ y varianza como en §3.1. Se quitan los triples con el factor $\alpha L$ y se aplica la cota condicional de la varianza de las monedas. Así $|V_T|\sim n\gamma^2/2$ con probabilidad $1-o(1)$.

Para cada $q\notin F_*$ bueno de (1e) y $z\in\mathcal B_q$ la media de la cuenta en su fila borrada es al menos
$$
 \frac{\alpha^2(1-\alpha)^L}2
 \sum_{W_*} I_{qz} a_0 Y(Y-1)
 \ge (s_S-o(1))\,\frac{\alpha^2 K_q c_Y}2 .
$$
Se ha usado $1-1/Y\ge1-\rho^9$. Las clases de los compañeros están congeladas. Dos sitios distintos de la fila de $q$ no pueden depender de una misma etiqueta $r$ porque $qr>n$, y sus monedas son distintas. Suprimir $q>n^b/\ell^3$ cuesta masa $o(1)$ y deja media $\gg c_Y\ell^3$. La cola relativa $\ell^{-1/2}$ cuesta $\le\exp(-c c_Y\ell^2)$, sumable en todas las opciones. También $s_{F_*}=o(1)$. Basta usar $\alpha^2 K_q=n^b/q$ para concluir simultáneamente
$$
 \sum_{x\in V_T}I_{qz}(x)\ge
 (s_S-o(1))\,\frac{n^b}{2q\rho^9\log(1/\rho)}.
$$
Respecto del orden $n^b/(q\rho^7)$ de B-276 la razón crece como una constante por $1/(\rho^2\log(1/\rho))$.

A la vez, hasta $n^{1-b}$ prohibiciones de parejas posteriores afectan $o(|V_T|)$ sitios por el §3.2 con $W_*\subset\{U_S=1\}$, sin la cuenta de terceros. Esto **no preserva automáticamente** la cuota de cada opción tras esas prohibiciones. Con presupuesto adicional disponible, quitar las dos incidencias de cada doble rechazado que pasaba los cortes de B-276 cuesta por fila $\le|T|-1=o(n^{-0.100}K_q)$. En una sola palabra no se crean dobles nuevos. Las filas consultadas en (1h) son externas. Si no queda presupuesto, $V_T$ sigue siendo un subconjunto de los dobles. No se ha producido el reparto, la familia disjunta ni las tres exclusiones del teorema de B-276. Tanto esta deducción como (1b) sin ponderar usan solo la versión de la criba correspondiente para funcionar con $S$ sola.
## 5. Distribución sobre primos y clases completas

### 5.1. Las cotas (7)–(10b)

Escribo $e_p(x)=\exp(2\pi i x/p)$ y $\bar x$ para el inverso de una unidad. Para un primo $p$, la suma completa de $e_p(ux+v\bar x)$ sobre los $x\ne0$ vale $-1$ si $u=0$, $v\ne0$. Si $uv\ne0$ solo depende de $uv$. La suma de cuartas potencias de los módulos para todos los $u,v$ es por ortogonalidad $p^2$ veces el número de dos parejas ordenadas con igual suma e igual suma de inversos. Para suma no nula queda fijado el producto y la segunda pareja tiene a lo sumo dos órdenes. Para suma cero hay $(p-1)^2$ elecciones de las dos parejas. El total del momento es $\le3p^4$ y cada valor con $uv\ne0$ se repite por lo menos $p-1$ veces. Resulta $O(p^{3/4})$ por suma completa. La expansión de la indicadora de un intervalo de longitud $\le p$ tiene coeficientes en módulo $O((1+\min(j,p-j))^{-1})$ por suma geométrica. Completar la suma incompleta cuesta $O(\log p)$.

Para (8), hasta $D\le p^{0.503}$, $1\le d_i\le2D$, se tiene $4D<p$ eventualmente. La suma de dos inversos no se anula. Fijada dicha suma con inverso $c$, se busca $d_1d_2\equiv c(d_1+d_2)\pmod p$. Entre los múltiplos $0,c,\ldots,\lfloor\sqrt{p/D}\rfloor c$ hay dos a distancia circular $\le\sqrt{pD}$ en residuos enteros. Su diferencia da $1\le v\le\sqrt{p/D}$ y $u\equiv vc$ con $0<|u|\le\sqrt{pD}$. Entonces
$$
 vd_1d_2-u(d_1+d_2)=jp,\qquad
 |j|\le 8D^{3/2}/\sqrt p,\qquad
 (vd_1-u)(vd_2-u)=u^2+vjp.
$$
El último entero no es cero módulo $p$ y tiene altura polinómica. Para cada $j$ sus divisores con signo dan $p^{o(1)}$ elecciones, porque $\nu+1\le2^\nu\le r^{\epsilon\nu}$ para primos $r$ suficientemente grandes y los demás admiten un factor constante por primo. Fijando libremente la primera pareja se obtiene energía $\ll p^{o(1)}D^2(1+D^{3/2}/\sqrt p)$.

En (9) con $D\le M$, entradas positivas $<p$ en bloques diádicos y coeficientes de tamaño $p^{o(1)}$, Hölder en $m$ cuesta $M^{3/4}$, y el cuarto momento restante se completa en las frecuencias distintas $h\bar m$ con $h\ne0$. Por ortogonalidad queda la cuarta raíz de $p$ por la energía anterior. Para restringir $md$ a un intervalo resto dos prefijos. Expando $1_{d\le Y/m}$ en $d$ recortado a $[1,p-1]$. Los coeficientes dependen de $m$ pero el mayorante geométrico por frecuencia es uniforme. Se puede absorber la fase en la segunda variable y sumar esos mayorantes.

La identidad de Vaughan (10) se obtiene de $\mu*\mathbf1=1_{\{1\}}$ y $\mathbf1*\Lambda=\log$. En efecto, $\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le V}*\mathbf1=\mu_{\le U}*\mathbf1*\Lambda_{>V}$. Sumar $(\mu_{>U}*\mathbf1)*\Lambda_{>V}$ da $\Lambda_{>V}$, y al añadir $\Lambda_{\le V}$ se recupera $\Lambda$.

Con $U=V=p^{0.110}$ el primer sumando cuesta $O(V\log p)$. En los dos siguientes fijo el factor o producto de factores pequeños, de tamaño $\le UV$. El factor restante recorre un intervalo y el logaritmo se retira por suma parcial. El coste es $\le p^{0.970+o(1)}$ por divisores y la cota incompleta. Si el extremo superior es $p^{1.006}$, se omiten los múltiplos de $p$ y a lo sumo $p^{0.006}$ períodos enteros de suma $-1$ más dos restos mantienen esa cota. Para el último término ambos factores son $>p^{0.110}$, de modo que incluso en el intervalo ampliado son $<p$. En bloques de producto $\le p^{1+\xi}$, con $\xi=0$ o $0.006$, se tiene $D\gg p^{0.110}$, $D\le p^{(1+\xi)/2}$. La cuarta potencia en (9) se acota por
$$
 p^{4+3\xi+o(1)}(D^{-1}+D^{1/2}/\sqrt p)
 \le p^{4+3\xi-0.110+o(1)}.
$$
Tras la raíz y los bloques quedan $0.9725+o(1)$ y $0.977+o(1)$. Retirar las potencias de orden $\ge2$ cuesta $O(p^{(1+\xi)/2}\log^2 p)$ y quitar el logaritmo por suma parcial conserva el margen para $0.975$ y $0.980$. Son (7) renombrando el módulo y (10b), uniformes en el intervalo y la frecuencia no nula.

### 5.2. Las dos inversiones, (5), (6), (10c) y (10d)

Tomo una franja fija $C$ de extremos en exponentes entre $0.4995$ y $0.4997$, abierta a izquierda. En (5) $|A|\le2n^{1.004}$ es entero y $z+A\ne0\bmod q$. Se busca el cociente, incluso negativo,
$$
 (A+1)/p\le l\le(A+n)/p,\qquad l\equiv(z+A)\bar p\pmod q.
$$
Hay a lo sumo uno porque $pq>n$. Para cada $0<X\le n^b$ la exclusión (6) añade intervalos de radios $3K_0/j$ con $1\le j\ll n^{0.0025}$. Contando el redondeo su longitud total es $O(K_0\ell)$ y su masa $\ll n^{-0.0015}\ell$. Se cortan sus extremos además de las particiones en razón $1+n^{-0.005}$. Son $O(n^{0.005}\ell)$ partes. En una que empieza en $R$ los extremos del intervalo de $l$ oscilan $O(n^{0.999}/R)$. Se encierra por dentro y por fuera con intervalos enteros de tamaños $n/p+O(1+n^{0.999}/R)$. Son más cortos que $q$, incluso si cruzan cero. La frecuencia constante aporta el cardinal dividido por $q$ y el resto por (7) cuesta
$$
 O(n^{0.005+0.502\cdot0.975}\ell^2)=O(n^{0.49445}\ell^2)=o(K_0).
$$
El error relativo de la parte constante es $O(n^{-0.001})$. Se obtiene $(s_C+o(1))K_q$ y, al restringir a subintervalos con la exclusión, el mismo argumento da error aditivo $o(\ell^{-4})K_q$ respecto de la masa efectiva. El margen es de potencia y uniforme, también para subintervalos con extremos móviles.

Si en una franja plena esas clases están centradas en $-A$ salvo $o(K_0)$ excepciones o la exclusión estructurada, en cada fila no centrada $x+A$ es no nulo, de módulo $\le3n^{1.004}$ y admite a lo sumo dos primos de $C$. Cada excepción ordinaria cuesta a lo sumo un sitio. Quedan $\ge(s_C/2-o(1))K_q$ visitas a la unión. Toda opción aceptada debe ser centrada y $M\le2$ fuera del posible $-A$. Este último se puede borrar. Pero tal masa alineada de $P$ ya fuerza pérdida positiva por las parejas fuera del centro. El caso no demuestra un déficit con pérdida pequeña arbitraria.

En el sentido dual, para $p\in P_0\subseteq P$ y $x\in I$ fuera de su clase $a_p$, el sitio $x+jq$ da una visita precisamente si
$$
 (1-x)/q\le j\le(n-x)/q,\qquad j\equiv(a_p-x)\bar q\bmod p.
$$
Para todo $p$ sirve (10b) porque $0.4992\cdot1.006=0.5021952>b$. Parto $Q$ en la misma razón, sustituyo el peso $q/n$ por los extremos superior e inferior y encierro los intervalos enteros en cada parte. La parte constante es $(1+O(n^{-0.005}))/p$ por primo $q$ tras aplicar el peso, ya que el redondeo relativo es $O(1/K_0)$. El coste agregado de las demás frecuencias es
$$
 O(n^{0.005+b-1}p^{0.980}\ell^2)\ll n^{-0.003196}\ell^2
 =o(n^{-0.005}N/p),
$$
usando $N/p\gg n^{0.0022}/\ell$. Se obtiene (10d). Para los $p$ que ya aciertan en $x$, su única posible visita es la del propio $x$. Se cuenta **una** visita en la unión para todos ellos, con peso $\le1/K_0$. Sumando y aplicando Markov a $T_q U_{P_0}(x\bmod q)$ se deduce (10c),
$$
 \frac{M(x)}N\ge1-\frac{(1+O(n^{-0.005}))s_{P_0}+n^{-0.498}}{\rho}.
$$
Si $s_{P_0}\le\rho(1-n^{-0.004})$ la cota es $\ge(1-o(1))n^{-0.004}$ y $M>L$ en todo sitio. Esto incluye el déficit proporcional fijo en la masa y muestra por qué se eligió $s_{P_0}\sim\rho$.
## 6. Construcción con masas decrecientes

### 6.1. Productos, niveles y listas, (2), (11)–(15b)

Por el §1 se puede seguir una sucesión de $n$ en que $J=Q\cap[0.99n^b,n^b]$ contiene $\gg n^b/\ell$ primos. Parto $(Y/C,Y]$ en un número acotado de intervalos de razón $\le1.005$ y elijo uno de extremo superior $Z$ con $\gg Y/\log Y$ primos. Para $n=\lceil Z^{1/b}\rceil$ el redondeo en $n^b/Z$ tiende a uno y ese intervalo cabe en $J$. Se toma $Y$ creciente suficientemente separado. Dividiendo $J$ en piezas de longitud $\lfloor K_0/100\rfloor$ hay una $\mathcal U=J\cap[X,X+K_0/100]$ con $\gg K_0/\ell$ primos y $0.98n^b\le X\le n^b$ entero.

Sea $A_0=X^2-\lfloor n/4\rfloor$. Para $u\ne v$ en $\mathcal U$,
$$
 0\le uv-X^2\le2n^b K_0/100+K_0^2/10^4,
$$
luego $x_{uv}=uv-A_0\in I$. Son sitios distintos para parejas no ordenadas por factorización única, de grado dos exacto entre las filas centradas en $-A_0$ de $\mathcal U$. En la fila centrada de $q\in\mathcal U$, $x+A_0=jq$ con $|j-X|\le3K_0$ por $q\ge0.99n^b$. Si algún $p$ de $C=(n^{0.4995},n^{0.4997}]$ dividiera $x+A_0$, dividiría $j$ y pertenecería a (6). Por ello $C'=C\setminus C_{\rm exc}$ evita esas filas y conserva masa separada de cero.

En este ejemplo $F$ denota el prefijo de $(n^{0.4992},n^{0.4994}]$ hasta masa $2\ell^{-1/100}$. Su exceso es $\le n^{-0.4992}$. Se fijan antes de sortear las clases
$$
 \lambda=1-\prod_{p\in F}(1-1/p),\quad R=\lceil 2000\ell\rceil,\quad d=n^{-0.010},
 \quad \rho=\lambda+(1-\lambda)(R+1/2)d.
$$
Así $\rho\sim s_F\sim2\ell^{-1/100}$ y eventualmente $\rho\ge\ell^{-1/100}$. Para los centros enteros $1\le A_i\le n$ con $1\le i\le R$ se hará primero la selección del §6.2. Dada tal selección, corto $C'$ por masa acumulada en $R+1$ conjuntos consecutivos $C_i$, con $s_i\sim s_{C'}/(R+1)$ uniformemente, a coste de redondeo $O(n^{-0.4995})$ por extremo.

En una fila no centrada en $-A_i$, el número de candidatos de $C_i$ que aciertan es $(s_i+o(\ell^{-4}))K_q$ por §5.2. Si es centrada y $i>0$, no hay acierto de ese grupo porque $0<x+A_i\le2n<pq$ eventualmente, con margen $0.4995+a-1>0$. Para $i=0$ solo se necesita esa conclusión en $\mathcal U$, probada con (6).

Incluyo cada $p\in C_i$ independientemente con probabilidad $d/s_i\ll Rd$, en la clase $-A_i$. Para el conjunto $C_*$ resultante la esperanza de su masa es $(R+1)d$. Por Markov el tope $4(R+1)d$ falla con probabilidad $\le1/4$. La media del número de incidencias por $K_q$ es $(R+1)d+o(d)$ si faltan todos los centros y $\le Rd+o(d)$ en los otros dos casos de (13). En el segundo se exige estar centrado en algún $i>0$ **sin** estar centrado en cero, y en el tercero se exige $q\in\mathcal U$ al coincidir con el centro de índice cero. La suma de errores es $O(R^2d)o(\ell^{-4})=o(d)$. No hace falta clasificar los demás casos.

Por sitio hay a lo sumo dos candidatos por grupo por la altura de $x+A_i>0$. Las parejas de candidatos quitan en esperanza $O(R^4d^2)=o(d)$ al pasar de incidencias a unión. En una fila fija cada $p$ toca a lo sumo un sitio, luego las indicadoras de ocupación son independientes entre sitios. Su media total es $\le2(R+1)dK_q$ en los casos considerados. El argumento exponencial del §3.1 con $|t|=1/(4(R+1)\ell)$ da para el error $dK_q/\ell$ probabilidad $\le2\exp(-dK_q/(8(R+1)\ell^2))$. Sumando sobre todas las filas se puede fijar $C_*$ con el tope de masa y (13).

Ahora $P_0=F\cup C_*$. En $S$ uso el prefijo $S_0$ hasta masa $\rho^{12}$, con exceso $\le n^{-0.368}$. Elijo independientes y uniformes los residuos de $F,S_0$. Para cualquier elección de las clases de $S_0$,
$$
 T_q U_{S_0}\le s_{S_0}+|S_0|/K_q=o(\rho^{10})
$$
en toda fila. De ahí que $\mathcal B_q=\mathcal A_q$ como listas íntegras. Para la ocupación final de una fila por $P_0$ la media es $\lambda |X_{qz}|+(1-\lambda)h_{qz}$ con $h_{qz}$ su ocupación por $C_*$. En los tres casos de (13) la distancia al umbral $\rho K_q$ es $\ge dK_q/3$ en el sentido requerido por (14). El sesgo de $O(1)$ por el cardinal real de la fila es despreciable.

Al revelar un residuo de $p\in F$, el incremento de la esperanza condicional es el beneficio promediado sobre el futuro, frente a omitir $p$, menos su media condicional. Ese beneficio está entre cero y uno y solo puede ser positivo con probabilidad $\le(K_q+1)/p$. El incremento tiene módulo $\le1$ y varianza condicional acotada por esa probabilidad. Iterar $e^t\le1+t+t^2$ en $|t|\le1$ da logaritmo del momento centrado $\le t^2(K_q+1)s_F$. Con $|t|=d/10$ las colas son $\le2\exp(-c d^2 K_0)$ y $d^2 K_0=n^{0.478}$. Por unión se obtiene con fallo $O(n^{-5})$
$$
 \{-A_i\bmod q:1\le i\le R,\ q\nmid A_i-A_0\}
 \subseteq\mathcal A_q\subseteq\{-A_i\bmod q:0\le i\le R\},\qquad
 -A_0\bmod q\in\mathcal A_q\quad(q\in\mathcal U).
$$
La segunda inclusión evita la saturación por opciones adicionales.

Para (15), $\mathbb E_{\rm azar}w_F=s_F-\lambda\sim s_F^2/2$ desarrollando el producto, pues $\sum_{p\in F}1/p^2\ll n^{-0.4992}$. Cambiar una clase altera $w_F$ en $O(1/p)$, y la ortogonalidad de incrementos sucesivos da varianza $O(n^{-0.4992})$. Chebyshev a error $\rho^3$ cuesta $O(n^{-0.48})$. Añadir $C_*,S_0$ cuesta $\le 4(R+1)d+s_{S_0}+(|P|+|S|)/n=o(\rho^2)$ determinísticamente. Así valen las dos pérdidas de (2), ambas $\sim\rho^2/2$.

Para $k=\lceil\rho^{-8}\rceil$, $\eta=\ell^{-100}$, basta controlar el suceso $D_{S_0}\ge k$ para obtener (15b) sobre
$$
 D_{\rm nat}=\{x:\rho^{-8}\le M(x)\le L,\ \min(D_{S_0},D_{P_0})\ge\rho^{-8}\}.
$$
Su probabilidad en cada sitio es $\le s_{S_0}^k/k!=o(\eta)$ por el recuento de $k$ etiquetas. En una fila, cambiar la clase de $p\in S_0$ altera la fracción medida con $K_q$ en $\le2(1/p+1/K_q)\le4/p$. La suma de cotas cuadradas es $\le16n^{-0.368}s_{S_0}$. Iterar como antes con $t=\eta n^{0.368}/100$ para superar la media en $\eta/2$ da coste $\le\exp(-c\eta^2 n^{0.368})$ por fila. Todas las filas conservan el tope $\eta K_q$ con fallo $O(n^{-5})$.

### 6.2. Centros y reserva, (16)–(17)

Se eligen primero $R$ centros independientes uniformes en $[1,n]$ entero. La probabilidad de igualdad es $O(R^2/n)$ y la de tres congruentes en algún $q$ es $\ll R^3\sum q^{-2}\ll R^3 n^{-a}$. Fijado $x$, cada centro pequeño acierta en un máximo de un $q\in Q\setminus J$ por $0<x+A_i\le2n<qr$. Su probabilidad de acierto es $s+o(1)$ porque $s_J=O(1/\ell)$ y los pisos cuestan $O(N/n)$. Para el total $Z$ uso Markov con $e^{-Z}$. El coste de quedar por debajo de $2k+4$ es
$$
 \le\exp(2k+4-(1-e^{-1})R(s+o(1)))\le n^{-1.9}
$$
eventualmente, por $k=o(\ell)$ y $1000/502>1.9$. Se suma sobre $I$ y queda fallo conjunto $O(n^{-0.45})$ incluyendo las colisiones anteriores. Con (14) se conservan al menos $(R-2)/2$ opciones distintas en cada $q$, luego $G=Q$. En un sitio a lo sumo dos primos altos dividen $x+A_0\le3n^{1.004}$. Descartarlos quita a lo sumo cuatro índices de (16). Cada primo restante explica como máximo dos índices, y cada centro pequeño a lo sumo un primo. Resulta $\rho^{-8}\le M\le R+2\le L$ en todo $I$, con el extremo inferior ya garantizado por $Q\setminus J$.

La reserva $\mathcal W=Q\cap(Y/C,Y]$ para $Y=n^b/\ell^2$ está dentro de $Q$ eventualmente y tiene masa $\asymp1/\ell$. Se reparte **antes** del sorteo de centros en $R$ grupos de cardinales que difieren a lo sumo en uno, con masa máxima $O(s_{\mathcal W}/R)$. Los primos del grupo $i$ comparten el centro $A_i$. Para un sitio $x$, las aportaciones de grupos distintos son independientes y cada grupo aporta a lo sumo una fila. Su probabilidad $p_i$ es la masa de su grupo más $O(|\mathcal W_i|/n)$. Por ello la probabilidad de dos filas exactas es al menos
$$
 (1-\textstyle\sum_i p_i)((\textstyle\sum_i p_i)^2-\textstyle\sum_i p_i^2)/2
 \ge (1-o(1))s_{\mathcal W}^2/2.
$$
Sumo sobre los sitios y retiro los sorteos que fallan las condiciones de centros a coste $\le O(n^{0.55})$ en la esperanza. Se pueden fijar los mismos centros para todas las condiciones, con al menos $(1-o(1))n s_{\mathcal W}^2/2$ sitios dobles.

Fijados esos centros, las diferencias no nulas, incluida la de cada $A_i$ con $A_0$, eliminan $O(R^2)$ primos de la reserva por altura. Se quitan todos los sitios que esos primos tocaban a coste $O(R^2(n^{1-a}+1))=o(ns_{\mathcal W}^2)$. Las opciones restantes están garantizadas por (14). Como los argumentos del §6.1 valían uniformemente para esos centros, ahora se puede fijar $C_*$ y sortear los residuos de $F,S_0$.

Para cada $x_{uv}$ y cada familia $B=F,S_0$, la probabilidad de $k$ impactos exactos en ese sitio es
$$
 \prod_{p\in B}(1-1/p)\frac{(\sum_{p\in B}1/(p-1))^k}{k!}(1+o(1)).
$$
Tras ordenar los aciertos se excluyen repeticiones en $k$ extracciones de pesos proporcionales a $1/(p-1)$. Cuestan $O(k^2/(s_B\min B))=o(1)$. El logaritmo del inverso de la probabilidad es $O(k\log\ell)=o(\ell)$. Las dos familias son independientes. Restar los riesgos de (14), (15) y (15b), que ahorran una potencia, deja $\ge n^{-o(1)}$ para cada pareja. Por linealidad de la esperanza, sin independencia entre productos, hay datos inferiores comunes con (2), (14), (15b) y al menos $n^{0.996-o(1)}$ parejas que alcanzan los dos grados en su sitio. Los borrados todavía no se han especificado.
## 7. Las dos palabras de contraste y la media

### 7.1. De los productos a (3), (4) y (19)

Para cada familia admisible de borrados, el grafo de las parejas del §6.2 pierde a lo sumo
$$
 |H|+\sum_{q\in\mathcal U}|E_{q,-A_0\bmod q}|
 \ll n^{0.880}+n^{0.498+0.498-0.061}.
$$
Los sitios eran distintos y ambos exponentes son estrictamente menores que $0.996$. La elección uniforme de $m=\lfloor\alpha N/\ell\rfloor=n^{0.253-o(1)}$ vértices sin reemplazo conserva cada arista con probabilidad $m(m-1)/(|\mathcal U|(|\mathcal U|-1))$. Existe por ello $T$ con al menos $n^{0.506-o(1)}$ aristas. Se usa $-A_0$ en todos los vértices y el grado tras borrados es exactamente dos en los productos retenidos. Además $s_T\le m/(0.99n^b)\ll\alpha/\ell^2=o(\gamma)$ y $m\le\lceil4\alpha N\rceil$. Esto da (3)–(4) con los dos grados inferiores por encima del umbral y los cortes de $M$. El máximo de sitios para esta longitud es $\binom m2$ por unicidad de la intersección. El solo polinomio $X+A_0$ puede borrar todas esas parejas si su altura está autorizada.

El conjunto $D_0$ de sitios de esas aristas se fija después de $T$ y antes de colorear. Cualquier fila lo toca a lo sumo $m$ veces, pues o bien es una elegida y solo cuenta aristas propias o bien encuentra a cada elegida en a lo sumo un sitio. Así $m=o(\eta K_0)$ da la condición (30) de B-276. Se colorea en rojo y azul reteniendo por esperanza al menos media cuenta de aristas entre colores. Agrupando por grado rojo $b_q$ de los azules, hay una celda $D\le b_q<2D$ con $n^{0.506-o(1)}$ aristas. Tanto el número de azules de esa celda $|B|$ como $D$ están entre $n^{0.253-o(1)}$ y $m$ salvo factores constantes. Para $U=n^b/2$ las etiquetas de la celda pertenecen a $(U,2U]$ y
$$
 \gamma n/(4U\ell^6)=n^{0.249+o(1)}\le D\le m\le\gamma n^b,\qquad
 h=\left\lceil n\gamma^2/(D\ell^7)\right\rceil=n^{0.249+o(1)}<|B|.
$$
Son exactamente las escalas de B-276 (31) con constante de masa uno.

Se retiene cada rojo independientemente con probabilidad $p_0=\gamma n/(n^b D\ell^{14})=n^{-0.004+o(1)}$. Cada azul de la celda conserva al menos $p_0D/2$ vecinos salvo un fallo conjunto $o(1)$ por $p_0D=n^{0.249+o(1)}$ y el momento exponencial. Se puede imponer por Markov masa $\le4p_0\gamma$ y longitud $\le4p_0\gamma n^b$ a la muestra roja $R'$, pues la segunda cota se sigue de la primera. Para $f=1_{D_0}\sum_{r\in R'} I_{r,-A_0\bmod r}$ se tiene $0\le f\le2$ y
$$
 \mathbb E f\le m|R'|/n\le n^{-0.498+o(1)},\qquad \mathbb E f^2\le2\mathbb E f.
$$
Esta media es también $\le4\eta p_0\gamma$ por la prueba sobre cada fila. No se piden cotas sobre la multiplicidad de todas las ofertas fuera de $D_0$.

Sea $t=p_0DU/(4n)=\gamma/(8\ell^{14})=n^{-0.249+o(1)}$. En la opción borrada de cada azul, la suma dividida por $K_q\le n/U$ llega a $2t$, con $\mathbb E f=o(t)$. La media sobre residuos completos
$$
 \mu=\sum_{q\in Q\cap(U,2U]}\frac1q
 \#\{z:T_q f(z)-\mathbb E f\ge t\}
$$
es positiva porque cada clase azul admitida sigue dando la desviación sin el borrado azul. Por (18) es $\le(n^\kappa+13)\mathbb E f^2/t^2\le n^{0.004+o(1)}$. El número de primos con alguna opción genuina que pase incluso tras el borrado es $\ge |B|$. Se obtiene (19), con razón de este número sobre $\mu$ al menos $n^{0.249-o(1)}$.

### 7.2. Conjunto previo de (19b) y contraste con B-276 (33)

$D_{\rm nat}$ solo usa datos inferiores y listas, antes incluso de $H,E$. La nueva función $f_{\rm nat}=1_{D_{\rm nat}}\sum_{r\in R'}1_{X_{r,-A_0\bmod r}}$ domina a $f$ y vale a lo sumo dos por la altura de $x+A_0$. Con (15b) su media es $\le4\eta p_0\gamma=o(t)$ y el segundo momento a lo sumo el doble de la media. También se permiten los borrados rojos. Los mismos azules llegan al umbral, mientras que (18) da
$$
 \mu_{\rm nat}\ll n^{0.004}\eta p_0\gamma/t^2
 \ll \eta n^b\ell^{14}/D,\qquad
 \mu_{\rm nat}/h\ll\eta\ell^{21}/(\rho s)=o(1).
$$
Como $|B|\ge n^{0.253-o(1)}$ y el exponente de $n^b/D$ es $0.249+o(1)$, la segunda separación es de factor $\ge n^{0.004-o(1)}$. En ambas pruebas se conservan las mismas opciones cuando se reutiliza una etiqueta. El conjunto de sitios con muchas ofertas verdes sería **todo** $I$ en este ejemplo. Se ha verificado (30) sobre el conjunto indicado, no sobre todo ese conjunto verde.

En el modelo de B-276 §7.2 la palabra de $\lfloor\alpha N/2\rfloor$ filas usa primos en $(n^a,Cn^a]$ con $C$ fijo. Por ello su masa es $\asymp n^{-0.248}/\ell$ y la razón respecto a $\gamma$ es $\asymp n^{0.001}/(\ell\sqrt\rho)\to\infty$. El contraste de B-280 remedia este problema de masa de la palabra y calcula todas las clases aceptadas.

Para contrastar, en B-276 §7.3 se usan sublistas $\{1,z_q\}$ con $z_q$ uniformes independientes y $\rho=\ell^{-1/100}$. Fuera de uno hay a lo sumo una fila de centro uno en cada sitio. El máximo de $M$ fuera de uno es $\le2\ell$ con probabilidad $1-o(1)$ por la cota factorial para aciertos con media $s$. Si falla (29), se puede orientar cada pareja testigo hacia un extremo de clase aleatoria. Un coloreo independiente retiene con probabilidad acotada inferiormente una fracción fija de parejas con ese extremo azul, el otro rojo y al menos $\lceil\rho^{-3}/8\rceil$ ofertas aleatorias verdes en el sitio. En efecto, fuera de los extremos hay $\ge\rho^{-3}-3$ candidatos y condicionado a las clases el número de verdes entre ellos es binomial. Revelados solo los verdes, para $j$ sitios de una fila se necesitan testigos verdes disjuntos distintos del primo de la propia fila. Con $l=\lceil\rho^{-3}/8\rceil-1$ la probabilidad es $\le(s^l/l!)^j$ sumando las elecciones disjuntas. Tomando $j=\lceil\eta K_q\rceil$ y pagando $\binom{\lceil K_q\rceil}j$ se logra (30) con alta probabilidad uniforme. Esta prueba usa la incompatibilidad de dos visitas de otra clase fija a una misma fila.

Tras la selección de una celda de (31) en B-276 y la reducción roja descrita allí, se enumeran **todas** las muestras rojas de longitud $\le4 C_1p\gamma n^b$ con (32), donde $p=\gamma n/(n^b d\ell^{14})$ para un nivel $d$ de grado. Para cada función fija en esa enumeración se dejan sin revelar los azules. No se condicionan al suceso global de $M$ pequeño. Aplicando (18) a denominadores $\le2U$ y al umbral $pdU/(4n)$, con $2U>\sqrt n$, la **esperanza** del número de azules exitosos es
$$
 \ll_{C_1}(U^2/n)(n/(pdU))^2 \eta p\gamma\ell
 =O_{C_1}(\eta n^b\ell^{15}/d).
$$
El cociente por $h=\lceil n\gamma^2/(d\ell^7)\rceil$ es $o(1)$. Por independencia la probabilidad de $h$ éxitos es $\le\mu^h/h!\le e^{-h}$, mientras que el logaritmo del número de muestras es $O_{C_1}(\ell+n\gamma^2/(d\ell^{13}))=o(h)$ por $d\le C_1\gamma n^b$. Así se justifica el paso aleatorio. El primer fallo al extenderlo a listas genuinas sería identificar esa esperanza sobre clases uniformes con una cota del número de primos que admiten alguna clase. Las dos construcciones de (19) y (19b) refutan esa sustitución bajo las condiciones que efectivamente verifican. No refutan (33) para el modelo aleatorio original.

### 7.3. Segunda palabra y exclusiones de parejas, (4b)

Con los mismos $H,E$, la reserva de §6.2 ya libre de diferencias conserva masa $s_*\sim s_{\mathcal W}$. Al contar solo los sitios originalmente dobles ajenos a las filas retiradas, los borrados cuestan a lo sumo $n^{0.880}+n^{-0.061}ns_*=o(ns_*^2)$. Resulta un grafo simple de al menos $(1-o(1))ns_*^2/2$ aristas. Retengo cada vértice con probabilidad $\gamma/s_*\in(0,1)$, que denoto por $t_*$. La masa tiene media $\gamma$ y varianza $\le n^{-a}\gamma=o(\gamma^2)$. La media de aristas retenidas es $\ge(1-o(1))n\gamma^2/2$. La varianza es
$$
 O((t_*|\mathcal W|)^2+(t_*|\mathcal W|)^3)
 \le n^{0.759+o(1)}=o((n\gamma^2)^2),
$$
por $t_*|\mathcal W|\ll\gamma Y$ y el recuento de aristas adyacentes. Se obtiene una palabra $T'$ de masa $\sim\gamma$ y longitud $\le Ys_{T'}\le4\alpha N$. Cada arista retenida da un sitio de grado exactamente dos después de los borrados y con los dos cortes de $M$.

Si $f(-A_i)=0$ para algún grupo de la reserva, la primitividad e irreducibilidad dan $f=\pm(X+A_i)$. Ningún primo de otro grupo puede servir porque se quitaron los de las diferencias. Los del mismo grupo no se cruzan. En los demás casos cada $f(-A_i)$ es un entero no nulo de altura $\le(d_0+1)n^{h_0+d_0}$. Solo $O_{d_0,h_0}(1)$ primos por grupo lo dividen. Cada polinomio cuesta $O(R^2)$ aristas, de modo que hasta $n^{1-b}$ prohibiciones posteriores cuestan $O(n^{1-b}\ell^2)=o(n\gamma^2)$. Esto prueba (4b) sin los dos grados inferiores de (4) ni un tercer primo.

### 7.4. Prueba adversaria de las hipótesis

Para cualquier conjunto no vacío $V$, todos los aciertos de todas las opciones sumadas se acotan por $(R+2)|V|$, incluso antes de borrar. La segunda entrada de B-276 (7) en **cada** opción de cada primo bueno exigiría al menos
$$
 \frac{(R-2)|V|}{512\rho^4}(s-o(1)),
$$
pues sobreviven $\ge(R-2)/2$ opciones distintas en cada primo. Es incompatible con el tope de $M$. Contar una sola opción elegida por primo pierde ese factor. En la ley uniforme de cualquier prefijo $Z\le2M/(R-2)\le2(R+2)/(R-2)$, con lo que $W$ se vacía para $n$ grande y falla (1d). Se ve directamente el papel de la masa fija de $S$. La pérdida de $P_0$ también impide aplicar el criterio de una banda de B-276. En particular $\rho$ de (12) no cumple el requisito $w_{P_0}=o(\rho^{10})$, pues el cociente es asintótico a $1/(2\rho^8)$.
## 8. Centros sobre $P$ plena, (20)

Fijo un entero $1\le t\le n^{0.0025}$. En cada clase módulo $t$ uso el orden numérico de los primos de $Q$, partido en tramos consecutivos, $J$ en total. Cada tramo lleva un centro entero $A$, $|A|\le2n^{1.004}$, con $m$ valores distintos. La prueba permite escoger los tramos y los centros tras conocer los residuos bajos, siempre bajo esas condiciones. Escribo $P_A=\{p\in P:a_p\equiv-A\bmod p\}$, $w=w_P$.

Fuera de $-A$ el grado de $P_A$ no supera dos, pues tres divisores de $|x+A|$ tendrían producto $>3n^{1.004}$. El segundo factorial se acota entonces por $2(D_P-1)_+$. Cobro el posible centro por $|P|^2/n$ y uso el resto chino y la diagonal recíproca. Sale $s_{P_A}^2\le2w+O(n^{-0.0004})$. En la fila de $-A$ cuento solo $P\setminus P_A$. No hay tales impactos en el centro y fuera de él a lo sumo dos primos altos del mismo centro comparten un sitio por la altura de $x+A$. Por ello sustituir el grado parcial por la unión plena cuesta, en la suma ponderada de las visitas, como máximo $2mw$, usando $1/(qK_q)=1/n$.

La versión de (10b) para una progresión módulo $t$ cuesta $O(t)$ sobre la cota allí demostrada. Solo hay clases coprimas posibles porque $q>t$. En tipo I un primer factor fijo que puede contribuir es coprimo con $t$ y obliga al restante a una clase $tk+r$. Como $p>t$, su inverso es $\bar t\,\overline{k+r\bar t}\bmod p$ donde esté definido. La suma incompleta y las sumas por períodos se aplican tras la traslación. En tipo II enumero como máximo $t$ clases de la primera variable y la de la segunda queda fija en cada caso. Esas dos restricciones se absorben en los coeficientes del producto bilineal. La retirada de potencias y la suma parcial no empeoran el factor.

Para $p\notin P_A$ el problema de la visita es
$$
 (1+A)/q\le j\le(n+A)/q,\qquad
 j\equiv(a_p+A)\bar q\bmod p .
$$
Se permiten ambos signos de $A$ y del cociente. La longitud sigue siendo menor que $p$ y la frecuencia desplazada es no nula. Cortar cada clase en razón $1+n^{-0.005}$ y en los extremos de los tramos produce $O(t n^{0.005}\ell+J)$ partes. Aquí se necesita que cada tramo de primos de la clase sea la intersección con un intervalo numérico. La variación de los extremos reales de $j$ es $O(n^{-0.001}n/q)$ por la altura del centro. Con el peso $1/n$ por incidencia la frecuencia constante paga $(1+O(n^{-0.001}))/(pq)$ por pareja. Sumando las no constantes sobre las partes y sobre $p$ se obtiene
$$
 \ll(t n^{0.005}\ell+J)t n^{(1+0.980)0.4998-1}\ell
 =(t n^{0.005}\ell+J)t n^{-0.010396}\ell.
$$
La estimación es uniforme en todos los centros de la altura indicada. La obtención de un primer momento por centro coincide con el tipo de exclusión de [B-268 §2.2](../../packets/rectas_altas/informe.md) para la masa alineada, pero aquí las visitas se evalúan con $U_P$ sin prueba de $S$.

Si $r$ denota la masa rechazada en (20), la suma total ponderada de visitas es $\le \rho s+(1+1/K_0)r$. Al compararla con la minoración anterior, reponiendo la masa excluida de $P_A$ y la pérdida de unión, se obtiene
$$
 r\ge(s_P-\rho-O(\sqrt w+n^{-0.0002}))s-2mw
       -O(t^2 n^{-0.005396}\ell^2+tJ n^{-0.010396}\ell).
$$
El redondeo $O(s/K_0)$ cabe en el primer error. Para $tJ\le n^{0.010}$, $mw=o(1)$ ambos errores de los tramos ahorran al menos la potencia $0.000396$ antes de logaritmos. Rellenar los huecos de una subfamilia de masa $s-o(1)$ con el centro vecino y completar una clase vacía con uno ya usado añade a lo sumo $t$ tramos, con coste absorbido por el primer error de tramos. La masa rechazada es entonces $\ge s_P s-o(1)$. Un centro aislado cumple el tope uniformemente cuando $w_P\to0$, también al promediar con pesos de suma uno sobre centros. Este promedio no controla la elección de un centro nuevo por primo. El patrón de (14) para un centro pequeño fijo de cada tamaño obligaría a que faltase solo en divisores de $A_i-A_0$, de masa $o(1)$, y por ello queda excluido en este régimen de $P$ plena.

**Primer ensayo pendiente.** Para la versión con ambas bandas bastaría, a lo largo de alguna subsucesión de cada sucesión hipotética con $s_G=s-o(1)$ y $w_{P\cup S}=o(\rho^{10})$, elegir borrados y una ley previa en las listas del prefijo para que el lado izquierdo de (1d) fuese $\le(1-\epsilon)\rho s$ con $\epsilon>0$ fijo. También bastaría un fallo de (1b) con déficit fijo y probabilidad separada de cero. La ley uniforme reduce el problema a limitar $\sum_{q\in F}1_{\{\text{opción conservada en }x\}}/|\mathcal B_q|$ en los sitios de grado alto. El siguiente caso discriminante es separar la parte de los primos con una única opción y comprobar si ella sola puede soportar el segundo momento en $W$. Si todas son unitarias no hay libertad de ley. La falta de una estimación en ese régimen no se resuelve promediando sobre los $q$ residuos.

En la vía de $P$ sola, para centro fijo el primer momento de $B_A(q)/K_q$ de §7.3 del autor, con pesos $1/q$, vale $(s_P-s_{P_A})s+o(1)$. Si $w_P\to0$ y se probara desviación cuadrática media $o(1)$ respecto de $s_P-s_{P_A}$, Chebyshev dejaría visitas parciales separadas de cero salvo masa $o(1)$. El coste agregado $\le2w_P$ permitiría entonces aplicar Markov y concluir masa admitida $o(1)$ para ese centro. La expansión cuadrática exige los términos mixtos con módulo $pr$ de tamaño cercano a $n$. (10b) no controla esa escala. Sigue pendiente esa hipótesis y también la elección irrestricta $A(q)$.

## 9. Fuentes, comprobaciones y relevo

Leí en la copia las instrucciones locales, el procedimiento, el estado, el documento del obstáculo, la ficha, las reservas y los relevos pertinentes. Consulté parcialmente el diario y el registro de intentos. No repetí el sorteo. Leí íntegros el informe y el programa de B-280 y el informe de B-276. Para las entradas de otras fichas cotejé B-253 §§1–6, su alcance y las pruebas correspondientes del lector, B-241 §3.1, B-271 §§1–3.6, B-268 §§1–2 y la criba de §3.1, B-262 §§1–2 y el alcance de B-261 como contexto. Las lecturas de los demás paquetes se limitan a esos antecedentes. No uso los programas lineales de B-271, los resultados con cuatro marcas de B-268 ni las conclusiones de B-261 sobre palabras de color. La reconstrucción del §3 delimita la dependencia de B-276, sin emitir otro dictamen sobre sus demás propuestas.

La rama de revisión difiere de la base de reserva solo en la ficha de asignación. Sin remoto configurado. Cotejé también la referencia local `main` en `721183c4db087b5129e940e15d674a699cdb3d02`, versiones 102/13/202. Cambiaron estado y catálogo desde la copia. No hay diferencias en las fuentes matemáticas ni controles de la lista siguiente, salvo que el programa nuevo de esta revisión solo está en la copia. Registro SHA-256 desde la raíz de la rama.

```text
4a1e30b28157466a7f1b7f5a93e762b0ea8695833591592fa7be0dab86076fd3  research/packets/ofertas_reales/informe.md
71c594da574b753bdccb0fac4c0d92a70f700d293af5ba698b05cbceee86c42c  research/packets/ofertas_reales/verificar.py
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
d5ba6d2e038cdd6253ddabbf02b3337b239639c1c8f3398464e341fff463c3c1  research/packets/muestra_comun/informe.md
89b30adbad11d70287267b011db341ff7607f8242f29cf20202cb626fb23fb00  research/packets/muestra_comun/verificar.py
d4cf918adff7de16d4c12544fc0793f8e22c27e2a797ac5a10764497da460072  research/packets/vecinos_altos/informe.md
aa16b6c0d20b287c11728c1b900313d3f00a1a21f14c390e8ece621e1c96759e  research/packets/vecinos_altos/verificar.py
dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb  research/packets/rectas_altas/informe.md
77ba9144bc83ef7ee5a07d387c81838be993063a8c8c20876176589f17c7853d  research/packets/rectas_altas/verificar.py
02d22488d9f26df6fe6e29a51b40106163c379c8d85ffa7497eb2e62d65c3f7c  research/packets/momento_filas/informe.md
fef3837ef57ee5bdf471eb861d49e40332a1a449db28c6aecb190b6a5f7c18fe  research/packets/momento_filas/verificar.py
affdf9b47e278d3a0dab5620ad07c536365b2520275be3ce0a8a74f7efbcff14  research/packets/proceso_colores/alcance.md
e2686aea3e6e69f68ddbc584dac1fa37bccff910766b88d326124c904fb78cb6  research/packets/proceso_colores/verificar.py
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
a278431a9c0f21179c69d836115ffa1c759d9ff431849969b674638b6d87cf48  research/reviews/lectura_copias/control.py
a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6  research/packets/curvatura/informe.md
a6b51a6c2e61900f80b86c311972e386ab21a65e1473921c515c58bc545aefd7  research/reviews/lectura_ofertas/control.py
```

### 9.1. Qué ensayan los dos programas

El programa del autor verifica por separado la ocupación de grupos con un mismo centro, los dos primeros momentos de la reserva, la identidad de Vaughan por coeficientes de logaritmos, los desplazamientos de intervalos y los intercambios en máximos finitos. Reproduje sus diez grupos de resultados y la mutación que da indebidamente centros independientes a los primos de un mismo grupo. Hay dos límites de interpretación de esos ensayos.

* En `inverses()` las tablas finales por suma de inversos y por su inverso se corresponden por una permutación. La prueba local de la factorización sí comprueba cada identidad, pero comparar esos dos segundos momentos no reconstruye las soluciones a partir de los divisores.
* En `geometry()` se comprueba la lista por una unión y se miden aciertos de umbral entero dos. No se simulan ambas pruebas inferiores de (1) ni la desviación centrada exacta de (19). En `given_law()` los dos residuos usados se fijan directamente. Por tanto esos registros describen mecanismos finitos.

El control independiente usa Python estándar y aritmética entera o racional. No importa ni ejecuta los programas del autor. Los parámetros finitos sirven para contrastar identidades y cuantificadores. No son tamaños donde se acrediten las hipótesis asintóticas de las franjas fijas.

* En $n=10403$, $R=100$ y $k=2$ reconstruyo por marcas y por grados el recorte de 1224 a 648, incluido el representante de cero en $n$. Se comprueban 324 índices de copia negativos.
* En $n=30000$ uso $S=\{3,5,17\}$, los primos $28<p\le173$, los primos $1300<q\le1367$ y $\rho=947/1000$. Los de $S$ reciben uno. Los de $P$ cubren en orden los sitios de la clase dos módulo 1301 y los restantes reciben uno. Verifico por dos métodos las 10.606 clases, 10.605 aceptadas por $P$ y 10.576 por ambas bandas. Borrar tres visitas de la fila de clase dos antes de aplicar la prueba de $P$ alteraría el resultado. Para la ley uso un tope finito de multiplicidad igual al número de primos altos y doy peso positivo en cada uno de los siete primeros primos a las clases de $1$ y $20506$, con borrados que dejan nulo el aporte de una opción en cada uno de dos primos. Todas las demás opciones reciben probabilidad cero.
* Enumero las $3^7=2187$ palabras de esa ley, contando la ausencia. Los sitios elegibles son $1$ y $20506$, de pesos distintos y en la misma clase módulo 1367. La media ponderada de parejas es $47493/160000$ y la de sitios dobles $4044787433/20480000000$. El control negativo descuenta $\sum_q Z_q$ en lugar de $\sum_q Z_q^2$ en la identidad de la media. La predicción cambia a $201169/800000$, que difiere de la enumeración. La probabilidad conjunta de dobles en los dos sitios no factoriza si las opciones todavía se sortean.
* En la prueba local de intercambio restrinjo el objetivo a $\{1,20506,16\}$ con grados bajos $(3,2,2)$, topes $(3,2,2)$ y cargas $(3,2,0)$. Agrupar todas las clases por su patrón de visitas conserva las multiplicidades. Hay 17.274 reemplazos, incluidos 6.577 con el propio primo. En diez el coste erróneo que omite $Y=k$ rompe la comparación. Dos cambios conjuntos pueden mejorar el valor y la prueba individual sigue siendo válida. Con las cinco clases elegidas ya congeladas, verifico por enumeración la reserva y la interpolación de las dos monedas en los primeros sitios. Las probabilidades $9/125$ y $7/200$ dan la conjunta $63/25000$. En todas las subpalabras se verifica también que borrados **posteriores** de hasta $|T|-1$ por fila podrían anular los dobles.
* Pruebo la desviación centrada exacta con una función roja de valor uno en esos dos sitios y umbral $1/25$. Seis primos azules tienen alguna opción que pasa y el cociente respecto a la media de residuos supera 500. Contrasto el histograma cuadrático con el recuento por parejas. En otro ejemplo compruebo que un centro común permite excluir los 15 productos por una condición lineal. Con tres centros, sus tres condiciones lineales dejan las nueve aristas de la reserva, y para cada arista construyo una condición cuadrática irreducible que la toca.
* En la verificación de (8) reconstruyo el histograma completo por divisores con signo e índices $j$, incluido $D=16>\sqrt{251}$ en la extensión. Para (10b) agrupo los coeficientes de $\log r$ por clase de progresión e inverso en dos módulos, omitiendo los múltiplos del módulo e incluyendo primos superiores a él. En (20) comparo 396 recuentos de incidencias por cocientes y por sitios con centros interiores y exteriores. Los márgenes de exponentes se calculan con fracciones.

### 9.2. Ejecución y resultado

Linux x86_64, Python 3.12.14, Git 2.56.1. Usé `PYTHONDONTWRITEBYTECODE=1`, un límite de ocho segundos por invocación con `subprocess.run` y `RLIMIT_AS` de 2.000.000.000 bytes por hijo. Para cada fichero de la tabla ejecuté desde la raíz los cuatro comandos siguientes. Las siete primeras filas usan `research/packets/NOMBRE/verificar.py` y las dos últimas `research/reviews/NOMBRE/control.py`.

```sh
python3 "$f"
python3 -O "$f"
python3 "$f" --self-test
python3 -O "$f" --self-test
```

Los 36 procesos dieron salida estándar idéntica byte a byte entre intérpretes para cada modo, salida de error vacía, prefijo `CONTROL_OK` y código 0 en ordinario o prefijo `VIOLATION:` y código 10 en negativo. En la serie completa el máximo por invocación fue 2,460 s y la mayor memoria residente de los hijos 44.652 KiB. Las cuatro ejecuciones propias tardaron 0,395, 0,466, 0,227 y 0,246 s en el orden de los comandos. La tabla da los primeros 16 dígitos hexadecimales del SHA-256 de cada salida.

| Control | Ordinario | Mutado |
|---|---|---|
| ofertas_reales | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` |
| muestra_comun | `3f3fa5ab38abc546` | `9c070db951e07562` |
| vecinos_altos | `b724c39d0b41a9df` | `756ac80605335996` |
| rectas_altas | `77da50b8988e11fb` | `105ebb75537f209b` |
| momento_filas | `87abd70c3645aec0` | `8aea3e170c58ef66` |
| proceso_colores | `1c3b147e3bcb0db9` | `dc5457a945c4c0da` |
| copias_filas | `1254aac3751c27b0` | `227bf642a4298f74` |
| lectura_copias | `73cd97886c681e71` | `424d98d535cb5934` |
| lectura_ofertas | `0ee9d8a869e418ff` | `517da2ae2913ae2f` |

Salidas del control independiente, incluidas las fracciones exactas.

```text
CONTROL_OK recorte (10403, 2, 1224, 648, 324) listas (10606, 10605, 10576) ley (2187, '47493/160000', '4044787433/20480000000') cambios (17274, 6577, 10, 10) monedas (('9/125', '7/200'), '63/25000', 20) media (6, '108091312265012251154163/9531087918126155784753671', '11957/450000000') inversos (6890, 1170) progresiones (387, 12) prohibiciones (15, 9, 9) tramos (396, 5, 9) escalas ('-1/20000', '-1/6000', '389/400', '977/1000', '-799/250000', '2599/250000', '1/250', '249/1000')
VIOLATION: diagonal por primo 201169/800000 47493/160000
```

Comprobé también los archivos sin seguimiento frente a la entrada vacía.

```sh
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_ofertas/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_ofertas/control.py
python3 tools/check_public.py
```

Sin diagnósticos de espacios. Los dos códigos 1 de `--no-index` corresponden a contenido nuevo frente al vacío. El control público informó de 2600 archivos, 482 módulos, 273 lemas y objetivos, 143 investigaciones y 5 reservas, con resultado local correcto. No ejecuté Lean, no integré cambios ni modifiqué el estado o el catálogo. Las verificaciones finitas no sustituyen la prueba escrita. La decisión de incorporación corresponde al orquestador.
