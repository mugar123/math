# B-237 · Revisión independiente del flujo y la posición de los saltos

Codex, `lectura_flujo`, 26–27 de diciembre de 2026 UTC. Dictamen sobre el [informe de `flujo_real`](../../packets/flujo_real/informe.md) y su [verificador](../../packets/flujo_real/verificar.py), leídos íntegramente. Las fórmulas numeradas entre paréntesis remiten a ese informe. Reserva `3986efe1e3b192be8a27cc13c8d157fb5ed03817ceabd44c91a31b6a6d333884`, base `aff5b9fe780c1fa3187d441fd9234e9664818eb8`, copia `9781dc5e95be6511a0d42cffa23e1083a9fa6b7c`, versiones 73/10/119.

**Dictamen favorable con los alcances siguientes.** Bajo pérdida por posición tendente a cero, el mínimo del flujo dirigido conjunto de [B-231 §7.1](../../packets/marca_alta/informe.md) en los cortes centrales es $3/16+o(1)$. La cota para ventanas elegidas al conocer la llegada también pasa la revisión. Para la detección en el ejemplo de un centro hay que conservar la condición de tamaño de las celdas que figura en §1 del autor. En §5.2 de este dictamen doy un contraejemplo a omitirla. La implicación desde (26) es válida. Su premisa queda abierta y la cota general de primer orden para el problema 688 sigue en $1/e$.

| Afirmación | Resultado de la lectura |
|---|---|
| (1)–(3), (6)–(13) | Válidas. El control vectorial se justifica sin usar (19c) de B-227. Se incluye el retorno al sitio inicial. |
| (4), (14)–(16) | Válidas con el máximo dentro de la esperanza. El coeficiente de la masa de los primos retirados es uno. |
| (5), (17) | Válidas para $b>u$ fijo, con celdas pequeñas en los primos del detector. Se puede tomar $a=b$. |
| (18), (19) | Válidas en todo el dominio fijo $1/3<u<v<1/2$. (19) recorta el grado local. El determinante conserva el orden requerido. |
| (20), (21) | Válidas con los márgenes y, en (21), la hipótesis de cola indicados. Se incluyen los exponentes frontera. |
| (22) y centros | Válida en probabilidad. El ejemplo de tres centros da exactamente $21/1937$ de flujo y $3/91$ de salida condicional. |
| (23) | Válida con los índices fijados antes de permutar. El argumento directo fija también las celdas. En §7 explico cómo permitir su elección posterior. |
| (24)–(26) | (24) y (25) válidas. (26) identifica una condición suficiente. En §8 cuantifico cuánto puede ganar una elección adaptativa sobre las mejores ventanas comunes. |

**Ensayo de refutación.** Busqué primero una pérdida al pasar de un único corte a un máximo distinto por llegada. Probé después la rama negativa del residuo de (13), la retirada de etiquetas en (16), las rectas excepcionales en (19) y las particiones más gruesas del ejemplo de un centro. El criterio de cierre fue reconstruir cada implicación necesaria sobre estas fuentes, aislar el primer fallo de cualquier extensión falsa y contrastarlo con una cuenta exacta o una sucesión explícita. Los añadidos de revisor se distinguen en §§5.2, 7 y 8. Este dictamen es una revisión de prueba escrita, sin ejecución de Lean ni cambio de estado.

## 1. Hipótesis, ley estacionaria y cortes

Se fijan $1/3<u<v<1/2$, $\omega=\min(3u-1,1-2v)$, $0<\theta\le\omega/1000$ y $0<\epsilon<\theta/2$. Sea $P$ el conjunto de primos $n^u<p\le n^v$. En $I=[1,n]\cap\mathbb Z$ se elige una clase con representante $a_p\in[1,p]$ por cada $p\in P$. En su fila el índice es $(x-a_p)/p$ y se toma su residuo $j_p$ módulo $p$. Una etiqueta $i=(p,J)$ usa una celda de una partición en a lo sumo $K_p=\lfloor n^{1-\theta}/p^2\rfloor$ intervalos cíclicos no vacíos. Escribo $I_i$ para la incidencia y $I_p$ para la de la fila. Las elecciones son arbitrarias, incluso las particiones después de las clases. El detector requiere $|J|\le Cp/K_p$ en sus filas con $C$ fijo. Las mallas con las $K_p$ celdas casi iguales lo cumplen.

Sean $D=\sum I_p$, $s=\sum1/p$, $s_0=\log(v/u)$, $w=\mathbb E(D-1)_+$ con $\mathbb E$ la media uniforme en $I$, $E=\{D\ge2\}$, $H\subseteq E$ arbitrario y $Z=\sum_H D^2\ge cn$ con $c>0$ fijo. Uso subíndices para subfamilias y $s_{a,b}$ para la masa de $(n^a,n^b]$. La uniformidad se refiere a las asignaciones, $H$ y los tests en los presupuestos declarados. Los márgenes fijos pueden intervenir en las constantes.

Por conteo en módulos $p$ y $pq$ para $p\ne q$,
$$
\mathbb ED=s+O(n^{v-1}),\qquad
\mathbb ED(D-1)=s^2-\sum_p p^{-2}+O(n^{2v-1}).
$$
El error de cada clase es a lo sumo uno. La estimación $\sum p^{-2}\le n^{-u}s$ basta. Para el valor de $s$ comprobé [B-231 §1.2](../../packets/marca_alta/informe.md). Los incrementos de $\sum_{p^j\le t}\log p$ en $(m,2m]$ están acotados por $\log\binom{2m}m$, luego la suma es $O(t)$. Quitar los suelos de las valoraciones de $\lfloor t\rfloor!$ cuesta $O(t)$. Los términos con $j\ge2$ cuestan también $O(t)$ por la convergencia de $\sum_{k\ge2}\log k/(k(k-1))$. Integrar $\log t$ y sumar por partes da $\sum_{p\le t}(\log p)/p=\log t+O(1)$ y $s=s_0+O(1/\log n)$. Esto comprueba (3), incluida $\mathbb ED^2=O(1)$.

Para $S_i=\sum_H DI_i$ se tiene $\sum_i S_i=Z$. Con $\mu(x)=1_H(x)D(x)^2/Z$ y elección uniforme de una etiqueta activa, $m_i=S_i/Z$. Condicionada a la etiqueta, la vuelta $Y$ es una segunda muestra independiente con la misma ley que $X$. Para $S_i>0$ uso $P_i$ para esa ley y $C$ para la ley conjunta de los extremos.
$$
 P_i(x)=\Pr(X=x\mid i)=1_H(x)D(x)I_i(x)/S_i,\qquad
 C(x,y)=\sum_{S_i>0}m_i P_i(x)P_i(y).
$$
Así $C$ es simétrica, tiene ambas marginales $\mu$ y admite $x=y$. Para $\mu(y)>0$, $P_y(x)=\Pr(X=x\mid Y=y)$ es el promedio de $P_i(x)$ sobre las $D(y)$ etiquetas activas en $y$. En particular la vuelta por una etiqueta pondera por $D$, y la referencia $\alpha_i=|J|/(s p^2)$ solo sirve para centrar. Las etiquetas nulas no intervienen al condicionar y se puede tomar $a_i'=0$ para ellas en el cálculo del flujo.

Dado $U\subset H$, $z=\mu(U)$ y $a_i'=P_i(U)$, el flujo es
$$
 F(U)=\sum_i m_i a_i'(1-a_i')=z(1-z)-\operatorname{Var}_m(a').
$$
Además $\mathbb E_\mu 1_U D^{-1}\sum I_i a_i'=\sum_i m_i(a_i')^2$. Restar cualquier constante en el segundo factor de la covarianza conserva por tanto la varianza. Aplicando (6) del §2 en $H$ con $f_i=a_i'$ y centro $\bar f=\sum\alpha_i f_i$, la media cuadrática de $D^{-1}\sum I_i f_i-\bar f$ bajo $\mu$ cuesta $O(n\rho/Z)$, donde $\rho=w+n^{-\theta+\epsilon}$. Cauchy da (2), incluso con factor $\sqrt{z(1-z)}$ en el error. El cálculo incluye $z=0,1$. Solo para $z>0$ es $F(U)/z$ la probabilidad condicional de salir. La tabla inicial del autor muestra por qué no basta la masa retenida. Si las cuatro casillas sitio–etiqueta pesan $1/4$ cada una y solo se conservan las dos de la diagonal, tras normalizar $z=1/2$ y $a_i'\in\{0,1\}$ para el corte entre los dos tipos de sitio. La varianza es $1/4$ y el flujo cero. Es una cuenta de probabilidades sin progresiones.

Eventualmente $w>0$ por el segundo factorial. Si $w\to0$, para $T=\max(12,\lceil s_0^2/(2w)\rceil)$ el complemento de $H_T=\{D\ge T\}$ cuesta a lo sumo $(T-1)w\le s_0^2/2$ en ese factorial para $n$ grande. Así $Z/n\ge s_0^2/2-o(1)$ y $\max_x\mu(x)\le n^{2v}/Z=o(1)$. El primer prefijo que alcance $1/4$ tiene masa $1/4+o(1)$. Por (1)–(2) el mínimo entre $1/4\le z\le3/4$ vale $3/16+o(1)$ aun restringido a prefijos. En la mitad se obtiene $1/4+o(1)$. El supuesto $F(U)\le1/16$ en un corte central requeriría varianza al menos $1/8$ y, con $Z\ge cn$, pérdida $w\gg1$ para $n$ grande. Se recupera el diagnóstico de la [lectura de B-231 §7](../lectura_marcas/informe.md).

## 2. Reconstrucción de (6) sin la estimación de B-227

Comparé la estrategia con [B-227 §§4.1, 5.1, 6 y 6.3](../../packets/energia_espectral/informe.md) y [su alcance](../../packets/energia_espectral/alcance.md). El coste $n^{-\theta+\epsilon}$ y la cuenta de los denominadores se justifican aquí directamente. No se necesita transferir (19c) a parámetros nuevos.

### 2.1. Constantes, clases centradas y bordes

Para vectores $c_p$ de norma acotada con $\sum c_p/p=0$, la media de $1_E\|\sum I_pc_p\|^2$ tiene diagonal $O(w)$ por $1_ED\le2(D-1)_+$. La parte cruzada es la misma que en $I$, luego es $-\sum\|c_p\|^2/p^2+O(n^{2v-1})$. Así sale (8), con la diagonal omitida de signo favorable. Para vectores $f_i$ de norma a lo sumo uno tomo $b_p$ su media en los $p$ residuos y $c_p=b_p-\bar f$.

