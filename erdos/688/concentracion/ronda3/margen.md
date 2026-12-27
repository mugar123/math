# Margen numérico de las ternas

Complemento a [ternas.md](ternas.md). En su teorema podemos tomar

$$\boxed{\eta=10^{-5},\qquad\kappa=(\sqrt{17}-1)/4+10^{-5}.}$$

El umbral de $n$ continúa sin ser efectivo. Mantenemos $I=(0.01n,0.015n]$, $J=(0.38n,0.45n]$ y $w=L^{512}$ de aquella nota. En esta versión tomamos $z=w$ y en la suma de recíprocos que define las diferencias buenas solo se consideran primos $\ell\ge5$.

## 1. Discrepancia relativa para módulos polilogarítmicos

Para cada $d\le w^8=L^{4096}$ y cualquier clase $a\bmod d$,

$$\#\{h\in S_I:h\equiv a\pmod d\}
=\frac{\kappa|I|}{Ld}\left(1+O(L^{-1+o(1)})\right). \tag{9}$$

Justificamos la uniformidad a partir de las dos estimaciones de arcos mayores de Harper, [arXiv:1408.1662v1](https://arxiv.org/abs/1408.1662v1), sección 2.2, páginas 15–16. Como $d$ puede superar $(\log n)^{20}$, aquí se aplican directamente esas dos estimaciones. Para $x=0.01n,0.015n$ y una fracción reducida $b/r$ con $r\mid d$, la primera estimación con $\delta=0$, $A=5000$, da error $O(\Psi(x,y)L^{-5000})$. En efecto, $y$ supera toda potencia fija de $L$ y $r\le y^{c_2}$ para la constante absoluta del enunciado. Por la segunda estimación, ya que $r\le y^{1/4}$, el término principal se puede reemplazar por $\Psi(x,y)V(x,x;r,0)/x$ con error

$$\ll \Psi(x,y)\frac{\log(u_x+1)}{\log y}\frac{2^{\omega(r)}r^{1-\alpha}\log^2(r+1)}{\varphi(r)}
\le \Psi(x,y) L^{-1+o(1)}/\varphi(r).$$

Se usa $\alpha=1-o(1)$, $r\le L^{4096}$ y la cota elemental $2^{\omega(r)}\ll_\epsilon r^\epsilon$ para todo $\epsilon>0$. Para $r>1$ la suma $V(x,x;r,0)$ es $O(r)$, pues es la suma hasta $x$ del promedio de $e(bm/r)$ sobre las unidades $b\bmod r$, de media nula en cada periodo de longitud $r$. La expresión de este promedio es la suma de Ramanujan normalizada $\mu(r/(m,r))/\varphi(r/(m,r))$. Para $r=1$ se usa directamente el término exacto $\Psi(x,y)$.

Al invertir Fourier módulo $d$ aparecen $\varphi(r)$ frecuencias de denominador $r$ para cada divisor de $d$. Tras dividir por el término principal $\Psi(x,y)/d$, el error es

$$O\left(dL^{-5000}+\tau(d)L^{-1+o(1)}+d^2/x\right)=O(L^{-1+o(1)}).$$

Se usa $\tau(d)\ll_\epsilon d^\epsilon$ para todo $\epsilon>0$. Restar los dos prefijos y aplicar la estimación de $\Psi(x,y)$ en la nota de parejas prueba (9).

## 2. Cotas de las diferencias y del producto local

Sea $H_0$ el conjunto de los $h\in S_I$ con $6\mid h$ y $\sum_{5\le\ell\le w,\ \ell\mid h}1/\ell\le0.3$. Todas las letras $\ell$ de esta nota son primos. Entre los $h\in S_I$ divisibles por 6, la media de la suma anterior es a lo sumo $0.14+o(1)$ por (9) con $d=6\ell$ y por

$$\sum_{\ell\ge5}\ell^{-2}\le\sum_{j\ge0}(5+2j)^{-2}\le1/25+1/10=0.14.$$

Por Markov,

$$|H_0|\ge\left(\frac{0.77\cdot0.005}6(1-0.14/0.3)+o(1)\right)\frac nL>0.0003\frac nL.$$

El producto de (7) tiene factor conjunto 9 en 2 y 3. Para $\ell\ge5$ su factor mínimo $f_\ell=(1-3/\ell)/(1-1/\ell)^3$ cumple $0\le1-f_\ell\le6/\ell^2$, por lo que $-\log f_\ell\le8/\ell^2$. Así el producto es al menos $9\exp(-8\cdot0.14)>2.7$. Para la cota superior solo aumentan el producto los $\ell\mid h$, con $-2\log(1-1/\ell)\le2.5/\ell$. Resulta un máximo $9\exp(2.5\cdot0.3)<19.1$.

Como $0.04n-O(1)\le |J_h|\le0.07n+O(1)$, el peso medio de las ternas por diferencia de $H_0$ queda entre los límites de (7). La sustitución de la sección 3 de la nota de ternas tiene error global $o(n^2/L)$ incluso para subconjuntos de diferencias. Todos los logaritmos de primos de $J$ son $(1+o(1))L$. Por tanto en la sección 6 de aquella nota podemos tomar

$$c=0.00003<0.0003\cdot0.04\cdot2.7,\qquad C_1=1.4>0.07\cdot19.1.$$

## 3. Grado de un primo y conclusión

Repetimos la criba del apartado 5 de la nota de ternas con $\mathcal D$ igual a los enteros sin cuadrados $d\le w^4$ soportados en los primos de $[5,w]$. Los mínimos comunes múltiplos $[d,e]$ no superan $w^8$. En consecuencia el error por cada término es $X_0 g([d,e])L^{-1+o(1)}$ por (9). La fórmula de inversión da

$$|\lambda_d|\le\frac{1}{Gg(d)}\sum_{r\in\mathcal D,\ d\mid r}\frac1{f(r)}\le\frac1{g(d)f(d)}=\prod_{\ell\mid d}(1-2/\ell)^{-1}\ll(\log w)^2.$$

Aquí $f$ y $g$ son las funciones de Selberg de aquella nota. También

$$\sum_{d,e\in\mathcal D}g([d,e])\le\prod_{5\le\ell\le w}(1+6/\ell)\ll(\log w)^6.$$

El error sumado es $X_0 L^{-1+o(1)}$. Bajo el producto completo de $1+1/f(\ell)$ para $5\le\ell\le w$ el valor esperado de $\log d$ es $(2+o(1))\log w$. Por Markov, para $n$ suficientemente grande,

$$G\ge0.4\prod_{5\le\ell\le w}(1-2/\ell)^{-1}
\ge\frac{0.4}{9}\prod_{\ell\le w}(1-1/\ell)^{-2}.$$

Los dos pesos $B_w$ aportan precisamente el producto final como factor de normalización. La suma de (8) queda a lo sumo en $(9/0.4+o(1))X_0\le(0.09+o(1))n/L$ porque $\kappa\le0.80$. Esto permite $C_2=0.10$. En particular $c/(C_1+9C_2)=0.00003/2.3>10^{-5}$ y se puede tomar $c_0=10^{-5}$.

Para convertir el ahorro en el margen anunciado sin dividirlo por cuatro, elegimos $\kappa=\kappa_*+c_0$. La función $t\mapsto t/(2+t)$ es estrictamente creciente. Por tanto existe

$$\kappa_*-1/2<m<\frac{\kappa}{2+\kappa}.$$

Como $m/\kappa<1/(2+\kappa)$, las parejas siguen usando distancias mayores que $0.13n$. Se puede tomar $W$ con masa $M>\kappa_*-1/2$ en la construcción de parejas. Así $\kappa-c_0-M<1/2$, como se necesitaba.
