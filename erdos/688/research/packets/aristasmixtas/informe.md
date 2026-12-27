# C-13 · Transferencia de aristas mixtas con centro hasta n/4

Codex aristasmixtas, 26 de diciembre de 2026. Auditoría escrita de la misma familia.

**Dictamen favorable con dos precisiones y una omisión reparable.** Para las mixtas se deducen (1), (2) y la discrepancia absoluta total de la línea 115 de `concentracion/ronda3/innovacion.md`, bajo los resultados citados. Hay que ampliar (9) de `margen.md` a cualquier potencia **fija** de logaritmo y trabajar por encaje con máscaras no negativas también en la criba. La línea 103, «Solo ocurre en mixtas», es falsa para la familia completa. Al fijar el primo libre de una pareja de lisos queda otra correlación de dos lisos, que se resuelve directamente abajo. No encuentro una hipótesis pendiente de independencia o de uniformidad de lisos de orden superior para esta transferencia.

## Alcance y fuentes

Sea $L=\log n$, $\kappa>0$ fijo, $U=\rho^{-1}(\kappa/L)$, $y=n^{1/U}$, $w=L^{512}$. Se fija $b=\lceil n/2\rceil$ y la clase de $b$ para $y<p\le n/4$. En la transferencia aún no se ha seleccionado el conjunto de primos retirados de $(n/4,n/2]$. Con signo $s=\pm1$ las formas son $p,h,q=p+sh,u=p-sh$, con $p,q$ primos, $h,u$ lisos positivos de paridad par e impar respectivamente. En libres son $x,z,P=x+z$ con $z$ liso impar o primo retirado y $x$ liso par. Trabajamos con un número fijo de rectángulos y pesos escalonados $W\ge0$ de la línea 41, con todas las formas en compactos positivos a escala $n$. El resultado no da uniformidad para mallas que varían libremente con $n$.

Cotejé las copias de `/workspace/scratch/round3/review/` por `pdftotext -layout nombre.pdf - | cmp - nombre.txt` para ambos nombres, con coincidencia byte a byte. Las referencias siguientes son a esas versiones. Tomo como insumos los enunciados de Harper 1408.1662v1 y Teräväinen 2610.03707v2, sin certificar sus demostraciones ni su estado editorial. Uso también los resultados clásicos citados en las notas, en particular Mertens, Siegel, Brun–Titchmarsh y el teorema de los números primos en clases fijas. El argumento es inefectivo. La comprobación de los puentes que sigue es matemática escrita. No es una pasada de Lean, revisión entre familias, certificación de novedad ni resolución de I o II.

## 1. Normalización local (líneas 43–55)

En módulo 6 hay dos pares por tipo mixto. Para $h=0$ sirven las dos unidades $p$, para $h=2,4$ se impone $p=sh\pmod3$ y $p$ impar, de donde $u=3\pmod6$. En libres, para $x=0$ sirven ambas unidades de $z$, para $x=2,4$ sirven la unidad congruente con $x$ módulo 3 y, si $z$ es liso, también 3. La negación permuta los pares de cada tipo. Fijado un par, la masa inicial sobre las dos coordenadas es $3^k/36$ con $k$ formas primas. Tras multiplicar por $36/3^k$, fijar la forma $v$ en su residuo y quitar su peso, la media en la coordenada restante **incluido el indicador de su clase** es $6/d_v$, donde $d_v=3$ para primo y 1 para liso. El «uno» de la línea 55 se refiere a los factores de $\ell\ge5$, o bien a una normalización condicional adicional en 6.

