# B-285 · Revisión de los niveles, las fases y los cortes de frecuencia

**Dictamen independiente de Codex, `lectura_cotangente`, lote 157.** 27 de
diciembre de 2026 UTC. Favorable como **prueba escrita** a (1)–(32) del
[informe de `ley_cotangente`](../../packets/ley_cotangente/informe.md)
en sus respectivos dominios. La exactitud por períodos de (20) en el §6.4
atañe a las entradas con signos de la primera línea. El supremo de la
segunda línea conserva su error. En §5 de esta lectura doy una partición
de período tres que separa ambas afirmaciones. En el paso a centros
reales de (10) y (17) se ajusta la cuenta auxiliar de raíces como se
indica en §3.1.

El residuo de cada coincidencia lleva el factor $1/D$. El perfil de la
suma de cotangentes recupera así la **pérdida**, incluso cuando el número de
parejas por sitio es mucho mayor. La comparación con la columna de período
uno necesita cobertura en todo el intervalo. En (23) el corte y el nivel
son comunes. En (30) el conjunto de celdas también es común y solo el punto
de evaluación puede variar por celda. La prueba no fuerza una pérdida
positiva uniforme ni una mejora de $1/e$ para Erdős 688.

El **anexo A** es trabajo adicional del revisor, separado del dictamen.
Pruebo una versión de (30) con huecos, un converso por la ley de Boole y
una obstrucción al siguiente ensayo del autor. Si se permite retirar un
mismo conjunto de densidad cero, las diferencias entre cortes separados
a lo sumo $n^{-1+o(1)}$ tienen energía pequeña para **toda** asignación.
Sin retirar celdas, el umbral uniforme cambia. Para algunas asignaciones
con pérdida positiva no hay señal fija en ventanas de ninguna anchura
decreciente. El anexo queda pendiente de otra lectura.

## 1. Pregunta, identificación y dependencias

**Prueba de refutación.** En el intervalo de enteros $I=\{1,\ldots,n\}$
fijo una sola clase por primo. ¿Puede fallar el control agregado si cada
pareja elige su propio nivel, si una raíz cruza el extremo del intervalo
real o si la parte fraccionaria de $p\theta$ es cero? Mi primer ensayo fue
rehacer los signos del contorno con una raíz en cada extremo y repetir
el cálculo al añadir la columna de prueba. Busqué en períodos completos
si las fases se pueden separar arbitrariamente sin error. Como criterio
de parada exigí encontrar la primera inferencia inválida hacia una
separación fija, o justificarla con todas las elecciones enteras.

La reserva parte de `aa24c35356187c5dbb3ef17f491d5a1936176eee`. La copia
de trabajo es `e78fd202524185d3d6e50681671ae3d45d87d98c`, rama
`r20/lectura_cotangente`, versiones **102/13/203** de estado, prioridad
y catálogo. Solo cambia el registro de reserva. No hay servidor Git
configurado. La producción, lote 153, declara la base
`accdd1bbd6ee57de55855856eee2910ce3b940f1` y la copia
`7cee50954024c6d7ff1ff976b1b5998e8852e354`, versiones 101/13/198.

Revisé el informe y el programa completos de B-285. Leí el
[estado](../../../docs/STATE.md), el
[obstáculo](../../../docs/research/bottleneck-brief.md), la ficha,
las reservas y los relevos pertinentes del
[catálogo](../../../docs/research/priority-state.json), el informe de
[B-282](../../packets/producto_analitico/informe.md) y los alcances de
[B-261](../../packets/proceso_colores/alcance.md),
[B-257](../../packets/giros_comunes/alcance.md),
[B-227](../../packets/energia_espectral/alcance.md) y
[B-266](../../packets/operador_filas/alcance.md). La consulta del diario,
mapa, intentos y otras revisiones fue parcial. Los antecedentes sitúan la
pregunta. B-285 no depende de la conclusión de ninguno de ellos. El producto
de B-282 detecta los ceros repetidos y permite estudiar extensiones. Aquí
las matrices se obtienen directamente de la suma meromorfa. Bastan cálculo
de residuos, Cauchy, Liouville, convergencia dominada, Tonelli, inversión y
convolución de Fourier y la cuenta elemental de primos que rehago abajo.

Huellas SHA-256 del objeto de la lectura y de las fuentes de la ficha,
con rutas relativas a la raíz del proyecto.

```text
4ff8d487a1c80e26dc7b4b067b28f6e9a070d2690f1a4ef3f5f1c3612031127a  research/packets/ley_cotangente/informe.md
f216c227b524d8e3bc84dca4ded57ff542c7305b4749caa361a5bd2f44dc857b  research/packets/ley_cotangente/verificar.py
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
0cd6b1010f2ca20b315c64549c536ea292ed525e2919cf7a5620c4cdc7326645  research/packets/producto_analitico/informe.md
affdf9b47e278d3a0dab5620ad07c536365b2520275be3ce0a8a74f7efbcff14  research/packets/proceso_colores/alcance.md
25f89ca7852602c530fd12e24c1678b406ec19b1630459d2b32b4a0db6734a2b  research/packets/giros_comunes/alcance.md
81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6  research/packets/energia_espectral/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
```

## 2. Residuos, comparación y consecuencia aritmética

### 2.1. Signos y bordes de (5)–(9)

Para una lista no vacía de $m$ etiquetas con períodos enteros $d_p\ge1$
y centros enteros $b_p$, pongo $\tau_p=1/d_p$, $s=\sum\tau_p$,
$P=\max d_p$, $C_p(z)=\tau_p\cot(\pi(z-b_p)/d_p)$,
$S=\sum C_p$ y $B=-S'/\pi=\sum(C_p^2+\tau_p^2)$ en la recta regular.
Sean $X_p$ la indicadora de la clase, $D=\sum X_p$,
$w=n^{-1}\sum_I(D-1)_+$ y
$R=n^{-1}\sum_{D(j)>0,\ j\in I}X(j)X(j)^{\mathsf T}/D(j)$.
En cada sitio de grado $d>0$, antes de dividir por $n$,
el vector de sumas por filas es $X$,
la traza vale uno y la suma fuera de la diagonal es $d-1$. Por tanto la
suma de la fila $p$ es $\tau_p+O(1/n)$ y $\sum_{p\ne q}R_{pq}=w$.
Se cuentan parejas ordenadas. Este cálculo vale con repeticiones.

En cada hueco entre polos consecutivos, $S$ desciende estrictamente de
$+\infty$ a $-\infty$. Para $y$ real hay una raíz simple por hueco. En
$I^\circ=[1/2,n+1/2]$ su número difiere del número de polos distintos
en a lo sumo dos. En cada raíz $\alpha$ se usa
$V_p=C_p(\alpha)/\sqrt{B(\alpha)}$, de modo que $\sum_p V_p^2\le1$.
La matriz $K(y)$ es la suma de $VV^{\mathsf T}/n$ en esas raíces, con
medio peso en cada extremo.

Sea $F=C_pC_q/(S-y)$, $f=\tau_p\tau_q/(y+is)$. En el semiplano superior
$\Im C_p<0$, luego $F$ es holomorfa y tiende a $f$ al subir. Por reflexión
no hay otros polos complejos. En $j$ con $D(j)>0$ el residuo es
$X_p(j)X_q(j)/(\pi D(j))$, aun si $p=q$. Donde solo hay un factor singular
en el numerador, la división cancela el polo. En una raíz el residuo es
$-V_pV_q/\pi$, con cero si el polo resulta removible. Retiradas esas
partes principales, el resto es real en la base. El núcleo
$\Im(x-a+i\epsilon)^{-1}=-\epsilon/((x-a)^2+\epsilon^2)$ integra en
el límite $-\pi$ para $a$ interior y $-\pi/2$ en un extremo. Sale
$K_{pq}-R_{pq}$ en (5), con los dos signos.

Para el rectángulo orientado en sentido positivo, la integral inferior
de $F-f$ equivale a la superior, ambas de izquierda a derecha, más $i$
veces la diferencia de las integrales verticales izquierda y derecha hacia
arriba. Al tomar la parte imaginaria quedan las **partes reales** en las
verticales. El término superior tiende a cero. Integrar el módulo de $F$
en vez de $|\Re(F-f)|$ cerca de una raíz del borde podría introducir una
divergencia logarítmica.

Escribo $v_p(h)=-\Im C_p(x+ih)$, $V(h)=\sum v_p(h)$ en un extremo $x$.
Por Cauchy con pesos $v_p$,
$$
 \sum_{p,q}\sup_y|F(x+ih)|\le
 \frac{(\sum|C_p|)^2}{V(h)}
 \le\sum_p\frac{|C_p|^2}{v_p}
 \le\sum_p\tau_p\coth(\pi h/d_p)\le s+\frac{m}{\pi h}.
$$
El cociente para la cotangente sin escala es
$(\cosh(2b)+\cos(2a))/\sinh(2b)$ en $a+ib$. Para $h\ge P$ la serie
geométrica da $|C_p+i\tau_p|\ll\tau_p e^{-2\pi h/P}$ y $V(h)\gg s$.
Restar los dos cocientes cuesta en suma $O(s e^{-2\pi h/P})$, también
con el supremo dentro. De una constante pequeña $\delta$ a $P$ la
integración cuesta $O(sP+m\log(2P))$.

