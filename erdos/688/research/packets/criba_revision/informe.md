# Arbitraje independiente de la criba simultánea

25 de diciembre de 2026. **Dictamen favorable para las dos afirmaciones tal como están acotadas en la nota** [prueba.md](../union/simultanea/prueba.md), con las definiciones de [CRIBA.md](../union/CRIBA.md). No he usado dictámenes ajenos. El dato externo a esas dos notas para mi recálculo es la lista de 41 multiplicadores KNOTS. La malla se calculó desde esos datos antes de cotejar las fórmulas de redondeo del programa original. Se trata de revisión matemática y de aritmética exacta por otro agente de la misma familia, sin formalización.

El margen más pequeño de D es algo más de $10^{-6}$ en el caso global. En C, aun conservando el techo del autor para el término de ternas, el margen antes de los errores asintóticos es mayor que $1.98\cdot10^{-6}$. No detecté un error que exija cambiar los enunciados. No se calcula ningún umbral efectivo de L o n. En particular, el resultado solo aborda C con las condiciones de altura, coprimalidad y masa omitida, y D como condición necesaria, sin probar la unión de un octavo para clases arbitrarias.

## 1. Comprobación de los signos y de la constante del núcleo

Sea $P(T)$ el factor local antes de extraer la serie armónica, $T=p^{-s}$ y $e\le f$ las dos valuaciones. La inversión de Möbius da
$$
 c_k(t)=\sum_{a\mid(k,t)}a\mu(k/a).
$$
Para $j\le e$ la contribución local al núcleo de $p^j$ es $\varphi(p^j)$. En $j=e+1$, si $e=f$, ambas sumas de Ramanujan valen $-p^e$, dando $p^e/(p-1)$. Si $e<f$, la segunda vale $\varphi(p^{e+1})$, dando $-p^e$. Después las entradas son cero. El factor extraído deja $G_p(T)=(1-T/p)P(T)$ para $p\nmid d$.

En el caso discrepante $P(T)=(1-T)\sum_{j=0}^ep^jT^j$. La derivada respecto a s en cero aporta $+(1-1/p)(1+p+\cdots+p^e)\log p=(p^e-1/p)\log p$. El signo contrario saldría de derivar respecto de T omitiendo $dT/ds$. Si hay dos discrepancias se anulan tanto el valor como la derivada primera del producto. Si solo hay una, multiplicar por los demás factores da $a(1-p^{-e-1})\log p/g(d)$, con $a=\min(m,h)$. En el caso diagonal $P(1)=p^{e+1}/(p-1)$ y $P'(1)=eP(1)+1/(p-1)$, por telescopado de las totientes. Por tanto $G_p(1)=p^e$ y la derivada logarítmica en s es $(1/(p-1)-e-p^{-e-1})\log p$. Para $p\mid d$ queda $1-T/p$ con derivada logarítmica positiva $(\log p)/(p-1)$.

También comprobé el signo al pasar de la serie al corte. Si $h_r$ son los coeficientes restantes, el sumando armónico introduce $-\sum h_r\log r$, que es $G'(0)$ y va sumado en (9). La contribución en la diagonal es por tanto $-\log m$ más correcciones de orden $O_A(\log\log X)$, pues fuera de $dm$ la corrección es $\log p/(p(p-1))$ y dentro basta separar en $p\le\log X$ y $p>\log X$.

## 2. Uniformidad y paso al límite

Para $\delta=1/\log\log X$, en el producto de normas absolutas ponderadas los primos ajenos a $dmh$ dan $1+O(p^{-2+2\delta})$, uniformemente sumable desde $\delta\le1/4$. Para $p\mid d$ el logaritmo del producto está acotado por $\sum_{p\mid d}p^{-1+\delta}$. En los pequeños basta $p^\delta\le e$ y Mertens. Los mayores de $\log X$ son $O_A(\log X/\log\log X)$ y cada uno cuesta $\le e/\log X$. Para $p\mid mh$ la norma de $P$ es como máximo $2p^e p^{\delta(e+1)}$ y la del factor $1-T/p$ como máximo dos. Aquí $e+1\le e+f$, incluso si $e=0$. El error al extender la armónica se controla por $O(\delta^{-1} z^{-\delta}\sum |h_r|r^\delta)$, que también justifica derivar en cero.

Al sumar $|E_{mh}|/(mh)$ sale el máximo común divisor $g=(m,h)$, de modo que $(m,h)/(mh)=1/(g m'h')$ para $m=gm', h=gh'$. La suma de $4^{\omega(mh)}$ con esos pesos cuesta como mucho una potencia fija de $1+\log Y$ por producto de Euler. El factor decisivo vale
$$
 (Y^2/z)^\delta=\exp\{-(1/2-2b)\delta l+2\delta\log l\}.
