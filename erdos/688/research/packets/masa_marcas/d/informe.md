# D · Cuánta masa puede aportar cada escala de grados

**B-385, séptima sesión. D, Codex.** Base b1f4166203d7b87a5892f7216102de7505311381, versiones 179/16/380. Reserva dc17ed9bd2c6359a95402aeb44fd009b7e3e3409, catálogo 381. Prueba escrita y [cuatro lemas finitos en Lean](lean.md). Parto de [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md), el [presupuesto de B-384 A](../../ciclos_centros/a/universal.md) y el [corte de B-380 A, §4](../../visitas_aritmeticas/a/informe.md). Doy los cálculos necesarios aquí.

**Resultado.** En el término de marcas de (D4), salvo error tendente a cero cuando $M(P)\to0$, solo aportan los sitios en una fila de $S$ y con grado de $P$ menor que un umbral $o(\log n)$. Se puede precisar el coste a cada umbral usando la media armónica de los costes de las columnas listadas. Si esa media es $O(1/\log n)$, la cuestión se reduce a contar sitios ocupados sin pesos. Queda abierta la cota positiva incluso en ese caso. Una visita eliminada en esta estimación deja de contribuir significativamente **al déficit ponderado**. No tiene por qué ser escasa en el recuento de visitas.

## 1. Notación y desigualdad

Para $n=5^j\to\infty$ se toman los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad
 S=(n^{.4975},2n^{.4975}].
$$
Escribimos $a,b,\sigma$ para sus masas recíprocas. Por Mertens y el teorema de los números primos, $a,b$ tienden a $\log(369/368),\log(493/490)>0$ y $\sigma\asymp1/\log n$. Sea $E$ la media en $[1,n]$. Dada una clase por primo de $P$, sean $d$ su grado, $U=1_{d>0}$ y $G=d-U$. Para $i=(q,z)$ de $T$ sea $X_i=1_{x\equiv z\bmod q}$. Definimos
$$
 u_i=q E[U X_i],\qquad M=\sum_{q\in T}\frac1q\min_z u_{qz},
 \qquad L_q=\{z:q E[d1_{d\le3}X_{qz}]\le .05a\}.
$$
Sea $l_q=|L_q|$ y sea $\mathcal I$ el conjunto de todas las columnas listadas. La marca es $m=\sum_{i\in\mathcal I}X_i/l_q$. Sea $s$ el grado de cualquier vector $Z$ de clases de $S$. El resto chino da $V=nE[ds]=na\sigma+O(n^{.8665})$. La ley de sitios de visitas uniformes pesa $\mu=ds/V$. El criterio (D4) pide una cota positiva uniforme para
$$
 \mathcal D_n(P)=M+\min_Z F(Z),\qquad F(Z)=\frac{E[ds/(1+m)]}{a\sigma}.
$$

Sea $B=\sum_{\mathcal I}1/((1+l_q)q)$ y definamos
$$
 W_*=\sum_{i\in\mathcal I}\frac1{(1+l_q)q u_i},\qquad
 \rho=W_*^{-1}+n^{-.014}.
$$
Cada $u_i$ es positivo para $n$ grande, pues incluso una clase de un solo $p$ cruza la columna. Trabajamos con $M$ menor que una constante fija suficientemente pequeña. Veremos que $B\asymp1$, por lo que $B/W_*$ es una media armónica con normalización acotada por arriba y por abajo. Para cualquier $H\ge1$ sea
$$
 F_H(Z)=\frac{E[1_{s=1,\ d\le H}\,d/(1+m)]}{a\sigma}.
$$
Uniformemente en las clases y el umbral se tiene
$$
 \boxed{\quad \rho\ll M+n^{-.014},\qquad
 E\frac{G^2}{1+m}\ll \rho,\qquad
 0\le F(Z)-F_H(Z)\ll\frac{\rho}{H\sigma}+H\sigma .\quad}        \tag{D6}
$$
También se puede sustituir $F_H$ por $E[ds1_{d\le H}/(1+m)]/(a\sigma)$ con el mismo error. Esta última variante conserva la separación del mínimo fila por fila.

## 2. Peso de las columnas baratas

