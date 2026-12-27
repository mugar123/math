# B-141 · Franjas y altura de la reparación

Codex, alturaoptima. Propuesta escrita para revisión, 26 de diciembre de 2026.

## Resultado y alcance

Para $a=0{,}36$, $b=0{,}18$, dentro del modelo del encargo **la franja completa con $C=1$ es óptima incluso frente a cualquier número finito de franjas disjuntas**. Si se exige $C>1$, se obtiene el mismo supremo por continuidad. El factor de supervivencia óptimo y el umbral correspondiente satisfacen

$$
0{,}4954583<s_*<0{,}4954589,\qquad
0{,}316060<\Phi(s_*)<0{,}316062.
$$

Así, bajo la hipótesis siguiente, hasta $0{,}316060\,n/\log n$ huecos iniciales bastan para reparar finalmente. La mejor franja única de primer nivel imposible par y nivel anterior completo da un supremo entre $0{,}30721$ y $0{,}30723$. UR aleatoria da $1-\log 2$. Para $b/a=r$ fijo y $m=1/a\to\infty$, la ganancia relativa óptima tiene logaritmo
$-m(\log m+\log\log m-1+o(1))$, frente a $-(2+o(1))m\log m$ para la referencia de nivel completo. El §4 da una estimación más precisa.

**Hipótesis de transferencia.** Para cada diseño fijo con centros y dilataciones independientes admito la regla conjunta del encargo. Basta que la supervivencia de los huecos tenga media a lo sumo $(s+o(1))h$ para $h$ huecos iniciales y que, para cada longitud fija $k$, las filas antiguas completas de esa longitud queden totalmente cubiertas en media con probabilidad al menos $(1-s)^k-o(1)$, promediando sobre los primos de esa longitud con orígenes arbitrarios. Los errores se pueden interpretar con tolerancia arbitraria y los parámetros auxiliares del centro elegidos para esa tolerancia. Se incluye el efecto de las clases uniformes en el complemento. Para estas últimas, sobre cualquier fila fija de paso primo antiguo los índices distintos dan residuos distintos módulo cada primo nuevo grande, luego evitar un subconjunto de $j$ posiciones tiene probabilidad producto de $1-j/p$, equivalente al producto de $(1-1/p)^j$. Se obtiene la ley conjunta por inclusión y exclusión.

Como en [UR](../reparar/informe.md) y [su alcance](../reparar/alcance.md), se liberan los primos de filas totalmente cubiertas, prolongando si hace falta hasta $\lceil n/p\rceil$ términos. Para filas de longitud entre 2 y $J$ la esperanza de huecos supervivientes menos primos liberados, en unidades $Q=n/\log n$, se acota superiormente por

$$
(s+o(1))h/Q-\sum_{k=2}^J(1-s)^k/(k(k-1))+o(1).
$$

Se elige una realización antes de tomar la parte positiva y se reasignan los primos. Para $h/Q\le B<\Phi(s)=1/s-1+\log s$, se fija $J$ suficientemente grande para que la expresión sea negativa finalmente, pues la suma infinita es $s\Phi(s)$. El orden es diseño fijo, límite en $n$, eliminación de tolerancias y cola de filas, y solo luego optimización o límite en $a$. No se afirma transferencia uniforme para diseños variables, ni se establece el lema de uniformidad, ni se exige estructura de los huecos. No hay auditoría Lean ni revisión independiente en este paquete. Las dos preguntas originales siguen abiertas aquí.

## 1. Función que se optimiza

Se puede multiplicar los exponentes y la altura por la misma constante. Para una banda $[u,v]$ en esas unidades escribo $\nu(dt)=1_{[u,v]}dt/t$, $\lambda=\log(v/u)$ y $M_j=\nu^{*j}/j!$, con $M_0$ la masa unidad en cero. Sean

$$
\mu=\sum_{j\ge0}(-1)^jM_j,\quad D(x)=\mu([0,x)),\quad
G(x)=1-e^\lambda D(x)=e^\lambda\mu([x,\infty))\quad(x>0).
$$

