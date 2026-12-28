# Revisión de D por A · B-385

**Dictamen favorable** a [(D6), (D7) y (D8)](../d/informe.md) con los cuantificadores indicados. Se controla qué sitios pueden aportar al déficit, sin garantizarles masa positiva. La equivalencia de convergencia a cero sobre $R_S$ se demuestra con las hipótesis de coste. La desigualdad general de (D8) por sí sola no da una cota positiva para (D4).

## 1. Comprobación de las estimaciones

Con la notación de D, dos columnas de primos distintos $v,w$ se cortan en $n/(vw)+O(1)$ sitios. Las del mismo primo y clases diferentes son disjuntas. En el cálculo del presupuesto de listas, $U\le d1_{d\le3}+d/4$ da $\mathbb E UY\le(.30a+o(1))\gamma$. Además $\mathbb E G^2=\mathbb E d(d-1)-\mathbb E G$ y $2G\le d(d-1)$. Al aplicar Cauchy a la covarianza queda una constante estrictamente positiva por $.70a-a^2/2>0$ en el límite. Por tanto se absorbe el error cuadrático $O(n^{-.014}\gamma^2)$ y se obtiene $\gamma=O(1)$ sin suponer de antemano ese presupuesto. Los dos recortes de minimizadores dejan masa $\ge b/2$ eligiendo primero $L_0$ y luego el umbral de $M$. El peso $\sum_{q\in J}1/(q\min_z u_{qz})$ es a lo sumo $(1+L_0)W_*$ y el producto con $M$ domina $(b/2)^2$. Los costes son positivos ya que $pq<n$.

Para los pesos armónicos escribo $w=\sum_i\lambda_i X_i$. Al sustituir $u_i=q\,\mathbb E UX_i$ se obtiene exactamente
$$
 \mathbb E Uw=B/W_*,\qquad
 \mathbb E U\sum_i\lambda_i^2X_i+\mathbb E R=1/W_* .
$$
No hace falta acotar $\max_i\lambda_i$. En efecto $\sum_i\lambda_i/q=1$ implica $\sum_i\lambda_i\le n^{.493}$. Las parejas de módulos distintos en $\mathbb E Uw^2$ cuestan a lo sumo $1+n^{-.014}$ al omitir $U$, y $\mathbb E G Uw=\mathbb E dw-\mathbb E Uw=a-B/W_*+O(n^{-.138})$. El resto de $\mathbb E d(d-1)$ cuesta $O(n^{-.262})$ en la cota superior. Es correcto acotar por $B/W_*$ el coste lineal y por $1/W_*$ el cuadrático. La misma marca $m$ de (D4) da $y^2\le mR$ por Cauchy. Así la pérdida tras dividir el cuadrado de $G$ por $1+m$ es $O(W_*^{-1}+n^{-.014})$.

Si $s=1,d>H$ entonces $Hd\le d^2\le4G^2$. Para $s\ge2$ y $d\ge2$ se tiene $Hds\le2G^2+H^2s(s-1)$, y para $d\le1$ basta $H^2s(s-1)$. Esta última cantidad se puede dejar sin divisor $1+m$. Al sumar, $\mathbb E s(s-1)\le\sigma^2+O(n^{-.005})\ll\sigma^2$ porque $\sigma\asymp1/\log n$. Dividir por $Ha\sigma$ da exactamente el error de (D6). Permitir $s>1$ en el término retenido solo reduce ese error.

En (D7), con una cota positiva para (D4) se puede elegir $A$ grande y después $\eta$ pequeña, pues para $H=A(1+\rho/\sigma)$ el error se acota por $O(1/A+A(\sigma+\rho))$ y $\rho\ll M+n^{-.014}$. Eliminar $m>K$ cuesta a lo sumo $V/(na\sigma(1+K))$. Para el recíproco se conserva el factor $V/(na\sigma)=1+o(1)$ uniforme en $Z$ y basta la masa postulada. El mínimo no introduce una elección distinta de clases para cada conjunto de sitios.

Para (D8), $\mathbb E s(1+m)\ll\sigma$ por $rq=o(n)$ y la normalización de cada lista. Cauchy con $U\le\sqrt d$ da la cota inferior para todo $Z$. Para la superior se usa un minimizador de $R_S$. En $s=1$, al aplicar Cauchy con $U$ puede reemplazarse $(1+m)^{-2}$ por $(1+m)^{-1}$ y $d^2\le U+4G^2$. El coste de $s>1$ es $O(\sqrt\rho+\sigma)$ con $H=\max(1,\sqrt\rho/\sigma)$. Solo en la deducción de límites hace falta acotar $\rho/\sigma$ o pedir la condición de producto final de D.

## 2. Cotejo de los controles

El [bloque Lean](../d/lean.md) cubre cuatro pasos finitos. En `sync_bound`, $B$ del lema es $na^2$, $c=1/a$, $M$ del lema se toma $n\max(1,B)/W_*$ con el $B$ del informe, y un mismo error suficientemente grande de orden $n^{.986}$ cubre los tres redondeos. En `weighted_square`, $L=R/y$ si $y>0$ y cero en otro caso da $y\le Lm$ y $Ly\le R$. `discard_point` admite todas las posibilidades enteras fuera del recorte, incluido $s=0$. En `discard_sum` las tres funciones se aplican como $ds/(1+m)$, $G^2/(1+m)$ y $s(s-1)$, restringidas al complemento del conjunto retenido. Sus dos últimas sumas son menores o iguales a las sumas completas. El uso de minimizadores de lista corta que menciona la introducción de `lean.md` es un caso particular. Las mismas firmas sirven para los pesos armónicos de todas las opciones. El recuento por congruencias y los pasos asintóticos son escritos.

