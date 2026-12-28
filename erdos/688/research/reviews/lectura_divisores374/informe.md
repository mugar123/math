# B-374 · Revisión de los productos hasta el exponente 3/20

**Dictamen favorable como prueba escrita a los §§1–10 y (1)–(13).** Si $E=\limsup_n\varepsilon_n=1/e$, para cada $J\ge1$ fijo hay longitudes $M\to\infty$ y en cada una un traslado común $z$ tal que
$$
\begin{aligned}
 b_z(d)&>1.16125 &&(1\le d\le M^{3/20},\ \Omega(d)\le J),\\
 b_z(p)&>1.203 &&(p\text{ primo},\ M^{0.08}\le p\le2M^{0.08}).
\end{aligned}
$$
El margen uniforme más estrecho en las cotas del autor es $0.000013838$ antes del error asintótico. La existencia de un fallo para cada intervalo largo sigue abierta. La conclusión incondicional sobre $E$ permanece en $E\le 1/e$.

Revisión matemática independiente de Codex, agente `lectura_divisores374`, lote 295 del 28 de diciembre de 2026 UTC. La fuente es la [prueba de autor de Codex](../../packets/divisores_completos/informe.md) de `divisores_completos`, lote 291. Examino §§1–10 y (1)–(13) en la rama `r20/lectura_divisores374`, base `740358332fa2ace269e9e1e510b9126ea64d8f9a`, copia `214e57533dde5c18be2212e4ef77c6db6ef5b304`, versiones 170/16/361. No hay remoto configurado.

## 1. Pregunta de revisión

Dada una clase por primo de $(M^{0.582},M]$ cuya unión $U$ en $[1,M]$ satisface $|U|/M\to0$ sin tasa, ¿puede imponerse el perfil (2) con un solo traslado para cada longitud, para todos los enteros $1\le d\le M^{3/20}$ con $\Omega(d)\le J$ fijo, y con una familia prefijada de primos de masa recíproca decreciente? Si falla la estimación en una clase tras dividir por el máximo común divisor, o se pierde uniformidad al cribar después de dividir por $d$, los dos niveles de §1 dejan de estar justificados por este argumento. El primer ensayo consiste en reconstruir (7) en los extremos $q'=1$ y $q'\le M^{0.151}$, incluyendo productos repetidos y cofactores cortos. El criterio de parada es aislar el primer fallo con su alcance o verificar toda la implicación, incluidos los márgenes y su aplicación al #688.

Sea $P_B=\prod_{p\le B}p$, $\Pi(B)=\varphi(P_B)/P_B$, $L=\log M$, $a=0.582$, $c=0.15675$, $s=0.15$, $Z=M^a$, $Y=M^c$. Se usa
$$
 b_z(d)=\frac{dL}{M}\#\{1\le x\le M:\ d\mid x+z,\ ((x+z)/d,P_M)=1\}.
$$
Se mide la parte exacta de $x+z$ formada por potencias de primos hasta $M$. El logaritmo es $L$ incluso para $p$ del segundo nivel. El traslado $z$ es un entero no negativo sin restricción de altura. Para $1\le d\le M^s$ todos los primos de $d$ son menores que $Y$. Escribo $\mathcal D$ para los de este rango con $\Omega(d)\le J$, contando multiplicidades. Contiene al 1 y es cerrada bajo divisores.

La afirmación más precisa es (2). Hay un conjunto $\mathcal E$ de primos en $((\log M)^8,Y]$ que depende solo de $M$, de cardinal a lo sumo $M^{o(1)}$ y masa recíproca $o(1)$. Para cada familia $\mathcal B$ prefijada en el mismo intervalo con $\sum_{p\in\mathcal B}1/p=o(1)$ se pone $\mathcal H=\mathcal E\cup\mathcal B$ y $d_{\mathcal H}=\prod_{p\in\mathcal H}p^{v_p(d)}$. Se puede elegir $z$ conservando todas las clases altas prescritas, con
$$
 \max_{d\in\mathcal D}|b_z(d)-\Lambda(\log d_{\mathcal H}/L)|\to0,
 \qquad \Lambda(v)=\frac{e^{-\gamma_{\rm E}}}{c} j(v),
$$
donde, para $0\le v\le0.151$,
$$
 j(v)=\sum_{k=0}^6\frac{(-1)^k}{k!}
 \int_{\substack{c\le t_i\le a\\\sum t_i\le1-v}}
                       \prod_{i=1}^k\frac{dt_i}{t_i}.
$$
El término de orden cero vale uno.

El antecedente de [B-356, §§1–2](../../packets/umbral_general_lean/informe.md) tiene el sentido necesario. En efecto $a\sum_{j=1}^8 1/j!>1$, de modo que $u_0=1/e<v_0=a/(1+a)$. Si $F_{a,1}>0$, existe $\delta>0$ con ocupación local de al menos $\delta M$ para todas las elecciones y longitudes grandes. Para $n^{u_0}<p\le n^{v_0}$ se toma $M=\lfloor n/p\rfloor+1$. Cada primo $M^a<q\le M$ supera $p$ porque $p\le(n/p)^a$, y la fila de $p$ hereda una clase de índices módulo $q$. Se pierde a lo sumo un índice al volver al intervalo real. Contar una unidad por fila y sitio con algún socio mayor cobra a lo sumo el exceso $W$ pues queda sin cobrar el mayor primo de cada sitio. Así $W/n\ge\delta\log(v_0/u_0)-o(1)$ en cualquier corte fijo $\lambda\le u_0$, $\lambda>0$. La capacidad es $(-\log\lambda+o(1))n$ por Mertens y $\pi(n)=o(n)$. Para un $\lambda<u_0$ fijo suficientemente próximo a $u_0$ la capacidad es menor que $n+W$, lo que excluye toda cobertura para $n$ grande. Por monotonía, incluso sin alcanzar el supremo, $E\le\lambda<u_0$.

Por tanto $E=1/e$ implica $F_{a,1}=0$. Hay una sucesión de longitudes y elecciones con $|U|=o(M)$ porque el mínimo se toma en cada longitud antes del límite inferior. Desde aquí se admite **cualquier** sucesión así, con una elección por primo fijada antes del sorteo. No se necesitan los resultados de B-372 como premisas.