La estimación lineal (9) coincide con [B-152 (4)](../../packets/estructura_filas/informe.md). Para un tramo de $N$ índices y una frecuencia común se abren las clases centradas de $Q_0<q\le2Q_0$ en caracteres no triviales de módulo $q$. Sus frecuencias tienen separación circular $\ge1/(4Q_0^2)$. El término más cercano cuesta $\le N/Q_0$ y el resto $O(Q_0\log(2n))$ al sumar la progresión geométrica por orden de distancia, incluido el peso $1/q$. La suma diádica cuesta $O((Nn^{-u}+Q)\log(2n))$ si $n^u<q\le Q$. La fila de $p$ impone una clase por $q\ne p$ y admite su propia frecuencia común.

Escribo $M_p=n/p^2$, $T_p=\lfloor M_p\rfloor$. Tanto $M_p$ como $p/M_p$ son $\ge n^\omega$. Sea $f_p(j)$ el vector de la etiqueta de ese residuo. Uso $e(x)=\exp(2\pi\mathrm i x)$, $\widehat f_p(h)=p^{-1}\sum_j f_p(j)e(-hj/p)$ y el núcleo de Fejér $\Phi_l(t)=l^{-1}|\sum_{k=0}^{l-1}e(kt)|^2$. Para $2T_p<p$, válido eventualmente, $\Phi_{T_p}$ tiene media uno en la malla. Su convolución $\psi_p$ conserva $b_p$ y la cota de norma. Para $1\le J\le p/2$, el promedio de $\|f_p(j+l)-f_p(j)\|^2$ en $j$ y $1\le l\le\lceil p/J\rceil$ es $O(K_p/J)$ por los cortes de la malla. Cada frecuencia $|h|\ge J$ tiene peso al menos uno en Parseval, ya que el módulo de la media de sus fases es a lo sumo $1/2$. Luego la energía de esa cola es $O(K_p/J)$. Con $c_{ph}=(1-|h|/T_p)_+\widehat f_p(h)$ y $\eta_{ph}=n^{-\theta}+|h|/M_p$, las bandas diádicas dan
$$
 \sum_{h\ne0}\eta_{ph}\|c_{ph}\|^2+
 \frac1p\sum_j\|f_p(j)-\psi_p(j)\|^2
 \ll n^{-\theta}+(K_p/T_p)\log(2n).
$$
El segundo sumando usa el multiplicador $\min(1,|h|/T_p)^2$. Se obtiene (10) con normas euclídeas en todo el cálculo.

Para un bloque $S$ de anchura $\xi=\epsilon/20$ como máximo en exponentes, $g_p=\|f_p-\psi_p\|^2$ tiene variación cíclica $\le16K_p$. La suma de módulos de sus coeficientes es $O(K_p\log(2n))$ tomando una diferencia. En la fila de $p$ hay $n/p+O(1)$ índices y a lo sumo $M_p+1$ por residuo. Para el propio primo y las medias de los compañeros sirve (10). Para las clases centradas aplico (9) con $Q=p n^\xi$ y obtengo
$$
 p\,\mathbb E I_p D_Sg_p
 \ll n^{-\theta}\log(2n)
   +(n^{-u}+p^2 n^{-1+\xi})K_p\log^2(2n)
 \ll n^{-\theta+2\xi},
$$
pues $M_p n^{-u}\le n^{-\omega}$. La media del cuadrado del error vectorial del bloque está acotada por la suma sobre $p$ de estas cotas divididas por $p$, por Cauchy puntual. El número de bloques es fijo.

### 2.2. La parte fraccionaria y el recuento (11)

Con $h,k$ enteros y $\|\cdot\|_{\mathbb T}$ la distancia al entero más próximo, fijados $p$, $0<|h|<T_p$, $n^{-\theta}\le\sigma\le1$, $1\le l\le2n^\theta$, pongo $M=M_p$,
$$
 L=\lceil 8\sigma M n^{3\xi}\rceil,\quad
 \delta=l n^{2\xi}/M,\quad A=\lfloor1/(2\delta)\rfloor .
$$
Si $p n^{-\xi}\le q\le p n^\xi$, $|k|\le 2\sigma n/q^2$ y $\|h q/p-k p/q\|_{\mathbb T}\le l p q/n$, tomo el entero más cercano $m$. Entonces $|m-\lfloor h q/p\rfloor|\le1+2\sigma M n^{3\xi}+l n^\xi/M\le L/2$. Multiplicando el error por $q/p$ queda $|h(q/p)^2-mq/p-k|\le\delta<1/2$. Cada $(q,m)$ permite a lo sumo un $k$. El peso triangular en $m$ vale al menos $1/2$ y $\Phi_A$ del último argumento antes de restar $k$ vale al menos $4A/\pi^2$.

Solo tras esa mayoración positiva se extiende a $q=bp+t$ con $0\le b\le\lfloor n^\xi\rfloor$ y $0\le t<p$, incluido $q=0$. Al escribir $m=\lfloor hq/p\rfloor+j$, el modo cero de $\Phi_A$ cuesta $O(pL/A)$ por $b$. Para $1\le a<A$, escribo $S_a$ para la suma en $t$ de los términos que quedan tras sumar en $j$.
$$
 S_a=\sum_{t=0}^{p-1}\Phi_L(aq/p)\,e((aq/p)\{hq/p\}),\qquad q=bp+t.
$$
Los modos negativos son conjugados. Aquí se necesita que el centro del peso triangular sea entero, también para $h<0$.

Se cumple $n^{0{,}9\omega}\le A,L<p$ para $n$ grande, por $M,p/M\ge n^\omega$ y $\xi<\theta/40$. El representante centrado $z$ de $at\bmod p$ recorre toda la malla. Sea $at=rp+z$. Al multiplicar $\{hq/p\}$ por el factor entero $ab+r$ de la descomposición $aq/p=ab+r+z/p$ se pueden quitar las llaves módulo uno. Sustituir $t/p=r/a+z/(ap)$ da
$$
 (aq/p)\{hq/p\}\equiv
 h r^2/a+h(z/p)(b+r/a)+(z/p)\{hq/p\}\pmod1 .
$$
Para $z<0$ el entero $ab+r$ es el techo de $aq/p$. Denoto por $\bar p$ el inverso de $p$ módulo $a$ cuando $a>1$. En concreto $r\equiv-\bar p z\bmod a$ con $0\le r<a$ si $z\ge0$ y $1\le r\le a$ si $z<0$. Para $a=1$ se usa $\bar p=0$ y las dos ramas dan $r=0,1$. El primer término es $h\bar p^2 z^2/a$ módulo uno. El segundo sí necesita la elección de representante.

Con $Z_0=\lfloor p n^{4\theta}/L\rfloor$ también $n^{0{,}9\omega}\le Z_0<p/2$. La masa total del peso en $z$ es $p$ y la cola fuera de $|z|\le Z_0$ cuesta $O(p^2/(LZ_0))=O(p n^{-4\theta})$. En la parte central, $|z|/p\ll n^{-4\theta}$ y $|h z|/p\ll n^{5\theta}$. Se quita el último término de la fase y se redondea $r/a$ a una malla de paso $\le n^{-10\theta}$ a coste conjunto $O(p n^{-4\theta})$. Para cada signo las preimágenes de los tramos son intervalos cíclicos en $-\bar p z\bmod a$, incluso para el último extremo. Abrirlos cuesta $O(\log(2a))$ por tramo y solo cambia el término lineal. La variación de $\Phi_L(z/p)$ en la zona es $O(L^2Z_0/p)=O(L n^{4\theta})$. Si $\mathcal B(a)$ es el máximo del módulo de la suma de $e(h\bar p^2z^2/a+\beta z)$ sobre todo subintervalo entero de esa zona y toda $\beta$ real, la sumación parcial da
$$
 |S_a|\ll p n^{-4\theta}+L n^{14\theta}\log(2n)\mathcal B(a).
$$

Al cuadrar y agrupar por $d=1,\ldots,2Z_0$, aparte de $O(Z_0)$ queda una suma de $O(\min(Z_0,\|2dh\bar p^2/a\|_{\mathbb T}^{-1}))$. Si la distancia es $\le t\le1/2$ hay $|j|\le At$ con $a\mid 2dh-p^2j$. El entero es distinto de cero aun para $j=0$, pues $0<|2dh|\ll p n^{5\theta}<p^2$. De tamaño $O(n^3)$, tiene $O_\nu(n^\nu)$ divisores para todo $\nu>0$ por la cota elemental del producto de exponentes más uno. El número de denominadores posibles es por tanto $O_\nu(n^\nu(1+At))$. Con el primer tramo hasta $1/Z_0$, incluidos los ceros exactos, y duplicaciones, la suma de los mínimos por $d$ cuesta $O_\nu(n^{\nu/2}(Z_0+A\log(2Z_0)))$ ajustando el exponente en la cota de divisores. Se obtiene
$$
 A^{-1}\sum_{a=1}^{A-1}\mathcal B(a)^2
 \ll_\nu n^\nu(Z_0+Z_0^2/A).
$$
Basta $\nu=\omega/5$ tras absorber logaritmos. La media de $\mathcal B$ es $O(Z_0 n^{-\omega/3})$. Como $18\theta-\omega/3<-4\theta$, los modos no nulos cuestan $O(p n^{-4\theta})$ por $b$ después de dividir por $A$. Al sumar también los modos cero se paga $O(p n^\xi(L/A+n^{-4\theta}))\ll p l\sigma n^{6\xi}$, que es (11).

### 2.3. Volver de las frecuencias a (6) y (7)

La ventana de §3.3 del autor usa $R=n^{-1+\theta}$ y la convolución de $[1-\lceil1/R\rceil,n+\lceil1/R\rceil]$ con los coeficientes $V(t)$ de $(1-\|\beta\|_{\mathbb T}/R)_+$. Integrando se obtiene $V(t)=R(\sin(\pi Rt)/(\pi Rt))^2$ con $V(0)=R$. Son no negativos, suman uno por convergencia absoluta y la masa de $|t|\le1/(2R)$ está separada de cero. Así $0\le W\le1$ y $W\gg1$ en $I$. En el exterior el coste por fila es
$$
 \sum_{x\notin I}W(x)I_p(x)
 \ll 1+\frac1p\sum_t V(t)\min(n,\lceil1/R\rceil+|t|)
 \ll 1+\frac{\log(2n)}{Rp}.
$$
Para $p\ne q$ la fase antes de abrir la clase común tiene frecuencia $h/p^2-k/q^2$. Hay a lo sumo una traslación por múltiplos de $1/(pq)$ en el soporte, pues $2Rpq<1$. Con $r=n\|h q/p-k p/q\|_{\mathbb T}/(pq)$, la suma geométrica da la cota $O(L_{ph,qk}/(pq))$ para la media ponderada, donde $L_{ph,qk}=1_{r\le n^\theta}/(1+r)$.