Reproduje [el verificador](../d/verificar_lean.py) con Lean 4.36.0, `leanchecker` y auditoría del tipo y de los axiomas. El registro reproduce byte por byte [la salida de D](../d/lean.log). Para [el control racional](../d/control.py), `python3 -B -I` y el mismo comando añadiendo `-O` dan código 0 y `CONTROL_OK [4, 11, 11] columnas, siete umbrales por longitud`. En ambos modos `--self-test` suprime el sumando uno en la talla efectiva de los pesos sin cambiar $W_*$, y da código 10 y `VIOLATION: normalización de los pesos`. Son ejemplos fuera de las franjas.

## 3. Contraste y voto

Leí [B](../b/informe.md) y [C](../c/informe.md) a efectos de decisión. Sus pruebas tienen revisión aparte. [A](informe.md) y [su apéndice](ponderacion.md) trasladan parte de la pregunta a perfiles de $T$ pero permiten que esos perfiles marquen los mismos sitios. B limita la masa de unas pocas direcciones elegidas. Falta la desigualdad contraria que obligaría a concentrarla en ellas. D identifica escalas relevantes y deja pendiente la masa en (D7). C permite el déficit pequeño manteniendo $P,T$ auténticas condicionalmente a $M\to0$ cuando se relaja $S$. No da un ejemplo del problema.

**Contraste cuantitativo entre A y C.** Escribo aquí $\epsilon=M+n^{-.014}$, $F=(d+t-1)_+/(a+b)$ de C y $f_{C'}=q\mathbb E[F1_{C'}]$ para una clase alternativa $C'$ de $q\in T$. Una sola alternativa listada cumple $f_{C'}\ge(.70-o(1))a/(a+b)$ por $F\ge G/(a+b)$ y la cuenta de $U$ del §1. B ha observado la misma separación. Para familias hay una precisión adicional. Para todo $\delta>0$ fijo,
$$
 \sum_{\substack{C'\ {\rm alternativa\ listada}\\ f_{C'}<.95-\delta}}
       \frac1q\ll_\delta\epsilon .
$$
En efecto, $\mathbb E(F-G/a)^2\ll\epsilon$ porque $(a+b)F=G+(t-1)_++U1_{t>0}$ y basta el primer cuadrado de [A, §1](informe.md). Si $Y$ suma las columnas de la fórmula y $\beta$ es su masa, $\mathbb E Y^2\ll\beta$ por el presupuesto y el resto chino. Como $\mathbb P(d>3)\ll\epsilon$, se tiene
$$
 \mathbb E UY\le .05a\beta+O(\sqrt{\epsilon\beta}),\qquad
 \mathbb E FY\ge .95\beta-O(\sqrt{\epsilon\beta}).
$$

Para la última desigualdad se usa $\mathbb E dY=a\beta+O(n^{-.138}\beta)$. Comparar con $(.95-\delta)\beta$ prueba la precisión. Por (C2), si la masa de alternativas listadas se separa de cero y $M\to0$, al usar $\delta=.01$ el relleno de C obliga salvo masa $o(1)$ a un exceso relativo $\ge .94(a+b)/(1-a-b)-o(1)$ en el cruce con cada $r$. Para clases genuinas se tiene a lo sumo $O(n^{-.0095})$ por el resto chino. Esto detecta ese relleno concreto. No exige que exista una alternativa listada ni excluye que otro relleno elimine el exceso.

**Voto por detener aquí esta campaña.** Para retomarla pediría una estimación que fuerce, en una supuesta sucesión de déficit nulo y $M\to0$, un exceso sobre alguna alternativa de orden mayor que $n^{-.0095}$ para cualquier reparto compatible, incluyendo el caso de listas unitarias. Otro umbral verificable sería la cota inferior de [B, §4](../b/informe.md) por una constante fija para la masa sin registro más la capturada por un número fijo de direcciones. Ninguna de las dos estimaciones está hoy disponible. Repetir el conteo con más direcciones o mejorar el corte de grados no las proporciona.

## 4. Versiones del dictamen

Base `b1f4166203d7b87a5892f7216102de7505311381` y reserva `dc17ed9bd2c6359a95402aeb44fd009b7e3e3409`. Huellas SHA-256.

~~~text
e8107e7c0e0d574cd90647a9f256e69e31acc7d09620a2db8b93ef863d70156b  d/informe.md
f42e7d1fc231ad4dedcc2a34c36df649a197834c2de6dd3d9a925c397e468839  d/control.py
a17310c97456041c3b94648aa08dcf19a0a9188789e66c0c57dd847ad7202d1c  d/lean.md
9b7f7a9a3a256d6995ced185526e439571d33a6af155bf8a11f4b4164d69e864  d/verificar_lean.py
67c87c2d84a1d02bb874ed593980e87c627d3dfeb7f411287a7404feed8c8557  d/lean.log
e736b710c1dff3cebdcd483fc2b90eebcf935ed35adda67b482fa0be01158031  bloque de Lean
55063c5ef016c355d82f784fe1e1a2bfa9a8fee0cd51e3a3246ea02ad56b6604  b/informe.md
189590b3d04f2e47ac66a596fec9e573910f4049c02c7f6526e9cf5338fba6c1  c/informe.md
3ec7a2bd424e61742d3f5062943ab5079d0f431acdd1268c2ee85ca16932fb07  a/informe.md
8ee79654e899f6ae056d475b1009e95868ab5caca30f3cbe7a60a1260337104e  a/ponderacion.md
~~~
