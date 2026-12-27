# C-14 · El extremo del modelo con centro hasta n/4

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Resultado

Sea $\rho$ la función de Dickman, $\gamma$ la constante de Euler, $L=\log n$, $t=\log L$. Para $\kappa=1+O(t/L)$ definimos
$$
 \rho(u)=\kappa/L,\qquad y=n^{1/u},\qquad D=\frac{\rho(u-1)}{\rho(u)}.
$$
Para todo primo $y<p\le n$ se elige una clase módulo $p$. Se impone que para $y<p\le n/4$ sea la de **un mismo entero** $0\le b\le n$, que puede variar con $n$. El resto de los primos puede elegir libremente. Llamamos $h$ al número de enteros de $[1,n]$ que quedan sin cubrir. Es importante que el corte superior del tramo fijo es $n/4$, no $n^{1/4}$.

Definimos
$$
 H(z)=-z\log z-(1-z)\log(1-z),\quad A(z)=1-\gamma+H(z)-\log2,
 \quad B(z)=2H(z)-1-\log2,\quad a_*=\frac{5-\sqrt 2}{12}.
$$
Se adopta $0\log0=0$. La propuesta es la cota uniforme
$$
 \boxed{\quad \frac{2Lh}{n}\ \ge\
 \kappa-1+\kappa A(a_*)\frac{D}{L}+\frac{B(a_*)}{L}
 +o(1/L).\quad} \tag{1}
$$
Para $b=\lceil n/2\rceil$ se puede usar $1/2$ en vez de $a_*$ en toda la fórmula. Aquí
$$
 D=t+u+o(u),\qquad u\sim t/\log t,\qquad
 A(a_*)=0,33949452\ldots,\qquad A(1/2)=1-\gamma=0,42278433\ldots
$$
De este modo, **en $\kappa=1$ no hay cobertura** para $n$ suficientemente grande en el modelo, ni siquiera desplazando el centro. Quedan al menos $(A(a_*)/2-o(1))nt/L^2$ huecos. En el centro medio el coeficiente se eleva a $(1-\gamma)/2$. Si $\kappa=1-\theta t/L$ con $\theta$ fijo menor que $A(a_*)$ se mantiene un coste de ese orden. Incluso para $\theta=A(a_*)$ hay al menos $(A(a_*)/2-o(1))nu/L^2$ huecos. Se aplican las mismas conclusiones con la constante mejorada en el centro medio.

La prueba no necesita la construcción para $\kappa<1$ ni supone que sea óptima. No se cubre el caso de clases arbitrarias en todo el intervalo de primos de Erdős 688.

## 2. La cuenta de los números lisos en dos escalas