En $0<h<\delta$, como $x$ es semientero,
$c_p=C_p(x)$ y $A_p^2=c_p^2+\tau_p^2$ cumplen $A_p\ll1$ por la distancia
al polo. La identidad $|\sin(a+ib)|^2=\sin^2a+\sinh^2b$ da
$|C_p'|\le\pi A_p^2$ y $C_p''=-2\pi C_p C_p'$. Si
$B_x=\sum A_p^2$ y $b=S(x)-y$, el denominador es
$b-i\pi h B_x+O(h^2 B_x)$, de módulo $\gg|b|+hB_x$ para $\delta$
absoluta suficientemente pequeña. Restar $c_pc_q/(b-i\pi h B_x)$
cuesta $O(A_p A_q/B_x)$, por la variación $O(h A_p A_q)$ del numerador
y el error de segundo orden del denominador. La integral de
$|b|/(b^2+\pi^2 h^2B_x^2)$ es a lo sumo $1/(2B_x)$, también para $b=0$.
El supremo en $b$ se toma **después** de integrar. Sumando por pareja,
$(\sum A_p)^2/B_x\le m$. Con $\Im f=-s\tau_p\tau_q/(s^2+y^2)$ resulta
(1) sin factor adicional por la elección posterior de los niveles.

### 2.2. Anchos, primos y exponente en (2)–(4)

En cada hueco, $|dS/dx|=\pi B$. El cambio de variable, incluidos los
dos huecos parciales de borde, da $K^{(a)}=P_a*K$ en el nivel para
$P_a(t)=a/(\pi(a^2+t^2))$ y $a>0$. Los pesos de borde solo cambian
valores en un conjunto finito de niveles. El número de raíces y la norma
de cada vector dan convergencia absoluta. Por inversión de
$e^{-2\pi a|\xi|}$ en las dos semirrectas, $P_a*P_s=P_{a+s}$.
Cada error queda acotado por su propio supremo en (1). Esto incluye
simultáneamente todos los anchos y $a=0$ por definición.

Para los primos, el binomio central da
$\sum_{\ell<p\le2\ell}\log p\le\ell\log4$. Sumando escalas se deducen
$\sum_{p\le x}\log p\ll x$ y $\pi(x)\ll x/\log x$. En
$\log(\lfloor x\rfloor!)$ redondear las potencias $p^k\le x$ cuesta
$O(x)$ en total, pues cada primo con $k\ge2$ cuesta a lo sumo
$\log x$ por esas potencias y $p\le\sqrt x$. Los términos principales
de orden al menos dos se acotan por
$x\sum_{d\ge2}\log d/(d(d-1))$. Así
$\sum_{p\le x}(\log p)/p=\log x+O(1)$ y por sumación parcial
$s=\log(v/u)+O_u(1/\log n)$ en $n^u<p\le n^v$, con $u$ separado de cero
y $v\le1$. En una franja fija con $1/e<u<v<1$ el error de (2) es
$O_{u,v}(n^{v-1})$. Al elegir los primos con pesos $\tau_p/s$,
el factor $pq$ cancela las dos masas. La diferencia entre el supremo del
módulo y $pq R_{pq}$ queda acotada por el supremo del error multiplicado
por $pq$, ya que $R_{pq}\ge0$. Esto da (3) con la diagonal omitida.
La probabilidad de esa diagonal es a lo sumo $n^{-u}/s$.

Para $s_0=\log(v/u)$ una probabilidad $\eta$ con discrepancia al menos
$\epsilon$ implicaría $\liminf\min w\ge\eta\epsilon s_0^2$. Para cada
$c$ fijo entre $\exp(-1-\eta\epsilon s_0^2)$ y $1/e$, la banda pertenece
a los primos disponibles y el exceso solo aumenta al agregar clases.
La capacidad por sitio es $\le-\log c+o(1)$, incluido el redondeo
$\pi(n)/n$. Restar la pérdida deja menos de uno. Por inclusión tampoco
se cubre a cortes mayores, sin necesitar que el supremo se alcance.
Esto prueba la implicación de (4). Su antecedente sigue abierto.

## 3. Estimaciones uniformes de (10)–(22)

### 3.1. La inversa y el precio de los extremos

Para (10) permito centros reales, períodos enteros, intervalo de longitud
$n$ y extremos sin polos. En $R$ se suman los polos reales interiores
por posición y se conserva la multiplicidad. El argumento de residuos es
el mismo. **Precisión para (10) y (17).** La cota auxiliar $n+2$ para el
número de raíces en §2.3 del autor presupone la retícula entera. Con
centros reales bastan $ns+m+2$, pues cada etiqueta tiene a lo sumo
$n/d_p+1$ polos en el intervalo. Esta cota uniforme en el nivel solo se
necesita para justificar la integral a lista fija, sin pagarla en el
error. Con tres etiquetas de período uno y centros $0,1/3,2/3$ hay tres raíces
por unidad con el convenio de borde.

Para $G=1/(S-y)$, sea $L_0$ un período común. En cada raíz
$\alpha$ el residuo es $-\mu_\alpha$, con
$\mu_\alpha=1/(\pi B(\alpha))>0$. Añadir a $G$ los términos
$\cot(\pi(z-\alpha)/L_0)/(B(\alpha)L_0)$ de un período deja una función
entera, periódica, acotada al subir y bajar y real sobre la recta. Es
constante por Liouville. Su valor es $-y/(s^2+y^2)$ por el límite
superior. En particular, el signo de (12) se comprueba por la masa
$\sum_{\alpha\bmod L_0}1/B(\alpha)=L_0s/(s^2+y^2)$.

La expansión de $\pi\cot(\pi z)$ se obtiene sumando los residuos de
$\pi\cot(\pi w)/(w^2-z^2)$ en cuadrados de semilado $N+1/2$.
La integral es $O_z(1/N)$ y los residuos en $\pm z$ suman
$\pi\cot(\pi z)/z$. Se obtiene $1/z+\sum_{j\ge1}2z/(z^2-j^2)$.
Tras escalar, la contribución de cada polo de $G$ a la parte imaginaria
es $\mu_\alpha r/(u^2+r^2)$ en $x+ir$, con $u=\alpha-x$. En la diferencia
de partes reales a alturas $h,r$ es
$\mu_\alpha u((u^2+h^2)^{-1}-(u^2+r^2)^{-1})$. Ambas sumas sobre todas
las copias convergen absolutamente. En esta última expresión, después de
dividir por $h^2+r^2$ e integrar el módulo, el coste es cero si $u=0$ y
para $u\ne0$ es a lo sumo
$$
 \frac{\mu_\alpha |u|}{u^2+r^2}\int_0^\infty\frac{dh}{u^2+h^2}
 =\frac{\pi\mu_\alpha}{2(u^2+r^2)} .
$$
Por positividad y Tonelli resulta la forma explícita de (11)
$$
 \int_0^\infty\frac{|\Re G(x+ih)|}{h^2+r^2}\,dh
 \le\frac{\pi}{2r}\bigl(|\Re G(x+ir)|+\Im G(x+ir)\bigr)
 \le\frac{\pi}{\sqrt2\,r V(r)} .
$$
El nivel es fijo dentro de la integral y arbitrario en la cota. Una raíz
en el extremo no causa divergencia. El período común no figura en la
constante.

Escribo $R_p=\Re C_p$ y $r_p=\operatorname{dist}(x,b_p+d_p\mathbb Z)>0$.
En (14) el numerador real es proporcional a
$\sin(2\pi(x-b_p)/d_p)$ y el denominador domina
$(r_p^2+h^2)/d_p^2$. Así $|R_p|\ll r_p/(r_p^2+h^2)$. Para $v_p$
el polo más próximo da $h/(\pi(r_p^2+h^2))$ y los demás, aun en empate,
aportan $O(h/d_p^2)$ cuando $h\le d_p$. Para $h>d_p$ vale $v_p\asymp\tau_p$.
Al multiplicar $(R_p-i v_p)(R_q-i v_q)G$ la parte mixta de (15) tiene
signo positivo ante $\Im G$. Se integra con coste agregado $O(m)$ porque
$\sum v_q=V$ y $\int_0^\infty |R_p|\,dh\ll1$. Hasta $H=m/s$ la constante
$f$ y los productos $v_p v_q$ con $\min(d_p,d_q)<h$ cuestan $O(sH)$
por $|G|\le1/V$.

En bloques diádicos $r\le r_p<2r$ de tamaños $m_r$ pongo
$M_r=\sum_{l\le r}m_l$. Se cumple $rV(r)\ge M_r/(5\pi)$ y también
$R V(R)\gg M_r$ para $r\le R<2r$. Con la segunda etiqueta en $l\ge r$,
$|R_pR_q|\ll(r/l)/(h^2+r^2)$ y el producto restante de las partes
imaginarias se acota por $O(1/(h^2+l^2))$. Por (11) el coste integrado
contra $|\Re G|$ es $O(r/(lM_r)+1/M_l)$ por pareja, con supremo exterior.
Para cada $l$, sumar con multiplicidades cuesta a lo sumo una constante
por $m_l(\sum_{r\le l}r/l+\sum_{r\le l}m_r/M_l)\le3m_l$. No hay
dependencia de la mínima distancia real al extremo.