Agrupo por duplicaciones en $r$ desde uno y en $|k|/M_q$ desde $n^{-\theta}$. Cada rectángulo de extremos $l,\sigma$ cuesta $O(1/(l\sigma))$ por candidato en $L_{ph,qk}/\eta_{qk}$. Por (11) resulta $\sum_{q\ne p,k} L_{ph,qk}/\eta_{qk}\ll p n^{6\xi}\log^2(2n)$ en el bloque. Aplicar $2ab\le t a^2+b^2/t$ con $t=q\eta_{ph}/(p\eta_{qk})$ y simetría deja
$$
 \ll n^{6\xi}\log^2(2n)\sum_{p,h}\frac{\eta_{ph}}p\|c_{ph}\|^2
 \ll n^{-\theta+6\xi}\log^3(2n).
$$
La diagonal en $E$ cuesta $O(w)$ y dentro de $I\setminus E$ la parte cruzada se anula. Al retirar el exterior basta acotar el negativo de la parte cruzada por la diagonal, gracias a la no negatividad del cuadrado completo. El coste tras sumar y dividir por $n$ es $O(n^{-\theta}\log(2n)+n^{v-1})$.

Se reúnen los bloques con Cauchy, el error de alisado y las constantes de §2.1. Como $6\xi<\epsilon$, queda
$$
 \mathbb E1_E\left\|\sum_i I_i(f_i-\bar f)\right\|^2\ll \rho .
$$
En particular el coste es independiente de la dimensión. Restringir a $H$ y multiplicar por $n/Z$ da la primera cota de (7). Con $f_i=\operatorname{sgn}(m_i-\alpha_i)$ el valor medio centrado es exactamente $\sum_i|m_i-\alpha_i|$, luego Cauchy da la segunda.

## 3. La ley adaptativa (4)

Aquí la cantidad es
$$
 \mathcal D(B)=\sum_y\mu(y)\max_{A\in\mathcal A_B}|P_y(A)-\mu(A)|,
$$
con $B\ge1$ entero y $\mathcal A_B$ las uniones de hasta $B$ intervalos de enteros en $I$, incluido el vacío. Para medidas en un conjunto finito uso $\operatorname{TV}(P,Q)=\tfrac12\sum|P-Q|$. Intercambiar la suma y el máximo cambia la respuesta en los seis perfiles cortos de §9. En particular (2) por sí sola no comprueba (4). Para una partición fija en hasta $B$ intervalos, la variación total entre la ley de la parte de $X$ junto con $Y$ y el producto de sus marginales es la media en $y$ de las distancias por partes. Cada distancia se alcanza uniendo las partes donde $P_y$ supera a $\mu$. Por ello la variación total es $\le\mathcal D(B)$. Con las partes unitarias y $B=n$ se obtiene exactamente $\operatorname{TV}(C,\mu\otimes\mu)$, pues se admiten todos los subconjuntos.

### 3.1. Compañeros en ventanas cortas

Tomo $Q=(n^u,n^{u+\lambda}]\cap\mathbb P$, $0<\lambda\le\min((v-u)/2,\theta/16)$ fija. La masa $s_Q$ queda separada de cero. En los índices de $p$ los compañeros de $Q\setminus\{p\}$ forman una suma $A_p(t)$ de indicadores de las clases $t\equiv(a_q-a_p)p^{-1}\bmod q$, con media de referencia $S_p=s_{Q\setminus\{p\}}$. Se extienden a todo $t\in\mathbb Z$. Sean $N=n/p$, $d=\lfloor p^3 n^{-1+\theta/2}\rfloor$, de modo que $n^\omega\ll d=o(p)$ y $p<N$.

El promedio móvil de $A_p(t+j)$ para $0\le j<d$, centrado en $S_p$, tiene energía de coeficientes $\ll1/d$. Para cada $q$ hay exactamente $r=d\bmod q$ comienzos con un acierto adicional entre los $q$ posibles. Su varianza es $r(q-r)/(q^2d^2)\le1/(qd)$, incluso si $q\mid d$ o $d>q$. Las frecuencias no nulas son distintas, con separación circular $\ge n^{-2(u+\lambda)}$. Al expandir el cuadrado en un tramo de longitud $\le3N$, sumar las progresiones por distancias y repartir cada producto entre dos cuadrados, la media con divisor $N$ cuesta
$$
 \ll\frac1d+\frac{n^{2(u+\lambda)}\log(2n)}{Nd}
 \ll n^{-3\theta/8}\log(2n).
$$
Se usó $Nd\gg p^2 n^{\theta/2}$ y $2\lambda\le\theta/8$. La raíz se absorbe en $O(n^{-\theta/6})$.

Para $g$ real, $|g|\le1$, de soporte en los índices de la fila, el mínimo y el máximo de $g(t+j)$ en la misma ventana acotan por abajo y arriba la suma original contra $A_p$ al integrarlos contra el promedio móvil. En efecto se compara cada $g(t+j)A_p(t+j)$ usando $A_p\ge0$ y luego se traslada. Esto vale para signos cambiantes y en los extremos por la prolongación por cero de $g$. Cada envolvente tiene soporte de longitud a lo sumo $3N$ y difiere de $g$ en norma uno a lo sumo $d V(g)$ por telescopado, con $V(g)=\sum_t|g(t+1)-g(t)|$. Cauchy da (14) en la forma
$$
 N^{-1}\left|\sum_t g(t)(A_p(t)-S_p)\right|
 \ll n^{-\theta/6}+d V(g)/N.
$$

### 3.2. Dominar las piezas y pagar una vez el descarte

Sea una partición de posición en $k\le20 n^{1-2a+2\theta}$ intervalos $J_b'$ de longitud relativa $\ell_b$, con $u\le a\le v$. Escribo $P_{ib}=\Pr(i,X\in J_b')$. En $1_H DI_i/Z$ reemplazo $D$ por $c_Q D_Q$ con $c_Q=s/s_Q$. Por (8) y Cauchy el coste total sobre las piezas es
$$
 \le Z^{-1}\sum_H D|D-c_Q D_Q|\ll\sqrt{w+n^{2v-1}} .
$$
En las filas $p\in Q$, retirar la incidencia propia cuesta a lo sumo $c_Q\sum_H D/Z=O(w)$. El peso restante es no negativo y se puede extender de $H$ a la fila completa. Adelantar esta extensión a la sustitución del grado perdería el control de la diagonal en (8).

Por cada $p\le n^a$ elijo como $g$ el signo de la suma de $A_p-S_p$ en la pieza que ocupa cada índice. Cambia en los bordes de posición y en las repeticiones de las celdas, con
$$
 V(g)\ll K_p(M_p+1)+k+1,\qquad
 dV(g)/N\ll n^{-\theta/2}+n^{2a-1+5\theta/2}\ll n^{-\theta/2}.
$$
Así (14) paga la suma de errores absolutos, con pesos $1/p$ al agregar las filas. Cada residuo de $j_p$ fija una clase módulo $p^2$, por lo que la pieza contiene a lo sumo $|J|(|J_b'|/p^2+1)$ incidencias. Con $Z\ge cn$ queda (15) en la forma
$$
 \sum_{i:\,p\le n^a}\sum_b
       \big(P_{ib}-C_0\alpha_i(\ell_b+p^2/n)\big)_+
 \ll \sqrt w+n^{-\theta/6}.
$$
Solo hace falta esta dominación. Incluye las piezas con un solo entero.

Las etiquetas de $p>n^a$ pesan $s_{a,v}/s+O(\sqrt\rho)$ por (7). Entre las otras se descartan las de $2m_i<\alpha_i$, de masa total $\le\sum_i|m_i-\alpha_i|$. Pongo $v_{ib}=0$ en ambos descartes y, en el resto,
$$
 v_{ib}=\min\{P_{ib}/m_i,\ 2 C_0(\ell_b+n^{2a-1})\}.
$$
Puesto que $2m_i\ge\alpha_i$, el recorte adicional tiene coste a lo sumo el lado izquierdo de la última cota. Para cada $y$ queda una submedida $Q_y$ en las partes, el promedio de los $v_i$ activos. La diferencia $R_y$ con la ley original es no negativa. Con $\bar R=\mathbb E_\mu R_Y$ el coste de esa diferencia en la distancia a la marginal satisface
$$
 \tfrac12\mathbb E_\mu\|R_Y-\bar R\|_1
 \le\tfrac12(\mathbb E_\mu\|R_Y\|_1+\|\bar R\|_1)
 =\mathbb E_\mu\|R_Y\|_1 .
$$
De ahí el coeficiente uno para la masa retirada, sin renormalizar.

La norma al cuadrado de $(v_{ib}/\sqrt{\ell_b+1/k})_b$ es $\le2C_0(1+kn^{2a-1})$ porque $\sum v_{ib}\le1$. Divido el vector por $\sqrt{2C_0(1+kn^{2a-1})}$ y aplico (7). El centro óptimo para el cuadrado es la media en $y$. Con $\sum_b(\ell_b+1/k)=2$, Cauchy transforma el coste en variación total en $O(\sqrt{\rho(1+kn^{2a-1})})$. Para la ley por partes $\nu_y(b)=P_y(J_b')$ y su marginal $\nu(b)=\mu(J_b')$ se obtiene (16), incluso con intervalos elegidos tras ver las clases.
$$
 \mathbb E_\mu\operatorname{TV}(\nu_Y,\nu)
 \le s_{a,v}/s+O\!\left(n^{-\theta/6}+\sqrt{\rho(1+kn^{2a-1})}\right).
$$

### 3.3. Pasar de la partición común a consultas diferentes

Para $\eta=(\rho B n^{2a-1})^{1/3}\ge1$ basta la cota trivial. En otro caso tomo $K=\lceil B/\eta\rceil$. Aíslo los átomos de masa $>1/K$ y acumulo las demás posiciones por orden hasta antes de exceder $1/K$. Cada par de bloques contiguos en un mismo tramo ordinario supera esa masa. Emparejarlos deja a lo sumo $2K$ bloques emparejados, un sobrante por tramo y a lo sumo $K$ átomos aislados. Así $k\le4K+1$. Como $B/\eta=\eta^2 n^{1-2a}/\rho\le n^{1-2a+\theta}$ se cumple el presupuesto de (15) y $\rho k n^{2a-1}\le9\eta^2$.

Para cada $A\in\mathcal A_B$ se usan dos uniones de bloques, interior y exterior. Difieren en a lo sumo $2B$ bloques ordinarios. Un átomo aislado siempre se decide exactamente. Para ambos signos de la discrepancia se paga la variación total de la partición más la **masa marginal** de esos bordes, $\le2B/K$. La condicional puede cargar un borde entero. La cota es simultánea en $A$, así que primero se maximiza para cada llegada. Al promediar,
$$
 \mathcal D(B)\le s_{a,v}/s+
 O\!\left(\sqrt\rho+n^{-\theta/6}+(\rho B n^{2a-1})^{1/3}\right).
$$
Con $a=v$ se alcanza $B\le n^{1-2v}$ para $w\to0$. Si $B=n^{1-2v+o(1)}$, se toma primero $a<v$ fijo y luego $a\uparrow v$. El término $n^{o(1)}$ no se multiplica sin control por una pérdida de tasa desconocida.

## 4. Detector y masa independiente

Fijo $u\le a\le b\le v$ con $b>u$ fijo y $L\ge1$. Para una llegada $y$ con $D(y)\le L$, por cada etiqueta activa en $n^a<p\le n^b$ se toman los $x$ con $\operatorname{dist}(x-y,p^2\mathbb Z)\le p(|J|-1)$. Fuera de ese recorte de llegada se toma el vacío. Levantar los dos residuos al mismo intervalo entero que representa la celda, incluso al atravesar cero, da $x-y=p(hp+r)$ con $|r|\le|J|-1$. Hay a lo sumo $n/p^2+4$ componentes por tira, así que $B\ge6L n^{1-2a}$ basta. El acierto medio es al menos
$$
 \mathbb E_\mu 1_{\{D\le L\}}D_{a,b}/D
 \ge (s_{a,b}/s)\,\mu(D\le L)-O(\sqrt{w+n^{2v-1}}),
$$
por (8) con coeficientes $1_{(n^a,n^b]}(p)-s_{a,b}/s$. No se divide por $s_{a,b}$.

Para acotar la masa de una elección independiente, sea $D'=D_{u,b}$. En $\mathbb E(D')^2 e(\alpha x)$ la parte de parejas ordenadas se estima sustituyendo cada compañero por $1/q$ dentro de la fila de $p$, frecuencia $p\alpha$. Según (9) el coste total es
$$
 \ll n^{-1}\sum_{p\le n^b,\ p\in P}
       ((n/p+1)n^{-u}+n^b)\log(2n)
 \ll n^{2b-1}\log(2n).