La serie converge en variación total por comparación con $e^\lambda$. El enunciado da $D$ como densidad. La supervivencia conjunta es $s=r\prod_i(1-G_i)$ con $r=b/a$. Se pueden descartar las ganancias negativas volviendo al azar. Para ganancias en $[0,1]$ la ganancia total $1-s/r$ es a lo sumo la suma de ganancias.

Si $k$ par es el primer nivel imposible y el anterior está entero, $(k-1)v\le x\le ku$, por lo que $\lambda\le\log(k/(k-1))$. En este caso $D=P_{k-1}(\lambda)$ con $P_d(t)=\sum_{j=0}^d(-t)^j/j!$ y la derivada de $1-e^\lambda P_{k-1}(\lambda)$ es $e^\lambda\lambda^{k-1}/(k-1)!$. Para $a=0{,}36$ hace falta $k\ge4$. El extremo $k=4$ se logra en el límite con $v=0{,}36$, $u=0{,}27$, $C=1{,}08$, estrechando ligeramente si se exigen desigualdades estrictas. Para cada $k$ par mayor decrece tanto la masa máxima como la ganancia a masa fija en este rango, pues los dos términos añadidos a $P_{k-1}$ suman positivo. De ahí el umbral de referencia $\Phi((2/3)P_3(\log(4/3)))$.

## 2. Optimalidad en 0,36 y 0,18

Normalizo cada banda separadamente llevando su extremo superior a 360. Queda $180\le u<360$ y $x\ge1000$ porque el extremo superior original era a lo sumo $0{,}36$. La suma de las masas sigue siendo a lo sumo $\log 2$. Si $u\le195$ y $1000\le x\le1060$, se cumplen

$$
x\partial_x G=e^\lambda(D(x-u)-D(x-360))<0,\qquad
\partial_\lambda G(1000)=e^\lambda(D(1000-u)-D(1000))>0{,}01.
$$

En la segunda fórmula se mueve $u=360e^{-\lambda}$. Las identidades se siguen de $t\mu(dt)=-(1_{[u,360]}dt)*\mu$ y $\partial_\lambda \mu=-\delta_u*\mu$ en el sentido de distribuciones, multiplicando cada convolución por la suma de sus coordenadas o variando cada límite inferior. Basta integrar las derivadas casi en todas partes, pues en los intervalos usados las funciones son absolutamente continuas por las integrales finitas.

Para comprobar el primer signo, la diferencia de $D$ en el intervalo $[x-360,x-u)$ incluye solo $M_2-M_3+M_4$. Si $1000\le x\le1020$ se mayoran los términos positivos con la banda $u=180$ en $[640,720]$ y $[0,880]$ respectivamente, y se minora el negativo en magnitud con $u=195$ en $[660,805]$. Para $1020\le x\le1060$ se usan respectivamente $[660,720]$, $[0,880]$ y $[700,825]$. Los márgenes certificados son positivos. Para la derivada respecto de la masa, en $[1000-u,1000)$ solo entran los niveles 3 a 5. Basta $M_3^{195}[820,1000]-M_4^{180}[0,1000]>0{,}01$, con el superíndice que indica el extremo inferior.

Para las otras posibilidades, si $\lambda\le t$ y $e^\lambda\le R$, la suma de las colas pares desde $k$ par, con la normalización de $G$, se acota por

$$
E_k(t,R)=R\frac{t^k}{k!}\left(1-\frac{t^2}{(k+1)(k+2)}\right)^{-1}
$$

cuando el denominador es positivo. Siempre se puede empezar en 4 porque $2\cdot360<1000$. Para masa total a lo sumo $t$, la misma cota sirve para la suma de bandas por superaditividad de cada potencia. Para una masa individual $\lambda\le t$ se puede además multiplicar la cota por $\lambda/t$. El verificador comprueba las siguientes alternativas para la banda de mayor masa, es decir la de menor $u$ normalizado.

