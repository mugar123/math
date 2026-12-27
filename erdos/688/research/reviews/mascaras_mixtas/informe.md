# Revisión independiente de B-155 · Cuatro grados antes del emparejamiento

Codex, `dictamen_mixtas`, 26 de diciembre de 2026. La [propuesta](../../packets/mascaras_mixtas/informe.md) es de Codex, `mascaras_mixtas`. Examino si (3)–(4) valen para todo $\kappa>0$ fijo, $c=1,2$ y cada núcleo de Borel no negativo, acotado e integrable en el sentido de Riemann, con soporte compacto en (1). Admito las entradas externas indicadas más abajo. El objetivo para el #688 es conservar las tres cargas en parejas del centro de B-151 y habilitar impactos en $\pm\ell,\pm2\ell$. Esto precede a la agrupación de B-156.

El primer ensayo consiste en contar las fibras conservando una coordenada y fijando dos residuos de primos. Un corte en módulo doce o una máscara posterior con error de orden $n^2/\log n$ refutaría la sustitución. El criterio de cierre es reconstruir (4) o aislar la primera implicación sin justificar.

**Dictamen favorable a (3)–(4) con esas hipótesis.** Para el soporte indicado se transfieren las tres marginales con discrepancia absoluta total $o(nQ)$ y se obtiene para el cuarto papel el perfil $H_c/3$. La fracción cambiada de masa es $1/(3c)$ si $\tau>0$. No encuentro una laguna que exija modificar el enunciado. El §5 da dos contraejemplos a extensiones de la uniformidad. Esta lectura es independiente dentro de la familia Codex. No decide un cambio de estado ni evalúa el emparejamiento posterior.

## 1. Qué se compara

Sea $L=\log n$, $Q=n/L$, $U=\rho^{-1}(\kappa/L)$ en la rama decreciente, $Y=n^{1/U}$ y $w=L^{512}$. Los enteros $x,z$ pertenecen a $J=[1-\lfloor n/2\rfloor,n-\lfloor n/2\rfloor]\cap\mathbb Z$. En unidades de $n$, $X=x/n,Z=z/n,d=Z-X,t=(2Z-X)/c$. El soporte compacto está en
$$
 -1/2<X<Z<1/2,\quad XZ\ne0,\quad 1/4<d<1/2,\quad 1/6<t<1/4 .
$$
Así $p=z-x$ cae en la reserva de B-151 para $n$ grande, cuando es primo. También $y=2z-x=c\,nt$ está en $J$. Se mantienen márgenes fijos tras un ligero ensanchamiento. Estos mismos márgenes absorben el redondeo de $J$ y permiten el reflejo $(x,z)\mapsto(-z,-x)$, que deja $p$ y lleva el tercer impacto al lado negativo.

Sean $S(j)=(L/\kappa)1_{\{j\ne0,\ |j|\ Y\text{-liso}\}}$ y $\Lambda'(j)=\log j$ para primos positivos, cero para los demás. Con $a=W(X,Z)S(x)S(z)\Lambda'(p)/L$, la parte ordinaria $a_0$ restringe $a$ a $\ell=y/c$ entero y coprimo con seis. La nueva $a_1$ multiplica $a_0$ por $\Lambda'(\ell)\mathcal C(x,z)/3$, con $\mathcal C$ de (2), y es cero fuera de esa restricción. La sustitución deja el peso no negativo $a-a_0+a_1$. El peso de cada arista mixta tiene cota $O(L^3)$ porque las constantes ordinarias de $\mathcal C$ son $1+2/(r(r-3))$ y los demás factores son $\le1$.

Para un papel $v$ sea $B_v=S$ en posiciones y $\Lambda'$ en primos. Escribo $A_x,A_z,P,H_c$ para las secciones de $W$ del informe, con variables de integración $Z,X,X,d$ respectivamente. Conservaré una sola máscara $0\le f(v)\le1$ hasta evaluar la discrepancia. En los §§2–3 los errores de sumas se expresan **antes** del divisor $L$, salvo indicación expresa.

## 2. Reconstrucción de las entradas de Fourier

En esta aplicación [B-151, §3](../../packets/dosintrusos/informe.md) aporta una estimación con un primo. El [argumento corregido de C-13](../../packets/aristasmixtas/alcance.md) permite tratar dos. La restricción $\kappa<1/2$ del emparejamiento de B-151 no interviene en las estimaciones. Tampoco se utiliza la construcción de clases del centro hasta $n/4$ de C-13.