Desde $H$, la desviación $E(h)=\sum_p|C_p+i\tau_p|$ se acota por
$\sum_p 2\tau_p/(e^{2\pi h/d_p}-1)\le m/(\pi h)\le s/\pi$.
Así $|G|\ll1/s$. Restando cocientes se paga
$O((sE+E^2)/s+s^2 E/s^2)=O(E)$, ya con supremos dentro. La integral
de cada mayorante es
$-\pi^{-1}\log(1-e^{-2\pi H/d_p})\ll\log(1+d_p/H)$.
Al dividir por $n$ y promediar en el nivel se obtiene (10).
Para $n^{c_n}<p\le n$, $c_n\to c\in(0,1)$, se tiene $s\to-\log c$ y
$m\ll n/\log n$. La función $x(1+\log(1+A/x))$ crece para $A>0$, por
lo que el error es $O_c(\Delta_n)$, $\Delta_n=\log\log n/\log n$.
Esto cubre (3) con ese error incluso para $pq>n$.

### 3.2. Las fases libres de (17)

Con $e(t)=\exp(2\pi i t)$, $z_p=(z-b_p)/d_p$ y
$A_{p,t}=e((t-1/2)z_p)/(d_p\sin(\pi z_p))$, el residuo en
$b_p+k d_p$ es $e(tk)/\pi$. Para $z$ real regular,
$|A_{p,t}|^2=C_p^2+\tau_p^2$. El reflejo
$A_{p,t}^\#(z)=\overline{A_{p,t}(\bar z)}$ es $A_{p,1-t}$. Sean
$N=A_{p,t}A_{q,1-u}$ y $J$ una de $(N+N^\#)/2,(N-N^\#)/(2i)$.
Ambas son reales en la recta. En (5) para $JG$ se obtienen las
componentes de $L^{(0)}_{pq}-R_{pq}(t,u)$. En la matriz de polos la fase
es $e(tk_p-u k_q)$ en cada coincidencia. Para
$\delta\le t,u\le1-\delta$, $\delta>0$ fijo, la constante en altura
infinita es cero.

Para $h\le d_p$, la fórmula del seno da
$|A_{p,t}|\ll1/(r_p+h)$ y la derivada cuesta $O(r_p^{-2})$ para
$h\le r_p$. Aquí valen incluso $0\le t\le1$. Para $h\ge d_p$ el
decaimiento es $O_\delta(e^{-2\pi\delta h/d_p}/d_p)$, lo mismo para el
reflejo. Ordeno $R=r_p\le T=r_q$, en bloques $r,l$.

* En $h<R$, $|\Re J|\ll1/(RT)$ y $|\Im J|\ll h/(R^2T)$ al partir del
  valor real de borde. La primera parte se integra con (11) y cuesta
  $O(r/(lM_r))$. En la segunda se usa
  $\sum_{r_p\ge h}h/r_p^2\ll V(h)$ y
  $\int_0^\infty\sum_{r_q\ge h}1/r_q\,dh=m$.
* Para $R\le h<T$ se tiene $|J|\ll_\delta1/(hT)$ y
  $\sum_{r_p\le h}1/h\ll V(h)$. De nuevo se paga $O_\delta(m)$ en total.
* En $h\ge T$, $|\Re J|\ll_\delta1/(h^2+T^2)$ cuesta
  $O_\delta(1/M_l)$ por (11). Para la parte imaginaria, al retirar en
  $r_p\le h<d_p$ el término $e(tk_p)/(\pi i h)$ del polo más próximo,
  el error es $O(r_p/h^2+1/d_p)$. En efecto, se resta primero la parte
  principal en el polo, con resto acotado tras escalar en
  $|\Re z|\le1/2,\ 0\le\Im z\le1$, y luego se cambia la distancia
  compleja por $ih$. Para $h\ge d_p$ se toma cero como principal y el
  error exponencial anterior. El mayorante $e_p(h)$ de esos errores
  integra $O_\delta(1)$. En el producto, cuando están presentes ambos
  principales, sale $-e(tk_p-u k_q)/(\pi^2h^2)$ para $N$ y su conjugado
  para $N^\#$. En cada $J$ el principal es real. De ahí
  $|\Im J|\ll_\delta(e_p(h)+e_q(h))/h$. Cancelando $V(h)$ como antes
  se paga $O_\delta(m)$.

Estos cálculos acotan la suma de los supremos **por pareja**. Salvo en
los usos de (11) se han dado mayorantes integrables tras sumar que admiten
supremos interiores. El promedio de §2.2 añade todos los anchos, lo que
prueba (17). Para centros enteros y períodos impares,
$(-1)^{(j-b_p)/d_p}=(-1)^{j-b_p}$ en cada polo de $p$. Por tanto la
fase $1/2$ y el factor $(-1)^{b_p}$ igualan los residuos a
$(-1)^j/\pi$. Esto alcanza $|R_{pq}(t,u)|=R_{pq}$ simultáneamente.
En las demás fases se usa $|R_{pq}(t,u)|\le R_{pq}$. Quedan (20) y (21).
La suma escalar de (22) incluye la diagonal, que cuenta una unidad por
raíz con su peso, pues el vector normalizado de cosecantes tiene norma
uno. Al agregar el exceso se recupera $s+O(m/n)$, sin separar el exceso
de la densidad de la unión.

## 4. Fases en el borde y observación de celdas

### 4.1. La columna de prueba en (23)–(27)

Aquí se toman **todos** los primos $n^{c_n}<p\le n$, $c_n\to1/e$,
con una clase entera por primo que cubre $I$ junto con las demás. Solo
para los numeradores se añade $(d_0,b_0)=(1,0)$. Para $0\le\theta<1$,
$k_p=\lfloor d_p\theta\rfloor$, $t_p=d_p\theta-k_p$, resulta
$$
 Z_{p,\theta}=e(-k_p z_p)(C_p-i\tau_p)
 =C_p-i\tau_p-2i\tau_p\sum_{l=1}^{k_p} e(-l z_p).
$$
Se deduce multiplicando $\cot(\pi z_p)-i=2i/(e(z_p)-1)$ por
$e(-k_p z_p)$. El residuo siempre es $1/\pi$ y
$Z_{0,\theta}=\cot(\pi z)-i$. Con $\theta$ común los factores dependientes
de $z$ en las dos exponenciales exteriores se cancelan en
$Z_{p,\theta}Z_{q,\theta}^\#=e(\theta(b_p-b_q))A_{p,t_p}A_{q,1-t_q}$.
La matriz de polos se calcula en $I$ con **el grado original**. Si hubiera
un hueco, $Z_0 Z_0^\#$ tendría allí un polo doble sin el correspondiente
polo de $S$. La prueba de autor de (25) no permite ese cambio.

La cobertura da $V(h)\gg\min(h,1)$ en ambos extremos hasta $h=n$.
Se suma en la serie positiva el polo a distancia $1/2$ si $h\le1$ y los
$\lfloor h\rfloor$ enteros cubiertos más cercanos en caso contrario.
Así $v_0=\tanh(\pi h)\ll V(h)$ y las cotas con $V$ siguen siendo válidas
incluyendo la nueva etiqueta en las sumas. En (11) permanece el $G$
original. Los radios donde se usa (16) son a lo sumo $n/2$.

Para $H_1=Cn/\log n\ge m/s$ con $C$ fijo suficientemente grande, hasta
$H_1$ se repite §3.2 si $h<d_p,d_q$. Las estimaciones locales son
uniformes en las fases **cerradas** $[0,1]$. Si $h\ge d_p$ basta
$|A_{p,t}|\ll\tau_p\ll v_p$. Cuando $r_q\le h$ el otro factor es
$O(v_q)$ tanto antes como después de $d_q$. Se paga
$O((s+1)H_1)$ tras cancelar $\sum v_q\ll V$. Si $r_q>h$, se cancela
la suma de $v_p$ y se integra $1/r_q$ sobre $0<h<r_q$.
En las dos orientaciones el coste conjunto es $O(m+1+(s+1)H_1)$.

Para $H_1\le h\le n$, $|G|\ll1$. En cada factor se usa
$$
 |A_{p,t_p}|\le
 2\tau_p\frac{e^{-2\pi h(\theta-k_p/d_p)}}{1-e^{-2\pi h/d_p}} .
$$
En el reflejo aparece $(k_p+1)/d_p-\theta$. Retirar los denominadores
cuesta $O((m+1)/h)$ en cada suma. Las dos sumas son $O(1)$. Si
$\theta\le1/2$ elijo el lado de $k_p+1$ y si $\theta>1/2$ el de $k_p$.
Las fracciones elegidas de los primos están estrictamente entre cero y uno
porque $p$ es impar y grande. Son distintas y reducidas. En la columna
de prueba la distancia correspondiente es $\ge1/2$. Esta elección permite
incluso $t_p=0$ y el acercamiento unilateral a $1$.

En $P'<p\le2P'$ las distancias están en un mismo lado de $\theta$ y se
separan por $1/(4P'^2)$. Al ordenar y sumar la geométrica el coste es
$O(1/P'+P'/h)$, o $O(1/\log n)$ por la masa de los primos. Hasta
$P'\le h/\log n$ la primera cota suma $O(n^{-c_n}+1/\log n)$.
Quedan $O(\log\log n)$ bloques en que se aplica la segunda. Así un
factor en cada producto agregado, incluso en los reflejados, cuesta
$O(\Delta_n+(m+1)/h)$. La horizontal de longitud $n$ a altura $n$ y
las verticales desde $H_1$ cuestan en total
$O(n\Delta_n+(m+1)\log(n/H_1))=O(n\Delta_n)$. No se hace tender la
altura a infinito en esta estimación.

Se obtiene (25), con $\sup_\theta\sum_{p,q}\sup_y$ y la posibilidad de
añadir el supremo en el ancho dentro de la suma. No se ha estimado
$\sum_{p,q}\sup_{\theta,y}$. Al asignar coeficiente $-1$ a la columna
nueva y uno a las demás, el valor de la forma de polos es
$$
 \frac1n\sum_{j\in I}\frac{(D(j)-1)^2}{D(j)}\in[w/2,w].
$$
Con $\mathcal E_y(f)=n^{-1}\sum_{S(\alpha)=y}'|f(\alpha)|^2/B(\alpha)$
en $I^\circ$, sean $U_\theta=\sum_{p\ne0} Z_{p,\theta}-Z_{0,\theta}$ y
$Q_\theta=\sum_{p\ne0}\tau_p\sum_{l=1}^{k_p}e(-l z_p)$. Puesto que
$U_\theta-U_0=-2iQ_\theta$, la desigualdad triangular para
$\mathcal E_y^{1/2}$ da exactamente el coeficiente uno de $w$ en (23).
Por cobertura, $1+w=s+O(m/n)$, de modo que $w=o(1)$.
Cambiar a una subbanda de **frecuencias** cuesta a lo sumo un factor
cuatro en energía. La identidad no separa subfamilias de primos.

### 4.2. El conjunto común en (30)–(32)

Extiendo las clases por periodicidad a todos los enteros, $g(l)=D(l)-1$.
Para $H_j=\sum_l |g(l)|/(1+|j-l|)^2$, la parte interior suma $O(nw)$
por cobertura. Una posición exterior a distancia $k$ aporta peso agregado
$O(\min(1/k,n/k^2))$. En las dos bandas $R\le k<2R$ la masa de $|g|$
es a lo sumo $2((s+1)R+m)$. Sumando en $R$ diádico se obtiene (31) con
error $O((s+1)\log(2n)+m)$.

Para $W_\theta=e(\theta z)U_\theta$ cada columna
$e(\theta b_p)A_{p,t_p}$ tiene residuo $e(\theta l)/\pi$ en su retícula.
La derivada y la serie de polos dobles de (32) tienen las mismas partes
principales. La diferencia es entera por columna y su módulo se conserva
al trasladar por $d_p$. La serie converge localmente de forma absoluta
fuera de los polos y decae hacia ambas alturas infinitas, pues la suma
de $(h^2+(x-l)^2)^{-1}$ sobre los enteros es $O(1/|h|)$ para $|h|\ge1$
por comparación integral. La derivada también decae, aun para
$t_p=0$ porque el término constante desaparece al derivar. Liouville
da (32), con el factor $-1/\pi$.

Si $H_j<1/5$, la integralidad impone $g(j)=g(j+1)=0$ por los pesos uno
y $1/4$. En el rectángulo de la celda todas las demás distancias dominan
$(1+|j-l|)/3$. Luego $|W_\theta'|\ll H_j$ a la vez para todo $\theta$, y
en la parte real abierta $B(x)=1+\cot^2(\pi x)+O(H_j)$ por la serie de
la derivada. La cobertura produce una raíz $\alpha_j$ de $S=0$ en cada
$(j,j+1)$. En ella $|W_0|^2=\cot^2(\pi\alpha_j)+(s-1)^2$. Si además
$|\cot(\pi\alpha_j)|>1$, se tiene $|W_0|^2/B\gg1$ y (27) limita el
número de estas celdas. Se retiran solo las dos familias recién descritas.
En el resto $J$, independiente de $\theta$, se tiene $B(\alpha_j)\ll1$ y
$$
 \sum_{j\in J}\sup_{z\ \mathrm{en\ la\ celda}}|W_\theta(z)|^2
 \ll n\mathcal E_0(U_\theta)+\sum_{j\in J}H_j^2
 \ll n(w+\Delta_n).
$$
También $n-|J|\ll n(w+\Delta_n)$, absorbiendo la posición final.
La identidad $-2iQ_\theta=e(-\theta z)W_\theta-W_0$ termina (30)
por acotación del exponencial en la banda compleja fija. El mismo cálculo
para $W_0$ controla el desplazamiento cuadrático medio de las raíces a
los puntos medios, ya que $|\tan(\pi t)|\ge\pi|t|$ para $|t|<1/2$.

## 5. Ley continua, separación de polos y ejemplos

Para $0\le c_p\le1$, $S_c=\sum c_p C_p$, $s_c=\sum c_p\tau_p$,
la exponencial $\exp(-it S_c)$ tiene módulo a lo sumo uno arriba si
$t\ge0$. Mover la integral hasta $H>0$ cuesta $2H/n$ y en esa altura
$|S_c+i s_c|\le m/(\pi H)$. El cambio de la exponencial cuesta
$t m/(\pi H)$, integrando sobre un segmento en el semiplano inferior.
Con $H=\sqrt{tmn}$ para $t>0$, conjugación para $t<0$ y la cota trivial
dos, queda (28). Los polos en la base son un conjunto de medida cero.
La convergencia de las funciones características si $m=o(n)$ se refiere
a medir $x$ continuo. No da el muestreo sobre una fila elegida.

En (29) mantengo fija la lista y el tamaño y uso desplazamientos
$\epsilon h_p$ con los $h_p$ distintos en $(-1/4,1/4)$. Si el nivel
no coincide con los extremos originales, las raíces entre cúmulos
distintos permanecen dentro o fuera del intervalo y convergen con sus
vectores. En un polo de grado $d$ el cambio $x=j+\epsilon z$ produce
$d-1$ raíces nuevas, convergentes tras reescalar a los ceros de
$\sum_{p:X_p(j)=1}(z-h_p)^{-1}$. Se usa convergencia local fuera de
los polos y monotonía en cada intervalo. Los vectores reescalados,
normalizados, son proporcionales a $((z-h_p)^{-1})_p$ en el grupo y
nulos fuera. Tienen suma cero y son ortogonales dos a dos por cociente de
diferencias. Dan la proyección $\operatorname{Id}-\mathbf1\mathbf1^{\mathsf T}/d$.
Así la traza y la suma de módulos fuera de la diagonal del salto son
ambas $w$, y el salto fuera de la diagonal es negativo. Para $a>0$ se
promedia por $P_a$ con dominación por la cuenta de polos con multiplicidad
más dos, a lista fija. Se eliminan las excepciones de borde.

* Tomar todas las clases de período impar $d$ da
  $S=\cot(\pi z)$ por residuos y límites en altura. En períodos completos
  (1) es exacta repitiendo el intervalo. En (17) se aplica el mismo
  razonamiento a las entradas con signos para $t=u=1/2$.
* Para los primos $n^u<p\le n^v$, $1/e<u<v<1/2$, la elección cero tiene
  $D\le2$ en $I$, pues $3u>1$. Por el resto chino y el error total
  $O(n^{2v-1})$ por sitio en las parejas distintas, $w\to\log^2(v/u)/2$.
  Perturbar con centros reales separados elimina todas las coincidencias
  y conserva (28). La elección de $\epsilon_n$ en el §6.3 es válida
  por límite para cada lista finita. No es una asignación de residuos
  enteros. Con $d=\lfloor\sqrt n\rfloor$ repetido y
  $\lfloor d\log(v/u)\rfloor$ clases distintas se tiene pérdida cero,
  $m=o(n)$ y la misma ley límite para pesos uno. Falta el recuento por
  pareja de primos.
* En el proceso de colores del §6.4, $d$ impar divide $n$,
  $K=\lfloor d^{1/4}\rfloor$, $r=\lfloor d/K^2\rfloor$. Con número fijo
  de colores de masas $s_a>0$ que suman uno, los $r$ sitios especiales
  tienen grado $K+O(1)$. Los demás, de grado uno, aportan la distribución
  prescrita salvo redondeo $O(1)$ por color. Por $r/d\sim K^{-2}$ la
  pérdida es $\sim1/K$ y los segundos momentos factoriales por grupos
  son $s_a s_b+o(1)$, también en la diagonal de colores. Tras la traslación
  uniforme se obtiene estacionariedad. La etiqueta de cada copia es
  distinta. Falta la condición de un período primo diferente por etiqueta.
  En (25) los productos de columnas son periódicos por (24) y a altura
  infinita desaparecen para cada $\theta$ fijo, pues en cada producto
  aparece una fase $1-t_q>0$ o $1-t_p>0$. Las verticales se cancelan y
  (25) es exacta por períodos. Se deduce (23) con cota $w$, y la prueba
  de (30) sigue valiendo porque $\sum_{j=1}^n H_j\ll nw$ por periodicidad.

**Precisión sobre (20).** La igualdad exacta en períodos completos para
«las entradas con signos» no se extiende al supremo libre de su segunda
línea. Para $d=n=3$ y las tres clases distintas, $w=0$, $S=\cot(\pi z)$.
En $y=a=0$ las raíces son $1/2,3/2,5/2,7/2$, con medio peso en las dos
exteriores y $B=1$. Para $b_p=0$, $b_q=1$, $t=2/3$, $u=1/2$,
$\zeta=e(1/36)$, la suma directa da
$$
 L_{pq}^{(0)}(0;t,u)=\frac{2}{27}(-\zeta+\zeta^3+\zeta^5-\zeta^7)
 =-\frac{2}{27}\zeta(1-\zeta^2)(1-\zeta^4)\ne0.
$$
El producto cambia por $e(1/6)$ al trasladarlo tres unidades. El ejemplo
persiste con un número de períodos congruente con uno módulo seis, con
la normalización correspondiente. Es compatible con el error de (20).

**Orden de elección.** Incluso en los enteros de una cobertura periódica
las dos posiciones del supremo dan resultados distintos. Añádanse a una
columna de período uno dos copias de $0\bmod3$ y una de $1\bmod3$.
Para los sitios $0,1,2$ y las tres posibilidades de $\lfloor3\theta\rfloor$,
la tabla de $|Q_\theta|^2$ por filas es
$(0,1/3,1)$, $(0,1/3,0)$, $(0,1/3,1)$. El máximo de la media es $2/3$,
y la media de los máximos $7/9$. Es un contraste de operaciones, sin
afirmar una violación de (23) en sus raíces ni de (30) en sus celdas.

## Anexo A · Resultado adicional del revisor, pendiente de lectura

### A.1. Comparación de la energía y el número de defectos

Sea $c_n\to1/e$ y sea $\mathcal P$ cualquier subconjunto de los primos
$n^{c_n}<p\le n$. Se elige una clase entera por primo de $\mathcal P$.
Se forman $m,s,D,Q_\theta$ solo con esa familia, incluso vacía. Defino
$$
 \mathcal R_j=\{z:j\le\Re z\le j+1,\ |\Im z|\le1\},\qquad
 \sigma=\frac1n\sum_{l\in I}|D(l)-s|,\qquad L=\log n .
$$
No exijo cobertura. Para $J\subset\{1,\ldots,n-1\}$ escribo el
miembro izquierdo de (30) como
$$
 \Phi(J)=\frac{n-|J|}n+
  \sup_{0\le\theta<1}\frac1n\sum_{j\in J}
                 \sup_{z\in\mathcal R_j}|Q_\theta(z)|^2 .
$$
En $\Phi^+(J)$ se permite
$\theta=\theta(j)$ constante por tramos de enteros consecutivos, cada
uno de longitud al menos $n/\sqrt L$, formando una partición de
$\{1,\ldots,n-1\}$. La partición y los cortes se escogen en el supremo
después de $J$. Se cumple
$$
                 \min_J\Phi^+(J)\ll \sigma+1/L .                       \tag{A1}
$$
Para la lista completa, sea $h=n^{-1}\#\{j\in I:D(j)=0\}$. Entonces
$$
 \begin{split}
        w+h&\ll\min_J\Phi(J)+m/n,\\
        \min_J\Phi(J)&\le\min_J\Phi^+(J)\ll w+h+1/L.
 \end{split}                                                          \tag{A2}
$$
En particular una separación fija para (30) detectaría precisamente la
imposibilidad de tener simultáneamente $w,h\to0$, aun sin cobertura.
En el sentido directo bastan (A1) y
$\sigma\le w+h+|1-s|\le2(w+h)+m/n$, pues $1+w-h=s+O(m/n)$ con
constante de redondeo uno. La comparación inversa usará dos observaciones
de los cortes comunes en los enteros, la última suma y la media.

### A.2. Una estimación discreta con el mismo conjunto excluido

Para sucesiones finitas en $\mathbb Z$ escribo
$$
 Tu(j)=\sum_{l\ne j}\frac{u(l)}{j-l},\qquad b(k)=(1+|k|)^{-2}.
$$
Dada $f$ finita, hay un conjunto $E_f$ de cardinal $\ll\|f\|_1$ tal que
$$
 \sup_{|u|\le |f|}\sum_{j\notin E_f}
       \left(|Tu(j)|^2+|(b*|f|)(j)|^2\right)\ll\|f\|_1 .                \tag{A3}
$$
El supremo se toma sobre una sola $u$ para toda la suma. Las normas en
este apartado son sin normalizar.

Doy los detalles de la descomposición de Calderón–Zygmund para conservar
la independencia del conjunto excluido. Tomo los intervalos diádicos
maximales $K$ con $\sum_K|f|>|K|$. Son disjuntos, su longitud total es
a lo sumo $\|f\|_1$ y cada suma es $\le2|K|$ por el intervalo padre.
Fuera de ellos $|f|\le1$. Si $r_K=|K|$ y $a_K$ es su centro, excluyo
$|j-a_K|\le2r_K$ para cada $K$. Sustituir $u$ en cada $K$ por su media
da una parte de norma cuadrada $\le2\|f\|_1$. La norma de $T$ en
$\ell^2$ es a lo sumo $\pi$ por Parseval, pues en $(0,1)$ el multiplicador
$2\pi i(t-1/2)$ tiene coeficientes de inversión $1/k$ para $k\ne0$
y cero en el origen. Para $b$ basta la suma absoluta.

La diferencia en $K$ tiene suma cero y norma uno a lo sumo $4r_K$.
Al restar $1/(j-a_K)$ dentro de $T$ se acota su contribución exterior
por un múltiplo de
$\lambda_K(j)=r_K^2/(r_K+|j-a_K|)^2$. El mismo mayorante sirve para
$b*(|f|1_K)$, sin cancelación. Para $r_M\le r_K$,
$$
 \sum_j\lambda_K(j)\lambda_M(j)\ll r_M\lambda_K(a_M).
$$
Si la distancia de centros es $\le r_K$ basta sumar $\lambda_M$.
En otro caso se separa según cuál de las distancias al punto $j$ sea
al menos la mitad de la distancia de centros. Las dos cotas son
$O(r_K^2 r_M/|a_K-a_M|^2)$ y $O(r_M^2 r_K/|a_K-a_M|^2)$.
Además $r_M\lambda_K(a_M)\ll\sum_{j\in M}\lambda_K(j)$.
Por disjunción, sumar primero en $M$ cuesta $O(r_K)$.
Se concluye $\|\sum_K\lambda_K\|_2^2\ll\sum_K r_K$ y (A3). La parte
de $b*|f|$ procedente del exterior de los $K$ se acota por la norma dos.

### A.3. Localización en los dos extremos y en el centro

En este apartado $R$ denota una longitud. Sea $R_0$ la primera potencia
de dos $\ge n/L$ y $R_*$ la última $\le n/\sqrt L$. Para $n$ grande
$R_0<R_*$ y $2R_*<n$. Con $d(j)=\min(j,n+1-j)$ se retiran primero los
$j$ con $d(j)<R_0$. Para cada $R=R_0,2R_0,\ldots,R_*/2$, los sitios
con $R\le d(j)<2R$ forman dos bloques, uno de cada lado. El intervalo
central $d(j)\ge R_*$ se divide en bloques consecutivos de longitud
$R_*$ y uno final posiblemente menor, todos con escala $R_*$.

Para cada bloque $B$ de centro $a_B$ y escala $R$, uso
$\chi_B(l)=\chi((l-a_B)/R)$, con $0\le\chi\le1$ suave, uno en
$[-1/2,1/2]$ y cero fuera de $[-3/4,3/4]$. Vale uno en $B$ y está
soportada en $I$ pues $d(a_B)\ge R$. En los bloques laterales
$R/4\le d(l)\le3R$ en el soporte. Las ventanas centrales se solapan un
número acotado de veces, incluso con el último bloque. Por tanto
$f_B(l)=\chi_B(l)(D(l)-s)$ satisface
$\sum_B\|f_B\|_1\ll n\sigma$. Este corte elimina ambos exteriores antes de
estimar las frecuencias.

Sea $\kappa_\theta(t)=\int_0^\theta e(-ut)\,du$ y
$U_{B,\theta}(z)=\sum_l f_B(l)\kappa_\theta(z-l)$.
Para $j\in B,\ z\in\mathcal R_j$, usando
$\kappa_\theta(t)=(1-e(-\theta t))/(2\pi i t)$ con valor continuo en cero,
$$
 |U_{B,\theta}(z)|\ll
 |T f_B(j)|+|T(e(\theta\,\cdot)f_B)(j)|+(b*|f_B|)(j).
$$
Para $|j-l|\ge3$ el cambio del inverso de $z-l$ por el de $j-l$
cuesta $O(b(j-l))$. Para los demás sitios se acotan la integral y los
términos de $T$ por constantes. Los exponenciales están acotados en la
banda. Se retira $E_{f_B}$ dentro de cada bloque y queda un conjunto
común $J$ con $n-|J|\ll n/L+n\sigma$. Por (A3),
$$
 \sum_B\sup_{0\le\theta<1}\ \sum_{j\in J\cap B}
               \sup_{z\in\mathcal R_j}|U_{B,\theta}(z)|^2\ll n\sigma.    \tag{A4}
$$
Cada bloque tiene longitud a lo sumo $n/\sqrt L$. Cualquier asignación
por tramos de (A1) usa en él a lo sumo dos cortes. El coste sigue acotado
por dos veces la izquierda de (A4), con $J$ ya fijo.

### A.4. Error al recuperar las frecuencias, incluidos los primos altos

Por la expansión finita de cada indicadora en los enteros,
$$
 D(l)-s=\sum_{p\in\mathcal P}\frac1p\sum_{k=1}^{p-1}
                           e\bigl(-k(l-b_p)/p\bigr).
$$
Cada frecuencia $a=k/p$ tiene peso $1/p$ y fase $e(a b_p)$.
Defino $K_j(t)=\sum_l\chi_B(l)e(t(l-j))$ para $j\in B$.
Su integral en $[-1/2,1/2]$ es $\chi_B(j)=1$.
Para $\|t\|$ la distancia al entero más cercano,
$$
 |K_j(t)|\ll R(1+R\|t\|)^{-3}.
$$
En efecto, la cota trivial es $O(R)$ y la suma absoluta de las terceras
diferencias es $O(R^{-2})$ por la derivada tercera de la ventana.
Multiplicar por $(1-e(t))^3$ da la otra cota.

Escribo $z=j+\xi$. Tras retirar de $U_{B,\theta}$ la fase, el peso y
$e(-az)$ de esta frecuencia, su multiplicador es
$$
 \int_0^\theta e(-(u-a)\xi)K_j(u-a)\,du.
$$
Difiere de $1_{\{a\le\theta\}}$ en
$$
 O\bigl(R^{-1}+(1+R\|a\|)^{-2}+(1+R|\theta-a|)^{-2}\bigr).              \tag{A5}
$$
En $|u-a|\le1/2$, sustituir la exponencial por uno cuesta $O(R^{-1})$
por el primer momento del mayorante. Si el tramo contiene el origen
en la variable $u-a$, se estiman las dos colas omitidas. En caso
contrario se estima la cola que sí se integra. En $1/2<|u-a|\le1$
la distancia al entero vecino es al menos $\|a\|$ porque $0\le u\le1$.
Integrar el mayorante da (A5), también en el salto $a=\theta$.
La parte imaginaria acotada de $z$ solo cambia constantes.

La suma con pesos $1/p$ de los dos primeros errores es $O(m/R)$.
Para el segundo se usa
$\sum_{k\ge1}(1+R k/p)^{-2}\le p/R$ en ambos extremos de frecuencia.
Para el tercero divido en bloques diádicos $P<p\le2P$, de tamaño $m_P$.
Las fracciones distintas se separan por $1/(4P^2)$, pues los denominadores
son primos distintos o se trata de numeradores distintos con igual
denominador. Por orden de distancias, y alternativamente sumando en cada
progresión de paso $1/p$, el coste del bloque se acota por
$$
  \sum_{p\text{ del bloque}}\sum_{k=1}^{p-1}\frac{(1+R|\theta-k/p|)^{-2}}{p}
 \ll\min\left(\frac1P+\frac{P}{R},\,
                      \frac1L+\frac{m_P}{R}\right).                    \tag{A6}
$$
Para la segunda cota $m_P/P\ll1/L$ porque
$P\ge n^{c_n}/2$. Hasta $P\le R/L$ la primera suma
$O(n^{-c_n}+1/L)$. Por encima quedan $O(\log L)$ bloques ya que
$R\ge n/L$. Sumando la segunda queda, uniformemente en todas las clases,
$$
 \sup_{\theta,\ j\in B,\ z\in\mathcal R_j}
 |Q_\theta(z)-U_{B,\theta}(z)|\ll \Delta_n+m/R .
$$
De los dos extremos sale $\sum_{R<R_*}2R(m/R)^2\ll m^2/R_0$.
El centro aporta a lo sumo $n m^2/R_*^2$. Ambos son $O(n/L)$,
al igual que $n\Delta_n^2$. Con (A4) queda (A1), y con el redondeo
de (A2) su cota superior. El punto espacial se puede elegir en cada
celda. La modulación de $T$ ha de ser común en cada suma de (A4).

### A.5. Converso mediante los polos de una suma racional

Vuelvo a la lista completa, $s\to1$. Escribo $g_+=(D-1)_+1_I$,
$g_-=1_{\{D=0\}}1_I$, $M=\sum g_+=nw$, $H=\sum g_-=nh$,
$k=|\operatorname{supp}g_+|$. Para todo $J$, el último corte
$\theta=1-1/n$ incluye todos los numeradores $1,\ldots,p-1$. En los
enteros $Q_\theta=D-s$. Para $n$ grande, $|D-s|\ge1/2$ si $D\ne1$, así
$$
                  H+k\ll n\Phi(J).                                     \tag{A7}
$$
También se tiene la identidad puntual
$$
 Y(j)=-2\pi\Im \int_0^1 Q_\theta(j)\,d\theta
     =\operatorname{pv}\sum_{l\ne j}\frac{D(l)-s}{j-l}.                 \tag{A8}
$$
El valor principal se toma simétrico alrededor de $j$. Para
$r=e(-(j-b_p)/p)\ne1$, la suma $\sum_{a=1}^{p-1}(1-a/p)r^a$
vale $r/(1-r)=-1/2-(i/2)\cot(\pi(j-b_p)/p)$, por la serie geométrica
y su derivada. Si $r=1$ es real. La expansión de la cotangente usada en
§3.1 da (A8). Cambiar de sumación simétrica en el índice de una retícula
a simétrica en distancia altera a lo sumo un número acotado de términos
finales por clase, al tomar el representante más próximo. En una
retícula que pasa por $j$, retirar el propio sitio deja suma simétrica
nula. La constante $s$ tiene valor principal cero.

Por Cauchy, $\sum_{j\in J}|Y(j)|^2\le4\pi^2 n\Phi(J)$.
En cada intervalo de enteros la suma de $D-s$ tiene módulo $\le m$
por redondeo, incluso fuera de $I$. Sumar por partes en las dos colas
de (A8) da
$$
 Y(j)=Tg_+(j)-Tg_-(j)+(1-s)T1_I(j)+O(m/d(j)),\qquad j\in I.
$$
La parte exterior supera en módulo uno en $O(m)$ sitios como máximo.
Las normas dos al cuadrado de $Tg_-$ y $(1-s)T1_I$ son a lo sumo
$\pi^2 H$ y $\pi^2 n(1-s)^2$. Con (A7), para $t=16$,
$$
 \#\{j\in I\setminus\operatorname{supp}g_+:|Tg_+(j)|>t\}
     \ll n\Phi(J)+m+n(1-s)^2 .                                         \tag{A9}
$$

Para la cota inferior uso la ley de Boole y explicito el paso a enteros.
Si $M>0$, defino $F(x)=\sum_{l:g_+(l)>0}g_+(l)/(x-l)$.
Para $t>0$ el conjunto $F>t$ se compone de un intervalo a la derecha
de cada polo, hasta la raíz siguiente de $F=t$. La suma de esas raíces
es $\sum_{l:g_+(l)>0}l+M/t$ por el coeficiente de segundo mayor grado
tras multiplicar por el denominador. La longitud total es $M/t$.
Para $F<-t$ se obtiene lo mismo a la izquierda.

Si $t>2M/n$, en $x>n+1/2$ los polos de la mitad izquierda cuestan
$\le2M/n$, y los restantes a lo sumo su masa dividida por
$x-(n+1/2)$. En $x<1/2$ se intercambian los lados. Se asigna el
posible polo central a una sola mitad. La longitud exterior total es
a lo sumo $M/(t-2M/n)$. Intersectar los $2k$ intervalos con $I^\circ$
y contar enteros pierde a lo sumo $2k$, incluso si un extremo ya es
entero. Por tanto el cardinal de (A9) domina
$$
                 \frac{2M}{t}-\frac{M}{t-2M/n}-2k .
$$
Como $M\le2n$ para $n$ grande, a $t=16$ resulta $M/24-2k$.
Para $M=0$ la cota es inmediata. Se deduce
$M+H\ll n\Phi(J)+m+n(1-s)^2$.
El último término es $\le|1-s|(M+H+m)$ por el redondeo y
$|1-s|\to0$. Se absorbe y queda la primera línea de (A2).

### A.6. Dos cortes próximos con descarte de celdas

Vuelvo a cualquier subfamilia $\mathcal P$. Para $0\le d\le1$ pongo
$$
 \Psi_d(J)=\frac{n-|J|}n+
 \sup_{\substack{0\le\alpha\le\beta<1\\\beta-\alpha\le d}}
   \frac1n\sum_{j\in J}\sup_{z\in\mathcal R_j}
                     |Q_\beta(z)-Q_\alpha(z)|^2 .
$$
Sin hipótesis de cobertura ni de pérdida se cumple
$$
                \min_J\Psi_d(J)\ll\frac{1+\log(1+nd)}{\log n}.          \tag{A10}
$$
Vale incluso permitiendo dos perfiles de cortes como en (A1), si su
distancia es $\le d$ en cada sitio. El conjunto $J$ puede depender
de $d$ y de las clases, y se elige antes de los dos perfiles.

Corto los denominadores en $R=n/(1+nd)$, de modo que $Rd<1$.
En un bloque $P<p\le2P$ el peso de las frecuencias $k/p$ en un intervalo
de anchura $d$ se acota por
$$
 \min\bigl(1/P+4P d,\ m_P(1/P+d)\bigr).                                \tag{A11}
$$
Basta contar puntos separados por $1/(4P^2)$, o numeradores por primo.
En $p\le R$ uso la primera cota para $P\le R/L$, con suma
$O(n^{-c_n}+1/L)$, y la segunda en los $O(\log L)$ bloques restantes,
con $O(1/L)$ por bloque. Esto incluye el bloque cortado. Puesto que
$|e(-az)|\le e^{2\pi}$ en las celdas para $0<a<1$, la aportación total
a la diferencia es $O(\Delta_n)$ **punto a punto**.

En la familia alta $p>R$ la masa recíproca $s_>$ es
$O((1+\log(1+nd))/L)$ por el número de bloques entre $R$ y $n$ y
el tope de primos por bloque no vacío. La media de $|D_>-s_>|$ es
$\le2s_>+m/n$ por positividad. Aplico (A1) a esta única familia. Su
mismo $J$ sirve para ambos cortes y se paga a lo sumo cuatro veces la
cota de energía. Al incorporar la parte baja basta $\Delta_n^2\ll1/L$.
Se ha probado (A10).

En particular si $\log(1+nd)=o(\log n)$, aun el peor par de cortes
sobrevive con coste $o(1)$ en algún conjunto común de densidad uno,
para todas las asignaciones. Esto excluye deducir una separación fija
**solo de esas diferencias** si se puede retirar cualquier conjunto
de densidad cero. No afirma esa cota para todo $J$ impuesto previamente.

### A.7. Umbral uniforme sin descarte

Con todos los sitios $1\le j<n$, sin el término de descarte, se cumple
$$
 \sup_{\substack{0\le\alpha\le\beta<1\\\beta-\alpha\le d}}
 \frac1n\sum_{1\le j<n}\sup_{z\in\mathcal R_j}
 |Q_\beta(z)-Q_\alpha(z)|^2\ll
                   \Delta_n^2+\frac{nd}{(\log n)^2}.                   \tag{A12}
$$
En particular el ensayo sin descarte también falla para $d=o(L^2/n)$.
Las clases centradas muestran que el umbral $L^2/n$ es óptimo en orden
para que el lado izquierdo sea $o(1)$ uniformemente, sin descarte.

Para probarlo, en cada bloque $P$ escribo la diferencia como
$F_P(z)=\sum_a c_a e(-az)$, con $a=k/p$ en $(\alpha,\beta]$,
$|c_a|=1/p$. Divido $[0,1)$ en cajas de longitud $1/n$ y llamo $W_i$
a la suma de estos módulos en la caja $i$. Se tiene
$$
        \frac1n\sum_{1\le j<n}\sup_{\mathcal R_j}|F_P|^2
                      \ll \sum_i W_i^2 .                               \tag{A13}
$$
Por la desigualdad del valor medio para $|F_P|^2$ en discos de radio
uno alrededor de los máximos, la suma se acota por un múltiplo de
la integral sobre $0\le\Re z\le n+1$, $|\Im z|\le2$, con solapamiento
acotado. A altura fija uso un mayorante suave no negativo de soporte
compacto $\psi(x/n)$, con $\psi\ge1$ en $[0,2]$. Tras dividir por $n$,
dos integraciones por partes acotan cada producto cruzado por
$C|c_a c_b|/(1+n^2|a-b|^2)$. Los factores de altura son acotados.
Se agrupa por cajas y se suma mediante
$2W_i W_k\le W_i^2+W_k^2$ y la serie de $(1+|i-k|)^{-2}$. Esto da (A13).

Se estima $\sum_i W_i^2$ por $\max_i W_i\sum_i W_i$, aplicando
(A11) con anchos $1/n$ y $d$. Sumo las **raíces cuadradas** de (A13)
por desigualdad triangular. Para $P\le n/L$ cada raíz cuesta
$$
 \ll\sqrt{(1/P+P/n)(1/P+Pd)}
 \ll 1/P+\sqrt d+1/\sqrt n+P\sqrt{d/n}.
$$
La suma es $O(n^{-c_n}+L\sqrt d+L/\sqrt n+\sqrt{nd}/L)$.
En los $O(\log L)$ bloques superiores, la otra cota de (A11) da
$O((1+\sqrt{Pd})/L)$ por bloque, con suma
$O(\Delta_n+\sqrt{nd}/L)$. Así se obtiene (A12).

Para la escala $d=L^2/n$ y la familia completa, tómese
$b_p=\lfloor n/2\rfloor$ para todo $p$, $\alpha=0$, $\beta=d$.
Hay $\gg n/L$ primos en $(\lambda n,n]$ para alguna constante
$\lambda>0$. En efecto, $\binom{2r}r\ge4^r/(2r+1)$ y la contribución
logarítmica de cada primo al binomio es a lo sumo $\log(2r)$, pues
cada potencia contribuye a la valoración a lo sumo uno. Con
$r=\lfloor n/2\rfloor$ se deduce $\pi(n)\gg n/L$ y se resta el tope de
$\pi(\lambda n)$ eligiendo $\lambda$ pequeña. En $|j-b_p|\le1/(8d)$
todas las fases tienen parte real al menos $1/\sqrt2$. Cada primo de
esa franja aporta masa $\lfloor pd\rfloor/p\ge d/2$. En
$\gg1/d$ sitios el módulo es $\gg nd/L$, lo que da energía
$\gg nd/L^2$, de orden al menos constante. Esos sitios tienen densidad
cero, en consonancia con (A10). Este ejemplo es una elección legal de clases, sin reclamar
cobertura.

### A.8. Ventanas de cualquier anchura decreciente en una asignación con pérdida positiva

El alcance de (A10) es uniforme en las asignaciones. Si se busca **alguna**
asignación que impida forzar una discrepancia fija con ventanas de
anchura decreciente, se puede ir más lejos. Para la familia completa
escribo $\delta=n^{-c_n}$ y $\omega(x)=x\log(8/x)$ en $0<x\le2$.
Para todo $n$ suficientemente grande existe una elección de una clase por
primo con $h,w\ge1/10$ y
$$
 \frac1n\sum_{j=1}^{n-1}
 \sup_{\substack{0\le\alpha\le\beta<1\\ z\in\mathcal R_j}}
 \frac{|Q_\beta(z)-Q_\alpha(z)|^2}{\omega(\beta-\alpha+\delta)}
 \ll 1 .                                                               \tag{A14}
$$
La misma elección sirve para todos los anchos y permite ambos cortes
elegidos por celda, sin retirar celdas. Así las diferencias con
$\beta-\alpha\le d_n\to0$ tienen energía $o(1)$ en este ejemplo.
La última suma completa sigue detectando los huecos por (A7).
El ejemplo no es una cobertura.

**Incrementos en un punto.** Elijo $b_p$ independientes uniformes módulo
$p$. Fijo $z$ con $|\Im z|\le2$. En un intervalo $A=(\alpha,\beta]$
de longitud $d$ en $[0,1]$ uso los numeradores $1\le k<p$ con $k/p\in A$,
incluido el caso auxiliar $\beta=1$ con esta convención. Denoto la
contribución del primo por $X_p(A,z)$, usando $X_p$ solo en este apartado
para la variable compleja. Son independientes entre primos y centradas.
Como $|e(-kz/p)|\le e^{4\pi}$, por ortogonalidad en cada primo se cumple
$$
 \begin{split}
 |X_p(A,z)|&\le e^{4\pi}(d+1/p),\\
 \sum_p\mathbb E|X_p(A,z)|^2
  &=\sum_p\frac1{p^2}\sum_{k/p\in A}|e(-kz/p)|^2
    \ll \sum_p (d/p+1/p^2)\ll d+\delta .
 \end{split}
$$
Pongo $X(A,z)=\sum_p X_p(A,z)$ y $r=d+\delta$. Para $v\ge1$ se obtiene
$$
 \Pr\{|X(A,z)|>C(\sqrt{rv}+rv)\}\le4 e^{-v} .                         \tag{A15}
$$
En efecto, para cada componente real centrada $Y_p$, se tiene
$|Y_p|\le C_0r$ y $\sum_p\mathbb E Y_p^2\le C_0r$ con una constante
absoluta. Para $|\lambda|\le1/(C_0r)$, la cota
$e^t\le1+t+t^2$ en $|t|\le1$ da
$\mathbb E e^{\lambda\sum Y_p}\le e^{C_0r\lambda^2}$.
Basta Markov con
$|\lambda|=\min(\sqrt{v/(C_0r)},1/(C_0r))$ en ambos signos y ambas
componentes, aumentando $C$.

**Todos los cortes.** Sea $K$ el entero con $\delta\le2^{-K}<2\delta$.
En los intervalos diádicos $(a2^{-l},(a+1)2^{-l}]$ de nivel
$0\le l\le K$ se toma $v=3(l+1+t)$ en (A15), $t\ge0$. Hay $2^l$
intervalos en cada nivel. Para los intervalos arbitrarios de longitud a
lo sumo $2^{-K}$ hay a lo sumo $(n^2+1)^2$ incrementos distintos,
pues los numeradores disponibles son menos de $n^2$. Se usa (A15)
con $v=8(\log n+1+t)$ en un representante por incremento. Por unión,
salvo probabilidad $O(e^{-t})$, simultáneamente
$$
 |X(A,z)|\ll
 \begin{cases}
 (1+t)\sqrt{\omega(2^{-l})},& A\ \text{diádico de nivel }l\le K,\\
 (1+t)\sqrt{\omega(\delta)},& |A|\le 2^{-K}.
 \end{cases}
$$
Aquí $r\le2\cdot2^{-l}$ en el primer caso y $r<3\delta$ en el segundo.
Se usa $\log(1/\delta)\asymp\log n$ y que $x\log(8/x)$ está acotada en
$(0,2]$, para absorber el término lineal $rv$.

Todo intervalo de longitud $d$ se descompone en a lo sumo dos intervalos
diádicos de cada nivel con $2^{-l}\le d$, $l\le K$, y dos fragmentos
finales de longitud $\le2^{-K}$. Basta tomar los intervalos diádicos
maximales contenidos en él hasta esa resolución. La suma de
$\sqrt{\omega(2^{-l})}$ sobre esos niveles es $O(\sqrt{\omega(d)})$
para $d>0$, por convergencia de $\sum_{u\ge0}2^{-u/2}\sqrt{1+u}$.
Como $\omega$ es creciente, se concluye, integrando en probabilidad la
cola del múltiplo de $(1+t)^2$,
$$
 \mathbb E\sup_A \frac{|X(A,z)|^2}{\omega(|A|+\delta)}\ll1.             \tag{A16}
$$
Se puede tomar el supremo sobre extremos racionales por continuidad por
la derecha de las sumas parciales con los saltos incluidos, o agrupar
por cada conjunto de frecuencias y tomar el ínfimo de los anchos que lo
producen.

**Celdas y elección de la lista.** Cada incremento es una función entera
de $z$. Por el valor medio en discos de radio uno, el supremo
de la razón de (A16) en una celda se acota por una constante veces la
integral del supremo puntual sobre
$[j-1,j+2]+i[-2,2]$. Estas regiones se solapan un número acotado de veces.
Por (A16) y Tonelli la esperanza del miembro izquierdo de (A14) es
$O(1)$. Por otra parte
$\mathbb E h=\prod_p(1-1/p)\to e^{-1}$ porque $s\to1$ y
$\sum_p 1/p^2\le s\delta$. Puesto que $0\le h\le1$, la probabilidad
de $h\ge1/5$ se separa de cero. Por Markov, tomando una constante
suficientemente grande en (A14) se conservan realizaciones con
$h\ge1/5$. En ellas $w=h+s-1+O(m/n)\ge1/10$ para $n$ grande.
Esto prueba (A14) con una sola elección por primo.

La obstrucción de (A14) afecta a una minoración exigida **para todas las
asignaciones** mediante ventanas de anchura decreciente, aun al escoger
las ventanas por sitio. No excluye una prueba que use además cobertura
u otras restricciones sobre esas asignaciones. En (A10), en cambio,
la pequeñez con descarte para anchos $n^{-1+o(1)}$ ya es universal.

## 6. Comprobaciones, alcance y relevo

### 6.1. Control independiente

El [programa de revisión](control.py) usa aritmética exacta de la biblioteca
estándar, sin importar rutinas del autor. Huellas SHA-256 del programa y
de los cinco controles de la ficha.

```text
2bf442c3b047868a26096d683d499be2815f0b86d765f8853966341563f56eb8  research/reviews/lectura_cotangente/control.py
309ece940730ab5c7bb6665d6fd00b347c08a9679ec9cd8d2d8cafccd3157b0d  research/packets/producto_analitico/verificar.py
e2686aea3e6e69f68ddbc584dac1fa37bccff910766b88d326124c904fb78cb6  research/packets/proceso_colores/verificar.py
8718ebd3c274d6fe11c5b2674e7617f910a1b9b9ad943b36aba97cf618504419  research/packets/giros_comunes/verificar.py
70e8df110926784f3d1123392dbcc2877cc2814d28a00258f8f1548c93dfb743  research/packets/energia_espectral/verificar.py
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
```

1. **Niveles y extremos.** Para $a,b$ copias de las clases par e impar
   uso $Y=\cot(\pi x/2)$, $S=(aY-b/Y)/2$. Dada una raíz racional
   $t>0$, la otra es $-b/(at)$. Evalúo las sumas de (1) sobre un período,
   con $Y=1$ en los dos extremos. Pruebo (12) en puntos racionales
   adicionales con $\cot(\pi(x-\alpha)/2)=(Yt+1)/(t-Y)$ y verifico la
   masa de la inversa. La mutación da peso uno a ambos extremos en
   lugar de medio. Ya $a=b=t=1$ da $5/4$ frente a uno.
2. **Fases.** En $\mathbb Q[\zeta]$, $\zeta=e(1/36)$, reduzco por
   $\zeta^{12}-\zeta^6+1=0$. Para $r$ de orden $d>1$,
   $(1-r)^{-1}=-\sum_{k=1}^{d-1} k r^k/d$. Esto da las cotangentes
   y las fases exactas. Uso períodos uno y tres con multiplicidad
   total constante $m_0$, de modo que $S=m_0\cot(\pi z)$. Pruebo cinco
   desplazamientos de raíces y cinco cortes, incluidos pisos exactos,
   la columna de período uno con denominador intacto, los signos, la
   diferencia de fases del §5, la media de (A8) y la tabla de máximos.
   Con los tres centros reales de §3.1 y $n=2$ pruebo las siete raíces
   de peso total seis, la derivada y las 45 entradas de (17) para cinco fases
   comunes. En efecto $S=3\cot(3\pi z)$ por suma de cotangentes y
   $B=9$ en el nivel cero.
3. **Salto.** Compruebo la proyección de (29) para polos
   $(0,8)$, $(0,3,8)$ y $(-7,-1,1,7)$ con raíces racionales explícitas.
   Un cambio afín común los lleva al intervalo requerido sin cambiar
   los vectores normalizados salvo signo común.
4. **Anexo.** En 1 155 configuraciones de hasta tres polos sobre 181
   sitios cuento directamente los enteros con valor absoluto mayor que
   ocho y comparo con ambas cotas de longitud de §A.5, con error $2k$.
   En 945 casos la cota inferior es positiva. En 320 ventanas de primos
   $n^{1/3}<p\le n$ verifico las dos cotas de (A11) y el paso de masas a
   suma de cuadrados en cajas. Hay 158 coincidencias con extremos.
   En 50 combinaciones de punto y ventana recorro las seis elecciones
   para $p=2,3$ y compruebo la media, la varianza del incremento y la
   media de huecos. Son ensayos de las identidades finitas.

### 6.2. Ejecuciones y cotejo final

Con Python 3.12.14 ejecuté para cada `ruta` de los siete programas los
cuatro comandos siguientes. Para los casos negativos el código esperado
es 10.

```sh
python3 "$ruta"
python3 -O "$ruta"
python3 "$ruta" --self-test
python3 -O "$ruta" --self-test
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
```

Las 28 ejecuciones dieron código 0 con `CONTROL_OK` o código 10 con
`VIOLATION:` en la salida estándar, según el modo, sin salida de error
y con los mismos bytes al optimizar. Se aplicaron 8 segundos por
ejecución y un límite de espacio de direcciones de 2 GiB. Las dos
salidas del autor y las dos de este control fueron

```text
CONTROL_OK niveles, cot, csc, cortes (32, 396, 124, 2240) saltos (16, 568) bloques 4095 colores 45
VIOLATION: peso 1/D ((1, 0), (1, 0), (1, 0)) 0 0 0 4/3 4
CONTROL_OK niveles (500, 623, 25) fases (205, 1200, 3) reales 45 saltos 29 Boole (1155, 945) ventanas (320, 158) azar 50
VIOLATION: extremos 1 1 1 0 0 5/4 1
```

El control independiente tardó como máximo 1,844 segundos en la tanda
final de sus cuatro modos, con máximo residente de 14 144 KiB.
La revisión de espacios se hizo también sobre los dos archivos nuevos
mediante `git diff --no-index --check /dev/null "$ruta"`, sin diagnósticos
(el código uno indica archivos diferentes). El control público de la
copia registró 2 614 archivos, 482 módulos, 274 lemas y objetivos,
145 investigaciones y tres reservas. No se ejecutó Lean. Los controles
numéricos no certifican las estimaciones uniformes ni los límites.

Cotejé los contenidos de la copia y de `HEAD` con `git show` sobre
`main` local en `9e0c6c52b6f25ec80d1ed3b6afcfc6f40c1ccb16`, versiones
**103/13/204**. Se conservaron las trece huellas del informe y programa de
autor, las seis fuentes y los cinco controles previos. La ficha y el
relevo de producción B-285 son idénticos. Los cambios de estado por
B-280 y de catálogo ajenos a la prueba no cambian el objeto leído.
Se mantuvo la base de reserva sin incorporar esos cambios.

### 6.3. Relevo

Admitiría la prueba escrita de autor con la cuenta de raíces de §3.1
y la precisión de §5 sobre la exactitud periódica. En (25) la columna
de prueba conserva el grado original en el denominador.
(30) permite escoger el punto por celda, con un mismo corte por suma.
El paso pendiente consiste en probar una discrepancia fija bajo las
restricciones aritméticas reales. La partición con colores no sirve para
afirmar existencia de una cobertura con primos. El anexo A se conserva
como propuesta que requiere su propia lectura independiente.

**Siguiente ensayo.** Separar la parte de frecuencias de denominador
$p>\sqrt n$ y una ventana de **anchura fija**, por ejemplo $(1/4,1/2]$.
Para un corte común, tomar los dos productos cruzados de esa parte con
$p\le\sqrt n$ sobre el mismo conjunto $J$ y medir cuánto pueden cancelar
de la energía inferior. Al recortar hay que cobrar también la energía
inferior en $I\setminus J$. Incluso una cota aguda para la energía total
sobre $I$ deja ese término abierto. Los ejemplos de §§A.7–A.8 distinguen
la concentración en sitios descartables y la ausencia de señal en las
ventanas pequeñas. Ninguno prueba un margen para el problema 688.