* Si $u\ge220$, la suma es a lo sumo $E_4(0{,}493,360/220)\,0{,}694/0{,}493<0{,}009$.
* Si $195\le u\le220$, la suma es a lo sumo $(360/195)M_4^{195}[1000,1440]+E_6(0{,}614,360/195)+E_4(0{,}201,220/180)<0{,}009$. La masa restante es a lo sumo $\log(220/180)$.
* Si $u\le195$ y $x\ge1060$, basta $2M_4^{180}[1060,1440]+E_6(0{,}694,2)+E_4(0{,}081,195/180)<0{,}009$.
* En el caso restante se baja $x$ a 1000 y se aumenta la masa hasta $\log 2$. El aumento por masa es al menos $0{,}01\Delta$ con $\Delta=\log 2-\lambda$. Todas las otras bandas juntas aportaban a lo sumo $E_4(0{,}081,195/180)\Delta/0{,}081<0{,}01\Delta$ si $\Delta>0$.

La banda completa tiene $G>0{,}009$, lo que concluye la comparación. El caso sin bandas da ganancia cero.

## 3. Certificado numérico

Para $u=180$, $x=1000$ se evalúa exactamente en términos de tres integrales

$$
s_*=P_3(\log 2)+M_3[1000,1080]+M_4[0,1000]-M_5[0,1000].
$$

El control usa malla $1/d$, $d=400$ aquí y 10 para las comparaciones. Cada celda se reemplaza por su extremo izquierdo $i/d$ con peso $1/i$ para mayorar la masa, o el derecho para minorarla. Para sumar sobre $[A,B]$, en la cota superior se admiten sumas de índices $dA-j<l<dB$ y en la inferior $dA+j\le l\le dB$. Los bordes tienen medida cero. Si $c_j(l)$ es la convolución discreta dividida por $j!$, entonces $l c_j(l)=\sum_i c_{j-1}(l-i)$, por simetría. La suma móvil se hace con enteros en escala $10^{22}$ redondeando cada división hacia fuera. Los logaritmos se encierran por la serie de $2\operatorname{atanh}((x-1)/(x+1))$ hasta potencia 39 con resto geométrico. Las decisiones son racionales, los decimales impresos son orientativos.

Ejecutar «python3 verificar.py» y «python3 verificar.py --self-test». El primero terminó en CONTROL_OK con código 0. El segundo exigió deliberadamente un umbral de 0,317 y terminó en VIOLATION con código 10. Gate 0 pasó con límite de 2 GB en menos de un segundo. Se comprueban además la recurrencia por enumeración en soportes pequeños y ejemplos de la elección par del §4. La prueba asintótica es analítica y no se deduce de esos ejemplos.

## 4. Razón fija y exponentes que bajan a cero

En este apartado $0<r<1$ es fijo, se divide todo por $a$ y por tanto las bandas están en $[r,1]$ y $x=C/a\ge m=1/a$. Sea $\Gamma(m)$ el supremo de $1-s/r$ para el modelo finito. Para $\sigma>0$ defino

$$
P(\sigma)=\max_{\theta\in\mathbb R}
\int_r^1 \frac{e^{\sigma t}}t [-\cos(\theta t)]_+\,dt.
$$

Para todo $m$ suficientemente grande hay $\sigma=\log m+\log\log m+o(1)$ con $P'(\sigma)=m$. Se obtiene la cota bilateral

$$
\boxed{\quad\log\Gamma(m)=P(\sigma)-m\sigma+O_r(\log m).\quad} \tag{1}
$$

En particular $P(\sigma)=(1+o(1))m$. Una sola banda con extremo inferior $\max(r,\pi/(2\theta_\sigma))$, donde $\theta_\sigma$ es el máximo positivo, y altura $1+O(a)$ basta para (1). La elección del extremo inferior tiende a $\max(r,1/2)$. El óptimo se compara aquí hasta un factor polinómico en la ganancia. El incremento de $\Phi$ tiene el mismo logaritmo salvo $O_r(1)$ por su derivada en $r$.

### Localización del máximo

Sea $A=\int_r^1 e^{\sigma t}dt/t\sim e^\sigma/\sigma$ y $T$ aleatoria con esta densidad normalizada. Entonces $Y=\sigma(1-T)$ tiene densidad proporcional a $e^{-y}/(1-y/\sigma)$ en $[0,\sigma(1-r)]$. Sus momentos de orden fijo convergen a los de la exponencial de media uno por dominación con $e^{-y}/r$. El déficit relativo frente a $A$ es $\mathbb E f(\theta T)$, con $f(z)=1-[-\cos z]_+$. En $\theta=\pi+\pi/\sigma$ vale $(\pi^2/2+o(1))/\sigma^2$, por Taylor y los momentos anteriores.

