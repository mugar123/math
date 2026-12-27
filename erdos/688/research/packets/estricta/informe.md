# B-123 · Pérdida al contar solo las longitudes

Codex, agente de B-123, 26 de diciembre de 2026. Argumento escrito para revisión.

## Resultado

Uso la fórmula dual (3) de [UT](../transicion/informe.md) con su [alcance](../transicion/alcance.md). Escribo $g(d)=b(d)-(1-d)$, con $b(0)=b_0$ por límite. Obtengo

$$
 C+1+0{,}014 < b_0 < \gamma+1-0{,}1111.
$$

Más generalmente, sean $v(q)=\min(q,1-q)/q$ para $0<q\le1$ y $V(d)=\int_d^1 v(q)\,dq$. Para $0\le d\le1$,

$$
 C+\frac{0{,}369}{18}V(d)\le g(d)<\gamma-0{,}1111. \tag{1}
$$

Además, para $0\le d<r\le1$,

$$
 g(d)-g(r)\ge\frac{V(d)-V(r)}{240}>0. \tag{2}
$$

En particular, en la mitad inferior del intervalo, al bajar el corte en $s$ se gana al menos $(1+1/240)s$ en el umbral. El punto cero solo representa el límite iterado. La prueba no identifica los huecos aritméticos de Erdős 688 con una muestra ni decide la cobertura en el umbral.

## El perfil y la suma máxima

Para $0<h<1/2$ sean $a=1-h$, $u=a-h$ y

$$
 w_h(x)=\frac{(1_{[0,a]}*1_{[0,h]})(x)}{ah}
       =\frac{\min(x,h,1-x)}{ah}\quad(0\le x\le1).
$$

Es continuo, de variación acotada y de integral uno. Extendemos por cero. A paso $0<t\le1$, como todos los pesos son no negativos, basta maximizar sobre la fase de una red completa. Sea $p=\{a/t\}$ y $z=\{h/t\}$. Afirmo que

$$
 M_{w_h}(t)-1/t=\frac{t}{ah}\big(\min(p,z)-pz\big). \tag{3}
$$

En efecto, la suma periódica de la convolución es la convolución de las dos sumas periódicas en el círculo de longitud $t$, usando medida de longitud. Esto se ve partiendo la integral en períodos y sumando las traslaciones. Cada suma de indicadores vale casi en todas partes su parte entera correspondiente más el indicador de un arco de longitud $tp$ o $tz$. Los términos con algún factor constante son independientes de la fase. El producto de los dos indicadores en la integral mide el solapamiento de un arco con una traslación del reflejo del otro. Su máximo es $t\min(p,z)$ por inclusión y su media es $tpz$. La media de la suma normalizada completa es $1/t$. Así se incluyen los cambios de longitud de la fila y los casos de resto nulo.

Para $f(y)=\{y\}(1-\{y\})$ se tiene $2(\min(p,z)-pz)=f(p)+f(z)-f(p-z)$, separando los dos órdenes. Si $0<x\le1$, por cambio de escala hasta $t=x$ y por integración directa después,

$$
 I(x)=\int_0^1 t f(x/t)\,dt=x^2 I(1)+x-x^2+x^2\log x.
$$

Sobre $[1/(j+1),1/j]$ el integrando de $I(1)$ es $2j+1-1/t-j(j+1)t$. Su integral vale $(1/j+1/(j+1))/2-\log((j+1)/j)$. Sumando y pasando al límite resulta $I(1)=\gamma-1/2$. Luego

$$
 J(w_h)=\frac{I(a)+I(h)-I(u)}{2ah}
 =\gamma-\frac32+\frac1a+
 \frac{a^2\log a+h^2\log h-u^2\log u}{2ah}. \tag{4}
$$

## El coste de la transición

El mejor conjunto de medida $q$ es el intervalo central. La meseta mide $u$ y cada rampa tiene pendiente absoluta $1/(ah)$. Así

$$
 W_{w_h}(q)=\frac{q-(q-u)_+^2/(4h)}a,\qquad
 R_h=\int_0^1\frac{W_{w_h}(q)}q\,dq
 =\frac1a\left(1-\frac{(1-u^2)/2-2u(1-u)-u^2\log u}{4h}\right).
$$

Para todo peso admisible $w$, $W_w(q)\ge q$ tomando $F=q$. Con $P_d(w)=\int_d^1(W_w(q)/q-1)\,dq$, UT da para $d>0$ el ínfimo $g(d)=\inf_w(J(w)+P_d(w))$. En particular

