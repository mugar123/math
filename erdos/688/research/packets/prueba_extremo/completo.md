# B-212 · Déficit agregado de la consulta de ausencia en el borde alto con marcas independientes de la configuración

**Autoría y alcance.** Producer `prueba_extremo`, encargo B-212, copia `b88628d1…`, base `d0118ce9…`, versiones 49/7/78. Lectura **parcial**: solo las fuentes incluidas en el encargo (AGENTS, autoresearch, procedimiento, el fragmento `informe.md` y `alcance.md` de B-206). No he ejecutado ningún comando ni programa, ni he consultado el repositorio; todo lo que sigue es prueba escrita. Este texto es autocontenido y **sustituye** al fragmento recibido en todo lo que ambos digan.

## 1. Modelo

Sea $n$ grande, $P_0$ los primos de $(n^{1/4},n^{1/2}]$ y $Q$ los de $(n/\log n,n]$. La configuración es $a=(z_p)_{p\in P_0\cup Q}$ con $z_p$ uniforme en $\mathbb Z/p$, independientes. Para $q\in Q$ y $z\in\mathbb Z/q$, la fila es $R_q(z)=\{x\in[1,n]:x\equiv z \bmod q\}$, con $|R_q(z)|\in\{m_q,m_q+1\}$, $m_q=\lfloor n/q\rfloor\le\log n$. La **puntuación de ausencia** es
$$A_{q,z}=\#\{x\in R_q(z):\ x\not\equiv z_p \ (\mathrm{mod}\ p)\ \text{ para todo } p\in (P_0\cup Q)\setminus\{q\}\},$$
es decir, los puntos de la fila no tocados por las demás clases (se excluye el primo propio). Logaritmos naturales.

**Interfaz de muestreo.** Un marcado $M\subseteq P_0$ **independiente de $a$**, con $\Pr[p\in M]\le\pi=1/100$ e independiente entre primos. El selector observa $\mathcal F=\sigma\big(M,(z_p)_{p\in M},(z_q)_{q\in Q}\big)$ —esto es, la muestra baja **y toda la banda alta**— y entrega, para cada $q$, una clase $\hat z_q$ medible respecto de $\mathcal F$.

## 2. Teorema

Para todo $n$ suficientemente grande y **todo** selector $(\hat z_q)_{q\in Q}$ en el sentido anterior,
$$\sum_{q\in Q}\mathbb E\big[\max_z A_{q,z}-A_{q,\hat z_q}\big]\ \ge\ \frac{1}{3}\,\frac{n\log\log n}{\log n}.$$

### Lema A (cota superior para cualquier selector)
Para todo $q\in Q$: $\mathbb E[A_{q,\hat z_q}]\le (m_q+1)\big(2^{-(1-\pi)}+o(1)\big)$, uniformemente en $q$.

*Prueba.* Condicionando en $\mathcal F$, las etiquetas de $P_0\setminus M$ siguen siendo uniformes e independientes, y $\hat z_q$ es constante. Para $x$ fijo, los sucesos $\{z_p\not\equiv x\}$, $p\in P_0\setminus M$, son independientes, luego $\Pr[x\ \text{libre}\mid\mathcal F]\le\prod_{p\in P_0\setminus M}(1-1/p)$ (se descartan las condiciones de $M$ y de $Q$). Sumando sobre los $\le m_q+1$ puntos de la fila y tomando esperanza, con $M\perp a$,
$$\mathbb E[A_{q,\hat z_q}]\le (m_q+1)\prod_{p\in P_0}\Big(1-\frac{1-\pi}{p}\Big)=(m_q+1)\exp\Big(-(1-\pi)\sum_{p\in P_0}\tfrac1p+o(1)\Big),$$
y por Mertens $\sum_{P_0}1/p=\log\big(\tfrac12\log n\big)-\log\big(\tfrac14\log n\big)+o(1)=\log 2+o(1)$. $\square$