Recordamos por qué $\sum l_q/q=O(1)$. Poner $Y=\sum_{\mathcal I} X_i$ y $\gamma=\sum l_q/q$. El resto chino da $EY=(1+o(1))\gamma$, $E[dY]=(a+o(1))\gamma$ y $\operatorname{Var}Y\le(1+o(1))\gamma+O(n^{-.014}\gamma^2)$, pues hay a lo sumo $n^{.493}\gamma$ columnas y las de cada primo son disjuntas. Además $E[UY]\le .05a\gamma+E[dY]/4$ por las listas. Se tiene $EG\le E[d(d-1)]/2\le a^2/2+o(1)$ y $E G^2\le a^2+o(1)$. Así $\operatorname{Cov}(G,Y)\ge(.70a-a^2/2-o(1))\gamma$. Cauchy da el presupuesto porque ese coeficiente es positivo uniformemente.

El mínimo de cada $q$ que quede fuera de lista cuesta $u_{qz}>.05a/3$ por $d1_{d\le3}\le3U$. Estos primos tienen masa $O(M)$. Los de $l_q>L_0$ tienen masa $O(1/L_0)$. Fijamos $L_0$ suficientemente grande y $M$ suficientemente pequeño. Quedan minimizadores listados de talla $l_q\le L_0$ sobre un conjunto $J$ de primos de masa $\ge b/2$. Entonces $b/(2(1+L_0))\le B\le b$ y, por Cauchy,
$$
 (b/2)^2\le\left(\sum_{q\in J}1/q\right)^2
 \le M \sum_{q\in J}\frac1{q\min_z u_{qz}}\le M(1+L_0)W_*.
$$
Esta es la primera cota de (D6).

Usamos ahora **todas** las columnas de las listas, con pesos
$$
 \lambda_i=\frac1{W_*(1+l_q)u_i},\quad
 \sum_i\lambda_i/q=1,\quad
 y=U\sum_i\lambda_i X_i,\quad
 R=U\sum_i l_q\lambda_i^2 X_i.
$$
La normalización da $\sum_i\lambda_i\le n^{.493}$. Escribiendo $C_i=E[U X_i]=u_i/q$, se tiene
$$
 \sum_i\lambda_i C_i=B/W_*,\qquad
 \sum_i(1+l_q)\lambda_i^2 C_i=1/W_* .
$$
La desigualdad de Cauchy en cada sitio da $y^2\le m R$. Al desarrollar cuadrados, las parejas de columnas de un mismo primo distintas no contribuyen. Para las de primos distintos se puede descartar el factor $U$ en la cota superior. Por tanto
$$
 E y^2\le 1+1/W_*+O(n^{-.014}),\quad
 E Gy=a-B/W_*+O(n^{-.138}),\quad E G^2\le a^2+O(n^{-.262}).
$$
En el producto usamos $GU=G=d-U$ y el error de redondeo $\#P\sum_i\lambda_i/n$. Así, con $c=1/a$, se obtiene $E(y-cG)^2\ll\rho$.

Por $c^2G^2\le2(y-cG)^2+2y^2$ resulta
$$
 E\frac{c^2G^2}{1+m}\le2 E(y-cG)^2+2E R\ll\rho.
$$
Para el segundo lema de Lean se usa $L=R/y$ si $y>0$ y $L=0$ en otro caso. Los pesos nunca cambian las marcas de la definición. Son solo una forma de estimar el cociente. Tomar en su lugar peso constante normalizado sobre los minimizadores de $J$ y cero en las demás columnas da la misma cota con $M+n^{-.014}$ en lugar de $\rho$.

## 3. Retirar sitios

En cada sitio que queda fuera de $\{s=1,\ d\le H\}$ se tiene
$$
 H\frac{ds}{1+m}\le 4\frac{G^2}{1+m}+H^2 s(s-1).
$$
Si $s=0$ es inmediato. Con $s=1$ se usa $d>H\ge1$ y $d\le2G$. Con $s\ge2$ y $d\le1$ basta el último término. En los demás casos se usa $2Hds\le d^2+H^2s^2$, $d\le2G$ y $s^2\le2s(s-1)$. Al sumar y aplicar $E[s(s-1)]\le\sigma^2+O(n^{-.005})\ll\sigma^2$ se obtiene (D6).

Bajo $M=o(1)$ tomar $H=\max(1,\sqrt{\rho}/\sigma)=o(\log n)$. El error es $O(\sqrt{\rho}+\sigma)$ y es uniforme aun al minimizar en $Z$. En particular es despreciable la contribución al déficit procedente de $s\ge2$. A diferencia del [corte en B-380 A](../../visitas_aritmeticas/a/informe.md), que transfiere información desde parejas de $P$ si el grado supera una escala, aquí estimamos directamente el término que se quiere acotar por abajo, sin suponer el fallo de (L) ni de (D4).