$$
 g(d)\le J(w_h)+R_h-1.
$$

Para $h=9/50$, (4) y la fórmula de $R_h$ dan $1-(J(w_h)-\gamma)-R_h>1111/10000$, certificado abajo. La misma cota superior constante, con el mismo margen, vale por límite en cero. Para $h=1/3$, (4) da $C\le J(w_h)=\gamma-\log(3/2)<\gamma-0{,}405$.

## Cuánto cuesta acercarse al peso constante

Sea $e=\int(1-w)_+\,dx=\int(w-1)_+\,dx$. La función $W_w(q)-q$ es cóncava por mezcla de funciones admisibles, se anula en los extremos y alcanza al menos $e$ en $q=|\{w>1\}|$. Interpolando a ambos lados de ese punto se obtiene $W_w(q)-q\ge e\min(q,1-q)$, también trivial para $e=0$. En particular $P_d(w)-P_r(w)\ge e(V(d)-V(r))$.

Por otro lado,

$$
 J(w)\ge\gamma-A-Ke,\qquad
 A=\frac1{41}+\frac{H_{40}}{401}<0{,}036,\qquad
 K=\sum_{j=1}^{40}\frac1j\log\frac{401}{j+1}<18, \tag{5}
$$

donde $H_m=\sum_{j=1}^m1/j$. Para verlo, comparemos con el peso constante, cuyo exceso integrado es $\gamma$ por UT. En $1/(j+1)<t<1/j$ las filas de longitud $j+1$ empiezan en $[0,1-jt]$. Al promediar en esa ventana, los intervalos de las $j+1$ posiciones son disjuntos salvo bordes, pues $1-jt<t$. La pérdida media respecto a $j+1$ es a lo sumo $e/(1-jt)$, y por tanto lo mismo vale para la pérdida al maximizar. Integramos esta estimación solo hasta $400/(401j)$ para $1\le j\le40$, obteniendo el término $Ke$. El tramo omitido en cada banda tiene longitud $1/(401j)$. Allí y para $t<1/41$ basta acotar la pérdida por uno, pues la fase uniforme da $M_w(t)\ge1/t$ y el exceso constante es a lo sumo uno. Esto prueba (5).

Para la primera desigualdad de (1) usamos $J(w)\ge C$ y (5), que da $J(w)\ge C+0{,}369-18e$. Mezclamos ambas cotas con peso $V(d)/18$ en la segunda, admisible porque $V(d)\le V(0)=\log 2$. Al añadir $P_d(w)\ge eV(d)$ se cancela $e$. Tomamos el ínfimo y después el límite en cero. En particular $0{,}369\log(2)/18>0{,}014$.

Para (2) fijemos $0<d<r\le1$ y una sucesión minimizante en $d$. Por la cota superior estricta, finalmente $J(w)\le J(w)+P_d(w)<\gamma-0{,}1111$. Por (5), $e>(0{,}1111-0{,}036)/18>1/240$. Para esos pesos

$$
 J(w)+P_d(w)\ge g(r)+(V(d)-V(r))/240.
$$

Pasamos al límite en la sucesión y luego, si procede, en $d\downarrow0$. No se supone existencia de minimizador.

## Certificado

[verificar.py](verificar.py) usa racionales. Reduce cada argumento a $2^k y$ con $1\le y<2$ y calcula también $\log 2$ por la misma serie. Para $z=(y-1)/(y+1)$ suma $2z^i/i$ sobre impares de 1 a 23 y acota el resto por $2z^{25}/(25(1-z^2))$ mediante la serie geométrica. Los decimales impresos solo ayudan a leer los márgenes. En (3) comprueba además cada $h=i/n$ con $3\le n\le20$, $0<i<n/2$, y $9/50$, con pasos desde una unidad hasta el denominador reducido en la escala entera de cada perfil. Las fases enteras bastan en ese ensayo por linealidad entre vértices enteros.

El control normal devuelve `CONTROL_OK` y código 0. Con `--self-test` se exige al mismo perfil un ahorro de $0{,}112$, que el certificado rechaza con `VIOLATION:` y código 10. El cálculo comprueba las desigualdades numéricas y ensaya la fórmula de filas. La prueba general es escrita y queda pendiente de revisión independiente. No se ha ejecutado Lean.