## 2. Caracteres y excepciones de §3

Con $\ell=\log L$, $\eta=\ell^{-12}$, $K=L^8$, $W_0=\exp(\ell^{30})$ y $Q=M^{0.151}$, se tiene $K<W_0<Y$ eventualmente. Uso $W_0$ para el $W$ de ese apartado. Un carácter excepcional es primitivo no principal, de conductor $r\le Q$, con alguna suma inicial como en (3). La malla de razón $1+L^{-102}$ desde $M^{\eta/2}$ llega más allá de $4M$ sin rebasar $5M$ en $O(L^{103})$ pasos. Al subir al punto siguiente la suma cambia en módulo a lo sumo $TL^{-102}+1=o(TL^{-100})$, pues $\eta L$ domina toda potencia fija de $\ell$. Queda la mitad del umbral en la malla.

Para un punto $T$ tomo $b=\lceil 2/\eta\rceil$ y $X=T^b\ge M>Q^2$. La potencia $b$ de la suma tiene coeficientes $c_m$ de productos **ordenados**, con $m\le X$. La gran criba usada en (4) se deduce como sigue.

* Para un polinomio trigonométrico de coeficientes $c_m$ con $1\le m\le X$, las fracciones reducidas de denominador hasta $Q$ tienen separación circular $\ge Q^{-2}$. En arcos disjuntos de longitud $1/X$ se mayoran los valores centrales del módulo al cuadrado por la media y la variación. Al sumar, Parseval y Cauchy dan $(1+4\pi)X\sum|c_m|^2$. En general, para longitud $B$ y denominadores hasta $R$, el arco $\min(1/B,1/R^2)$ da $O(B+R^2)$ como factor. Trasladar los índices consecutivos multiplica por una fase de módulo uno.
* Para $\chi$ primitivo, la transformada aditiva de $\bar\chi$ en $m$ vale $\chi(m)\tau(\bar\chi)$. En las unidades basta el cambio de variable. Fuera de ellas, una unidad congruente con 1 módulo $r/(r,m)$ en la que $\chi$ sea distinto de 1 anula la suma por permutación. Existe por primitividad y por la sobreyección de las unidades al módulo divisor. Parseval da $|\tau|^2=r$. Al ampliar la suma de cuadrados sobre caracteres al grupo entero después de esta sustitución, ortogonalidad deja en cada fracción el peso $\varphi(r)/r\le1$. El módulo 1 es inmediato.
* $c_m^2\le\tau_b(m)^2\le\tau_{b^2}(m)$ uniformemente en $b$. En cada primo, dos composiciones débiles de un mismo exponente se realizan como márgenes de una matriz $b\times b$ repartiendo las unidades de las filas sucesivamente entre columnas que aún tienen demanda. Los márgenes recuperan la pareja inicial. El argumento se multiplica sobre primos. Sumar en el último factor y mayorar las otras sumas por la armónica da $\sum_{m\le X}\tau_{b^2}(m)\le X(1+\log X)^{b^2-1}$.

Cada excepción de la malla consume al menos $X^2(2L^{100})^{-2b}$ en (4). El logaritmo del número total queda acotado superiormente por $O(\ell+b\ell+b^2\log(1+b\log(5M)))=O(\ell^{25})$, entendiendo la cota trivial si el conjunto es vacío. Por periodicidad y media cero, $r\ge|\sum_{n\le T}\chi(n)|>M^{\eta/2}L^{-100}>M^{\eta/3}$ para una excepción de (3).

En $\mathcal E$ entran los divisores primos de esos conductores que estén en $(W_0,Y]$. Su cardinal es $\le L\exp(O(\ell^{25}))$ y su masa recíproca es a lo sumo ese límite dividido por $W_0$, que tiende a cero. Si $r\mid q'$ para un módulo permitido, una excepción tendría todos sus factores $\le W_0$. Se obtendría
$$
 \log r\le (J+4\ell^2)\ell^{30}<\eta L/3.
$$
Esta contradicción solo se usa para los conductores que dividen al módulo residual. No se supone un factor primo grande en todo conductor excepcional.