Detallo por qué fuera de entornos fijos pequeños de $\pm\pi$ se pierde al menos $cA/\sigma^2$ frente al mejor valor. Se tiene $f(z)\ge c_0\operatorname{dist}(z,\pi+2\pi\mathbb Z)^2$ por periodicidad y el cero cuadrático. Sobre $0\le Y\le1$ la densidad está acotada inferiormente por una constante positiva. El promedio de la distancia al cuadrado en un intervalo de longitud $L$ es al menos $c_1\min(L^2,1)$. Para $L\le1$ basta excluir la parte a distancia menor que $L/4$ de un cero, que ocupa como máximo la mitad. Para $L>1$ se toman subintervalos consecutivos disjuntos de longitud uno que cubren al menos la mitad. Así, si el déficit es a lo sumo $2\pi^2/\sigma^2$, entonces $|\theta|=O(1)$ usando $L=|\theta|/\sigma$. En ese mismo tramo de $Y$ algún punto tiene distancia $O(1/\sigma)$ a un cero, de modo que $\theta=h+d/\sigma$ con $h$ múltiplo impar de $\pi$ acotado y $d$ acotado. Uniformemente en esos parámetros,

$$
\sigma^2\mathbb E f(\theta T)
=\tfrac12\big((d-h)^2+h^2\big)+o(1).
$$

En efecto $f(h+w)=w^2/2+O(w^4)$ globalmente, y $\sigma w=d-\theta Y$. Para $|h|\ge3\pi$ esto excluye el déficit supuesto. Se prueba así la separación, también para frecuencias arbitrariamente grandes.

En un intervalo fijo pequeño alrededor de $\pi$ la integral maximizada es
$-\int_{l(\theta)}^1 e^{\sigma t}\cos(\theta t)dt/t$ con $l(\theta)=\max(r,\pi/(2\theta))$. Es continuamente diferenciable porque el integrando se anula en el extremo móvil cuando este varía. La segunda derivada en cada lado del posible cambio es
$\int_{l(\theta)}^1 t e^{\sigma t}\cos(\theta t)dt$ más un término de borde $O_r(e^{\sigma l(\theta)})$. El primero es $\le-cA$ para $\sigma$ grande por concentración junto a uno, y $\sup l(\theta)<1$. Hay pues un único máximo positivo $\theta_\sigma$ y es continuo en $\sigma$ por unicidad y compacidad local. La expansión anterior da $\theta_\sigma=\pi+(\pi+o(1))/\sigma$. Por derivación del máximo (acotar el cociente incremental usando los dos maximizadores) se tiene con $l=l(\theta_\sigma)$

$$
P'(\sigma)=-\int_l^1 e^{\sigma t}\cos(\theta_\sigma t)\,dt\sim e^\sigma/\sigma,
\qquad \int_l^1 e^{\sigma t}\sin(\theta_\sigma t)\,dt=0.
$$

Por continuidad hay una solución de $P'=m$ para cada $m$ grande, con la expansión indicada tomando logaritmos. También $P\sim A$.

### Inversión y cota superior uniforme

Para una banda $I$ escribo $B_I(z)=-\int_I e^{zt}dt/t$ y $R_I(z)=\exp B_I(z)-1-B_I(z)$. Para $x>1$,

$$
\mu_I([x,\infty))=\frac{e^{-\sigma x}}{2\pi}
\int_\mathbb R e^{-i\theta x}\frac{R_I(\sigma+i\theta)}{\sigma+i\theta}\,d\theta. \tag{2}
$$

En efecto se quitan de $\mu_I$ los niveles 0 y 1, soportados hasta uno. La medida restante tiene densidad integrable incluso al ponderarla con $e^{\sigma t}$ por convergencia absoluta, y transformada positiva en el signo de Fourier igual a $R_I$. Esta es integrable por $B_I=O_{\sigma,r}(1/|\theta|)$ en el infinito. Invirtiendo y luego integrando contra $e^{-\sigma t}$ desde $x$ se obtiene (2).