**Lisos.** Verifiqué en [Harper v1](https://arxiv.org/abs/1408.1662v1), pp. 5, 7, 12, 15–16 y 32–33, el rango de los enunciados empleados. Para $s\in[\delta n,n]$ con $\delta>0$ fijo, la asintótica de Dickman da $U\sim\log L/\log\log L$. El argumento $v=(\log s)/\log Y$ satisface $v=U+O(U/L)$ y $|\rho'|\le\rho(U-2)=L^{-1+o(1)}$ en ese tramo por la ecuación de Dickman. Hildebrand y (2.1) de Harper dan uniformemente
$$
 L\Psi(s,Y)/(\kappa s)=1+O(L^{-1+o(1)}),\qquad 1-\alpha(s,Y)=L^{-1+o(1)} .
$$
En efecto $\log Y=L/U$ supera $(\log\log s)^{5/3+1/10}$ y $Y\le s^{1/100}$ eventualmente.

Fijado cualquier $D$ para el módulo $m\le L^D$, tomo $B>D+10$, $R=L^{10(B+1)}$ y $A>B+10(B+1)+5$. Sea $G_s(\theta)=\sum_{1\le j\le s}(S(j)-1)e(j\theta)$, donde $e(\theta)=\exp(2\pi i\theta)$. Para $\theta=a'/r+\beta$ reducido con $r,|s\beta|\le R$, los dos resultados de arcos mayores dan
$$
 |G_s(\theta)|\ll \frac{nL^{-1+o(1)}}{r(1+|s\beta|)}+nL^{-B}.
$$
El primero se aplica con $Y$ y con $s$ como cota de lisura, y el factor $1+R$ queda absorbido por la elección de $A$. El segundo admite $r\le Y^{1/4}$, $|s\beta|\le\min(Y^{c_2},\exp(c_2(\log s)^{1/4}))$. También se cumple $r\le Y^{c_2}$ con la constante del primero. El segundo compara con $\Psi(s,Y)/s$ veces la suma completa, con los factores $2^{\omega(r)},r/\varphi(r),(r(1+|s\beta|))^{1-\alpha}$ y logaritmos auxiliares de tamaño $L^{o(1)}$. Ajustar la densidad cuesta el error relativo anterior por una suma geométrica $\ll r$ para $r>1$ o $\ll s/(1+|s\beta|)$ para $r=1$.

Fuera de estos arcos hace falta la **prueba** de la proposición 5 con corte ampliado. Dirichlet da $r\le s^{0.55}$ y $|s\beta|\ll s^{0.45}/r$. Si $r\ge s^{0.48}$, la estimación de Fouvry–Tenenbaum citada por Harper ahorra una potencia de $s$. En otro caso
$r^2 Y^3(1+|s\beta|)^2\ll s^{0.96+o(1)}\le s/4$. Con $(\log s)^3\le Y\le s^{1/3}$ el teorema 1 ahorra $R^{-0.45}L^{7/2}$ respecto de $\Psi(s,Y)$, ya que $r(1+|s\beta|)>R$ y $-1/2+3(1-\alpha)/2\le-0.45$. La suma completa cuesta $O(n/R)$. Resulta $G_s\ll nL^{-B}$.

Para $N_0=n/m$, la transformada del prefijo de la progresión $a+mk$ es
$$
 F(\theta)=m^{-1}\sum_{l=0}^{m-1} e(-a(\theta+l)/m)G_s((\theta+l)/m).
$$
Los centros proyectados distintos distan $\ge R^{-2}>2mR/s$. Sobre un centro reducido $b'/q'$ un denominador de preimagen es $r=q'g$ con $g=(r,m)$. La congruencia $(m/g)a'\equiv b'\pmod{q'}$ fija $a'$ módulo $q'$ porque $(m/g,q')=1$. Sumando $1/r$ sobre las preimágenes se obtiene a lo sumo $\tau_{\rm div}(m)/q'$ con $\tau_{\rm div}$ la función número de divisores. Si $\eta$ es el desvío del centro proyectado, $|\beta|=|\eta|/m$. Se deduce
$$
 |F|\le M+O(nL^{-B}),\qquad M\ll N_0L^{-1+o(1)}/(q'(1+N_0|\eta|)),
$$
con $M=0$ fuera de los arcos proyectados. La frecuencia cero da la primera cota de (8), y por tanto masa $O(N_0)$ de $S$ en cada clase. Parseval da $\int |F|^2\ll N_0 L$. El cubo de $M$ cuesta $O(N_0^2 L^{-3+o(1)})$ por la serie $\sum\varphi(q')/(q')^3$. El del exceso positivo de $|F|$ sobre $M$ cuesta $O(nL^{-B}N_0L)=O(N_0^2L^{D+1-B})$. Esto da la segunda cota de (8). Restar prefijos permite trasladar extremos en el compacto y reflejar maneja el signo negativo.

Además $\|F\|_4^4\le\|F\|_\infty\|F\|_3^3$. En $m=1$ recupero así directamente la cota $n^{3/4}L^{-1+o(1)}$ de B-151 en norma cuatro. Un peso acotado por $S,1$ o $\Lambda'$ tiene masa absoluta $\ll N_0 L^{o(1)}$ por lo anterior o Brun–Titchmarsh para $m\le L^D$ y $m/\varphi(m)=L^{o(1)}$. Una clase no reducida contiene a lo sumo un primo. Con el máximo puntual $O(L)$, Parseval e interpolación dan norma de Fourier cúbica $\ll N_0^{2/3}L^{1/3+o(1)}$ y, para $m=1$, normas dos y cuatro $O((nL)^{1/2})$ y $O(n^{3/4}L^{1/4})$.

**Primos.** En la parte mixta tomo
$$
 (b,q)=(p,\ell)\ \text{si } c=1,\qquad
 (b,q)=(\ell,p)\ \text{si } c=2,\qquad h=q-b,\qquad u=2b-q .
$$
En coordenadas $(b,h)$ las formas son $b,b+h,h,b-h$. Todas tienen módulo comparable a $n$ en los rectángulos admitidos y los primos son positivos y distintos. Los determinantes por pares son de módulo uno o dos. Las posiciones son $(-u,h)$ y $(-2h,u)$ respectivamente. Para $c=2$ vale $S(-2h)=S(h)$ desde $Y\ge2$ y $r\mid 2h\iff r\mid h$ si $r\ge5$. Se permite $u<0$.

Sobre rectángulos en $(b,h)$ se sustituyen únicamente los primos ajenos a la forma distinguida $\nu$. La factorización por lisos de $\mathcal C$ deja libre el factor sustituido de cualquier máscara excepto la clase módulo seis y el intervalo. En [Teräväinen v2](https://arxiv.org/abs/2610.03707v2), pp. 1–2, teorema 1.1, se admite $2\le w\le\exp((\log X_0)^{1/10})$ para $X_0^{5/8+1/10}\le H\le X_0$. Se divide el intervalo positivo del primo en piezas fijas $(X_0,X_0+H]$ de $H\asymp X_0\asymp n$ con $H\le X_0$. Con $k=3$ el exponente es $1/32$, luego $w^{-1/32}=L^{-16}$. El segundo error exponencial es menor. Para un posible cero excepcional, Siegel con exponente $1/1024$ y conductor $\le w$ da $1-\beta_0\gg L^{-1/2}$. La diferencia de modelos es $\ll(\log w)\exp(-c_0\sqrt L)$ por Mertens. Queda el modelo $B_w$ de B-155, §4. La deducción es inefectiva.

Al expandir el indicador de residuo, cada fase lineal se cancela en el cubo entero. Para $10n<N<20n$ primo, los cubos del soporte módulo $N$ se levantan a enteros porque sus aristas paralelas tienen diferencias congruentes de módulo $\le n$. El factor al pasar a la norma normalizada del grupo es $N^{-4/8}\|1_I\|_{U^3(\mathbb Z)}\le N^{-1/2}|I|^{1/2}$ para la pieza $I$. Tampoco hay ambigüedad de representantes al sumar en $b,h$, dados sus soportes y los coeficientes de $q,u$. Promediar traslaciones por el núcleo de cada una de las otras tres formas elimina sus factores por Cauchy–Schwarz. Cada incremento en la distinguida es uniforme porque el determinante correspondiente es invertible módulo $N$. El promedio queda acotado por la norma $U^3$ de esa forma por el producto de los otros tres máximos. Así el coste es $O(n^2 L^{-16}L^3)$, sin expandir aún la criba. Pasar de $\Lambda'$ a $\Lambda$ cuesta $O(n^{3/2}L^5)$ por las $O(\sqrt n L)$ potencias propias y las $O(n)$ parejas por valor.

## 3. Cálculo de las fibras

En el soporte de $a$, $p>3$ para todo $n$ grande. El corte en $\ell$ equivale a $3\nmid y$ y al requisito $x$ impar si $c=1$ o $4\mid x$ si $c=2$. Para cada $(p,\ell)\equiv(\alpha,\beta)\pmod 6$, con $\alpha,\beta\in\{1,5\}$, se obtiene
$$
 x\equiv c\beta-2\alpha\pmod{6c},\qquad z\equiv c\beta-\alpha\pmod 6 .
$$
En sentido inverso la primera congruencia y la segunda recuperan $p$ módulo seis y $2z-x$ módulo $6c$, porque $6c\mid12$. Fijamos el par.

**Ordinaria.** En un rectángulo de $(X,Z)$ desarrollo esas clases en fases, conservo la máscara de un papel y sustituyo un liso ajeno por uno. Para $x+p=z$, ortogonalidad y Hölder con exponentes $4,2,4$ dan el coste
$$
 \ll n^{3/4}L^{-1+o(1)}(nL)^{1/2}n^{3/4}L^{1/4}=n^2 L^{-1/4+o(1)} .
$$
Las fases trasladan la frecuencia. Con máscara en $p$ sustituyo ambos lisos por turno, como requiere la corrección de C-13. El número de $x$ sobre su recta es $nP(p/n)/(6c)+O(1)$. Fijado $x$, el primo ocupa una clase reducida módulo seis. Fijado $z$, ocupa la clase $z-c\beta+2\alpha$ módulo $6c$, reducida por coincidir con $\alpha$ módulo seis. El TNP en progresiones da los coeficientes $1/2$ y $1/(2c)$ respectivamente, con error $o(n)$ uniforme por diferencia de prefijos, sumable contra una masa $O(n)$. El recuento individual se hace solo en el término ya sustituido.

**Mixta.** Tras el cambio de primos del §2, paso a $(\nu,v)$ con $v=b$ si $\nu=h,u$ y $v=h$ si $\nu=b,q$. Cada cambio tiene determinante de módulo uno. El par fijado especifica una clase módulo seis en cada coordenada. Cada primo sustituido aporta $3$ en dos y tres. Para $r\ge5$ omito el peso primo de $\nu$ cuando corresponde y escribo el factor restante como $C_r(\nu)(1-R_r(\nu,v))$. Incluyo en $C_r$ la penalización del liso distinguido, si lo hay. Mi cuenta directa da

| Forma fijada módulo $r$ | $C_r$ | $G_r=\mathbb E_v R_r$ |
|---|---|---|
| Prima, unidad | $(r-2)/(r-3)$ | $1/(r-2)$ |
| Lisa, no nula | $r(r-2)/((r-1)(r-3))$ | $(2r-3)/(r(r-2))$ |
| Lisa, nula | $r/(r-1)$ | $1/r$ |

Si la forma fijada es no nula, las raíces de las otras tres en la variable complementaria son distintas por los determinantes. Cada raíz prima quita uno y cada raíz lisa quita $1/(r-2)$. En la última fila las raíces coinciden y la pérdida es uno en una sola clase. Las tres filas dan $C_r(1-G_r)=1$ y $G_r\le3/r$. No se aplica esta tabla en dos o tres. El producto $C=\prod C_r\ll(\log w)^2$ permanece en el peso de $\nu$.

Para un producto $d_0$ de primos distintos de $[5,w]$ pongo $m=6d_0$. Con $\nu$ en su clase, a lo sumo $3^{\omega(d_0)}$ clases de $v$ módulo $m$ tienen monomio $\prod_{r\mid d_0}R_r$ no nulo. La suma de sus valores es $d_0\prod_{r\mid d_0}G_r$ por el teorema chino del resto. En un rectángulo de $(\nu/n,v/n)$ el objetivo del promedio en la segunda coordenada es entonces $n|I_v|\prod_{r\mid d_0}G_r/6$.

* Para $\nu=h,u$ el otro liso es $b-\nu$. La primera cota de (8) en los intervalos trasladados y la masa $O(n L^{o(1)})$ de $B_\nu C f$ dan error agregado $\ll n^2 d_0^{-1} L^{-1+o(1)}$.
* Para $\nu=b,q$ quedan los dos lisos y $u=\nu-h$ o $u=\nu-2h$. Cada par de clases de $\nu,h$ módulo $m$ determina la de $u$ y el monomio. Restringir $u$ a un intervalo fijo que contenga su imagen mantiene la igualdad sobre el rectángulo. Se sustituye $S(u)$ y luego $S(h)$ conservando $\Lambda'(\nu)Cf(\nu)$. Al escribir cada variable como $a+mk$ la ecuación tiene coeficientes enteros no nulos, incluido el posible dos. Multiplicar la frecuencia por dos preserva la medida de Haar del círculo. No se requiere invertir dos módulo $m$. Hölder con tres exponentes tres y (8) cuestan $\ll (n/m)^2 L^{-1/3+o(1)}$ por par, luego $\ll n^2d_0^{-1}L^{-1/3+o(1)}$ en los $O(d_0\,3^{\omega(d_0)})$ pares. El redondeo final, $O(1)$ por clase, queda absorbido en estas cotas.

En los bloques $w^{2^{-j-1}}<r\le w^{2^{-j}}$, sea $P_j$ el producto de $1-R_r$, $U_j$ la truncación alternada hasta $k_j=2(K+j)$ y $E_j$ el simétrico de orden $k_j+1$. Bonferroni, también para probabilidades auxiliares independientes de parámetros $R_r$, y telescopado dan
$$
 0\le \prod U_j-\prod P_j\le\sum_j E_j\prod_{i\ne j}U_i .
$$
Se usan pesos no negativos. Cada monomio cumple $d_0\le w^{\sum_j(k_j+1)2^{-j}}=w^{4K+6}$. Fijado $K$, se aplica el §2 con $D=512(4K+6)+1$. Cada producto expandido usa una vez cada subconjunto que le corresponde. La suma de errores relativa a $n^2$ es
$$
 \ll L^{-1/3+o(1)}(1+\log\log w)\prod_{5\le r\le w}(1+1/r)=o(1)
$$
por Mertens, con producto sobre primos. En los principales sustituyo $R_r$ por $G_r$. Por bloque $\sum G_r\le C_*$ uniforme y $\prod (1-G_r)\ge\exp(-5C_*/2)$ porque $G_r\le3/5$. Tras multiplicar por $C=1/\prod P_j(G)$ el ancho del encaje es $\le\exp(\sum a_j)\sum a_j$ para $a_j=\exp(5C_*/2)C_*^{k_j+1}/(k_j+1)!$. Tiende a cero al crecer $K$ después del límite superior en $n$. El control en términos relativos evita un error multiplicado por una potencia de $\log w$ que crecería con $n$.

## 4. Grados, normalización y máscaras

El factor en la parte mixta para cada par, ya incluido el $1/3$ de (2), es $3^{2-1_{\nu\ {\rm prima}}}/(3\cdot6)$. Así se obtiene $1/2$ si $\nu$ es lisa y $1/6$ si es prima. También se recupera dividiendo el $6/d_\nu$ de C-13 por $4\cdot3$, pues allí se introdujo $36/3^2=4$ en el peso. Falta transformar las secciones.

| Papel | Sección mixta en la variable complementaria | Coeficiente final para el par |
|---|---|---|
| $x$ | $A_x$ | $A_x/2$ |
| $z$ | $A_z/c$ | $A_z/(2c)$ |
| $p$ | $P/c$ | $P/(6c)$ |
| $\ell$ | $H_c$ | $H_c/6$ |

El cambio de $(b,q)$ a $(x,z)$ tiene índice $c$ y recorre la subred $c\mid y$ una sola vez. Fijado $x$, el valor de $z$ tiene pendiente de módulo uno en $b$. Fijado $z$, el de $x$ tiene pendiente de módulo $c$. Fijado $p$, $dX=c\,dt$ en la sección. Fijado $\ell$, se integra en $d$. Para $c=2$, $x=-2h$ recorre sin repeticiones la clase módulo doce al recorrer $h$ la suya módulo seis. La máscara es $f(-2h)$ y el peso es $S(h)=S(-2h)$. No aparece un segundo factor $1/2$.

Cada fila de la tabla lleva además el indicador de su clase y el factor $n B_v(j)/L$. Las tres primeras coinciden con la parte ordinaria. Al sumar pares hay dos opciones para la otra unidad si se fija un primo. Al fijar una posición de paridad permitida hay dos pares si $3\mid j$ y uno si $3\nmid j$, porque queda una ecuación lineal módulo tres con los dos coeficientes no nulos. La paridad impone $e_c$ en $x$ y $g_c$ en $z$ como en (3). Se obtienen exactamente las cuatro expresiones de (3).

**Encaje para $W$ fijo.** Un cambio lineal invertible preserva la integrabilidad de Riemann porque la imagen de un conjunto nulo sigue siendo nula. Para una tolerancia fija se encierra $W$ entre escalones rectangulares $W^-\le W\le W^+$ dentro de los márgenes de (1), con $\int(W^+-W^-)$ arbitrariamente pequeña. Pueden usarse ínfimos y supremos sobre las clausuras y asignar cada borde a una sola celda. La parte ordinaria usa $(X,Z)$. En la mixta, primero se trabaja en $(b,h)$ con las coordenadas normalizadas para sustituir primos, y después se encajan los paralelogramos en $(\nu,v)$ para promediar el modelo de criba. Ambos pesos sin restar son no negativos, por lo que ambos encajes se aplican antes de tomar diferencias.

Para cualquier par de escalones el funcional discreto de sumas $D$ y el principal de secciones $T$ son positivos en el núcleo para $0\le f\le1$. Una vez divididos por $nQ$, se tiene
$$
 |D(W,f)-T(W,f)|\le
 \max_{\pm}|D(W^\pm,f)-T(W^\pm,f)|+T(W^+-W^-,1).
$$
Las secciones del núcleo original son de Lebesgue por la condición de Borel. Para los escalones son integrables en el sentido de Riemann, incluso tras el cambio lineal, pues las secciones de polígonos son afines a trozos con posibles saltos en un conjunto finito. Por (8) y el TNP en clases fijas el último término converge a una constante fija por la diferencia de áreas ponderadas. Esta misma cota sirve en el encaje intermedio. Se toma primero el límite en $n$, luego crece $K$ y al final se refinan los encajes, primero el interior. Así no se descarta ninguna fibra excepcional de la malla de enteros por tener medida cero en el continuo.

Se resta por partes positiva y negativa de $f$ y se toma $f(j)=\operatorname{sgn}(D_v^i(j)-T_v(j))$ **después** de formar los grados. El error uniforme en una máscara da la suma de valores absolutos, incluso al sumar los siete términos de (4). Para las masas se usa la proyección en $p$ con $f=1$, el TNP y $\int P=\tau$. El encaje anterior justifica este paso también para $P$ general. Al omitir $M_c$ el recuento en $x$ por cada $p$ cubre todos los residuos, lo que da $(\tau+o(1))nQ$ para $a$. El soporte implica $\log\ell/L=1+O(1/L)$ y hay $O(Q)$ primos en la banda, luego reemplazar esa razón por uno en el objetivo de grado cuesta $O(n^2/L^2)$.

**Geometría de (9).** El determinante de $(t,d)\mapsto(ct-2d,ct-d)$ tiene módulo $c$. Por eso $\int H_c=\tau/c$ y la masa mixta se proyecta con densidad $H_c/3$. En el engrosamiento de (9), la parametrización $s=ct/3$, $v=d-1/4-s$ da
$$
 X=s-1/2-2v,\quad Z=2s-1/4-v,\quad X-d=-3/4-3v,\quad ct+d=1/4+4s+v .
$$
Con $99/500\le t\le101/500$ y $|v|\le1/1000$, $X-d\le-747/1000$ y $ct+d\ge513/1000$. Se tiene $Z<0$ para $c=1$ y $Z\ge13/1000$ para $c=2$. Se cumplen las desigualdades estrictas de (1) y las de los dos saltos externos, de modo que en estas piezas hay exactamente tres puntos de la clase en $J$. Integrar el núcleo en $v$ da $H_c(t)/3=1_T(t)a_*(ct/3)/9$ con el convenio de extremos de (9). Una meseta común da el mismo perfil en las cuatro piezas, incluidas las reflejadas. Para un soporte general de (1) podría haber un cuarto impacto.

## 5. Intentos de refutación

1. **Dos.** Si solo se exige $c\mid y$ y $3\nmid y$, entonces $\ell$ par fuerza $x$ par para $c=1$ y $x\equiv2\pmod4$ para $c=2$. En ambas direcciones esa condición sobre $x$ basta para obtener $\ell$ par. La ordinaria sobre esa máscara tiene masa $(\tau/(3c)+o(1))nQ$. En efecto, por primo $p$ se fija una clase de $x$ módulo $2c$ y dos módulo tres. La mixta tiene masa cero allí.
2. **Tres.** Si se conserva $\ell$ impar pero se admite $3\mid y$, entonces $1_{3\mid x}+1_{3\mid z}-1=-1_{3\mid y}$, pues las tres posiciones son consecutivas de paso no nulo módulo tres. La combinación de las tres marginales vale cero en toda arista mixta. En las ordinarias su suma ponderada es $-(\tau/(6c)+o(1))nQ$ por el recuento en $x$. El defecto persiste con cualquier reponderación de las mixtas.
3. **Dos máscaras a la vez.** Incluso con los dos cortes correctos, $x\equiv2,\ z\equiv1\pmod5$ obliga a $5\mid y$ y anula la mixta. En la ordinaria equivale a $x\equiv2,\ p\equiv-1\pmod5$. La masa es $(\tau/(60c)+o(1))nQ$ por el TNP en clases fijas para $p$ y el factor $1/5$ en la sección en $x$, independientes de las restricciones en dos y tres por el teorema chino del resto. Esto refuta una extensión a productos de dos máscaras para $\tau>0$.
4. **Núcleo variable.** Para un rectángulo cerrado $E$ de área positiva interior a (1), $W_n=1_E 1_{\{nX\in\mathbb Z\}}$ es integrable de Riemann y tiene integral cero para cada $n$. Coincide con $1_E$ en toda pareja discreta y su sección $P$ es idénticamente cero. (4) fallaría para esta familia. La hipótesis de un núcleo fijo evita el ejemplo.

En cambio, se pueden retirar $o(Q)$ vértices cualesquiera de los papeles estimados con pérdida $o(nQ)$, pues cada objetivo es $O(n)$ y se dispone de la discrepancia total. Esto no establece un error máximo por vértice ni la conservación de las demás marginales tras imponer una selección arbitraria de densidad positiva.

## 6. Procedencia y reproducción

Reserva B-155, rol `reviewer`, en `56a980809e13dd20fd7df8bce2a1199b558acb10`. Rama `r19/dictamen_mixtas`, copia inicial limpia en `632914b032bfebdd77214cdfdb1afef01f99912b`, versiones de estado, prioridad y catálogo `6/3/11`. Solo cambió la reserva del catálogo. No hay remoto. Cotejé los relevos y las fuentes de la ficha. Durante la revisión observé `main` en `72b6cb36684259c1ed62a87d45c84689adde0d98` (`6/3/12`), `52c535ea952c60cf6f372e549e87c9327833ec98` y `edd02fad5acfdc295ea7f38298e9f3a29b5fea2b` (`8/3/13`), y al cierre en `507e77a4a36a09ac578f6893d066dde0e2ba7bb0` (`8/3/14`). Verifiqué la igualdad de la ficha, reserva y relevo de B-155 con la copia y la ausencia de cambios en las fuentes aquí revisadas.

Leí íntegramente la propuesta, su verificador, los dos informes de base, sus precisiones y los dictámenes indicados. Estas son las huellas SHA-256 bajo `research/`.

| Fichero | SHA-256 |
|---|---|
| [B-155](../../packets/mascaras_mixtas/informe.md) | `57f414bf5d9a54aa012395052f948459020a8612db1997cdcd4b038253577c15` |
| [Verificador B-155](../../packets/mascaras_mixtas/verificar.py) | `c3b8dbe2b439201610542351a874f9f20f1d2e0bc21f7df16e1c323a7acd9928` |
| [C-13](../../packets/aristasmixtas/informe.md) | `7473d973851e587c9aa8a74990989d114f9b8643773db30a76a907b5e6e0aaf1` |
| [Alcance C-13](../../packets/aristasmixtas/alcance.md) | `41a8a9c7ac44ca1937b760b6fc733a54c147b20450f4112a736fd4cf0919fccb` |
| [Revisión C-13](../densidades/informe.md) | `c3e1f4e3df5cc18bf244c45a349fa7f801d8d2fe1beb39d533c7a4fc0ae8a67c` |
| [B-151](../../packets/dosintrusos/informe.md) | `dedbca273dd7cd474b4eed42ec112a8f9d12883a83ec4818964d628085fe92de` |
| [Alcance B-151](../../packets/dosintrusos/alcance.md) | `e45d4a0b9664414021d66858cc6ae8275719d8252ac58977067eed6e8f0e1ff2` |
| [Revisión B-151](../dosintrusos/informe.md) | `416408861e68c516f6f0af4cc17814deb20e30ef0a626c234eef773e58cc19a0` |
| [Control de esta revisión](control.py) | `7f40a9d59ffbfa9a161727fab321c9b5cb0140610f28cbe761344cdaac0d0db9` |

Se cotejaron los pasos pertinentes de [innovación](../../../concentracion/ronda3/innovacion.md), [margen, §1](../../../concentracion/ronda3/margen.md), [parejas, §4](../../../concentracion/ronda3/parejas.md), [ternas, §3](../../../concentracion/ronda3/ternas.md) y [octavo, §4](../../../concentracion/ronda3/octavo.md) de esa revisión. El crédito de la transferencia de base corresponde a C-13 y sus revisores, y el de las parejas del centro a B-151 y su revisión. La lectura de los artículos externos fue parcial, sobre los enunciados y segmentos de prueba indicados. Usé los textos locales `harper.txt` y `tera.txt` en `/workspace/scratch/round3/review/`, SHA-256 `5ba6e80a4497a0ae9ce038096c140e19c873bcb0aa696bc956fbe356f0bdbd6d` y `8b771a714e4273c1de08f1092af80eaca4f04bf2a93ff94134f8b481cf0428f7`. Asumo esos resultados, Hildebrand y Fouvry–Tenenbaum tal como los recoge Harper, la ley de Dickman, el TNP en módulos fijos, Mertens, Brun–Titchmarsh y Siegel. No he verificado sus demostraciones ni ejecutado Lean.

Desde la raíz de la copia, con Git 2.56.1 y Python 3.12.14, ejecuté los comandos siguientes. Para cada verificador los modos normales dieron código 0 y los negativos código 10 con `VIOLATION:`.

```sh
git status --short --branch
git remote -v
git rev-parse HEAD main
sha256sum research/packets/mascaras_mixtas/* research/reviews/mascaras_mixtas/control.py
python3 -O -B research/packets/mascaras_mixtas/verificar.py
python3 -O -B research/packets/mascaras_mixtas/verificar.py --self-test
python3 -O -B research/packets/aristasmixtas/verificar.py
python3 -O -B research/packets/aristasmixtas/verificar.py --self-test
python3 -O -B research/packets/dosintrusos/verificar.py
python3 -O -B research/packets/dosintrusos/verificar.py --self-test
python3 -O -B research/reviews/mascaras_mixtas/control.py
python3 -O -B research/reviews/mascaras_mixtas/control.py --self-test
git diff --check
python3 tools/check_public.py
```

Cotejé los SHA-256 de los tres verificadores de producción y de sus salidas normales con sus recibos. El de B-155 reproduce las 19 350 fibras, 13 720 controles locales y 32 secciones positivas, con salida de huella `94d0e592b67226db624aadd7124659691c599bb7f49ea9484bafd32b55c0bfc7`. Detecta $x=2$ módulo doce. El de C-13 reproduce 4431 fibras y 17 280 proyecciones y detecta la razón incorrecta $9/10$. El de B-151 reproduce 984 fibras y seis grafos y detecta el salto $+61$.

El control independiente usa enteros y fracciones, sin importar código ajeno. Obtuve

```text
CONTROL_OK proyecciones 77400 cortes 42 criba 15220 grados 22603 mayor error 10073/1000
VIOLATION: mod 60 c 2 par 1 1 x 0 ordinaria 8 mixta 10 meta 8
```

* Se enumeran $p$ módulo $m$ y $\ell$ módulo $m/c$ para $m=60,120,180,300,420,660,840$, con modelo de unidades y lisos de densidad uno. Se calculan las siete sumas por las razones en $(b,q)$ y se comparan las cuatro proyecciones por par, además de los tres cortes de los puntos 1–3 del §5. El negativo omite la corrección en cinco para $c=2$. Supera las dos comprobaciones de primos y conserva la masa, pero en la fibra $x=0$ módulo 60 da 10 frente a 8 al omitir el factor común $m/\varphi(m)$.
* Para todos los primos de 5 a 193 se evalúa $C_r\sum_v(1-R_r)=r$ y el número de raíces por los cuatro cambios de coordenadas, incluido el caso de raíces coincidentes.
* Para $n=60000,60239$ se usan el modelo módulo 60 y tres rectángulos semiabiertos en $(t,d)$, con $1000t\in[198,202)$ y $1000d\in[d_0,d_0+4)$ para $(c,d_0)=(1,314),(2,382),(2,426)$. El último exige $u<0$. Se enumeran las clases completas y sus reflejadas en $J$. Se contrasta cada grado con su sección continua, incluidas las filas vacías. Cada periodo completo de 60 aporta el objetivo exacto y el resto cuesta a lo sumo $60\cdot45/8$ por la cota puntual del modelo. El mayor error observado fue $10073/1000$. Estos controles comprueban identidades finitas, sin estimar los errores asintóticos para primos y lisos reales.

`git diff --check` terminó sin incidencias y el control público informó de 1537 archivos, 307 módulos, 145 lemas y objetivos, 15 investigaciones y 5 reservas, con control local satisfactorio.

**Primer paso siguiente.** En B-156, al fijar $\ell$, tomar el mínimo de las cuatro cargas ya recortadas. El déficit de ese mínimo frente a un objetivo común está acotado por la suma de las cuatro discrepancias absolutas. Antes de extraer una asignación de clases aún se deben justificar las colisiones internas, los codegrados y el cierre exacto de la lista. Este dictamen no promueve esa extensión ni cambia la cota del #688.