$$
Para cada $b<1/4$ domina todos los factores polinómicos anteriores ya que $\delta l\ge l^{3/4}$. No hay uniformidad establecida en $b\uparrow1/4$, pero no se necesita. Primero se toma límite superior en X con b fijo. Después se acota la franja restante por la segunda restricción de §1, de coste $O(1/4-b)$, y en el resto se usa la variación uniforme del peso y la masa total a lo sumo uno. Así se llega al punto extremo sin utilizar el producto de Euler fuera de su margen.

Los lemas (2) y (3) de CRIBA.md también dan la uniformidad requerida. El primero usa separación de fracciones de orden $z^{-2}$ y la ortogonalidad aproximada con pérdida relativa $O(z^2\log z/N)=o(1)$. La cota inferior para la suma de $1/\varphi$ se obtiene agrupando por radical y sacando los factores que dividen la pendiente. La inclusión-exclusión del segundo lema deja, tras normalizar, $O_A((\log\log X)^3/\log M)$ incluso para el extremo inferior cero. Para $m\le M^c$, $c<1$ fijo, la longitud de la subprogresión es $M/m+O(1)\gg M^{1-c}$ y por ello se puede reemplazar por $M/m$ y su logaritmo por $(1-v_m)l$ con error relativo uniforme. La condición de no tener factores primos hasta $\sqrt M$ basta para el nivel de criba de la subprogresión. La masa armónica normalizada es acotada al sumar los errores. Esto justifica la segunda restricción, incluida la ausencia de átomos en puntos fijos del intervalo.

Para la forma W, la comparación de múltiplos $h=mp^j$ produce $b-v_m+o(1)$ por $\sum_{p\le y}(\log p)/p=\log y+O(1)$, también en $y$ acotado. Los divisores $h=m/p^j$ aportan $v_m+o(1)$. Añadir la diagonal da $1/2+b-v_m$. Las correcciones por los primos de $dm$ son uniformes por la misma separación de tamaños. El error ponderado en m es $o(1)$ porque se multiplica el error doble ya acotado por $g(d)/l=O_A(1)$.

Al evaluar en $H(j)$, para cada k permitido D actúa biyectivamente sobre los numeradores reducidos y la traslación E solo cambia su fase. Las frecuencias de denominadores diferentes no se mezclan. La cota de Gram es uniforme en el inicio del intervalo y el término independiente, también para pendiente negativa. La suma de cuadrados de coeficientes es exactamente $\sum_{m,h}C_mC_hK(m,h)$ porque hay $\varphi(k)$ fracciones con el mismo módulo de coeficiente. Su límite es $\int_0^b(1/2+b-v)\,dv=b(1+b)/2$. Para un índice marcado, $c_k(\pm mR)=c_k(m)$ puesto que $(R,k)=1$. No hace falta que $m$ y k sean coprimos. Como $N_m/M\le2/m$ y la masa total no supera uno, la cota inferior mediante la tangente al cuadrado solo requiere la media absoluta de los errores y el error uniforme. Esto verifica (7).

## 3. Aplicación a D

Una recta con dos índices predichos tiene coeficientes de altura polinómica porque sus dos valores tienen módulo a lo sumo $XM^\beta$ y los índices están entre cero y $M-1$. Un primo testigo distinto de las etiquetas de la fila aparece a lo sumo una vez en la fila original, ya que el paso de esta es invertible módulo dicho primo y la longitud es menor que el primo. Esta afirmación se hereda en cualquier bloque. Por tanto se pierden $O(1)$ marcas al retirar los primos que dividen el contenido, incluidos todos los de una recta constante. Para las demás el contenido divide al cofactor. Los errores $O(1)/M$ y todos los $o(1)$ anteriores son uniformes para la suma sobre particiones arbitrarias.

La integral del peso sobre la segunda mayorante se obtiene dividiendo $(h-v)^2$ por $1-v$, con $h=1/2+b$. El resultado es $2(b-b^2/2+2b(h-1)+(h-1)^2\log(1/(1-b)))$. Restar $b(1+b)/2$ y dividir por $h^2$ da el ahorro positivo del borrador. El peso residual no es negativo. La contribución triangular global tiene minorante $0.097758478248\ldots$ por la serie de $2\operatorname{arctanh}(1-u)$ truncada tras el término cúbico. El redondeo del CRT suma a lo sumo $O(n^{0.999})$ por la factorización única de los productos, y el límite de la suma doble se obtiene por Mertens, sin masa en la frontera. El coste del bosque se resta una vez por grafo con la cobertura completa. En local, el primer fallo por posición se cobra a la unión.

Los límites inferiores antes del error son al menos $0.15622647$ y $0.12839822$ para $6/25$ y $7/25$, respectivamente. Para $9/25$ el cálculo con el valor triangular debilitado a $0.097758$ da más de $0.00053108$, suficiente para <!-- const:Dglobal -->0.00053<!-- /const -->. El verificador acota los logaritmos por series racionales con resto geométrico y usa el extremo desfavorable en cada término.

## 4. Aplicación a C y certificado numérico