Escribimos $\Psi(x,y)$ para el número de enteros positivos $\le x$ con todos los factores primos $\le y$ y $\pi(x)$ para el número de primos $\le x$. La referencia de este apartado es [O. Gorodetsky, *Smooth integers and de Bruijn’s approximation Λ*](https://doi.org/10.1017/prm.2023.115), Proc. Roy. Soc. Edinburgh A 155 (2025), 792–820. Usamos resultados **incondicionales** de la introducción y el apéndice. En particular, el término principal de segundo orden está ya en la ecuación (1.2) allí atribuida a de Bruijn. Para la precisión $o(1/L)$ nos servimos de las estimaciones más finas que siguen.

Pongamos $r(v)=-\rho'(v)/\rho(v)=\rho(v-1)/(v\rho(v))$ para $v>1$. Los lemas 2.1 y A.4 de la referencia dan
$$
 r(v)=\xi(v)+O(1/v),\quad e^{\xi(v)}=1+v\xi(v),\quad
 \xi(v)=\log v+\log\log v+o(1)
$$
con la raíz positiva para $v>1$. Por integración de $r$, usando $\int_2^u\log\log v\,dv=u\log\log u+o(u)$,
$$
 t-\log\kappa=-\log\rho(u)
  =u(\log u+\log\log u-1+o(1)).
$$
Por tanto $u\sim t/\log t$, $D=ur(u)=t+u+o(u)$ y $\log y=L/u$.

Para $z$ en cualquier compacto fijo de $(0,1]$ se cumple uniformemente
$$
 \frac L n\Psi(zn,y)=\kappa z\left[1+(1-\gamma-\log z)\frac{D}{L}\right]+o(1/L).
 \tag{2}
$$
En efecto, sea $x=zn$, $v=\log x/\log y=u+\log z/\log y$. La ecuación (1.6) de la referencia, un resultado de [É. Saias](https://doi.org/10.1016/0022-314X(89)90099-1), permite sustituir $\Psi$ por $\Lambda$ con error relativo $o(L^{-2})$. Basta allí un exponente fijo $a=1/2$ del error del teorema de los números primos y un $\epsilon$ pequeño, pues $\log y\gg(\log\log x)^{2+\epsilon}$. Se puede tomar también cualquier $a$ fijo entre $0$ y $1/2$. La proposición A.5 da
$$
 \Lambda(x,y)=x\rho(v)K\left(-\frac{r(v)}{\log y}\right)
 \left(1+O\left(\frac1{\log x\log y}+\frac{y}{x\log x}\right)\right),
 \qquad K(s)=\frac{s\zeta(1+s)}{1+s}.
$$
Se verifica $x\ge y\ge(\log x)^2$ y el error relativo es $o(1/L)$. La expansión de Laurent da $K(s)=1+(\gamma-1)s+O(s^2)$. Para $w$ entre $u$ y $v$,
$$
 \frac{d}{dw}\log r(w)=r(w)-r(w-1)-1/w=O(\log u).
$$
Como $r(w)=O(\log u)$, se deduce $r(w)=r(u)+O(|v-u|(\log u)^2)$. En concreto,
$$
 \frac{r(v)}{\log y}=\frac D L+O(t^2/L^2),\qquad
 \frac{\rho(v)}{\rho(u)}=1-\frac D L\log z+O(t^2/L^2).
$$
Multiplicando queda (2). Los argumentos de las funciones de conteo son reales y éstas ya incluyen los extremos enteros.

Para $y\ge2$ los lisos impares hasta $zn$ son exactamente $\Psi(zn,y)-\Psi(zn/2,y)$. Si se denota su número por $N(z)$, la resta da
$$
 \frac L n N(z)=\frac{\kappa z}{2}\left[1+(1-\gamma-\log z-\log2)\frac{D}{L}\right]+o(1/L).
 \tag{3}
$$
En particular, en $z=1/2$ se cancelan los dos logaritmos. El signo de $1-\gamma$ es positivo. Por el teorema de los números primos con su error clásico,
$$
 \frac L n\pi(zn)=z+\frac{z(1-\log z)}{L}+O(1/L^2).
 \tag{4}
$$
Para (3) y (4) también necesitaremos, uniformemente en **todo** $0\le z\le1$, las versiones $z/2+O(t/L)$ y $z+O(t/L)$, respectivamente. Hasta $z=1/(2L)$ basta monotonía y la cuenta en ese extremo. Para $1/(2L)\le z\le1$ la demostración de (2) vale en $z$ y $z/2$ con $|\log z|\le t+O(1)$, pues $x\ge n/(4L)$, $v=u+O(ut/L)$ y los errores cuadráticos pasan a $O(t^4/L^2)$. El término lineal queda acotado al usar $z|\log z|\le1/e$. La misma expansión elemental de $\operatorname{Li}$ da (4) con el error requerido en ese tramo.

## 3. Posiciones obligatorias de paridad opuesta

Llamamos obligatorias en esta prueba solo a las posiciones de $[1,n]$ cuya distancia al centro es un liso impar positivo o un primo mayor que $n/4$. Ningún primo del tramo fijo las alcanza, pues para hacerlo tendría que dividir la distancia. Todas tienen paridad opuesta a $b$. Una clase de un primo de $J=(n/4,n/2]$ alcanza como máximo dos de esas posiciones y una de $p>n/2$ como máximo una. En efecto, dos aciertos de la misma paridad deben distar un múltiplo de $2p$. Trabajamos con $n$ grande, de modo que $2<y<n/4$.

Sea $a=\min(b/n,1-b/n)$. Las dos longitudes a ambos lados del centro son $an$ y $(1-a)n$, con una posible posición perdida en el extremo 0. De ahí que si $T$ es el número de posiciones obligatorias y $C$ la capacidad de las clases libres en esa paridad,
$$
 T-C\ \ge\
 \sum_{z\in(a,1-a)}\left(N(z)+\pi(n\max(z,1/4))\right)-\pi(n)-\pi(n/2)-1,
 \qquad h\ge T-C. \tag{5}
$$
La suma se entiende sobre **dos términos**, incluso si $a=1/2$. En efecto, en cada lado se resta $\pi(n/4)$ para contar las distancias primas y $C=\pi(n)+\pi(n/2)-2\pi(n/4)$.

Las versiones uniformes de (3) y (4) implican
$$
 \frac L n(T-C)\ge (1/4-a)_+-O(t/L).
 \tag{6}
$$
Si $a$ permanece en un compacto de $(0,1/2]$, se puede reemplazar $\max(z,1/4)$ por $z$ en (5) para obtener una cota inferior. Sustituyendo (3) y (4) y sumando,
$$
 \frac{2Lh}n\ \ge\ \kappa-1+\kappa A(a)\frac D L+\frac{B(a)}L+o(1/L). \tag{7}
$$
Para el centro medio, $a=1/2+O(1/n)$ y se concluye. La argumentación hasta aquí ya da para todos los centros la constante $A(1/4)>0$ si se exige $h=O(nt/L^2)$, por (6). A continuación reforzamos el control sobre $a$.
## 4. Distancias forzadas para los primos con dos aciertos

Para probar (1) basta considerar $h=O(nt/L^2)$. En efecto, el lado derecho de (1) sin el resto está acotado en módulo por una constante por $t/L$, así que se pueden omitir los casos en que $2Lh/n$ es mayor que esa cota. Denotemos $e=t/L$. Por (6) se tiene $a\ge1/4-O(e)$.

A cada posición obligatoria cubierta se le asigna **uno solo** de los primos que la cubren. Quedan a lo sumo $C-T+h=O(en/L)$ plazas sin asignar. Así, salvo $O(en/L)$ excepciones, cada primo $p\in J$ recibe dos posiciones. La diferencia es exactamente $2p$, porque $2p>n/2$ y $4p>n$. Ponemos las posiciones a escala $1/n$ y reflejamos por $z\mapsto1-z$ si es preciso para que el centro quede en $a$. Denotemos por $x_p<y_p$ las dos posiciones asignadas a un primo con dos aciertos. Son distintas entre sí y de las asignadas a todo otro primo. Se tiene $x_p<1/2<y_p$.

Damos a cada pareja peso $L/n$. En total tienen masa $1/4+O(e)$. El coste conjunto de sus distancias a los bordes es
$$
 \frac L n\sum_{p\ \mathrm{con\ dos}}(x_p+1-y_p)
 =\frac L n\sum_{p\in J}(1-2p/n)+O(e)
 =\int_{1/4}^{1/2}(1-2s)\,ds+O(e)=\frac1{16}+O(e). \tag{8}
$$
La última aproximación se sigue de (4) por sumación parcial.

Por (3) y (4), para todo intervalo de posiciones escaladas, la masa de posiciones obligatorias con peso $L/n$ se aproxima, con error $O(e)$ uniforme en los extremos, por la integral de
$$
 \frac12+1_{\{|z-a|>1/4\}}.
$$
Basta restar dos prefijos a cada lado. El posible extremo 0 cuesta $O(L/n)$. Poniendo $d=\max(a-1/4,0)$ y cambiando en su caso $a$ en $O(e)$, se puede usar igualmente la densidad
$$
 g_d(z)=\frac12+1_{\{z<d\}}+1_{\{z>1/2+d\}},\qquad 0\le d\le1/4.
$$

Cada extremo derecho $y_p$ tiene coste $1-y_p$. La densidad disponible es a lo sumo $3/2$. Como la masa de esos extremos es $1/4+O(e)$, su coste es al menos
$$
 \int_0^{1/6}\left(1/4-3r/2\right)\,dr-O(e)=\frac1{48}-O(e).
$$
En efecto, para cada $r$ se resta de la masa total la que cabe en $[1-r,1]$ y se integra el número ponderado de extremos con coste mayor que $r$.

Si $d\ge1/6$ la restricción $a\ge a_*-O(e)$ ya se cumple. Si $d<1/6$, en $[0,r]$ con $0\le r\le1/2$ caben a lo sumo $r/2+\min(r,d)+O(e)$ extremos izquierdos en la misma medida. Su coste es, pues, al menos
$$
 \int_0^{1/2-2d} (1/4-r/2-\min(r,d))\,dr-O(e)
 =\frac1{16}-\frac d2+\frac{3d^2}{2}-O(e).
$$
Aquí $1/2-2d>d$. Comparando con (8) se obtiene
$$
 72d^2-24d+1\le O(e),\qquad
 d\ge \frac{2-\sqrt2}{12}-O(e).
$$
La segunda raíz, $(2+\sqrt 2)/12$, está separada de $[0,1/6]$. Por tanto $a\ge a_*-O(e)$ como se buscaba. El argumento requiere casi saturación en las **posiciones obligatorias originales**, no solo dos aciertos cualesquiera en cada progresión.

Por monotonía de $H$ en $[0,1/2]$ y derivada acotada en un entorno de $a_*$, la sustitución de $a$ por $a_*$ en la cota inferior (7) pierde como máximo $O(e^2)=o(1/L)$. Esto demuestra (1). Finalmente, con $\kappa=1-A(a_*)t/L$ el lado derecho de (1) vale $(A(a_*)+o(1))u/L$ porque $D-t\sim u$ y $u\to\infty$. El mismo cálculo da el resultado anunciado en el centro medio.
## 5. Control finito

En esta carpeta, con Python 3, ejecutar en modo ordinario y luego con el indicador de prueba adversaria.

* `python3 -B -O verificar.py` recorre 14472 configuraciones, comprueba los 3371259 residuos de los primos libres de los casos y encuentra 20642 parejas asignadas. Contrasta los dos recuentos de distancias, la pérdida por el extremo, la capacidad por primo y los costes con la suma de las masas de los prefijos. Incluye clases elegidas por el centro, al azar reproducible y por máximo de posiciones pendientes.
* Se comprueban por aritmética racional 301 valores de la geometría y 729 restas de términos de primer orden. Son verificaciones de identidades. La uniformidad en $n$ y el tratamiento del error quedan en la prueba escrita.
* `python3 -B -O verificar.py --self-test` elimina la excepción de la posición 0 en el extremo izquierdo. Da código 10 y detecta $n=12$, $y=2$, $b=1$, con cuatro posiciones obligatorias frente a las cinco exigidas por el cálculo alterado.

No se atribuye a los controles finitos una verificación de los resultados externos. Tampoco se atribuye a esta nota una prueba formal del teorema completo.