$$
La segunda sustitución usa peso $s_{u,b}-1/p$ acotado y la diagonal peso uno en el intervalo entero. Se recupera [B-152 (9)](../../packets/estructura_filas/informe.md), con término principal $(s_{u,b}+s_{u,b}^2-\sum_{p\in P,\ p\le n^b}p^{-2})\mathbb E e(\alpha x)$. El margen $u+2b>1$ absorbe $n^{-u}$. Así queda (17).

Una tira es un intervalo cíclico módulo $p^2$, o todo el período. La suma de módulos de sus coeficientes de Fourier es $O(\log(2n))$ por suma geométrica. Su proporción en $I$ es $O(|J|/p+p^2/n)=O(n^{2b-1+\theta})$ bajo la condición de tamaño. El error de (17) tras abrir la tira se absorbe por $\log^2(2n)=O(n^\theta)$. Por tanto la suma sobre las tiras de la media de $(D')^2$ en ellas, sin renormalizar, cuesta $O(L n^{2b-1+\theta})$. Con $c'=s/s_{u,b}$, acotado para $b>u$ fijo, aplico
$$
 1_HD^2\le2(c'D')^2+2\,1_E(D-c'D')^2.
$$
El segundo sumando se cobra por (8) una vez en la unión de las tiras. Dividir por $Z/n$ y descontar la masa independiente prueba (5) para $B\ge6L n^{1-2a}$.
$$
 \mathcal D(B)\ge (s_{a,b}/s)\,\mu(D\le L)
 -O_b\!\left(\sqrt{w+n^{2v-1}}+L n^{2b-1+\theta}\right).
$$
Si $a=b$ o $L<2$ el término principal se anula. Los casos con $b$ acercándose a $u$ sin margen fijo no reciben esta uniformidad.

## 5. Contrastes en primos verdaderos

### 5.1. Centros y recortes

Si todas las clases pasan por $y_0\in I$, el grado fuera del centro es a lo sumo dos porque tres primos de la banda tienen producto $>n$. El centro aporta $o(n)$ a la suma de cuadrados, de modo que (3) da $w\to s_0^2/2$ y eventualmente $H_T=\{y_0\}$, con $Z=o(n)$. Para $H=E$ en cambio $Z/n\to2s_0^2$. Con el tamaño de celda de §1 el detector de §4 con $L=2$ y toda la banda recupera cada paso salvo a lo sumo la masa del centro como llegada. En (17) se toma $D'=D$ directamente, así que la masa independiente de las dos tiras es $o(1)$ aun con $w$ de límite positivo. Se confirma $\mathcal D(\lceil12n^{1-2u}\rceil)\to1$ bajo esa condición de celdas.

Para $n=2^{20}$, $u=3/8$, $v=7/16$ hay 40 primos, empezando por 191 y 193. Los centros $1,1+191^2,1+193^2$ llevan 12, 13 y 15 filas propias, respectivamente. El segundo y el tercero reciben además la fila del primo de su cuadrado. Su diferencia $768$ solo tiene factores 2 y 3. En los demás sitios hay a lo sumo seis aciertos. El recuento da $w=591/65536$, con $24w>1/36>\log^2(7/6)$, por lo que $T=12$ y quedan exactamente esos tres sitios. Cada pareja que incluye al primer centro comparte una fila y en esa fila ambos centros tienen el mismo residuo del índice. Con $Z=12^2+14^2+16^2=596$ el segundo tiene masa $49/149$ y su único cruce saliente vale
$$
 \frac{14\cdot12}{596(14+12)}=\frac{21}{1937}<\frac1{16}.
$$
Dividir por la masa da $3/91$. Se tiene $Z/n<1/147<\log^2(7/6)/3$, así que el tamaño finito ilustra el peligro de dar por cumplida la cota eventual de masa.

### 5.2. Límite del ejemplo de un centro, aportación del revisor

Si se leyera el ejemplo de un centro como válido para **cualquier** partición de a lo sumo $K_p$ celdas, la conclusión de detección sería falsa. Tomo $u=0{,}368$, $v=0{,}3685$, centro $1$, $H=E$ y una única celda por primo. Para todo $B=O(n^{1-2u})$ se cumple $\mathcal D(B)=o(1)$.

En la fila de $p$ los sitios son $1+pt$ para $0\le t\le N=\lfloor(n-1)/p\rfloor$. Para $1\le t\le N$ sea $A_p(t)=\sum_{q\in P\setminus\{p\}}1_{q\mid t}$. Allí $A_p\le1$ por $3u>1$ y $1_ED=2 A_p$. Ahora se puede repetir §3.1 con **todos** los compañeros y longitud móvil $d=\lfloor n^{1/5}\rfloor$, manteniendo la extensión de las clases a todos los índices. Para cualquier unión $A$ de hasta $B$ intervalos de $I$ uso $g(t)=1_A(1+pt)1_{[1,N]}(t)$, de variación $\le2B$. El mismo cálculo por separación y envolventes da
$$
 \frac1N\left|\sum_t g(t)(A_p(t)-s+1/p)\right|
 \ll \sqrt{\frac{1+n^{2v}\log(2n)/N}{d}}+\frac{Bd}N=o(1)
$$
uniformemente en $A,p$. Los márgenes son $3v-1<1/5<2u-v$. También $N^{-1}\sum g=\ell(A)+O((B+1)/N)$ con $\ell(A)=|A|/n$. El átomo $t=0$ pesa $|P|=o(N)$ antes de normalizar. Al tomar $A=I$ se obtiene $S_i=2(s-1/p)N+o(N)$ para la única etiqueta de $p$. Por tanto $\sup_{p,A}|P_i(A)-\ell(A)|=o(1)$. Tanto $P_y$ como $\mu$ son mezclas de estas leyes y resulta la afirmación.

El contraejemplo afecta a la ampliación sin la condición global de tamaño de §1 del autor. Usa $w\to s_0^2/2>0$. No se construye así una asignación de pérdida tendente a cero.

### 5.3. Asignaciones independientes y (22)

Al sortear una sola clase uniforme por primo, para cada posición los aciertos son Bernoulli independientes de medias $1/p$. La probabilidad de cualquier grado fijo converge a la de $\operatorname{Pois}(s_0)$ sacando el factor $\prod(1-1/p)$ y acotando repeticiones por $O_j(\sum p^{-2})$. El tercer momento queda acotado por expansión factorial. El valor esperado de $w$ es $s-1+\prod(1-1/p)$ y al revelar las clases sucesivamente su varianza es $\le\sum_p(2/p+2/n)^2\ll n^{-u}$ por ortogonalidad de los incrementos de esperanza condicional. El límite $w_0=s_0-1+e^{-s_0}$ es $\ge e^{-s_0}s_0^2/2$. Como $e^{s_0}=v/u<3/2$, el umbral es 12 con probabilidad tendente a uno.

Trabajo primero con umbral fijo 12 y $g(d)=d1_{d\ge12}$. Fijada la clase de $p$, en su fila la media de $g(D)$ es $\gamma+o(1)$ con $\gamma=\mathbf E g(1+\operatorname{Pois}(s_0))>0$, uniformemente por el cálculo de las probabilidades bajas y la media total. Para $x\ne y$ de esa fila independizo, de uno en uno, los pares de indicadores de los demás primos conservando las marginales. Condicionando en los otros pares, la diferencia en la esperanza del producto es
$$
 (1_{q\mid x-y}/q-1/q^2)\,\Delta g(d_x)\Delta g(d_y),
$$
con $d_x,d_y$ los grados sin $q$. Cada incremento es a lo sumo 12, también en el salto desde 11. Hay a lo sumo dos divisores primos de la banda en $x-y$. Así la covarianza condicional es $O(n^{-u})$ en módulo. La diagonal se controla con el segundo momento.

Para una pieza de $m$ posiciones determinada solo por la clase de $p$, la varianza es $O(m+n^{-u}m^2)$. El error absoluto esperado respecto a $\gamma m$ es $O(\sqrt m)+o(m)$ uniformemente, con error cero si la pieza es vacía. En $J$ piezas de tamaño total $O(n)$ el coste agregado dividido por $n$ es $O(\sqrt{J/n})+o(1)$. Este argumento no requiere independencia entre filas medidas.

* Cortando las filas por $k$ intervalos de posición fijos, $J\le k n^v$. Si $k n^v=o(n)$ los redondeos y el error anterior se anulan. Como $\sum I_p g(D)=Dg(D)$, se obtiene $Z/n\to s_0\gamma>0$, la marginal por intervalos se aproxima a las longitudes y la masa de las etiquetas con $p>n^a$ es $s_{a,v}/s+o(1)$, todo en probabilidad. En el suceso excepcional $Z=0$ se puede definir la ventaja como cero para expresar la convergencia.
* En las filas de $p\le n^a$ se separan primero los residuos individuales del índice. Entonces $J\le k n^{2a}$ y cada clase de módulo $p^2$ cuesta a lo sumo uno de redondeo por pieza. Para $k n^{2a}=o(n)$, tras dividir por $Z$ y descontar la masa de cada etiqueta multiplicada por $\ell_b$, la suma de errores absolutos tiende a cero en probabilidad. Esta conclusión se conserva al agrupar residuos en celdas elegidas después.

Si $B=n^{\beta+o(1)}$ prescrito y $\beta<1-2a$, se elige $k$ de exponente intermedio con intervalos casi iguales. Valen ambas condiciones pues $2a>v$. Promediar las condicionales por etiqueta y pagar los primos restantes por su masa da el límite superior $\log(v/a)/s_0$. El coste marginal de los bordes es $\le2B(1/k+1/n)+o(1)$. Para la inferior tomo $a>(1-\beta)/2$, $L=\log(2n)$ y $b=v$. El tercer momento bajo el sorteo da $\mu(D>L)=o(1)$ en probabilidad. Se recoge la masa efectiva de las etiquetas de $p>n^a$ salvo ese coste. Se usa (17) directamente con $D'=D$ para la masa independiente de las tiras, como en §5.1. Aproximar por exponentes fijos y saturar en cero y uno prueba (22) con las mallas casi iguales, $\mathcal D(B)\to G((1-\beta)/2)$ en probabilidad para $G$ definida en §6.3. La convergencia se refiere al sorteo de las clases, calculando la ley del salto después de fijarlas.

## 6. Cola de grado, extensión del determinante y exponentes

### 6.1. El objeto que cuenta el determinante

Para $u<b'\le v$ fijo se cubre $(n^u,n^{b'}]$ con bloques $(Q,2Q]$ por duplicación desde abajo y, si hace falta, el último con $Q=n^{b'}/2$. Para $n$ grande todos están dentro de la subbanda, pues $b'-u>0$ es fijo. Se permite solapamiento. En cada bloque pongo
$$
 z=\log_n Q,\quad s_*=\#\{p\in\mathbb P:Q<p\le2Q\},\quad K=\lceil n/Q^2\rceil,\quad
 B_*=\sqrt{s_*K},\quad N=\binom{s_*}2 .
$$
Por el teorema de los números primos, $s_*\sim Q/\log Q$ uniformemente, dado que $Q\ge n^u$. Escribo $d_Q$ para el grado y $g_Q=d_Q1_{d_Q\le2\sqrt{s_*}}$.

Dos sitios distintos no comparten tres primos. Si los $J$ sitios excluidos tienen $V$ incidencias, sumar por primo los cuadrados de sus cuentas da
$$
 V^2/s_*\le V+2J(J-1)\le V+V^2/(2s_*).
$$
Así $V\le2s_*$ y $\sum(d_Q-g_Q)^2\le2s_*^2$. El caso $J=0$ está incluido. Para una pareja $e=\{p,q\}$, el representante positivo de su intersección es $z_e\in[1,pq]$ y los sitios son $y=z_e+tpq$ con $0\le t<K<Q$ y $y\le n$. Una marca es el acierto de un tercer primo $r$ en uno de esos sitios con grado local permitido. Por $pqr>n$ hay a lo sumo uno por $e,r$. Si $m$ es la media por fila del número de marcas antes de las podas geométricas,
$$
 2Nm=\sum_{d_Q\le2\sqrt{s_*}}d_Q(d_Q-1)(d_Q-2).
$$
Con $m\ll B_*$ la suma es $\ll\sqrt n\,Q^{3/2}$. Los dos momentos menores cuestan $O(n)$ por (3) y se absorben en la cota anterior ya que $Q^3>n$. Esto da las dos cotas de (19). Un único centro de grado $s_*$ muestra por qué se recorta antes de contar el tercer factorial.

Para $1/e\le z\le0{,}37$, [B-218 (1), (8)](../../packets/incidencias_altas/informe.md) con [su alcance](../../packets/incidencias_altas/alcance.md) da $m\ll B_*$ tomando pesos uno y todas las parejas. En efecto $N=n^{2z+o(1)}\ge n^{1-z+\eta}$ con $\eta>0$ fijo menor que $3u-1$ cuando se trabaja en la primera banda de §5.2 del autor. La carta $(pq,z_e,1)$ es primitiva, de altura $\le n$ para $n$ grande y con puntos distintos por la primera coordenada. Las marcas son las originales del recorte de (1) de B-218. A continuación compruebo la extensión a otras bandas sin usar la constante de aquel (8).

### 6.2. Un solo grado en toda banda fija interior

Elijo $0<\kappa<\min(1/100,(3u-1)/12)$ y $R=\lfloor n^{(1-z)/2+\kappa}\rfloor$. Entonces $n^{0{,}16}\le R<Q$ y $B_*/R=o(1)$ uniformemente. Además $K/B_*\asymp n^{(1-3z)/2}\sqrt{\log n}=o(1)$ y $\sqrt{s_*}/B_*=K^{-1/2}=o(1)$. Esta separación es importante. Por ejemplo, para $z>2/5$ **fijo** se tiene $K=o(\sqrt{s_*})$, de modo que no se podría copiar el coste simplificado $O(K)$ de la banda original.

Comprobé [B-218 §§2–4 y apéndice](../../packets/incidencias_altas/informe.md) y [su lectura §§1–4](../lectura_incidencias/informe.md). Para el nuevo dominio bastan los siguientes pasos.

1. **Agrupación.** En el plano se extraen grupos de rango completo en grado $R$ hasta que quede una relación polinómica. Se factoriza sobre $\mathbb C$ y se asigna cada punto restante a una sola componente. Si una componente de grado $d_0$ no es proporcional a su conjugada, tiene a lo sumo $d_0^2$ puntos reales por Bézout. Para las reales absolutamente irreducibles de grado alto basta $O_\kappa(d_0^2 n^\kappa)$ por componente. Para las de grado acotado con más de $d_0R$ puntos, Bézout da una relación única salvo escala en grado $d_0$ y en grado $R$ solo sus múltiplos. Los menores de evaluación en grado acotado dan ecuación entera primitiva de altura $n^{O_\kappa(1)}$. Se agotan grupos de rango completo en el cociente, dejando a lo sumo $d_0R$ puntos por componente. Como $\sum d_0\le R$, el resto total es $O_\kappa(R^2 n^\kappa)$.
2. **Grado alto.** Para precisar la entrada anterior, en el apéndice se fija $k$ con $12/(k+3)<\kappa$, y se trata $d_0>k$ en la caja de altura $n$. Los monomios de grado $\le k$, en número $m_0=\binom{k+2}2$, son independientes sobre un arco regular por Bézout. Escalonar sus series analíticas da órdenes distintos y primer coeficiente wronskiano no nulo por Vandermonde, también para cada segmento inicial de la lista. Los numeradores de sus wronskianos y de las derivadas de la gráfica hasta $m_0$ tienen grado $O_k(d_0)$ por derivación implícita. Se corta en los ceros de esos numeradores cuando no son múltiplos de $G$, además de la frontera y $G_Y=0$. El número de arcos es $O_k(d_0^2)$, incluido el coste de las ramas en un punto singular. Una raíz de multiplicidad $m'$ de $G(x_0,Y)$ recibe a lo sumo $m'$ ramas por lado por continuidad de raíces. La suma de $m'-1$ se acota por el grado $O(d_0^2)$ del resultante de $G,G_Y$ en $Y$, pues en cada fibra la imagen de Sylvester es divisible por el divisor común especializado, aun si cae el grado. El defecto de rango da al menos ese orden de anulación. Los arcos, con $G_Y\ne0$, son gráficos y terminan en cortes por monotonía y continuación implícita.
3. **Cuenta por arco.** La no anulación de los wronskianos iniciales permite dividir por la primera función y aplicar Rolle a las derivadas de los cocientes, inductivamente. Una combinación no trivial tiene menos de $m_0$ ceros. A distancia $\ge h$ de los extremos, diferencias de orden $j$ con paso $h/(2j)$ en el sentido de módulo creciente dan $|f^{(j)}|\ll_k n h^{-j}$ para $1\le j<m_0$, por los signos constantes de la derivada y de la siguiente. En un tramo de longitud $l\le h$ el determinante de los monomios se acota por $O_k(n^{km_0}(l/h)^{m_0(m_0-1)/2})$ por diferencias divididas. Aun limpiando dos denominadores de altura $\le n$ por fila, $l/h\le c_k n^{-6k/(m_0-1)}$ obliga a que se anule. Las puntas de longitud $n^{-2}$ tienen $O(1)$ abscisas por separación. Las escalas diádicas restantes dan $O_k(n^{12/(k+3)}\log(2n))$ por arco, absorbido en $O_\kappa(n^\kappa)$. Así se verifica la dependencia cuadrática en $d_0$ necesaria en el punto 1.
4. **Rectas excepcionales.** Una marca determina $T=Y+tX-a_r Z$ módulo $r$. En componente de ecuación $G$ se exige $T\nmid G\bmod r$. En grado $d_0\ge2$ los coeficientes extremos de $G(X,c+aX,1)$ son $G(0,c,1)$ y $G(1,a,0)$, ambos no nulos como polinomios. Si uno es constante bastan sus divisores grandes. En otro caso las $\le d_0^2$ parejas de raíces complejas no anulan todos los coeficientes, por irreducibilidad absoluta. Una combinación con coeficientes en $\{0,\ldots,d_0^2\}$ evita esos ceros por unión de hiperplanos. Tomando resultantes sucesivos en $a,c$ se obtiene un entero no nulo de altura polinómica, divisible por los primos con raíz común modular tras descartar los divisores de los principales. La especialización con descenso de grado sigue anulando el determinante de Sylvester ante una raíz común. Dado $r>n^u$, solo se pierden $O_\kappa(1)$ primos por componente. Una vertical no tiene coeficiente de $Y$. En una recta $Y=c_1 Z+a_1X$ se retiran los divisores grandes de denominadores. Si $a_r\equiv c_1\bmod r$ y la marca se produjo en $y\ne c_1$, el numerador no nulo de $y-c_1$ admite $O_\kappa(1)$ de esos primos. En el único término posible con $y=c_1$ se pierden $\le2\sqrt{s_*}$ marcas por el recorte. El coste por fila es $O_\kappa(K+\sqrt{s_*})=o(B_*)$.
5. **Valoración.** Sea $h(m)=\binom{m+2}2$ en el plano y réstese $\binom{m-d_0+2}2$ en el cociente, con dimensiones de grados negativos nulas. Para un grupo de $j=h(R)$ filas, fijo un determinante entero $\Delta\ne0$ de monomios. Para cada $r,t$ sea $v_{r,t}$ el número de filas de ese grupo con la marca indicada. La multiplicación por $T^i$ es inyectiva módulo $G$ tras reducir por $r$ cuando $T\nmid G\bmod r$, por factorización única, incluso si hay factores repetidos. Los niveles tienen dimensiones $h(R-i)$ y pierden a lo sumo $D_*=R+1$ en el plano o $D_*=d_0$ en el cociente. Una base adaptada se levanta a múltiplos enteros de $T^i$ y se completa en el espacio entero de formas con múltiplos del mismo $G$. La matriz de cambio es invertible con denominadores primos a $r$. Las columnas de múltiplos de $G$ se anulan al evaluar. Expandiendo en menores, **cualquier** menor de orden $v=v_{r,t}$ en esas filas gana $\sum_{i=0}^{v-1}\lfloor i/D_*\rfloor\ge v^2/(2D_*)-v$ factores $r$. Por Laplace las cotas se suman sobre los $t$, porque cada fila tiene a lo sumo una marca por $r$. Se admite una base diferente para cada conjunto de filas.

En particular,
$$
 u\sum_{r,t}\left(\frac{v_{r,t}^2}{2D_*}-v_{r,t}\right)
 \le u\sum_r v_r(\Delta)
 \le\log_n|\Delta|\le Rj+\log_n(j!).
$$
Cada $v_{r,t}$ cuenta filas y $v_r(\Delta)$ designa la valoración. Se usa el extremo inferior sobre las valoraciones no negativas antes de abrirlas. Como $D_*/j\ll1/R$, el cuadrado de la norma del vector $(v_{r,t}/j)$ es $O_\kappa(1+\sum v_{r,t}/(jR))$.

Las filas sin agrupar cuestan a lo sumo $s_*$ marcas cada una y en la media cuestan
$$
 O_\kappa(R^2n^\kappa s_*/N)
 \le n^{1-2z+3\kappa+o(1)}=o(B_*),
$$
pues $(3z-1)/2-3\kappa>0$. Promediar los vectores con pesos $j/N$ y completar por cero da, por convexidad, una cota $O_\kappa(1+m/R)$ para el cuadrado de la norma euclídea. Hay a lo sumo $s_*K$ coordenadas. Cauchy, restituyendo los dos costes anteriores, da $m\le O_\kappa(B_*)\sqrt{1+m/R}+o(B_*)$. Para $x=m/B_*$ queda $x\le O_\kappa(1)+o(1)\sqrt x$ y se obtiene $m\ll_\kappa B_*$. Se verifica (19) sin reintegrar marcas en la norma, sin una segunda agrupación y sin extender a este dominio las constantes o la poda final de B-218.

### 6.3. De (19) a (18), (20) y (21)

Sea $d'=D_{u,b'}$, $G_*=\sum_Q g_Q$. El solapamiento final puede aumentar $G_*$. La desigualdad válida es $(d'-G_*)_+\le\sum_Q(d_Q-g_Q)$. Por Cauchy y Hölder con $O(\log n)$ bloques,
$$
 \mathbb E(d'-G_*)_+^2\ll n^{2b'-1}\log^2(2n),\qquad
 \mathbb E G_*^3\ll n^{(3b'-1)/2}\log^3(2n).
$$
Pongo $c'=s/s_{u,b'}$. En $H\cap\{D>2c'G_*\}$ se usa $D/2\le |D-c'd'|+c'(d'-G_*)_+$ y (8). En el resto con $D>L$ se usa $D^2\le(2c'G_*)^3/L$. Con $d=(3u-1)/2$, $L=n^{d+\delta}$ y $0<3(b'-u)/2<\delta$, la masa $\mu(D>L)$ es a lo sumo una constante fija multiplicada por
$$
 w+n^{2v-1}+n^{2b'-1}\log^2(2n)+
 n^{3(b'-u)/2-\delta}\log^3(2n).
$$
Tiende a cero para $w\to0$. Esto explica el exponente **inferior** $u$ en (18), frente al exponente superior de [momento de banda (1)](../../../concentracion/ronda6/momentobanda.md). La prueba anterior es autónoma respecto de esa cota histórica.

Para $B=n^{\beta+o(1)}$ defino $G(t)=\log(v/\max(u,\min(v,t)))/s_0$. Con $w\to0$, cada $a<(1-\beta)/2$ interior permite aplicar (4) y da $\limsup\mathcal D(B)\le G(a)$. Para la inferior, bajo $d+\theta<1-2v$ y con mallas casi iguales, cada $a>(1+d-\beta)/2$ interior permite escoger $\delta>0$ menor que $1-2v-d-\theta$ y $\beta-1+2a-d$. Entonces $B\ge6n^{d+\delta+1-2a}$ eventualmente y el término de tiras tiende a cero. Usar (5) con $b=v$ y (18) da $\liminf\mathcal D(B)\ge G(a)$. Por continuidad y las cotas triviales de cero y uno se obtiene (20), $G((1+d-\beta)/2)\le\liminf\mathcal D(B)\le\limsup\mathcal D(B)\le G((1-\beta)/2)$. Si solo se dispone de $d+\theta<1-2b$ se retiene la masa de $(a,b]$.

En la banda corta $\omega=0{,}104$, $\theta=0{,}000104$ y $d=0{,}052$. Se cumple $d+\theta<0{,}263=1-2v$ y $1-2u+d=0{,}316$. La ventaja tiende a cero para $\beta\le0{,}263$ y a uno para $\beta\ge0{,}316$. En ambos bordes la elección interior precede al paso al límite.

En (21) se presupone $w=n^{-r+o(1)}\to0$, $0\le r\le\theta$ y $\mu(D>n^{r+\delta})=o(1)$ para cada $\delta>0$. En el extremo $r=\theta$ se fija primero $a<(1+r-\beta)/2$ y después $\epsilon<\min(\theta/2,1+r-2a-\beta)$. Se anula $\rho B n^{2a-1}$, también para $r<\theta$ con la misma elección. En el otro sentido basta el razonamiento de las tiras con $r$ en lugar de $d$ porque $r+\theta\le2\theta<1-2v$. Ambos límites coinciden en $G((1+r-\beta)/2)$. Para grados $n^{o(1)}$ en probabilidad se tiene $w\ge(c/2)\mathbb E_\mu(1/D)\ge(c/2)n^{-\delta}\mu(D\le n^\delta)$, suficiente para $r=0$ si $w\to0$. Esta parte prescinde del determinante.

## 7. El modelo permutado y (23)

En [B-231 §6](../../packets/marca_alta/informe.md), $q=2^{8m}$, $n=q^{19}$, módulo formal $q^7$ y $\ell=q/4$. Contrasté los recuentos con [la revisión §6.1](../lectura_marcas/informe.md) y el antecedente [campoTernas §§1–2](../../../concentracion/ronda8/campoTernas.md). La interpolación de tres parámetros distintos fija el polinomio cuadrático y las otras dos ecuaciones fijan las coordenadas restantes. La alternancia da $q^{17}$ posiciones de grado $\ell$, con grado a lo sumo uno fuera antes de reparar. La reparación dentro de cada parámetro añade $\ell q^5(4q^5)^2=4q^{16}$ sitios de gráficos de grado $\ell$ y $\ell^2\binom{4q^5}2q^5=q^{17}/2-q^{12}/8$ sitios exclusivos de grado dos. Hay espacio por los al menos $3n/4$ huecos iniciales y por fila se cambian $(8q^5-1)q^5$ incidencias simples de $q^{12}-q^{11}$ disponibles. La interpolación en los gráficos conserva la unicidad de ternas. Así $w=1/(4q)+O(q^{-2})$ y el umbral formal de masa $1/4$ es $\sim q/8$. El recorte tiene $h=q^{17}+4q^{16}$ sitios de grado constante $\ell$, con $\mu$ uniforme en ellos.

Con las incidencias, índices y celdas ya fijados hay $J=O(q^{12-19\theta})$ etiquetas activas por la cuenta de filas $\ell q^6$ y el presupuesto $\lfloor q^{5-19\theta}\rfloor$. Si $N_i>0$ son sus tamaños en el recorte, $P_y(x)=\ell^{-1}\sum_{i\text{ común}}1/N_i$. Sumando en $y$ se obtiene la diagonal media $J/(\ell h)$. Para $x\ne y$ hay a lo sumo dos sumandos. Por Cauchy,
$$
 \frac1h\sum_y\sum_{x\ne y}P_y(x)^2
 \le \frac{2}{\ell^2 h}\sum_i\frac{N_i(N_i-1)}{N_i^2}
 \le \frac{2J}{\ell^2 h}.
$$
Esta es (23). En la diagonal hay $\ell$ sumandos, de ahí su pago separado.

Fijo $k$ intervalos de posición de tamaños iguales salvo redondeo antes de la permutación uniforme $\pi$. Para cada sitio $y$ identificado antes de permutar, la masa sin diagonal en una parte de longitud relativa $t$ tiene esperanza $t(1-P_y(y))$ y varianza $\le t\sum_{x\ne y}P_y(x)^2$. El muestreo es sin reemplazo, y las covarianzas entre indicadores de ocupación son no positivas. Añadir la diagonal, sumar con Cauchy y promediar en $y$ da como coste esperado de variación total frente a las longitudes
$$
 O(q^{-6-19\theta}+\sqrt{kq^{-7-19\theta}}).
$$
La marginal cuesta a lo sumo lo mismo por convexidad. Con $B=o(k)$ y $k=o(q^{7+19\theta})$ se absorben los bordes de las uniones como en §5.3 y se concluye por Markov. Para $\beta=0{,}32$ se cumple $19\beta<7+19\theta$. La permutación conserva los datos de incidencia y puede cambiar por completo los saltos en la recta. El módulo y la masa formal tampoco identifican este modelo con la banda real.

**Precisión del revisor sobre una elección posterior de celdas.** La varianza anterior usa $P_y$ fijada antes de permutar. Para admitir la elección de las mallas al final, manteniendo el índice de cada incidencia al mover su sitio, se puede uniformizar. Para una malla fija escribo $C(\pi)$ para la media sobre $y$ de la distancia de la ley por partes frente a sus longitudes. Intercambiar las imágenes de $x,x'$ cambia $C$ en a lo sumo
$$
 \sum_y\mu(y)(P_y(x)+P_y(x'))=\mu(x)+\mu(x')\le 2/h,
$$
prolongando por cero fuera del recorte. Al revelar las imágenes sucesivamente, dos opciones en un paso se acoplan por esa transposición. Los incrementos de la esperanza condicionada tienen módulo $\le2/h$. La cota exponencial para diferencias acotadas da probabilidad $\le 2\exp(-c h^2/(nq^2))\le2\exp(-c q^{13})$ de desviación $>1/q$. Se obtiene, por ejemplo, acotando la esperanza exponencial condicional por $\cosh(2t/h)\le\exp(2t^2/h^2)$ por convexidad y media cero, multiplicando las cotas y optimizando $t$. Elegir los cortes entre los $q^7$ residuos por fila da a lo sumo $\exp(O(q^{12-19\theta}\log q))$ mallas en total. La unión de las excepciones sigue teniendo probabilidad tendente a cero. Esto permite las celdas adaptativas con **índices conservados**. Reasignar los índices una vez vista la permutación sería una cuestión distinta.

## 8. Longitudes, criterio pendiente y siguiente ensayo

### 8.1. Comprobación de (24)–(26)

Fijo $u<b<v$, $d'=D_{u,b}$, $c'=s/s_{u,b}$. Por (8) para $D-c'd'$ y (3) para $D+c'd'$,
$$
 \mathbb E1_E|D^2-(c'd')^2|\ll_b\sqrt{w+n^{2v-1}} .
$$
En $E$ la diagonal $d'$ tiene media sin renormalizar $\le2w$. El segundo factorial se anula fuera de $E$ y, al contar por parejas en $A\in\mathcal A_B$, el error normalizado es $\le B n^{2b-1}$. La diagonal de pesos recíprocos que se excluye vale $O_b(n^{-u})$ y se absorbe. Con $H=E$ resulta
$$
 \frac Zn\,\mu(A)=s^2\ell(A)
 +O_b\big(\sqrt{w+n^{2v-1}}+Bn^{2b-1}\big).
$$
Para $H\subseteq E$ se conserva la cota superior por positividad, que es (24).

Con $B_0=\lfloor n^{1-2v}\rfloor$ y $b=(u+v)/2$ el último término es $\le n^{-(v-u)}$. En (4) tomo $a=v$. Entonces $\rho^{1/3}\ll w^{1/3}+n^{-\theta/6}$ por $\epsilon<\theta/2$ y se absorben los términos de raíz. Aplicar primero la discrepancia con $A_y$ dependiente de la llegada y después la cota marginal da
$$
 \Pr(X\in A_Y)\le
 \frac{s^2 n}{Z}\mathbb E_\mu\ell(A_Y)+
 O\big(w^{1/3}+n^{-\theta/6}+n^{-(v-u)}\big).
$$
Para $H=E$ valen ambos sentidos con el mismo error. Para $B=n^{1-2v+o(1)}$, (24) conserva margen y se usa el paso por $a<v$ de §3.3. Si $w\to0$, el factor $s^2n/Z$ es a lo sumo $2+o(1)$ en $H_T$ y vale $1+o(1)$ en $E$, usando $1_ED\le2(D-1)_+$.

Con $0<\delta<1/4$ fijo y radio entero $r=\lfloor\delta n^{2v}\rfloor$ tomo un conjunto $R_y$ de a lo sumo $B_0$ centros de desplazamiento por llegada y $A_y=I\cap\bigcup_{h\in R_y}[y+h-r,y+h+r]$. Entonces $\ell(A_y)\le B_0(2r+1)/n\le2\delta+n^{-2v}$. La suma de (26) es exactamente la probabilidad de acierto, pues cada trayectoria activa tiene peso $D(x)D(y)/(Z S_i)$, con $S_i=Zm_i$. El conjunto vacío aporta cero y para $0\in R_y$ entra la diagonal. De (25) se deducen las cotas $4\delta+o(1)$ en $H_T$ y $2\delta+o(1)$ en $E$.

Por tanto, si existieran $\delta\in(0,1/4)$ y $\tau>0$ fijos que forzaran (26) para infinitos tamaños de **cada** sucesión con $w\to0$, no podría existir ninguna de esas sucesiones. Por extracción resultarían un $c_0>0$ y un $n_0$ tales que toda asignación de la banda tiene $w\ge c_0$ para $n\ge n_0$. Con $u\ge1/e$ la banda está disponible en cada corte fijo $\exp(-1-c_0)<\xi<1/e$. La proporción cubierta por todos los primos $n^\xi<p\le n$ es a lo sumo $\log(1/\xi)-c_0+o(1)<1$, pues al añadir clases el exceso crece o queda igual, y el redondeo en la capacidad cuesta $O(\pi(n)/n)$. Por monotonía del conjunto de cortes permitidos se obtendría $\limsup\varepsilon_n\le \exp(-1-c_0)$. El razonamiento es condicional. No se dispone de la premisa ni de una nueva cota general.

### 8.2. Comparación exacta adicional del revisor

Para una medida $\nu$ en $I$, escribo $M(\nu)$ para la mayor masa que se puede cubrir con $B_0$ ventanas de radio $r$ y centros enteros, admitiendo menos ventanas. El máximo de la izquierda de (26) es
$$
 S=\sum_y\mu(y)M(P_y),\qquad
 0\le S-M(\mu)\le\mathcal D(B_0).
$$
Para la igualdad, trasladar los centros por $-y$ los convierte en desplazamientos admisibles para esa llegada. Para la primera desigualdad basta trasladar así las mismas ventanas óptimas de $\mu$ en todas las llegadas. La segunda se obtiene aplicando la discrepancia a las ventanas de cada máximo. Por otra parte, partir $I$ en $\lceil n/(2r+1)\rceil$ tramos de longitud a lo sumo $2r+1$ y escoger los de mayor masa da
$$
 M(\mu)\ge \min\left(1,\frac{B_0}{\lceil n/(2r+1)\rceil}\right)=2\delta+o(1).
$$
Así bajo $w\to0$ y con $H=E$ el máximo satisface $S=2\delta+o(1)$. En $H_T$ queda entre $2\delta-o(1)$ y $4\delta+o(1)$ y dista $o(1)$ del máximo marginal. Se separan la concentración de posiciones y la ventaja de conocer la llegada.

**Siguiente ensayo.** Sobre los sitios ordenados $x_j$ de $H_T$, calcular estos dos máximos con los pesos exactos $P_y(x_j)$ y $\mu(x_j)$, acumulando primero los pesos de **todos** los primos de la llegada. Si $l(j)$ es el primer índice con $x_{l(j)}>x_j+2r$ o el índice final ficticio, para pesos $v_i\ge0$ el óptimo de $b$ ventanas sobre el sufijo desde $j$ cumple
$$
 V_b(j)=\max\left\{V_b(j+1),\ \sum_{i=j}^{l(j)-1} v_i+V_{b-1}(l(j))\right\},
$$
con valor cero en el sufijo vacío o para $b=0$. Si se cubre $x_j$, una ventana que lo cubre puede empezar en él sin perder sitios posteriores. Esto prueba la recurrencia y evita cobrar dos veces las ventanas solapadas. Un objetivo suficiente sería forzar $S-M(\mu)\ge\tau$ con los mismos cuantificadores de (26). El control comprueba la recurrencia frente a la enumeración exacta. La dificultad es probar un margen para las **asignaciones de pérdida pequeña**. Tomar todas las tiras de un solo primo $p\le n^a$ con $a<v$ fijo consume del orden de $n/p^2\gg B_0$ tramos antes de fusionar. Los primos comparables a $n^v$ solo reúnen masa $o(1)$ por (3) y (7). El ejemplo de §5.3 tiene los saltos aritméticos y ventaja $o(1)$ a esta escala con pérdida positiva. Por ello la sola forma de las progresiones no fuerza un margen adaptativo.

## 9. Controles, alcance y fuentes exactas

### 9.1. Qué distinguen las pruebas finitas

El [control del autor](../../packets/flujo_real/verificar.py) reconstruye las incidencias, los umbrales, el flujo, las uniones adaptadas, las fases, las envolventes, las covarianzas del sorteo y el modelo. Confirmé los 157 sitios y los 170 cortes **contando las pruebas ejecutadas**, ya que para los conjuntos pequeños se incluyen los prefijos y luego todas las partes. La mutación conserva la masa total pero regresa uniformemente entre sitios de la etiqueta, cambiando la marginal en el primer centro. El ensayo vectorial usa techos artificiales. El ensayo de potencias contrasta holguras y no verifica el argumento geométrico. Las cotas uniformes y los límites se apoyan en la prueba escrita.

El [control de esta lectura](control.py) usa enteros y fracciones de la biblioteca estándar, sin importar código del autor. Entre los ensayos independientes están los siguientes.

* **Leyes.** Se reconstruye el ejemplo de $2^{20}$ por recuento en un vector de grados, con los pisos de $K_p$ certificados por potencias enteras. Para $n=2600$ la misma banda de exponentes tiene los primos $23,29,31$. Se usan centros $1,1300,2600$, con una celda por fila y luego con $4,3,2$ celdas y giros $2,4,7$. Se forma la matriz conjunta con denominador común por producto de las leyes de cada etiqueta. Se recorren todas las partes del recorte $E$, se cuentan sus bloques consecutivos y se contrasta el máximo de un intervalo con la oscilación de las sumas prefijas para cada llegada. También se incluyen recortes de un solo sitio. La mutación elige el intervalo antes de conocer $Y$ y mantiene el valor absoluto dentro de la media. En el primer perfil baja de $1064/21853$ a $3648/109265$. En los seis perfiles la diferencia es estricta.
* **Celdas y ventanas.** Hubo 54 pruebas de tiras con subfamilias incluso vacías, 49 apariciones en que la diferencia directa entre residuos sin levantar la celda tiene módulo al menos igual a su tamaño, 162 recortes vectoriales, 441 recortes efectivos de coordenadas, 54 casos de retirada de una etiqueta positiva pequeña y 54 apariciones de etiquetas nulas. Las ventanas de radios $0,61,260$ se optimizan sobre todas las máscaras posibles de $B_0=2$ ventanas y por la recurrencia de §8.2, y se vuelve a sumar (26) por trayectoria. En 12 de los 18 casos $S>M(\mu)$. Con centro 1300 y radio 61 se obtiene $M(\mu)=17/33$. El óptimo $S$ vale $17/33$ con una celda por fila y $25/33$ con las mallas giradas.
* **Casos de frontera.** Para $n=370$ se recorren las $11\cdot13=143$ asignaciones de la banda con dos mallas por asignación. Para $n=2600$ y centro 1300 se toman todos los $2^7-1$ subconjuntos no vacíos de $E$ con ambas mallas. En los 540 perfiles se contrastan las 5568 entradas de las leyes conjuntas con la construcción paso a paso. Hay 764 apariciones de etiquetas nulas y 14 perfiles de un solo sitio. Se prueban 3812 elecciones de radio, incluidos el radio cero, los dos lados de saltos de la cuenta y la cobertura completa.
* **Determinante.** En $n=16384$, bloque $(31,62]$, el centro común prueba la poda estricta por $d^2>4s_*$. Para $h=1,7,23$, la clase de 37 pasa por $1$ y $1+37h$. Se reparten los otros seis primos en dos ternas que pasan por esos centros. Hay seis filas de pareja interiores con marca de 37 en $t=0$. Se toman cinco de ellas y una pareja transversal. Se verifican 162 determinantes planos de orden seis, la divisibilidad de los menores del grupo de cinco, de los que 54 son no nulos, y la identidad del tercer factorial. Las divisiones internas de la eliminación de Bareiss se comprueban exactamente.
* **Caso que falla sin la poda.** En grado de evaluación $R=2,\ldots,5$ se ensayan también cónicas de ecuación $X(Y-1)=c$ con la base $1,X,\ldots,X^R,Y,\ldots,Y^R$. Son pruebas geométricas sobre enteros, sin exigir que $X$ sea un producto de dos primos. Para $r=13$, $j=2R+1$, el caso permitido toma $i=1,2,14,15,27,28,\ldots$ hasta $j$ índices, $m$ un múltiplo común con $m\equiv2\bmod r$, y puntos $(m/i,1+i)$. Se satisface $Y+X\equiv4\bmod r$ y la valoración es $R^2$, exactamente la suma de niveles. En efecto, descontar potencias inferiores de $Y$ y multiplicar cada fila por $i^R$ da el Vandermonde en $i$ salvo factores unidades. Las diferencias divisibles por 13 son las interiores a dos grupos de tamaños $R+1,R$. En el caso prohibido tomo $i=1,\ldots,j$ y puntos $(m/i,1+13i)$ con $13\nmid m$ múltiplo de todos los $i$. Ahora $Y-1$ divide la reducción de la ecuación. La valoración es $R(R+1)/2$ por los factores $13^a$ de las columnas $(Y-1)^a$ y el Vandermonde unidad. Para $R=4$ da 10, por debajo incluso de $j^2/4-j=45/4$. Para $R=5$ da 15, también por debajo de esa cota. Este fallo justifica comprobar la exclusión en §6.2.
* **Fases.** En 336 expansiones se comparan los pesos por exponente en $\mathbb Z/(ap^2)$ antes y después de reordenar por el residuo centrado, incluida la frecuencia auxiliar $a=1$. Usar siempre el representante $0,\ldots,a-1$ da 168 diferencias. En la cuenta de denominadores la inclusión en la unión de divisores es estricta 34 veces. Se incluyen 56 pruebas de distancia exactamente cero.
* **Permutaciones.** En un modelo de cuatro sitios de grado tres y seis posiciones se recorren las 360 inyecciones para cada una de dos mallas posibles y todas las transposiciones, en total 10 800 comprobaciones. El máximo de los dos costes esperados de variación total por partes es $127/360$. La esperanza del máximo da $13/36$, estrictamente mayor. Esto discrimina los cuantificadores de la precisión de §7.

### 9.2. Reproducción en la copia

Python 3.12.14. Los dos programas de B-237 se ejecutaron también por ruta absoluta con directorio de trabajo en la carpeta de cada uno. Las salidas respectivas fueron idénticas con y sin `-O` y en ambos directorios. Los dos controles antecedentes de B-231 dieron `CONTROL_OK` y, al mutar, `VIOLATION: descuento de los extremos` y `VIOLATION: covarianza condicional de (9c)`, con códigos 0 y 10 en cada intérprete.

```sh
for opt in '' '-O'; do
  for f in research/packets/marca_alta/verificar.py research/reviews/lectura_marcas/control.py \
           research/packets/flujo_real/verificar.py research/reviews/lectura_flujo/control.py; do
    python3 -B $opt "$f"
    echo "$?"
    python3 -B $opt "$f" --self-test
    echo "$?"
  done
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings \
  research/packets/flujo_real/verificar.py research/reviews/lectura_flujo/control.py
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_flujo/control.py
git diff --no-index --check /dev/null research/reviews/lectura_flujo/informe.md
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
grep -E '^[0-9a-f]{64}  ' research/reviews/lectura_flujo/informe.md | sha256sum --check -
```

Salida de los programas de B-237, primero el del autor y luego el propio, con sus códigos.

```text
CONTROL_OK flujo ((157, 170, 40, 66, 1142, 357, 8, 4, 157), ('591/65536', (12, 14, 16), ('21/1937', '49/149', '3/91'))) frecuencias (466, 11208, 11208, 442, 1200) ventanas (135, 160, 45, 95) covarianzas (80, 40, 14, 6) modelo (882, '1/2', '5/72') exponentes (360, '13/125000', '13/250')
0
VIOLATION: marginal de regreso 1 36/149 147/596
10
CONTROL_OK leyes ((6, 54, 49, 12, 162, 441, 54, 54), ('1336/3267', '400/1089')) bordes (540, 5568, 3812, 764, 14) plano (162, 54, 1) cónicas ((4, 10), (5, 15)) frecuencias (336, 168, 34, 56) órdenes (10800, '127/360', '13/36')
0
VIOLATION: intervalo elegido antes de Y 3648/109265 1064/21853
10
```

La salida normal del autor ocupa 287 bytes con SHA-256 `75aa858ca70d1c7628de360ba6b821d212b7e388c147f220532169a6e0b284ca`, igual al [recibo](../../packets/flujo_real/gate0_receipt.json). La propia ocupa 229 bytes con SHA-256 `23031dc3e4052b027582aca1babf0e9738fc27cd0ba02dccf1056141d406fd06`. El análisis estricto dio cero errores y cero avisos. El control de espacios de Git pasó sin diagnósticos. Al comparar cada archivo nuevo con el vacío se espera diferencia, código 1 y salida vacía. El control público de la copia dio `2299 archivos, 436 módulos, 236 lemas y objetivos, 98 investigaciones y 4 reservas. Control local OK.`

### 9.3. Identidad de las entradas

Rama `r20/lectura_flujo`. Al abrir la copia, `main` y `HEAD` coincidían en `9781dc5e95be6511a0d42cffa23e1083a9fa6b7c`. `HEAD` se conservó. Al verificar, `main` había avanzado a `e3185e7e8f7abae14e83b37783eaa5243cb3858a` con versiones 73/11/124. Comparé los cinco registros de investigación implicados, sus nueve relevos, la reserva de lectura y las 22 huellas de antecedentes y materiales de autor que siguen. Todos eran idénticos en esa nueva referencia. No hay remoto configurado. La única diferencia de la reserva a la copia fue la anotación en el catálogo. Los dos archivos del autor coinciden con los del cambio `1100c3d1b307dc6ca427df39c134f67634881f68`, cuyo padre fue `c976b2d268ed7c0bdfa193afcbcb95cf702e9c3b`. El relevo del productor partía de `0139d321a6a44bf2773953fadb14ae941e5618de` y versiones 70/10/115. Se cotejaron las cinco fuentes de la ficha B-237, las once huellas de su §8 y las 27 entradas de evidencia de los nueve relevos de B-152, B-218, B-227, B-231 y B-237 disponibles. No hubo discrepancias.

La lectura completa del paquete B-237 y la reconstrucción de las premisas usadas se distinguen de una auditoría global de los paquetes anteriores. Los textos de las rondas 5 y 6 y los de B-104 y B-146 se consultaron en los pasos relacionados con la separación de frecuencias, la valoración y el momento de banda. No se usa la parte de nilsecuencias de B-146 ni se requiere como caja negra el recuento externo de puntos de grado alto. El teorema de los números primos, Bézout y los hechos elementales de Fourier, álgebra y probabilidad se usan en la prueba escrita.

Huellas SHA-256 desde la raíz de la copia.

```text
903e6275f9dc87393df8b742907cd42f730ae9617ebae754f6c4229dc99a85ba  research/packets/flujo_real/informe.md
ca53dbae5e9d8e930bd2c3fb29bb68512ae212d6f076577e8d198d211ac056bb  research/packets/flujo_real/verificar.py
672d4fb1104b29a6f08b909b3ca6d858c526951ecc7869b4b7a03f8a1690d026  research/packets/flujo_real/gate0_receipt.json
71bcfb712205487f9d7e99931e2d74f5a5d4227d3c393a78223eeae5126bfcce  research/packets/marca_alta/informe.md
1336b2b726fa3068e5867b72dfe963904d2c73378769f988723e1fecd42dd8b2  research/reviews/lectura_marcas/informe.md
8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03  research/packets/energia_espectral/informe.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4  research/packets/incidencias_altas/alcance.md
f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d  research/packets/incidencias_altas/informe.md
c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec  research/reviews/lectura_incidencias/informe.md
82723ef8b0938c1e9426e892e8b19b31ea0f5aad88f8bd6c4ccc077940d69ac0  concentracion/ronda6/momentobanda.md
a9735229967bfdcaae66649e0b9b37b591c5d8c5e724b9cf9d5a36d87d50f689  research/packets/marca_alta/verificar.py
77c772bed3e9e9526f73fb42cf52ff5a1c48a64d50ec3d5996968ed12dfa1211  research/reviews/lectura_marcas/control.py
3aa2be76e1f896be78d6021819a66d022f24ec0c162be24ecc4d5cd088cdd9e5  research/packets/marca_alta/alcance.md
81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6  research/packets/energia_espectral/alcance.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
c6ab564027f058d8281463b956d3f39dbda435ad7f930621739fc864c4376c39  concentracion/ronda5/pendientes.md
4f8e47336719c797ec0a64060d7c54da975a5faa095e2f974c9704632844cddc  concentracion/ronda5/determinantelocal.md
1ba35ab7b58f5911b98ff84851cdb2c1d17272a392b9e492f9fabc442794e0c2  concentracion/ronda5/triples.md
f10b929ec855340fd5f5676213b24b8ab6dc39e8ec3e7db5590a4950be3d20f8  research/packets/recortefila/informe.md
fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d  research/packets/medidafilas/informe.md
6bdaebda750170203fb36e8656df9d79d17930de80fa2bc4a34565d5c0f8095d  research/reviews/lectura_flujo/control.py
```