Para $\ell\ge5$ las coordenadas $(p,q)$ son unimodulares. Tras el peso primo la razón $q/p$ es uniforme en las $\ell-1$ unidades. Las razones 1 y 2 anulan $h$ y $u$ respectivamente. Con los multiplicadores de la línea 49 cada una recibe masa $1/\ell$ y las $\ell-3$ restantes reciben en conjunto $(\ell-2)/\ell$. Por homotecia todo primo tiene marginal uniforme en unidades y cada liso en todo el cuerpo. En libres con $z=q$ la razón $P/q=1$ anula $x$ y recibe $1/\ell$, el resto $1-1/\ell$. Con solo $P$ primo basta la independencia de cada par. Las razones entre multiplicadores excepcional y ordinario son $(\ell-3)/(\ell-2)$ y $(\ell-2)/(\ell-1)$ respectivamente. Esto justifica la extensión factorizada aun cuando se quiten pesos primos, pues antes de sustituirlos los primos del soporte superan $w$ y después el modelo exige unidades. Las constantes ordinarias son $1+O(\ell^{-2})$.

Al fijar $v$ y promediar en una coordenada complementaria unimodular $t$, la media del producto local es la densidad marginal de $v$. Dividir por su peso primo cuando proceda da exactamente 1. Vale incluso para $v$ liso nulo módulo $\ell$, donde pueden coincidir raíces. Esto prueba la identidad de la línea 96 sin suponer raíces distintas.

## 2. Fourier y progresiones (líneas 57–78)

**Orden de elección.** Fijar primero geometría y truncación $K$ de la criba. Basta $D=512(4K+6)+1$ para $m=6d$ por el cálculo del apartado 4. Fijar $B>D+10$, $R=L^{10(B+1)}$ y $A>B+10(B+1)+5$. Solo después crece $n$. La fórmula (9) escrita en `margen.md`, líneas 9–27, se limita a $D=4096$, $A=5000$ y un intervalo concreto. Tampoco basta el error absoluto de (6) de `ternas.md`. Doy una deducción conjunta de la extensión y de (1).

Escribamos $E_x,D_x$ para las sumas exponenciales de lisos y de enteros positivos hasta $x$, y $G_x=LE_x/\kappa-D_x$. En $x\asymp n$, $x\le n$, con constantes de comparación fijas, Harper p. 12 da $U\sim\log_2 n/\log_3 n$ por la asintótica de Dickman, y (2.1) da $1-\alpha=L^{-1+o(1)}$. Aquí $\log_j$ es iterado. Hildebrand allí citado exige $y\ge\exp((\log\log n)^{5/3+\epsilon})$, satisfecho porque $\log y=L/U$. Así $L\Psi(n,y)/(\kappa n)=1+O(L^{-1+o(1)})$.

* En los arcos reducidos $a/r+\delta$, $r,|x\delta|\le R$, Major Arc Estimate 1 (p. 15) exige $\log^{c_1}x\le y\le x$, $r\le y^{c_2}$. Su error es a lo sumo $O_A(\Psi(x,y)(1+R)(y^{-c_2}+\log^{-A}x))$. Se aplica también con $y=x$ para identificar $V(x,x;r,\delta)$ con $D_x$ salvo ese error. Major Arc Estimate 2 (pp. 15–16) requiere además $r\le y^{1/4}$ y $|x\delta|\le\min(y^{c_2},\exp(c_2(\log x)^{1/4}))$, válidos para cada $R$ fijado como arriba. Su error dividido por $\Psi(x,y)$ es
$$
\ll \frac{\log(1+\log x/\log y)}{\log y}
\frac{2^{\omega(r)}r^{1-\alpha}\log^2(r+1)}{\varphi(r)}
\frac{\log^3(2+|x\delta|)}{(1+|x\delta|)^\alpha}
\ll \frac{L^{-1+o(1)}}{r(1+|x\delta|)}.
$$
La última absorción usa $\tau(r)=L^{o(1)}$, $r/\varphi(r)=L^{o(1)}$ y $|1-\alpha|\log(1+R)=o(1)$. Por tanto se compara $E_x$ con $(\Psi(x,y)/x)D_x$.
* Fuera de esos arcos la proposición 5 literal (pp. 32–33) ahorra solo $\log^{-5}x$ con corte $\log^{20}x$. Su prueba sí permite el cambio. Dirichlet da $r\le x^{0.55}$ y $|x\delta|\ll x^{0.45}/r$. Si $r\ge x^{0.48}$, Fouvry–Tenenbaum tal como lo usa Harper pp. 5 y 32 da $\ll x\log^3 x(x^{-0.245}+x^{-0.24}+x^{-0.22})$ pues $y\le x^{0.01}$. En otro caso $r^2y^3(1+|x\delta|)^2\ll x^{0.96+o(1)}\le x/4$. El teorema 1 (p. 7) admite $\log^3 x\le y\le x^{1/3}$ y da $\ll\Psi(x,y)R^{-0.45}\log^{7/2}x$ por $r(1+|x\delta|)>R$ y (2.1). Además $D_x\ll x/R$.
* Aplicar primero lo anterior solo a $x=n$ da $\|G_n\|_\infty\ll nL^{-1+o(1)}$. Para todo prefijo hasta $x\le n$, convolucionar su indicador con la media en $[1,H]$, $H=\lfloor n/L^2\rfloor$, como en `parejas.md` líneas 74–78. El error de borde es $O(HL)$ y la norma integral del núcleo transformado es $O(1+\log(n/H))$ por integrar $\min(n,1/\|t\|)\min(1,1/(H\|t\|))$. Se obtiene $G_x(0)\ll nL^{-1+o(1)}$, uniformemente. Así $L\Psi(x,y)/(\kappa x)=1+O(L^{-1+o(1)})$ en el compacto. Esto evita presuponer la variación de Dickman en los prefijos.