La altura $C L^{12/5}$ excluye cuatro primos distintos de S en un valor no nulo, y el cero cuesta a lo sumo $L^{0.99}=o(L)$ incidencias. Se sigue $2|V|\ge L\sum_S1/q-T-o(L)$. Se tiene $12/5-9/4=3/20=\rho$. Mantener $t=\log_L(m/C)$ con signo es indispensable. Para ilustrarlo, con $L=10^6$, $C=2$, $Q=64007\cdot64013\cdot64019=$ <!-- const:Q -->262303774145729<!-- /const -->, $d=1$, $a=1-Q$, el triple en uno satisface la altura y $Q>L^{12/5}$. Los tres pesos sin parte positiva seguirían siendo positivos al sustituir t por cero, pero sumarían menos de uno. El borrador ya conserva t con signo y por eso supera esta prueba. Los $m<C$ cuestan $o(L)$ porque hay $O_C(1)$ valores y en cada fila se aplica el límite de criba $O_C(g(d)M/\log L)$ a esos valores.

La pendiente d está acotada por $2CL^{12/5}/(L-1)$ y, para $q\in S$, la forma $(dx-a)/q$ en el índice de la fila es primitiva. La longitud $M=L^{1/4-u}+O(1)$ cumple el umbral auxiliar. Para $t\ge0$ y peso positivo se requiere $u<11/120$ si $c=6/5$ y $u<1/10$ si $c=1$. Así $G=1/4-u\ge0.15$. El desplazamiento entre $t/G$ y $\log_M m$ es $O_C(1/\log L)$ por la altura. Tras eliminar las marcas con $m<C$, las restricciones sobre la medida siguen siendo superiores. Para intervalos fijos la transferencia de variable se justifica ensanchando por un ancho fijo, tomando el límite en L y después el ancho hacia cero. La misma prueba sirve para el salto de P en $1/4$. En $v\ge0.43$, $Gv\ge0.0645>3/200$, c vale uno y el peso es no creciente, también al pasar a su extensión por cero. La optimización solo necesita dar multiplicadores admisibles, sin hipótesis de optimalidad.

He recalculado (11) con la misma partición y un redondeo independiente. Para una celda $i,j$ sea $g=5000-i$ y $D_0=6000000-gj$. Los dos numeradores del peso no truncado sobre denominador $15 D_0$ son $11D_0-36000i$ y $10D_0-30000i$. La variación de $u/(\rho-v/4+uv)$ en cada variable es no negativa en la región, por lo que bastan los vértices inferiores para cada c permitido. Se usa el mayor de ambos cuando $(g-1)j<600000\le g(j+1)$. En 2080 celdas se examinan las dos posibilidades. El multiplicador $\alpha$ se toma como fracción exacta no negativa en el extremo $v=0.43$ y $\lambda$ se interpola sobre denominador 50000. La penalización se evalúa con el ínfimo del peso P de la celda. La integral se acota usando la densidad al extremo derecho. Los techos a $10^{14}$ se toman tras restar las fracciones exactas, y también después de cada multiplicación por el peso superior de la fila. El mayorante para $T/L$ antes del error es <!-- const:T -->549936820141/20000000000000<!-- /const -->, inferior al del autor. El redondeo alternativo del autor, mayorando el peso y minorando lo que resta, también tiene la dirección correcta.

La malla tiene un número fijo de términos. Los $O(1)$ de longitudes suman $o(L)$ y los errores relativos de la criba son uniformes. En cada intervalo de exponentes la masa de primos se mayora por $1/(15000+i)+o(1)$ mediante Mertens. Al descontar $1/20000$ de masa y usar incluso el techo original $1099911/40000000$, la mitad de la diferencia es $0.125041980799\ldots$ antes de errores, estrictamente mayor que <!-- const:cgoal -->0.12504<!-- /const -->. El exponente $12/5$ queda justificado en el régimen indicado.

## 5. Repetición y alcance

En [independiente.py](independiente.py) se prueban 40 combinaciones de factores locales, 20 convoluciones truncadas y 16 identidades de energía por período, además de las sumas sobre 1720000 celdas y las series racionales. Los cuatro controles hostiles y sus contrapartes originales aparecen en [controles.log](controles.log). El control de malla endurece el techo que el verificador debe certificar, sin pretender refutar una cota sobre T mediante una mera mayorante. El cálculo de período completo comprueba la energía algebraica, mientras que la extensión a intervalos proviene del argumento de Gram.

```sh
python3 independiente.py --self-test
python3 independiente.py
python3 "$SWARM_TOOLS/packet_gate.py" run --script independiente.py --out gate0_receipt.json --timeout 10 --mem 2G
python3 "$SWARM_TOOLS/packet_gate.py" check --packet-dir . --require-constants
```

La opción `--emit` regenera el manifiesto desde el verificador. Los metadatos de casos ensayados se incorporaron al recibo tras ejecutar la puerta. Al repetir `run` se sobrescriben.