Para $\psi$ no principal módulo $q'$ inducido por $\chi$ de conductor $r$, reconstruí (6) con
$$
 \sum_{n\le T}\psi(n)
   =\sum_{\substack{d\mid q'\\(d,r)=1}}\mu(d)\chi(d)
                   \sum_{m\le T/d}\chi(m).
$$
Si $M^\eta\le T\le4M$ y $d\le M^{\eta/2}$ se aplica la negación de (3). La suma de $1/d$ cuesta $\le q'/\varphi(q')\ll\ell$ por Mertens hasta $L$ y a lo sumo $\log Q/\log L$ factores distintos mayores que $L$. En los restantes divisores el error relativo es $\le2^{J+4\ell^2}M^{-\eta/2}=o(L^{-100})$. Queda $O_J(L^{-99})$. Este paso controla enteros consecutivos. La cuenta de primos usa otra estimación.

## 3. Progresiones y cofactores de §4

Sea $f(m)$ la indicadora de que $m$ carece de factores primos en $(Y,Z]$. Para $M\le h<2M$, $q\le Q$ y una clase $r\bmod q$, pongo $g=(r,q)$, $q'=q/g$, $N=M/g$ y $v=\log g/L$. Se exigen primos de $q$ hasta $Y$ y $q'$ permitido en §3 del autor. Al sustituir $m=gn$, se tiene $f(gn)=f(n)$ y queda la clase unitaria $r/g$ módulo $q'$ en
$$
 I=(h/g,(h+M)/g]\subseteq (N,3N],\qquad
 q/M=q'/N,\qquad N\ge M^{0.849}.
$$
La longitud es real. Para $r=0$ se obtiene $q'=1$ y la media unitaria es la única clase. No se pierde el factor $g$ en la normalización.

### 3.1. Criba de una progresión y retirada de los cofactores cortos

Si $V\ge Y/3$, los primos de $(\max(Y,V),3V]$ en la clase unitaria $r_0\bmod q'$ tienen índices $u=(p-r_0)/q'$ de un intervalo de longitud $O(V/q')$. Llamo $B$ a su conjunto. Con $H=M^{0.001}$ y $d\le H$ libre de cuadrados coprimo con $q'$, cada $u$ evita la raíz $u_0=-r_0/q'$ en todos los primos de $d$. La suma de Ramanujan $c_d(u-u_0)$ vale $\mu(d)$, incluso para $d=1$. Por Cauchy, la energía en las fracciones reducidas de denominador $d$ es al menos $|B|^2/\varphi(d)$. La gran criba da energía total $O((V/q')|B|)$ porque
$$
 H^2/(V/q')\le 3M^{0.002+0.151-c}=3M^{-0.00375}.
$$
En la suma de $1/n$ hasta $H$, se separa la parte formada por los primos de $q'$ y se agrupa el resto por su radical $d\le H$. Prolongar las potencias a infinito da
$$
 \sum_{n\le H}1/n
 \le\frac{q'}{\varphi(q')}\sum_{\substack{d\le H\\(d,q')=1}}\frac{\mu^2(d)}{\varphi(d)}.
$$
Así $|B|\ll V/(\varphi(q')L)$, incluido el caso vacío. No aparece un teorema sobre distribución asintótica de primos en clases de módulos variables.

En la expansión de $f(n)$ el orden $k$ lleva signo $(-1)^k$ y divisor $k!$ porque se ordenan los primos distintos de $D=p_1\cdots p_k$, $n=tD$. Para $M$ bastante grande $Y^7>3M$. Cada entero tiene multiplicidad acotada aun al admitir repeticiones en los productos que lo dividen. La alteración está soportada en $\bigcup_{p>Y}\{n\le3N:p^2\mid n\}$ de tamaño $O(N/Y)$. Tanto en una clase como en su media el error normalizado es $O(q'/Y)$. Para $k=0,1$ se cuentan directamente los $t$, pues $D$ es una unidad. Los redondeos cuestan $O((1+Z)q'/N)=O(M^{-0.267})$.

Para $k\ge2$ fijamos $t,p_2,\ldots,p_k$. Si su producto no es unidad no hay contribución. En otro caso el primer primo ocupa una sola clase unitaria en $(V,3V]$, con $V=N/(t p_2\cdots p_k)$. Si $3V\le Y$ la cuenta es nula. Sumando la cota anterior para $t\le C M^\eta$, $C=1$ o $3$, el coste normalizado queda
$$
 \ll\frac{q'}{\varphi(q')L}(1+\log C+\eta L)
             \left(\sum_{Y<p\le Z}1/p\right)^{k-1}
 \ll \ell^{-11}.
$$
Esto incluye la media sobre clases. Permite retirar y reponer esos términos con el mismo presupuesto.

### 3.2. Comparación de cada clase con la media y cálculo de esta

Para $t>M^\eta$ y $2\le k\le6$ hay $O(L^5)$ intervalos de razón $1+L^{-4}$ por coordenada hasta $3N$ o $Z$, de forma que hay a lo sumo $O(L^{35})$ cajas. En una caja el producto varía en razón $1+O(L^{-4})$. Los productos retenidos que se pierden por tocar una frontera de $I$ están en dos bandas de longitud $O(NL^{-4})$. Contar los enteros en cada clase y usar la multiplicidad acotada cuesta $O(L^{-4}+q'/N)$ en total, sin factor por el número de cajas.

En una caja interior los extremos superiores $T,P_i$ satisfacen $T\prod P_i\le3N$. Al comparar la clase con la media unitaria por ortogonalidad se resta el carácter principal. Para los otros caracteres $\psi$, el factor del cofactor está acotado por $O(TL^{-99})$ aplicando (6) en ambos extremos, que pertenecen a $[M^\eta,3M]$. Los dos primeros factores primos tienen
$$
 \sum_{\psi\bmod q'}|A_i(\psi)|^2
   =\varphi(q')\sum_{b\bmod q'}^*
       \#\{p\text{ de la coordenada }i:p\equiv b\bmod q'\}^2
   \le \varphi(q')P_i(1+P_i/q')\le 2P_i^2
$$
porque $P_i\ge Y>q'$. Cauchy para esos dos y la cota trivial para el resto dan $O(NL^{-99}/\varphi(q'))$ por caja antes de normalizar. El error agregado es $O(\ell L^{-64})$. Aquí se necesita que las repeticiones ya estén admitidas para que las variables formen de verdad un producto.

Repongo los cofactores cortos en la media. Para $D\le NM^{-\eta}$ interesa el número de unidades en $I/D$, que vale
$$
 \frac{N\varphi(q')}{Dq'}+O(2^{J+4\ell^2})
$$
por inversión de Möbius, con error de un entero por divisor libre de cuadrados. Tras dividir por $\varphi(q')$ y multiplicar por $q'/N$ resulta $1/D$ con error agregado $O(\ell\,2^{J+4\ell^2} M^{-\eta})$, ya que cada $D$ admite a lo sumo $6!$ órdenes. En el complemento $D>NM^{-\eta}$ se tiene $t\le3M^\eta$, lo ya pagado en §3.1 de esta lectura. Allí no hay términos de orden cero ni uno, dado que $NM^{-\eta}>Z$ eventualmente.

Por Mertens, la masa recíproca de primos con exponentes en cualquier subintervalo de $[c,a]$ difiere de la integral de $dt/t$ en $O(1/L)$. Esto se deduce también por sumación parcial de $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Un extremo cerrado o abierto cambia a lo sumo $1/Y$ por extremo. Con las demás coordenadas fijas, la restricción $\sum t_i\le1-v-\eta$ deja un intervalo. Se sustituyen las medidas una a una con error total $O_k(1/L)$ porque las masas son acotadas. Mover el corte en $\eta$ cuesta $O_k(\eta)$ por la densidad acotada de una coordenada, argumento que prueba igualmente la propiedad de Lipschitz de $j$ y $\Lambda=e^{-\gamma_{\rm E}}j/c$. Todos los errores caben en $O_J(\ell^{-10})$. Así se recupera (7) para todo $0\le v\le0.151$ que provenga de una progresión permitida, incluidos $g=1$ y $g=q$.

## 4. La criba después de dividir, §5

Sea $\mathcal B\subset(K,Y]$ una familia prefijada de primos de masa recíproca $o(1)$ y $\mathcal H=\mathcal E\cup\mathcal B$. Se elige $h$ uniforme en $\{M,\ldots,2M-1\}$. Se conservan las clases altas como $-z\bmod p$, se toma $z=h$ en los dígitos de $(Y,Z]$ y $\mathcal H$, y se sortean independientemente las coordenadas restantes. Bastan los módulos $p^{1+\lfloor L/\log p\rfloor}$ por el teorema chino de los restos. En los primos altos solo se necesita el primer dígito. El representante puede ser cualquier entero no negativo.

Para $A_h=\{x:f(x+h)=1\}$ en $[1,M]$ y $d\in\mathcal D$, escribo $v_d=\log((h-z,d))/L$. Al retirar del cociente los primos hasta $K$ se cuentan las intersecciones $de\mid x+z$, con $e$ libre de cuadrados formado por ellos. Usar $\operatorname{mcm}(d,e)$ daría otra condición cuando $(d,e)>1$. Para $\Omega(e)\le3\ell^2$ se tiene
$$
 q=de\le M^{0.15}\exp(24\ell^3)\le Q,\qquad
 0\le\log((h-z,q))/L-v_d\le24\ell^3/L.
$$
Toda potencia de un primo de $\mathcal E$ que divide $q$ queda absorbida por $g=(h-z,q)$, incluso si $z=h$. Esto utiliza todos los dígitos pertinentes. El cociente $q/g$ es permitido y la clase de $m=x+h$ es $h-z\bmod q$. Por (7) y Lipschitz la cuenta de la intersección, multiplicada por $d/M$, es $(j(v_d)+O_J(\ell^{-10}))/e$.

Los dos órdenes consecutivos de Bonferroni alrededor de $\ell^2$ encierran la cuenta. Las sumas de los errores absolutos cuestan $O_J(\ell^{-9})$ pues $\prod_{p\le K}(1+1/p)\ll\ell$. La cola en el término principal está dominada por $\sum_{i\ge\lfloor\ell^2\rfloor}(C\log\ell)^i/i!=o(\ell^{-10})$. Al dividir por $\Pi(K)\gg1/\ell$ se conserva el $o(1)$ de (8), uniforme en todos los dígitos.

Para $p\in\mathcal H$ se pierde como máximo la cuenta en $dp\mid x+z$ con criba hasta $K$, olvidando $A_h$. El entero $(x+z)/(dp)$ recorre un intervalo de longitud $M/(dp)+O(1)$ y su coprimalidad con $P_K$ es la misma que la del cociente anterior porque $p>K$. Esto incluye $p\mid d$. El redondeo por los mismos órdenes de Bonferroni cuesta en total $\le K^{3\ell^2}=M^{o(1)}$, despreciable frente a $\Pi(K)M/(dp)\gg M^{0.69325}/\ell$. La pérdida ya normalizada es $\le2\sum_{p\in\mathcal H}1/p=o(1)$.

## 5. La unión sin tasa, §6

El paso delicado es controlar un máximo donde la cota trivial de la pérdida crecería como $d|U|/(M\Pi(K))$. Rehice el argumento espectral sin apelar a B-372. Para $D=\lfloor M^s\rfloor$ y $\delta=|U|/M$, uso
$$
 V_d=V_K(U,d),\qquad \Delta_d=\sum_{e\mid d}\mu(d/e)V_e,\qquad
 T(\theta)=M^{-1}\sum_{x\in U}\exp(2\pi i x\theta).
$$

Bajo la ley auxiliar uniforme de los dígitos hasta $Y$, $dP_K$ divide el período común, incluso cuando $d$ comparte factores con $P_K$. El núcleo $d\,1_{d\mid w,\ (w/d,P_K)=1}/\Pi(K)$ tiene media uno en ese período. Con el signo negativo en la transformada, la sustitución $z=du-x$ da el factor $T(b/q)$ en una frecuencia reducida $b/q$. Si $q\nmid dP_K$ el coeficiente se anula. En otro caso el denominador en las unidades $u$ pasa a ser $r=q/(q,d)$, divisor de $P_K$. La media del carácter aditivo es $\mu(r)/\varphi(r)$, por la suma sobre no nulos en cada primo.

Para $p^i\Vert d$, $i\ge1$, pongo $j=v_p(q)$. En la diferencia de Möbius se resta el factor local en $i-1$ del de $i$. Si $p\le K$ se obtiene $p/(p-1)$ para $j=i$, $-1/(p-1)$ para $j=i+1$ y cero en los otros casos. Si $p>K$ solo queda 1 para $j=i$. Los primos ajenos a $d$ mantienen el factor de Ramanujan. Por tanto el coeficiente de $\Delta_d$ solo puede ser no nulo para $q=dt$, $t\mid P_K$, y allí es
$$
 T(b/q)\frac{\mu(t)}{\varphi(t)}
       \prod_{\substack{p\mid d,\ p\le K\\p\nmid t}}\frac p{p-1}.
$$
Se admiten $q=1$ y $(d,t)>1$. En particular $p^2\Vert q$ con $p\Vert d$ y $p\le K$ puede contribuir. El último producto vale a lo sumo $2^J$.

Por Parseval el coste de (10) se obtiene sumando los cuadrados de estos coeficientes. El resultado de la gran criba de §2 aplicado a $T$ hasta denominador $R$ es $O((1+R^2/M)\delta)$. Distingo los tres rangos.

* Si $q\le\sqrt M$, para cada $q$ la suma en $t$ de $1/\varphi(t)^2$ está dominada por $\prod_p(1+(p-1)^{-2})<\infty$. Queda $O_J(\delta)$, incluyendo la constante $\delta^2$.
* Para $\sqrt M<q\le M$ en un bloque $R<q\le 2R$, $R\ge\sqrt M$, hay a lo sumo $\tau(q)$ elecciones y $t>R/D$. Se usa $t/\varphi(t)\le\tau(t)\le\tau(q)=M^{o(1)}$. Para ver la última cota, dado $\epsilon>0$, cada $p>2^{1/\epsilon}$ aporta $i+1\le p^{\epsilon i}$ si $p^i\Vert q$, y el resto como mucho una potencia fija de $1+L$. La gran criba cuesta entonces $O_J(M^{o(1)}D^2\delta/M)$ por bloque. Incluso sumando $O(L)$ bloques se tiene un factor que tiende a cero multiplicando a $\delta$.
* Para $q>M$, los sitios de $U$ son distintos módulo $q$. La suma sobre **todos** los residuos de $|T(b/q)|^2$ es $q\delta/M$. Al sumar en $d,t$ se obtiene
$$
  \ll_J \frac{D^2\delta}{M}\prod_{p\le K}
                       \left(1+\frac{p}{(p-1)^2}\right)
   \ll_J\frac{D^2\delta\log K}{M}.
$$
El producto tiene factores $1+1/p+O(1/p^2)$.

Así $\sum_{d\in\mathcal D}\mathbb E|\Delta_d|^2\ll_J\delta$. Para pasar a la ley real basta una comparación **por sumando**. $\Delta_d$ depende solo del residuo módulo $dP_K$ porque $U$ ya está fijada. En ese módulo los factores impuestos son exactamente $d_{\mathcal H}=\prod_{p\in\mathcal H}p^{v_p(d)}$. La probabilidad de cada resto de $h$ módulo $d_{\mathcal H}$ es $\le 1/d_{\mathcal H}+1/M$, y los demás factores son uniformes independientes de $h$. La esperanza real de cada cuadrado se multiplica a lo sumo por $1+D/M$. Por inversión y Cauchy,
$$
 \mathbb E\max_{d\in\mathcal D} V_d^2
 \le 2^J\sum_{e\in\mathcal D}\mathbb E|\Delta_e|^2
 \ll_J \delta ,
$$
pues $\tau(d)\le2^J$ y todos los divisores de $d$ están en la lista. Esto da (9) por Markov cualquiera que sea la velocidad de $\delta\to0$.

**Dos intentos de falsación.** En el argumento para conjuntos $U$ arbitrarios, si $U$ es una clase de paso primo $d$ de orden $M^{0.08}$ y se fuerza $z$ a alinearse con ella, $|U|/M\to0$ pero $V_d=1+o(1)$ por la criba en el intervalo de cocientes. Por eso no se puede suprimir el azar en el residuo impuesto. Este ensayo no exige que $U$ provenga de una unión alta. Tampoco se puede dominar en general la ley conjunta por el factor de una sola marginal. Para siete primos prefijados en $[M^{0.148},M^{0.149}]$, la masa recíproca tiende a cero y el producto supera $M^{1.03}$. El átomo de sus siete residuos correspondiente a $h=M$ tiene probabilidad $1/M$ en la ley real y la inversa del producto en la auxiliar. El argumento del autor evita ambas inferencias.

## 6. Concentración y simultaneidad, §§7–8

Condiciono para cada $d$ en $h$ y en $z\bmod dP_K$. La cuenta $N_d$ ya es medible. La divisibilidad por $d$ y la exclusión de primos hasta $K$ tras dividir vienen del segundo dato. Para $p\in\mathcal H$ se mira $x+h$ módulo $p^{v_p(d)+1}$. Para $Y<p\le Z$ basta $f(x+h)$ y para los altos se excluye $U$, pues ninguno divide a $d$. La pérdida adicional al restar $U$ es a lo sumo $V_d$ en la normalización de (8), aun con intersecciones entre los recortes. Se tiene
$$
 \max_{d\in\mathcal D}\left|\frac{d N_d}{M\Pi(K)}-j(v_d)\right|
     =o_{\mathbb P}(1).
$$

En cada primo libre $K<p\le Y$ el siguiente dígito está disponible aun si $p\mid d$. En efecto, con $d=p^i e$ y $p\nmid e$, el cociente reducido módulo $p$ es $(x+z)p^{-i}e^{-1}$, dividiendo primero el entero por $p^i$. Al variar el dígito de orden $i$ de $z$ recorre todos los restos. Los dígitos son independientes bajo el condicionamiento de ese $d$. Se obtiene exactamente
$$
 \mathbb E[b_z(d)\mid h,z\bmod dP_K]
   =\frac{dN_d}{M\Pi(K)}\,L\Pi(Y)\prod_{p\in\mathcal H}(1-1/p)^{-1}.
$$
Por Mertens $L\Pi(Y)\to e^{-\gamma_{\rm E}}/c$ y el producto adicional tiende a uno. La desviación máxima de estas medias respecto de $\Lambda(v_d)$ tiende a cero en probabilidad.

Cambiar un dígito de un primo libre modifica a lo sumo dos clases de paso $dp$. La suma de los cuadrados de las oscilaciones de $b_z(d)$ es $\ll L^2(K^{-1}+YM^{2s-2})=O(L^{-6})$. La desigualdad de diferencias acotadas da la cota $2\exp(-c_1L^4)$ para tolerancia $1/L$. Se aplica a funciones de variables independientes bajo cada condicionamiento, con límites deterministas de oscilación. Equivalentemente, al revelar los dígitos uno a uno, las diferencias de la martingala de medias condicionales tienen intervalos de longitud acotada por esas oscilaciones, lo que da la misma cota por el lema de Hoeffding. Tras integrar la probabilidad condicional se suma sobre a lo sumo $M^s$ divisores. No se revelan a la vez los residuos de los otros $d$, que podrían fijar los dígitos necesarios. Se obtiene (12).

Para $0<\epsilon<c$ fijo, condicionalmente en $h$, la probabilidad de que ningún $M^\epsilon<p\le Y$ fuera de $\mathcal H$ divida a $h-z$ es al menos $\Pi(Y)/\Pi(M^\epsilon)\to\epsilon/c>0$. En ese suceso
$$
 0\le v_d-\log d_{\mathcal H}/L\le J\epsilon
 \quad(d\in\mathcal D)
$$
por contar factores con multiplicidad. La probabilidad de un error mayor que $\epsilon$ en (12) tiende a cero, por lo que existe una elección que satisface ambas restricciones. El mínimo del error máximo de (2), sobre traslados compatibles con las clases altas, existe por periodicidad y tiene límite superior a lo sumo $(1+J\,\mathrm{Lip}(\Lambda))\epsilon$. Ahora se hace $\epsilon\downarrow0$. Esto da (2) sin pedir una tasa para (9). Para una sucesión y familia dadas se puede diagonalizar eligiendo umbrales crecientes para $J=j$ y error $1/j$. No hay garantía para un crecimiento prefijado de $J$.

## 7. Los dos niveles de §9

### 7.1. Densidad y concavidad

Para cada $0\le v\le0.15$ fijo sean $u=1-v$, $N=M^u$ y $R=(u-a)/c$. El intervalo $(N,2N]$ puede tener extremos no enteros. Para calcular la densidad de $f$ aquí se repite la cuenta de §3.2 de esta lectura con módulo uno y longitud $N$, sin exigir que $M^v$ sea un máximo común divisor entero. En los productos $D\le NM^{-\eta}$ el error de redondeo normalizado es $O(M^{-\eta})$. Para $NM^{-\eta}<D\le2N$ la cota trivial de $2N/D$ múltiplos y la masa en una banda de exponentes de anchura $\eta+\log(2)/L$ dan $O(\eta+1/L)$ una vez normalizado. Queda exactamente el límite $j(v)$.

Se cuentan entre los supervivientes $bp$ con $b\le M^{u-a}=Y^R$, todos los factores de $b$ hasta $Y$ y $p$ primo. Entonces $p>N/b\ge Z$, incluso si $b=M^{u-a}$, y el primo determina una representación única. Para cada $b$, el teorema de los números primos cuenta $(1+o(1))N/(b\log(N/b))$ primos en $(N/b,2N/b]$, uniformemente por $N/b\ge M^a$. En esta cuenta no se impone $p\le M$.

Para la suma de cofactores de [B-367, §3](../../packets/primos_cofactores/informe.md), las masas en la variable $\log_Y$ de $1/(m\log Y)$ sobre los enteros y de $1/p$ sobre los primos mayores que $Y$ convergen en intervalos a $dt$ y $ds/s$ respectivamente. Hasta $Y^R$ caben a lo sumo dos factores mayores que $Y$, pues $1072/627\le R\le8/3$. Al excluir múltiplos de uno y reponer los de dos distintos con peso $1/2$ en las parejas ordenadas, añadir la diagonal cuesta $O(\sum_{p>Y}1/p^2)$ normalizado. Los cortes de suma de exponentes tienen frontera de medida nula. La densidad límite para $b$ liso es así
$$
 \rho(y)=1-\int_{1<s\le y}\frac{ds}s
 +\frac12\iint_{s,t>1,\ s+t\le y}\frac{ds\,dt}{st}.
$$
La fórmula incluye $R<2$, cuando no hay parejas. Se tiene $0\le\rho\le1$ por comparación con los enteros. La derivada del último término para $y>2$ es $\log(y-1)/y$, luego $y\rho'(y)=-\rho(y-1)$ para $1<y<3$, incluso en 2 por continuidad de las dos derivadas laterales.

La función de prueba $1/(u-cy)$ está acotada por $1/a$ y el factor de escala es $\log Y/L=c$. Por tanto $j(v)\ge c\int_0^R \rho(y)/(u-cy)\,dy$. Tras multiplicar por $e^{-\gamma_{\rm E}}/c$ se recupera (13), $\Lambda(v)\ge H(u)$. La desigualdad es puntual entre funciones definidas antes de elegir los divisores.

Como $u-cR=a$, al derivar dos veces se obtiene
$$
 e^{\gamma_{\rm E}}H''(u)=
   \frac{\rho'(R)}{c^2a}-\frac{\rho(R)}{ca^2}
           +2\int_0^R\frac{\rho(y)}{(u-cy)^3}\,dy .
$$
Por $R-1\le5/3$, el opuesto del primer término es al menos $3(1-\log(5/3))/(8c^2a)$. El segundo término es no positivo y el tercero es $\le(a^{-2}-u^{-2})/c\le(a^{-2}-1)/c$. El control confirma la desigualdad estricta entre ambas cotas. Así basta verificar los extremos de $[0.85,1]$ y, por separado, de $[0.91,0.92]$.

### 7.2. Certificado racional independiente

En el programa de autor comprobé las expresiones de $I_j,J_k$ por integración por partes. El aporte de la derivada a $(k+1)J_k$ es $\int_0^{R-1}(1+y)^k\rho(y)\,dy$, de signo positivo. Para $R<2$ basta integrar directamente $1$ y $1-\log y$. En $R\ge2$ el resto de la serie en $(R-2)/R$ tras el grado 24 está acotado por la geométrica indicada en B-367, pues el coeficiente $2\sum_{j<k,\ j\ {\rm impar}}(1/j)/k$ es $\le2$. Los intervalos de logaritmos se usan en el sentido correcto, restando un extremo superior al minorar. En la constante de Euler la cola inferior $1/(2(n+1))$ sale de integrar $1/x-1/(j+1)$ en cada $[j,j+1]$ y de sumar en $j\ge n$. El truncamiento de grado 11 de $\exp(-0.5772157)$ es inferior.

Mi [control](control.py) integra directamente el polinomio de grado 15. Sean
$$
 G(y)=\sum_{i=0}^{15}\frac{c^iy^i}{u^{i+1}},\qquad
 F(y)=\int_0^y G(w)\,dw,\qquad A(y)=F(y)/y
$$
con la extensión continua en cero. Sustituyendo la fórmula anterior de $\rho$ o integrando por partes se llega a
$$
 \int_0^R G(y)\rho(y)\,dy
 = F(R)(1-\log R)+\int_1^R A(y)\,dy
 +\int_0^{(R-2)_+}
    \left(\frac{F(R)}{2+t}-A(2+t)\right)\log(1+t)\,dt .
$$
El paréntesis es no negativo porque $F$ crece. Para $0\le t\le2/3$, las sumas alternantes de $\log(1+t)$ hasta los grados 80 y 81 dan un extremo inferior no negativo y otro superior. Para $1/(2+t)$ se usan los grados 79 y 80. Primero se acota el logaritmo y luego el recíproco en cada producto. Así, aunque el paréntesis aproximado inferior resultara negativo en un extremo, el sentido de las desigualdades se conserva.

Para $\log x$ con $1\le x\le3$, tomo $z=1-1/x$ y $\sum_{j=1}^{100}z^j/j$ con resto $\le z^{101}/(101(1-z))$. La sucesión $H_n^{\rm arm}-\log(n+1/2)$ decrece hacia $\gamma_{\rm E}$ porque la integral de $1/t$ en $[n+1/2,n+3/2]$ supera $1/(n+1)$ por convexidad. Con $n=512$, $\log(512.5)=9\log 2+\log(1+1/1024)$ y $\log(1+w)\ge w-w^2/2$ dan $\gamma_{\rm E}<x_0=0.577216$. El truncamiento de $\exp(x_0)$ en grado 12 con cola $\le x_0^{13}/(13!(1-x_0/14))$ prueba $0.561459<e^{-\gamma_{\rm E}}$.

El producto de $0.561459$ por la integral de $G\rho$ es estrictamente inferior a $H(u)$. Obtuve los intervalos racionales de anchura menor que $10^{-13}$ cuyos dos extremos coinciden al truncar a nueve decimales.

| $v$ | $R$ | Truncamiento inferior |
|---|---|---|
| $0$ | $8/3$ | $1.161263838$ |
| $0.08$ | $1352/627$ | $1.203621726$ |
| $0.09$ | $1312/627$ | $1.204103088$ |
| $0.15$ | $1072/627$ | $1.168892211$ |

La concavidad da los márgenes uniformes $0.000013838$ y $0.000621726$ sobre los dos umbrales. El primer margen se aplica porque $\log d_{\mathcal H}/L\in[0,0.15]$. Para el segundo se eligen como $\mathcal B$ todos los primos de $[M^{0.08},2M^{0.08}]$, de masa $O(1/L)$ por Mertens. Eventualmente la banda está en $[M^{0.08},M^{0.09}]\subset(K,Y]$. En cada uno de esos primos $p_{\mathcal H}=p$. El argumento sirve para cualquier lista prefijada de masa $o(1)$ en el intervalo mayor. Toda la franja mayor tiene masa límite $\log(0.09/0.08)>0$, por lo que la condición de masa no debe omitirse. Los múltiplos de los primos impuestos conservan la contribución correspondiente en $d_{\mathcal H}$.

## 8. Comprobaciones y reproducción

El control independiente usa enteros y fracciones de la biblioteca estándar. Los modelos pequeños prueban identidades y distinguen posibles errores. Sus parámetros se eligen para que aparezcan bordes aritméticos y no pretenden satisfacer las relaciones de escala para $M$ asintótico.

* Se verifican 265 coeficientes de productos ordenados con $1\le b\le5$ y 4536 sumas de caracteres inducidos a partir de conductores $3,4,8,12,15$. Hay 83 pruebas de la criba en índices de primos entre 3000 y 9000. Se comparan la masa de los radicales, la raíz prohibida y la energía mediante las sumas de Ramanujan.
* Para $M=1513$ se compara la expansión de progresiones con la cuenta directa en 558 clases, incluidos restos cero y extremos $h=M,2M-1$. Aparecen 4873 representaciones ordenadas con $k\ge2$ y $t\le2$, y 5432 con repetición, contando por ensayo. Además se contrasta la separación del carácter principal en 40 clases de productos de dos a seis primos y un cofactor entero, usando todos los caracteres módulo 16 con valores gaussianos enteros.
* Con $M=179$ se prueban 560 casos de Bonferroni, con potencias compartidas y el 7 fijado. Para $M=105$, $D=49$, $P_K=30$ y 47 divisores se contrasta (11) por inversión en puntos y por la energía del período completo. Hay 22, 164 y 190 pares $(d,t)$ en los tres rangos de denominadores. Se comprueba la dominación de cada marginal. La de la pareja de residuos módulo 49 y 11 fallaría con ese mismo factor.
* Para $M=211$ se imponen los factores 11 y 13 y todas las clases por encima de 13, con $K=3$. Se recorren los 35 levantamientos de los dígitos de 5 y 7 por cada una de 4116 condiciones, con 3514 sitios disponibles sumando todas. Se cotejan la media exacta y la oscilación al variar un solo dígito. Se incluyen $d=25,35,49,121,175$.

Desde la raíz se ejecutaron estas órdenes. Las dos primeras se repitieron con `python3 -O`.

~~~sh
python3 research/reviews/lectura_divisores374/control.py
python3 research/reviews/lectura_divisores374/control.py --self-test
git diff --check
python3 tools/check_public.py
~~~

`git diff --check` terminó con código 0. Se contrastaron además los espacios de los dos ficheros nuevos. `python3 tools/check_public.py` dio código 0 con 3262 archivos, 540 módulos, 342 lemas y objetivos, 234 investigaciones y 6 reservas.

El control positivo da código 0 y el negativo código 10. En cada pareja se obtuvo la misma salida byte a byte, sin mensajes de error. Las cuatro ejecuciones de este lector con los límites indicados tardaron entre 0.61 y 1.26 segundos por ejecución. Las 22 alteraciones cambian los parámetros o las identidades que se examinan.

~~~text
CONTROL_OK [1161263838, 1203621726, 1204103088, 1168892211] (265, 4536) 83 (558, 4873, 5432) 40 560 (47, [22, 164, 190]) (4116, 3514)
VIOLATION: escala, curvatura, general, banda, momento, inducción, raíz, longitud, cofactor, orden, diagonal, conjugación, multiplicidad, excepcional, solape, constante, factor, signo, marginal, conjunta, fijados, libres
~~~

Los SHA-256 de las salidas respectivas son `0fd4d32ca7269efbf4b84fb9bdefc7fe7ba8ad9f2111cfd6af6d569867d4f7ff` y `de7d4b49ef76db6aeb3a9cc3d77ea9aa16877bf56cedf989188d2282ec270a40`. Se reprodujeron los seis verificadores y los cuatro controles previos enumerados en §9, cada uno en las cuatro modalidades. En Python 3.12.14, con límite individual de 7 segundos y 2 000 000 000 bytes, pasaron las 44 ejecuciones con los códigos y prefijos esperados e igualdad de salidas con y sin optimización. Para el autor de B-374 el SHA-256 positivo `75099d647ef26b6501d52553fb10d5575ebf45aa3def1d9d87cb844c0157cef5` reproduce el recibo, y el negativo es `75ab56d75d4c7fc280b80a2c6f8941a41d226f61a3cd59a0830dea066109df44`.

## 9. Fuentes, límites y primer paso siguiente

La reserva y el relevo de autor tienen clave `09fbf46acb28a0637f25aacf54450ee5ee68897ab995c254906091e37dcb516d`. Las ocho fuentes de la ficha y las dos evidencias coinciden con sus huellas. La base y la copia difieren solo en la reserva. En el cotejo con `main` local `49d7c00bfeebbca7f9e1fda4ffef592101bb34a5`, versiones 172/16/362, permanecían idénticas las diez entradas. La revisión se refiere a la copia asignada 170/16/361.

Se leyeron los informes fijados y las demostraciones utilizadas. Para B-356 se contrastaron además las definiciones y la cadena de la primera cota. La lectura de los dictámenes anteriores se limitó a las partes pertinentes de B-356, B-367 y B-368. B-366 sirve de contexto. De B-372 solo se compara el alcance en la versión fijada, sin presuponer la validez de su construcción. La gran criba se reconstruye a partir del argumento de [B-368, §4](../../packets/cocientes_simultaneos/informe.md). Los insumos clásicos son las fórmulas de Mertens, el teorema de los números primos, la ortogonalidad finita, Parseval y la desigualdad de diferencias acotadas en los dominios indicados. No se auditan aquí las pruebas históricas de estos teoremas. No se ejecutó Lean ni se afirma verificación formal de B-374.

Huellas SHA-256 de la evidencia, fuentes fijadas, referencias de contraste y programas reproducidos.

~~~text
e2122858e92e52a4139791e7b4e292937a4ac9900a9a9cbdd05d3b368f83281d  research/packets/divisores_completos/informe.md
f24170cf9118cdd9d535c9a73a35b6b5cf6aabe616c518e1d3bf904b7c1bf357  research/packets/divisores_completos/verificar.py
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
a98e42c83a8438d3fb62dbe3545795dd0b4d852be10ab73fb36a95781b5e8c48  research/packets/cocientes_sin_excepciones/informe.md
7b21165a98a6b1837def264e2daa8b265a17adf5c96e69f0d70d5ac216ec3f5f  research/packets/cocientes_simultaneos/alcance.md
99c4d2b209f6000e6b7974cb5d32ed64882d04234b594903712254c1585df2d0  research/packets/cocientes_simultaneos/informe.md
8b1004efa1e5018c8d96f5d26928978358e20dc3f75e95ef5d95bf520177a8e3  research/packets/primos_cofactores/alcance.md
a14b16fe087b9d08ee23eed6d2212e370516eadd24ff7bc9ae6c007f865c4af7  research/packets/primos_cofactores/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
d5aee19452b6f84ab06650268ccf6cb45cbb627d293ffb17931a139c47db7d9a  research/packets/cola_logaritmica/alcance.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
9109cdd5893aa03419186717f94dd08df71e117c33f649578edea7334e8f5b7b  RowFractionBands.lean
a3b1070d5a593833e0fb9e5e757ace7728e744ee077624fdd358d313ee14caaa  RowFractionRows.lean
33767f9a45b339de66648e231fd148b1f5fb091c1dd085994cc2426f912f67d1  RowFractionLoss.lean
52e9fc0f6b188f7010703026faddb2fcd6fb19b595f7064b4b1f9c6fc7a8a8e1  RowFractionCut.lean
68638beae55947bf22bfeac18b4c5baf26410e1564476ca6b10024d2df5c913a  research/reviews/lectura_fraccion356/informe.md
e93d1cb9cc891eb0a5fa1c0156673377b7c2b20f6948f35814bdc69facacb625  research/reviews/lectura_tuplas367/informe.md
a1e386f278ca845237a1c317fe8a79e6974448d9206cdaad8695e84e1fb36052  research/reviews/lectura_cocientes368/informe.md
2484f2d3ae8db2c20bd1fd53a79dc4957f3fa086eddc1ce58c8597d6125a3221  research/packets/umbral_general_lean/verificar.py
9fc73a424070613164dc0e649f6488f4f18dc93755b07b87a3832a05af1401ba  research/packets/cola_logaritmica/verificar.py
5cca51f99643bf671ea6cdd9cc921e58b40226c54b337b5449adc3e2fd06bb11  research/packets/primos_cofactores/verificar.py
12dad0d3bd88af78b4c35d1add838ca8332b6ee5547fbb190d697fca823ea140  research/packets/cocientes_simultaneos/verificar.py
06ce9d6f72a959bd625e7c477e20d8494beb9ec5612e82819f93917b45f72aef  research/packets/cocientes_sin_excepciones/verificar.py
ea08a64ca8f15b015834c16f4b1e9d9fb6ef8f209d80430a231fa1eaae5ef29c  research/reviews/lectura_fraccion356/control.py
1c0bdf40ad32c3697dfedd343fa910456bbc8d870c64fcca7735672430e6290c  research/reviews/lectura_coste366/control.py
52bc58004ea32a9c3744c2b25ededefa3000a48cc1832fdf1f8d714ff1f66492  research/reviews/lectura_tuplas367/control.py
d5bcb28ef7eb6ccba3c7ccb84e365464e9492624536a340acf253c4dd2a6c0f1  research/reviews/lectura_cocientes368/control.py
d34d9646452bd94c41bbeb0fcb203c13673683e7b525637aaf62ef264e37e87c  research/reviews/lectura_divisores374/control.py
~~~

**Primer paso siguiente.** Con las clases altas fijadas, intentar excluir que para cada subfamilia prefijada de la banda $[M^{0.08},2M^{0.08}]$ pueda elegirse un traslado que realice (2) en todos los productos permitidos. Un primer ensayo para $J=3$ es comparar conjuntamente las cuentas en $p,2p,3p,6p$ al prescribir distintas subfamilias de primos $p$ de esa banda. Los cuatro divisores entran en $\mathcal D$ para $M$ grande. En cada ensayo se debe permitir elegir de nuevo el traslado y mantener $\mathcal E$ común. Bastaría demostrar que para algún $J$ fijo en todo intervalo suficientemente largo falla al menos uno de los requisitos de §1 del autor. No se ha probado esa exclusión. Tampoco se incorporan a la misma elección los promedios adicionales de B-372 ni todas las potencias de exponente creciente.