En consecuencia $G_x\ll nL^{-B}$ fuera de los arcos, y dentro
$$
|G_x|\ll nL^{-1+o(1)}/(r(1+|x\delta|))+nL^{-B}.
$$
En el ajuste de densidad se usa $D_x\ll r$ para $r>1$ porque $R^2=o(x)$, y $D_x\ll x/(1+|x\delta|)$ para $r=1$.

Para $X=n/m$ la suma del prefijo en progresión es exactamente
$$
F(\theta)=m^{-1}\sum_{j=0}^{m-1}e(-a(\theta+j)/m)G_x((\theta+j)/m).
$$
Los centros proyectados distintos distan al menos $R^{-2}>2mR/x$. Sobre $b'/q+\eta$ reducido, cada preimagen de arco tiene $r=qg$ con $g=(r,m)$, y $(m/g)a'\equiv b'\pmod q$ para su numerador $a'$. Como $(m/g,q)=1$, hay a lo sumo $g$ posibilidades módulo $qg$. De ahí $\sum1/r\le\tau(m)/q$, también cuando $q=1$. Por tanto $|F|\le M+CnL^{-B}$, con $M\ll XL^{-1+o(1)}/(q(1+X|\eta|))$ en la unión y cero fuera.

**En frecuencia cero** resulta directamente $\sum_{j\le x,\ j\equiv a\ (m)}(S(j)-1)\ll XL^{-1+o(1)}$ sobre positivos. Restar prefijos prueba la ampliación de (9) con error absoluto en pesos, aun si el intervalo trasladado es corto. En particular $\sum S=O(X)$ por clase hasta $n$, por lo que Parseval da $\int|F|^2\ll XL$. No hay circularidad. Ahora $\int M^3\ll X^2L^{-3+o(1)}\sum_q\varphi(q)/q^3$ y $\int (|F|-M)_+^3\ll nL^{-B}XL\le X^2L^{D+1-B}$. Restando prefijos resulta (1), con extremo cero permitido.

Para pesos dominados por $S,1,\Lambda'$ la masa absoluta es $\ll XL^{o(1)}$ por lo anterior o Brun–Titchmarsh hasta $n$ con $m\le L^D$ y $m/\varphi(m)=L^{o(1)}$ (en clase no coprima a lo sumo un primo). El máximo puntual $O(L)$ da por Parseval y norma suprema de Fourier la cota cúbica $X^{2/3}L^{1/3+o(1)}$ en norma. Al escribir cada variable como $a_i+mt_i$ la ecuación puede ser incompatible, y si es compatible queda una ecuación entera en los $t_i$. Ortogonalidad, invariancia de Haar por multiplicación por entero no nulo y Hölder dan coste $X^2L^{-1/3+o(1)}$ por sustituir un liso completo. La máscara puede estar en otro factor, incluso elegida al final.