## 4. Una condición equivalente y un régimen con una sola cuenta

**Criterio.** La cota positiva uniforme en (D4) equivale a que existan constantes $\eta,c_0>0$ y $A,K\ge1$ fijas tales que en todo $n=5^j$ suficientemente grande, si $M\le\eta$, para cualquier $Z$ se tenga
$$
 \mu\big(s=1,\ d\le A(1+\rho/\sigma),\ m\le K\big)\ge c_0 .       \tag{D7}
$$
También equivale a su versión sustituyendo $\rho$ por $M+n^{-.014}$ en el corte.

En efecto, la condición da $F(Z)\ge(1+o(1))c_0/(1+K)$ cuando $M\le\eta$ y en otro caso basta $M$. A la inversa, con cota inferior $\delta>0$ para (D4) se tiene $F(Z)\ge\delta/2$ si $\eta\le\delta/2$. Aplicar (D6) con $H=A(1+\rho/\sigma)$ deja error $O(1/A+A(\sigma+\rho))$. Elegir primero $A$ grande y luego $\eta$ tan pequeña que el error sea menor que $\delta/4$ para $n$ grande, usando $\rho\ll M+n^{-.014}$. Quitar $m>K$ cuesta a lo sumo $(1+o(1))/(1+K)$ y basta fijar $K$ grande. El mismo cálculo sirve con el otro umbral.

**Consecuencia que elimina las marcas en un caso.** Sea $P$ una sucesión con $M\to0$, $\rho=O(\sigma)$, y pongamos
$$
 R_S(P)=\frac{1}{a\sigma}\min_Z E[s U]
       =\frac{1}{na\sigma}\sum_{r\in S}\min_z \sum_{x\equiv z\bmod r} U(x).
$$
Entonces $\mathcal D_n(P)\to0$ si y solo si $R_S(P)\to0$. Más precisamente,
$$
 R_S(P)^2\ll\min_Z F(Z)\ll
 \sqrt{R_S(P)\big(R_S(P)+\rho/\sigma\big)}+\sqrt\rho+\sigma.       \tag{D8}
$$
La doble cota vale también sin la restricción $\rho=O(\sigma)$, que se usa para la equivalencia de límites.

Por el resto chino $E[s(1+m)]\ll\sigma$ porque los pesos de las clases listadas de cada primo suman a lo sumo uno y $rq=o(n)$. Para cualquier $Z$, Cauchy da $(E[sU])^2\le E[sd/(1+m)]E[s(1+m)]$. Para la otra dirección elegimos un minimizador de $R_S$. El coste de $s\ge2$ es $O(\sqrt\rho+\sigma)$ una vez normalizado, por §3. En los sitios de una sola fila,
$$
 (E[1_{s=1}d/(1+m)])^2
 \le E[sU]\, E[1_{s=1}d^2/(1+m)]
 \le E[sU]\left(E[sU]+4E[G^2/(1+m)]\right).
$$
Aplicar (D6) termina (D8). En particular, incluso sin suponer $\rho=O(\sigma)$, una sucesión con $M\to0$ y $R_S(P)(1+\rho/\sigma)\to0$ haría fallar la cota positiva de (D4).

## 5. Qué queda

Ni siquiera en la rama $\rho=O(\sigma)$ se ha demostrado una cota positiva uniforme para $R_S$. En la otra rama, $1+\rho/\sigma$ puede crecer sin límite. El criterio (D7) localiza la masa que serviría para la prueba. No excluye que todas las visitas de esos sitios sean escasas o reciban marcas de peso creciente. Una estimación superior de $R_S$ por sí sola tampoco demuestra nada sobre la cota general de Erdős, pues (D4) es solo una condición suficiente para mejorarla.

[Revisión independiente de A](../a/revision_d.md). [Control finito](control.py) de las identidades de pesos, los errores de redondeo, el recorte y la comparación en una fila. La [comprobación en Lean](lean.md) usa las sumas sin dividir por $n$ en los lemas primero y cuarto. En el primero se toma $B$ del lema igual a $na^2$, $c=1/a$, el término de coste al menos $n\max(1,B)/W_*$ con el $B$ del informe y el término de error de orden $n^{1-.014}$. Los datos de la [sesión anterior](../../ciclos_centros/informe.md) se reprodujeron en sus seis controles de cuatro modos. En la base pasaron el control de publicación y la comprobación de diferencias de Git.