Por Taylor con resto integral, $|R_I|\le |B_I|^2 e^{\max(0,\Re B_I)}/2$. Para bandas disjuntas, $\sum_I |B_I|\le A$, y $\max_I |B_I|\ll_r e^\sigma\min(1,1/|\theta|)$ por integración por partes (para $\sigma>1/r$ el peso es creciente). En consecuencia

$$
\int_\mathbb R\frac{\sum_I |B_I|^2}{|\sigma+i\theta|}d\theta\ll_r e^{2\sigma}.
$$

Como $\Re B_I\le P$, $e^{\lambda_I}\le1/r$ y $x_I\ge m$, (2) da $\sum_I |G_I|\ll_r e^{P-m\sigma+2\sigma}$. Esto justifica el lado superior de (1) independientemente del número de bandas.

### Una banda que alcanza el exponente

Fijo $I=[l,1]$, $z_0=\sigma+i\theta_\sigma$ y omito el subíndice. Entonces $B(z_0)$ tiene parte real $P$, $B'(z_0)=m$ exactamente por las dos ecuaciones del máximo y $B''(z_0)/m\to1$ por concentración en uno. Todas las terceras derivadas sobre la recta vertical son $O_r(m)$. Tomo $x\in[m,m+2\pi/\theta_\sigma]$ tal que $\Im B(z_0)-x\theta_\sigma-\arg z_0$ sea múltiplo de $2\pi$. Esta elección utiliza la libertad de altura.

En (2) fuera de dos entornos fijos pequeños de $\pm\theta_\sigma$, la cota superior anterior con $P-cA/\sigma^2$ en vez de $P$ da una integral $o(e^P/(\sigma\sqrt m))$ antes del factor exterior. Se usa la separación demostrada y que $m/\sigma^2$ domina $\log m$. En los entornos se pueden quitar los términos $-1-B$ de $R$ con error $O_r((1+m)/\sigma)$. Para $|\eta|$ pequeño fijo,

$$
B(z_0+i\eta)=B(z_0)+im\eta-\tfrac12 B''(z_0)\eta^2+O_r(m|\eta|^3),
$$

de modo que la parte real está acotada por $P-cm\eta^2$ reduciendo el entorno si hace falta. Con $\eta=w/\sqrt m$, convergencia dominada por una gaussiana y $x-m=O(1)$, la integral del entorno positivo es

$$
\frac{\exp(B(z_0)-ix\theta_\sigma)}{z_0\sqrt m}(\sqrt{2\pi}+o(1)).
$$

El otro entorno aporta su conjugado. Por la elección de fase, la suma es positiva y asintótica a $2\sqrt{2\pi}\,e^P/(|z_0|\sqrt m)$. El factor $e^{-\sigma(x-m)}$ es al menos $e^{-O(\sigma)}$, una pérdida a lo sumo polinómica. Se concluye (1) y, para cada $m$ fijo antes de tomar $n$ grande, se usa $C=x/m$.

### Referencia sin truncamiento parcial

Para $m$ grande, el menor par $k>m$ permite en el límite $v=1$, $u=(k-1)/k$ si $m\le k-1$. Si $k-1<m<k$, las condiciones $x\le ku$ y $x\ge m$ obligan a $u\ge m/k$. En ambos casos la masa admisible es a lo sumo $\log(k/(k-1))$. Para una cota inferior uniforme se toma el par $k+2$, que sí admite la anchura completa y queda en $[r,1]$ finalmente. Para todo par admisible $j\ge m$ la ganancia de la referencia está entre $\lambda^j/j!$ y $e^\lambda\lambda^j/j!$ por la derivada del §1. Con $\lambda\le1/(j-1)$ y, para $j=k+2$, $\lambda\ge1/j$, la estimación $\log j!=j\log j+O(j)$ da el logaritmo anunciado. Esto cubre también la eventual admisión de $j=m$ par como borde sin anchura positiva.