## 3. Sustitución de primos (líneas 82–91)

Reservar $B_v f(v)$ con $B_v=S$ o $\Lambda'$ y $|f|\le1$. Para cada otro primo usar el modelo $B_w$ de `ternas.md` §3, es decir el indicador de evitar todos los primos hasta $w$ multiplicado por $\prod_{\ell\le w}(1-1/\ell)^{-1}$. Teräväinen pp. 1–2, teorema 1.1, (1.3)–(1.5), da para $k=3$, $\epsilon=1/10$, $2\le X_0^{5/8+\epsilon}\le H\le X_0$, $2\le w\le\exp((\log X_0)^{1/10})$,
$$
\|\Lambda-\widetilde\Lambda_w\|_{U^3((X_0,X_0+H])}
\ll w^{-1/32}+\exp(-(\log X_0)^c)\ll L^{-16}.
$$
Se particiona cada intervalo fijo positivo en piezas con $H\asymp X_0\asymp n$, $H\le X_0$, redondeando extremos. La restricción inferior más fuerte de (1.1) no pertenece a (1.5). El modelo con cero excepcional tiene factor $1-\chi(j)j^{\beta-1}$, conductor $Q\le w$. Por Siegel $1-\beta\gg Q^{-1/1024}\ge L^{-1/2}$ salvo la constante implícita, luego el cambio a $B_w$ cuesta $O(\log w\exp(-c'\sqrt L))$ en supremo sobre el soporte. Quitar potencias propias cuesta $O(n^{3/2}L^5)$ en la suma, contando $O(\sqrt n L)$ potencias y $O(n)$ puntos por fibra.

La norma de intervalo divide por $\|1_I\|_{U^3(\mathbb Z)}\le |I|^{1/2}$. La restricción de residuo se desarrolla en seis fases antes de pasar al grupo, cada fase lineal se cancela en el cubo entero. Para primo $10n<N<20n$ los cubos del soporte módulo $N$ se levantan porque diferencias paralelas en $[-n,n]$ congruentes son iguales. Así la norma normalizada en el grupo queda $O(L^{-16})$ por el factor $N^{-4/8}$. Los soportes de las dos coordenadas originales fijan representantes, y las formas de coeficientes pequeños no generan vueltas. Cada par tiene determinante de valor absoluto 1 o 2. Al trasladar por el núcleo de cada forma ajena y aplicar Cauchy–Schwarz sucesivamente como en `ternas.md` línea 43, cada incremento en la distinguida es uniforme. El coste es $O(n^2L^{-16}L^3)$, usando $U^2\le U^3$ si solo hay tres formas. La corrección ordinaria global es acotada y los factores variables pertenecen a los lisos, nunca al primo sustituido. Esta operación se hace **antes** de expandir la criba y antes del cambio de rectángulos.

Pasar ahora a $(v,t)$ como en la línea 91. Los cambios tienen determinante de módulo 1, en particular $(q,h)$ y $(u,p)$. Para $0\le f\le1$ encajar cada paralelogramo entre uniones rectangulares de malla fija con diferencia de área arbitrariamente pequeña. La integral de sección es $W_v$ sin jacobiano adicional. También el término principal queda encajado, y su diferencia con máscara 1 converge al área de diferencia por el apartado 2 o por primos en clases módulo 6. El error queda uniforme en $f$ al refinar después de los límites para cada malla. Los bordes de rectángulos admiten convenio semiabierto o coste $O(nL^4)$. Descomponer por partes positivas y negativas al final, también en las partes real e imaginaria si procede.

## 4. Criba y correlaciones (líneas 93–109)

En un rectángulo de $(v,t)$ extraer en 2 y 3 el factor $3^{k-1_{v\text{ primo}}}$. Para $5\le\ell\le w$ sea $C_\ell$ el producto de las normalizaciones de los primos sustituidos, la constante ordinaria y la corrección de $v$ si es liso. El resto $1-r_\ell$ es producto de indicadores de unidad en los primos restantes y penalizaciones de divisibilidad en los lisos restantes. Por el apartado 1,
$$
0\le r_\ell\le1,\qquad g_\ell(v)=\mathbb E_t r_\ell=1-C_\ell^{-1}\le3/\ell.
$$
En efecto, cada otra forma tiene coeficiente en $t$ invertible módulo $\ell$ y hay a lo sumo tres raíces. Para $v$ primo se trabaja solo en el soporte de $\Lambda'$, lejos de los primos pequeños. $C(v)=\prod C_\ell(v)\ll(\log w)^2=L^{o(1)}$ por Mertens. Se conserva entero dentro del peso de $v$, sin convertir su periodo en módulo de progresión.

Sea $d$ cuadrado libre de estos primos, $m=6d\le L^D$. Para $v$ fijo en su clase módulo 6 quedan a lo sumo $3^{\omega(d)}=L^{o(1)}$ clases de $t$ módulo $m$ con $\prod_{\ell\mid d}r_\ell$ no nulo. Por CRT la suma de esos valores sobre las clases es $d\prod_{\ell\mid d}g_\ell(v)$. Sea $I_t$ el intervalo escalado. El término objetivo de la suma interior es
$$
(n|I_t|/6)\prod_{\ell\mid d}g_\ell(v).
$$

* Sin liso restante basta contar enteros con error $O(1)$ por clase. Con uno, su pendiente en $t$ es $\pm1$. Para $v=h$ queda $u=p-sh$ y para $v=u$ queda $h=s(p-u)$ con $t=p$. En libres con $v=P$ y $z=q$ tomar $t=x$ y con $v=q$ también $t=x$. Si se fija un liso de dos, tomar el otro como $t$. El apartado 2 se aplica a los extremos trasladados en el compacto. Sumando con $B_vC(v)f(v)$, de masa absoluta $\ll nL^{o(1)}$, se pierde $O(n^2d^{-1}L^{-1+o(1)})$.
* Para $v=p,q$ mixtos tomar $t=h$. Queda $u=v-sh$ o $u=v-2sh$. Fijar primero la clase de $v$ módulo $m$ y luego una de las de $h$. Quedan fijadas la clase de $u$ y las penalizaciones del término $d$. Acotar $u$ por un intervalo fijo que contenga su imagen. Sustituir primero $S(u)$, luego $S(h)$ mediante el apartado 2. El coeficiente 2 no se invierte módulo $m$, se usa en la integral de Fourier. Con $O(d3^{\omega(d)})$ pares de clases el coste agregado es $O(n^2d^{-1}L^{-1/3+o(1)})$, incluido $C(v)$. El recuento final de $h$ da el objetivo por CRT. Aquí se controla la suma contra la máscara, sin reclamar una asintótica en cada fibra.
* **Reparación de la línea 103.** Para la libre con $v=P$ y $x,z$ lisos también quedan dos. Ningún primo se sustituye, $C_\ell=1$ y $r_\ell=0$ para todos los $\ell\ge5$. Solo contribuye $d=1$. Tomar $t=x$, $z=P-x$ y sustituir ambos lisos por turno, módulo 6, conservando $\Lambda'(P)f(P)$. El coste es $O(n^2L^{-1/3+o(1)})$. Contar $x$ da $n|I_t|/6+O(1)$.

Para sumar los errores usar los bloques de `octavo.md` §4, líneas 81–89. Con $k_j=2(K+j)$, Bonferroni da $0\le P_j\le U_j$ y $U_j-P_j\le E_j$ para el producto exacto, su truncación par y el simétrico de orden $k_j+1$. Vale para factores fraccionarios interpretando los $r_\ell$ como probabilidades de eventos independientes auxiliares. Telescopar da el encaje de la línea 107, que se multiplica por pesos **no negativos**. Cada monomio tiene
$$
d\le w^{\sum_{j\ge0}(2K+2j+1)2^{-j}}=w^{4K+6}.
$$
En cada producto expandido un subconjunto aparece una vez. Hay $O(1+\log\log w)$ productos. El error normalizado es por tanto
$$
\ll L^{-1/3+o(1)}(1+\log\log w)\prod_{5\le\ell\le w}(1+1/\ell)=o(1)
$$
para $K$ fijo. En los principales se reemplaza $r_\ell$ por $g_\ell$ manteniendo $C(v)$. Por Mertens $\sum_{\ell\in \text{bloque }j}g_\ell$ (suma sobre los primos de ese bloque) está acotada por una constante $C_0$ uniforme. Como $g_\ell\le3/5$, $P_j(g)\ge c_0=\exp(-5C_0/2)$. Poner $a_j=c_0^{-1}C_0^{k_j+1}/(k_j+1)!$. Entonces $E_j(g)/P_j(g)\le a_j$ y $1\le U_j(g)/P_j(g)\le1+a_j$. Al multiplicar por $C(v)=1/\prod P_j(g)$ el ancho del encaje es a lo sumo $e^{\sum a_j}\sum a_j\to0$ al crecer $K$, uniformemente en $v,w$. Esto evita amplificar por $C(v)$ un error absoluto de truncación. Se toma primero el límite superior en $n$, luego $K\to\infty$ y al final el refinamiento geométrico.

## 5. Qué se obtiene sobre grados

El coeficiente restante es $(36/3^k)3^{k-1_{v\text{ primo}}}/6=6/d_v$. Para cada par de residuos y papel,
$$
\sup_{|f|\le1}\left|n^{-2}\sum WB f(v)
-\frac6{d_v n}\sum_{v\equiv r\ (6)}B_v(v)f(v)W_v(v/n)\right|=o(1).
$$
Todas las cotas anteriores son independientes de la máscara. Tomar el signo de la diferencia de las dos masas de cada entero antes de sumar da la norma $\ell^1$, incluso con signo elegido después de construir los pesos. Al promediar pares un residuo de tipo liso de tamaño $s_0$ recibe $1/s_0$, una unidad prima $1/2$. Al dividir por $L$, en vértices presentes resulta $6nW_v/(\kappa s_0)$ para lisos y $nW_v\log v/L$ para primos. Reemplazar $\log v/L$ por 1 cuesta $O(n^2/L^2)$ en total por el soporte y el recuento de primos. Sumando las piezas y orientaciones ya repartidas en $W$, se obtiene grado $nD_v/c_v$ con discrepancia absoluta total $o(n^2/L)$ antes de seleccionar $A$, con $c_v=\kappa s_0/6$ o 1. No se deriva una cota máxima por vértice ni para una selección adversaria de $A$. No se auditan aquí el certificado continuo ni el emparejamiento posterior.

## 6. Control reproducible

Desde esta carpeta ejecutar `python3 verificar.py` y `python3 verificar.py --self-test`. El primero salió con código 0 y `CONTROL_OK`, también en la ejecución limitada a 10 s y 2 GB registrada en `gate0_receipt.json`. El segundo salió con código 10 y `VIOLATION:` al cambiar la pérdida mixta de $1/(\ell-2)$ a $1/(\ell-1)$, obteniendo $9/10$ en vez de $4/5$ en $\ell=5,p=1,h=0,s=-1$.

Se recorren con racionales las dos mixtas y ambas libres en todos los pares módulo 6 y módulo cada primo entre 5 y 47, con comprobación de la razón, de las fibras admisibles tras omitir el peso individual y del límite de raíces. Se enumeran también todas las preimágenes para $1\le m\le96$, $1\le q\le24$, $0\le b'<q$ coprimo con $q$. Se comprobaron 4431 fibras, 18 pares admisibles módulo 6 y 17280 proyecciones. Es evidencia finita de las identidades y de la contabilidad de denominadores. No mide la velocidad asintótica ni comprueba los teoremas externos.