Con $\pi=1/100$: $2^{-0{,}99}\le 0{,}5035$. Si el marcado **no** es independiente entre primos (solo $M\perp a$ y marginales $\le\pi$), por convexidad el peor caso es «todo o nada» y la cota pasa a $(m_q+1)\big(\tfrac{1+\pi}{2}+o(1)\big)\le 0{,}505\,(m_q+1)$. Usaré $0{,}505$, válido en ambos casos.

### Lema B (existencia de fila entera libre)
Uniformemente en $q\in Q$: $\Pr[\max_z A_{q,z}\ge m_q]=1-o(1)$, luego $\mathbb E[\max_z A_{q,z}]\ge m_q(1-o(1))$.

*Prueba.* Fijado $q$, al menos $q/2$ filas tienen el mismo cardinal $m\in\{m_q,m_q+1\}$; sea $\mathcal Z$ esa familia y $X=\#\{z\in\mathcal Z: A_{q,z}=m\}$. Como $m\le\log n<n^{1/4}<p$, los $m$ puntos de una fila son distintos módulo cada $p\neq q$, así que $\Pr[\text{fila libre de }p]=1-m/p$ y, por independencia entre primos,
$$\Pr[A_{q,z}=m]=\prod_{p\in P_0}\Big(1-\frac mp\Big)\prod_{q'\in Q\setminus\{q\}}\Big(1-\frac m{q'}\Big)=\exp\big(-(\log 2+o(1))m\big),$$
porque $m^2\sum_p p^{-2}=O((\log n)^2n^{-1/4})$ y $m\,s_Q\le\log\log n=o(m)+o(1)$, con $s_Q=\sum_{q'\in Q}1/q'=(1+o(1))\log\log n/\log n$. De aquí $\mathbb E X\ge \tfrac q2 e^{-(\log2+o(1))\log n}\ge n^{0{,}30}$, uniformemente.

Segundo momento: dos filas distintas son disjuntas. Para $z\neq z'$ y un primo $p$, $\Pr[\text{ambas libres}]=1-(2m-c_p)/p$ con $c_p=\#\{(i,j):p\mid x_i-y_j\}$. Cada diferencia no nula es $\le n$ en valor absoluto, luego tiene a lo sumo $3$ divisores primos $>n^{1/4}$; por tanto $\sum_p c_p\le 3m^2=O((\log n)^2)$. Así
$$\frac{\Pr[\text{ambas}]}{\Pr[z]\Pr[z']}\le\prod_p\Big(1+O\big(\tfrac{c_p}{p}+\tfrac{m^2}{p^2}\big)\Big)=1+O\big((\log n)^2n^{-1/4}\big),$$
uniformemente, y esto cubre también los $q'\in Q$ (ahí $p>n/\log n$). Luego $\mathrm{Var}\,X/(\mathbb E X)^2\le 1/\mathbb E X+O((\log n)^2n^{-1/4})=o(1)$ y Chebyshev da $\Pr[X=0]=o(1)$. Si $X\ge1$ hay fila con $m\ge m_q$ posiciones libres. $\square$

### Demostración del teorema
Cada sumando es $\ge0$ **con seguridad** (el máximo domina cualquier clase), así que basta sumar sobre $Q'=\{q\in Q: q\le n/100\}$, donde $m_q\ge100$. Por los Lemas A y B,
$$\mathbb E\big[\max_z A_{q,z}-A_{q,\hat z_q}\big]\ \ge\ m_q(1-o(1))-(m_q+1)(0{,}505+o(1))\ \ge\ 0{,}48\,m_q .$$
Finalmente $\sum_{q\in Q'}m_q\ge n\big(s_Q-\sum_{n/100<q\le n}1/q\big)-|Q|=n\,s_Q-O(n/\log n)=(1+o(1))\,n\log\log n/\log n$, pues $\sum_{n/100<q\le n}1/q=O(1/\log n)$ y $|Q|=O(n/\log n)$: el redondeo de $\lfloor n/q\rfloor$ y la cola $q>n/100$ son $O(n/\log n)$, un factor $\log\log n$ por debajo del término principal. Multiplicando, $0{,}48(1+o(1))>1/3$. $\blacksquare$

## 3. Fallos detectados en la simplificación propuesta

1. **El déficit por primo no es positivo en todo $Q$.** Para $q>n/2$ se tiene $m_q=1$ y la cota del Lema A vale $2\cdot0{,}5035>1$: ahí no se prueba nada. La solución es la empleada: positividad segura de cada término y restricción a $q\le n/100$. El enunciado «para todo $q\in Q$ hay déficit $\ge m_q/200$» del fragmento es, por tanto, **falso tal como está**; solo vale para $m_q$ grande.
2. **«O equivalentemente contando huecos» es incorrecto.** Un mismo $x$ puede contarse en $A_{q,\cdot}$ y en $A_{q',\cdot}$ (basta que esté libre de todos los primos). La suma del teorema es un agregado de pérdidas por primo en la subtarea de ausencia, **no** una diferencia de números de huecos de una configuración global. Traducirla a huecos exige un argumento adicional de solapamiento que no tengo.
3. **El «borde nítido $\pi<0{,}027$» no se sostiene.** Con la prueba anterior el déficit sobrevive para **todo $\pi<1$ fijo**, con constante $1-2^{-(1-\pi)}$ (o $1-\frac{1+\pi}{2}$ sin independencia entre marcas), que decrece continuamente a $0$. No hay umbral en $0{,}027$; se retira.
4. La redacción «$\exp(-0{,}99(\log2+o(1)))$» solo es correcta con marcas independientes entre primos; en general hay que usar $(1+\pi)/2$.

## 4. Conclusiones previas que se retiran

* Se retira el Corolario del fragmento en su forma uniforme sobre $Q$ (punto 1) y su constante $1/200$; se sustituye por el Teorema.
* Se retira «**(6) y la cadena (7)–(13) no pueden reproducirse aquí**». Dentro de sus hipótesis —palabra elegida **conociendo** $a$— B-206 no queda afectado: con acceso a la configuración el selector alcanza el máximo y el déficit es $0$. Lo aquí probado es una limitación del **interfaz de muestreo**, no de (6).
* Se retira el §7.5 («refutado por cálculo directo: $Z\equiv0$ cuando $k=0$») y las afirmaciones del §8 presentadas como comprobaciones: no se ha ejecutado nada. Además, si $k=0$ el valor de $t$ de B-206 no está definido, de modo que la extensión ingenua $G=1$ es **hipotética** y no puede usarse como refutación de (4) ni de (6).
* Se retira la comparación con «$\Theta(n\ell/L)$ en cada banda diádica» del §5: no la he reconstruido con estas hipótesis.

## 5. Cuantificadores, sesgo y límites

El orden es: para cada selector $\mathcal F$-medible, $\mathbb E_{a,M}[\text{déficit}]\ge\frac13 n\log\log n/\log n$. La cota del Lema A es uniforme sobre selectores, luego también acota al óptimo condicional; pero la esperanza incluye $a$, así que **no** se obtiene «existe $a$ tal que para todo selector…» sin un argumento minimax adicional. Hipótesis imprescindibles: etiquetas uniformes independientes, una clase por primo, $M\perp a$. Si la revelación puede depender de la configuración, o si el selector conoce las clases bajas (p. ej. transmitiendo $|P_0|=O(n^{1/2}/\log n)$ clases explícitas), la obstrucción desaparece: no es una imposibilidad algorítmica ni una cota inferior incondicional. Tampoco se afirma nada sobre el valor global $V_h$, sobre $\varepsilon_n$ ni sobre novedad bibliográfica. **Siguiente paso:** acotar el solapamiento $\sum_x\binom{D_{\mathrm{top}}(x)}{2}$ para convertir el agregado por primo en un déficit genuino de huecos.
