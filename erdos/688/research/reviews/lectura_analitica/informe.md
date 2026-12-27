# B-282 · Auditoría de los productos y de las opciones de extensión

Revisión independiente de Codex, `lectura_analitica`, lote 152. La producción de
`producto_analitico` se refiere al lote 148. Fecha de revisión 27 de diciembre de
2026 UTC.

**Pregunta sometida a prueba.** Con una clase por primo de
$n^u<p\le n^v$, $1/e<u<v<1/2$ fijos, y pérdida $w=o(1)$ en $[1,n]$,
¿se conservan los errores con $R\to\infty$, $Rw\to0$ al elegir, tras ver
el producto, una clase por cada primo ajeno entre $n^c$ y la raíz?
Mi primer ensayo es estimar la suma en (33) para coeficientes complejos
arbitrarios de norma uno y trasladarla a los máximos. Si se pierde un
factor creciente con el número de frecuencias o las clases, separaré la
conclusión que sobreviva. El criterio de parada es aislar el primer paso
sin prueba hacia una pérdida proporcional, o demostrar la separación
uniforme que mejoraría $1/e$ para el problema 688.

**Dictamen.** Favorable como prueba escrita de (1)–(41) en los dominios del
[informe](../../packets/producto_analitico/informe.md). El coste de escoger
las clases tras observar el producto sí queda controlado. La prueba de
extensión reconoce exactamente el coste de atravesar la unión de la primera
franja, salvo un error que tiende a cero. No fuerza que ese coste se separe de
cero. Las listas artificiales de §6 distinguen entre pruebas, pero ninguna
satisface las hipótesis aritméticas de (39). El anexo A desarrolla por
separado un criterio de fase por intervalos con una única elección para todos
ellos. No hay promoción de estado ni formalización en Lean.

## 1. Identificación, cobertura y premisas

La base de reserva es `2e514ffaf7a617939c7cf4b6c0e5b4791b030ea2` y la
copia examinada es `ca7c72e48d8752af96d301a28f8ec0355f63f824`,
rama `r20/lectura_analitica`, versiones **100/13/197** de estado, prioridad y
catálogo. La única diferencia de la reserva a la copia es el registro del
encargo en el catálogo. No hay remoto configurado. El original identifica
base `6c9fc10e18007651178616208c889827ab271358`, copia
`30f754625d9bc36c058e89fd3c9b47834e3fe6a4` y versiones 99/13/192.
Cotejé la ficha y los relevos con las huellas SHA-256 de la copia de revisión.

| Fuente leída | SHA-256 |
|---|---|
| B-282, [informe completo](../../packets/producto_analitico/informe.md) | `0cd6b1010f2ca20b315c64549c536ea292ed525e2919cf7a5620c4cdc7326645` |
| B-282, [programa completo](../../packets/producto_analitico/verificar.py) | `309ece940730ab5c7bb6665d6fd00b347c08a9679ec9cd8d2d8cafccd3157b0d` |
| B-253, [prueba finita (1), §§1–6](../../packets/copias_filas/informe.md) | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` |
| B-279, [§1 y §9, en especial (37)](../../packets/operador_suave/informe.md) | `2d9cb6b9d1093da9857d3ddbffe74399f7211e1ebd028ac37aa76d537fc49ec2` |
| B-273, [§1 y §2.1, en especial (6)](../../packets/energia_breve/informe.md) | `ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb` |
| B-266, [§§1 y 3](../../packets/operador_filas/informe.md) | `f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121` |
| B-277, [cuenta elemental, §2](../../packets/cuadrado_uniforme/informe.md) | `15ed1208927166cd9a2afb3b2ffb5324ec3b85e289c3a78fcffbf38a5c19216e` |
| B-272, [misma cuenta, §4.1](../../packets/signos_primos/informe.md) | `c71f96d295b544ffb4482a9d7821f7707261fadfdc05e0b172b286c1dfbd4bf2` |
| B-196, [comparación de costes, §1](../../packets/choque_entre_bandas/informe.md) | `76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59` |
| B-72, [recuentos, §1](../../packets/adversaria/informe.md) | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |

Leí los alcances de [B-261](../../packets/proceso_colores/alcance.md),
[B-257](../../packets/giros_comunes/alcance.md),
[B-259](../../packets/espectro_farey/alcance.md),
[B-266](../../packets/operador_filas/alcance.md),
[B-279](../../packets/operador_suave/alcance.md),
[B-253](../../packets/copias_filas/alcance.md) y
[B-273](../../packets/energia_breve/alcance.md). Los tres primeros son
contexto. No se usan sus leyes. La lectura de antecedentes se limita a las
pruebas pertinentes y sus precisiones. El insumo específico para (28) es la
cota de ternas truncadas de B-253. El argumento de frecuencias de B-273 para
(30) y la estabilidad de B-266 para (39) se pueden y se deben reconstruir
con los exponentes de B-282. El resultado previo más directamente comparable
a (40) es la primera clase de B-196. Las herramientas de análisis utilizadas
son Plancherel, Parseval, inversión y convolución de Fourier, integración por
partes, residuos y las desigualdades básicas de integración y probabilidad.

### 1.1. Franjas y efecto sobre el problema

Tomo $I=\{1,\ldots,n\}$, $E=n^{-1}\sum_I$, $e(t)=\exp(2\pi it)$,
$\widehat f(\xi)=\int f(x)e(-x\xi)\,dx$. Las normas continuas sin
normalizar se escriben $\|\cdot\|_2$. La discreta es
$\|d\|_{2,I}^2=E|d|^2$. Para $D$ entero no negativo en $I$, escribo
$U_A=1_{D>0}$, $g=D-U_A$, $K=\{D=0\}$, $H=\{D\ge2\}$,
$M=\sum_I g$ y $w=M/n$.

En la aplicación $D=D_A$ cuenta una sola clase por cada primo
$A=(n^u,n^v]\cap\mathbb P$, $1/e<u<v<1/2$ fijos.
Pongo $s_n=\sum_A1/p$, $s=\log(v/u)$. Para verificar los límites, la
valoración del binomio central implica
$\sum_{m<d\le2m}\Lambda(d)\le 2m\log2$ para
$\Lambda(p^j)=\log p$ y $\Lambda=0$ fuera de potencias primas. Sumando
escalas se obtiene $\sum_{d\le x}\Lambda(d)=O(x)$ y separando en
$\sqrt x$, $\pi(x)=O(x/\log x)$. Dividir la identidad de
$\log(\lfloor x\rfloor!)$ por $x$ y redondear cuesta $O(1)$.
Las potencias de orden mayor aportan a lo sumo
$\sum_{d\ge2}\log(d)/(d(d-1))<\infty$.
Así $\sum_{p\le x}\log(p)/p=\log x+O(1)$ por comparación integral.
Sumación parcial contra $1/\log x$ da $s_n=s+O_u(1/\log n)$ y, para
cualquier corte fijo $0<c<1$, masa $-\log c+o(1)$ en $(n^c,n]$.

Los pares ordenados de primos distintos fijan una clase módulo $pq$.
Cada redondeo cuesta a lo sumo uno incluso en un subintervalo. La diagonal
eliminada cuesta $\sum_Ap^{-2}\le n^{-u}s_n$. Por
$D(D-1)=g^2+g$ se obtiene (3), uniformemente. Además
$w^2\le(|H|/n)Eg^2$. Agregar clases aumenta o mantiene $M$.
Si $\liminf_n\min w\ge\delta>0$ en esta franja, toda cobertura en un corte
fijo $\exp(-1-\delta)<c<1/e$ tendría al menos $1+\delta-o(1)$ incidencias
por sitio, frente a la capacidad $-\log c+o(1)$, incluido el redondeo
$\pi(n)/n$. Por monotonía del conjunto de cortes se sigue
$\limsup\varepsilon_n\le \exp(-1-\delta)$. La cifra $0{,}021651248$
supera $-1-\log(0{,}36)$, como comprueba el control mediante una serie
con resto. Es una condición suficiente. Para usar una unión de franjas en
esta deducción hay que tener disponibles todos sus primos en el corte.

## 2. Reconstrucción de las proyecciones

### 2.1. Producto finito, (1)–(8)

Aquí basta cualquier lista $D$, incluso nula, y $h>0$. Denoto por
$b_j(z)=(z-j-ih)/(z-j+ih)$, $B_m=\prod b_j^{m(j)}$ y
$F=B_I\overline{B_D}=B_K\overline{B_g}$ sobre la recta. Para el producto
interno lineal en el primer argumento, $k_j=1-b_j$ tiene transformada
$4\pi h\,1_{\xi>0} e^{-2\pi h\xi}e(-j\xi)$. Invertirla comprueba el
signo. Las potencias de un polo inferior tienen soporte positivo, por
derivación en $h$. Los polos superiores dan soporte negativo por conjugación.
La multiplicación por $B_m$ es isométrica en la recta y preserva las
frecuencias positivas, por la transformada integrable de $B_m-1$.
Las evaluaciones en el semiplano superior se obtienen por inversión
amortiguada y Cauchy. Aproximar por entradas de espectro compacto justifica
que la extensión conmuta con el producto.

La evaluación $\langle u,k_j\rangle=4\pi h\,u(j+ih)$ y el plegado módulo
uno dan (5). El peso plegado varía entre
$L_h=4\pi h/(\exp(4\pi h)-1)$ y $U_h=4\pi h/(1-\exp(-4\pi h))$.
Por ortogonalidad de caracteres sobre un período, el Gram normalizado tiene
espectro en $[L_h,U_h]$ para sitios distintos. Su entrada de fila $y$,
columna $x$ es $k_x(y+ih)$, sin conjugar. Dualizar primero para listas
finitas da (6) con coeficiente $U_h/(4\pi h)$. En el telescopado de
$1-B_m$, dos sumandos son ortogonales porque, tras quitar el prefijo
común, el posterior se anula en el cero del factor del anterior. Esto
incluye repeticiones y da (7).

Solo $B_K(\overline{B_g}-1)$ contribuye a $P_-(F-1)$. Tras conjugarlo,
su parte negativa es la parte negativa de $(B_g-1)/B_K$. Interpolo $B_g-1$
en los huecos por $u=\sum d_j k_j$, $Gd=v$, $v_y=B_g(y+ih)-1$.
El cociente $(B_g-1-u)/B_K$ carece de polos superiores y $u/B_K$ carece
de inferiores. Ambos decaen en infinito. Pagar la norma de $u/B_K$ da
$E_{h,0}=M-v^*G^{-1}v$, con $E_{h,a}=\|P_{<-a}(F-1)\|_2^2/(4\pi h)$
y el término de huecos cero si $K$ es vacío. Si hay hueco y exceso,
$|B_g(y+ih)|<1$, luego la pérdida de energía es estricta.

La derivada de $e^{it}/(1+it)$ tiene módulo $|t|/(1+t^2)$.
Al telescopar los factores de $B_g(y+ih)$ con
$t=2h/(y-x)$ se obtiene (8). El multiplicador $2\pi i(t-1/2)$
sobre $(0,1)$ tiene coeficientes de inversión $1/j$ para $j\ne0$
y cero en el origen. Por tanto la primera convolución cuesta $\pi$ en
norma dos y la segunda a lo sumo $\sum_{j\ne0}j^{-2}=\pi^2/3$.
Resulta el coeficiente $L_h^{-1}(2\pi h+2\pi^2h^2/3)^2$ de (2).
Tiende a cero con $h$ sin dependencia de la lista, pero hay que multiplicarlo
por $Eg^2$ al comparar energías divididas por $n$.

Para $a\ge0$, el vector
$V=e(a\,\cdot)(B_K-B_g)-B_gP_+(e(a\,\cdot)(F-1))$
es de frecuencias positivas y también
$B_gP_-(e(a\,\cdot)(F-1))$. En $x+ih$, $x\in H$, tiene módulo al
menos $e^{-2\pi ha}\exp(-2\pi^2h^2/3)$ por el producto sobre huecos
distintos y $\log(1+t)\le t$. Usar (6) y elevar al cuadrado da (1) con
$c_h=U_h^{-1}\exp(-4\pi^2h^2/3)$. En particular (3) y
$w^2\le (|H|/n)Eg^2$ prueban las dos direcciones de (4) para $a,h$
fijos. No se exige una cota puntual sobre $D$.

### 2.2. Producto periódico, (9)–(15)

Para este paso solo se requiere masa recíproca acotada y un número de
factores $m_n\le n$. El cociente de senos de (9) se obtiene expandiendo
ambos senos en exponenciales. Cada factor y $Z$ de período uno son
isometrías en la recta de espectro no negativo. Basta convergencia absoluta
de sus series para cada $n$. Pongo $r=\exp(-2\pi h)$ y
$W=1_{[1/2,n+1/2]}$. En este apartado $h$ es fijo,
$0<a=a_n\le A_0$ y $na\to\infty$.

Para $f=e(a\,\cdot)WZ\overline B$,
$u=P_+(Bf)-BP_+f=P_+(BP_-f)$ tiene norma cuadrada a lo sumo
$n\mathcal N_a$. En cada $j\in H$, el cero doble de $B$ anula la
derivada del segundo sumando en $j+ih$. En el primero la derivada es la
integral de Cauchy con núcleo $(2\pi i)^{-1}(t-j-ih)^{-2}$.
Completar la recta cuesta $O(\delta_j^{-1})$ para la distancia al borde
$\delta_j$, y $\sum_I\delta_j^{-2}=O(1)$. El valor completo tiene módulo
$e^{-2\pi ha}2\pi r/(1-r^2)=e^{-2\pi ha}\pi/\sinh(2\pi h)$.
Al plegar la integral de una derivada, Cauchy en las réplicas da
$C_h=\sup_{0\le t\le1}\sum_{\ell\ge0}4\pi^2(t+\ell)^2 e^{-4\pi h(t+\ell)}$ y Parseval da (12). Usando
$|z+u|^2\ge |z|^2/2-|u|^2$ queda
$d_h=\pi^2/(2C_h\sinh^2(2\pi h))$ en (10).

La derivada logarítmica de cada factor sobre la recta dividida por
$2\pi i$ es la periodización de $P_h(t)=h/(\pi(t^2+h^2))$,
pues sus coeficientes son $e^{-2\pi h|k|/p}/p$ con la fase de su clase.
Esto da (13) sin completar el intervalo hasta un período común. En
$R_0=Z\overline B/F$ se eliminan todos los sitios interiores. Por lado y
clase exterior queda a distancia $L$ una suma a lo sumo proporcional a
$L^{-2}+1/(pL)$. Incluyendo la retícula de paso uno se sigue (14).
Con $L=n(an)^{-1/4}$, el error de sustituir $W$ por el corte lineal en
norma dividida por $\sqrt n$ es $O((an)^{-1/8})$. Quitar
$\overline{B_g}$ cuesta a lo sumo $\sqrt{4\pi h w}$. En el resto, $B_K$
no alimenta la banda $\xi<-a$ desde su complemento. Estimar la derivada
de $\chi R_0$ da en (15) los términos $(an)^{-3/4}$ y $(an)^{-1/2}$.
Como $w=O(1)$ se puede cuadrar. Con $a$ del orden exacto $1/n$ este
argumento de borde dejaría un error fijo.

Finalmente, multiplicar $WZ\overline B$ por $1-r e(x)$ equivale a
multiplicar $W\overline B$ por $r-e(x)$. En $\xi<-a$ la primera
traslación evalúa en $\xi-1$ y es contractiva al restringir. La segunda
da, por conjugación y $W$ real, la diferencia
$Y(\xi+1)-rY(\xi)$ sobre $\xi>a$, salvo signo y conjugación. Resultan
los factores $(1-r)^2,(1+r)^2$. El límite superior fijo para $a$ conserva
una constante estrictamente positiva en la cota inferior. Así se obtiene
(11) por (3), y de $\mathcal D_a\ge\eta$ se deduciría
$\liminf w\ge\eta/(4\pi h(1+r)^2)$ con uniformidad en las elecciones.

## 3. Segunda potencia y traslaciones

### 3.1. Reconstrucción de (16)–(24)

Vuelvo a la franja de §1.1. Fijo $h>0$, $L=n^{3/4}$, el corte real
$C^2$ del autor en $I^\circ=[1/2,n+1/2]$, $f=\chi B$,
$U=\chi B/B_g$, $V=B_g-1$, $A_0=f-U=UV$ y
$\partial=(2\pi i)^{-1}d/dx$. La notación $U_A$ queda reservada al
indicador de la unión discreta. Para una lista $a$ en $I$ uso
$P[a]\,(x)=\sum_I a(j)P_h(x-j)$.

Al retirar los ceros repetidos, la velocidad de fase interior se acota por
la suma sobre toda la retícula. La exterior cuesta $O_h(1/L+m_n/L^2)$
sobre el soporte del corte. Como $|P'_h|\le P_h/h$, también se controla la
derivada de esa velocidad. De ahí (19) y (20) por la segunda derivada de
$U$, cuya norma es $O_h(\sqrt n)$. Por (7), $\|V\|_2^2=4\pi hM$.
En $\int\partial V\,\overline V$ desaparece $\int\partial B_g$ por los
límites en infinito y queda $\int P[g]=M$. El soporte positivo convierte
este momento con signo en (21). En la integral de diferencias
$\int\|A_0(\cdot+t)-A_0\|_2^2\,dt/t^2$, la variación de $U$ cuesta a lo
sumo $O_h(\min(1,|t|))$ antes de elevar al cuadrado. El otro término
usa (21) por Plancherel y cambio de escala. Así esta integral
es $O_h(M)$ y se obtiene (22) por $\xi^2\le R|\xi|$ en $|\xi|\le R$.

Se tiene
$$
 \partial A_0=(\partial U)V+fP[g],\qquad
 \|P[g]\|_2^2=\sum_{j,k\in I}g(j)g(k)P_{2h}(j-k).
$$
La segunda igualdad viene de $P_h*P_h=P_{2h}$. La diagonal inferior es
$1/(2\pi h)$ y la suma de fila sobre todos los enteros es
$\coth(2\pi h)$, lo cual da (17). Para el borde de anchura $3L$,
$\sum g^2\le\sum D(D-1)\ll L+n^{2v}$ en esos dos tramos. La matriz
anterior da un coste $o_h(\sqrt n)$ en norma. Para el resto de centros,
donde $\chi\ne1$, basta el núcleo recortado a $|x|\ge L$.
Tanto la suma de todos sus traslados enteros como su integral son
$O_h(1/L)$. Cauchy con esos pesos e integración dan
$O_h(\sqrt n/L)$ en norma. En particular
$$
 \|(1-\chi^2)P[g]\|_2=o_h(\sqrt n).                                  \tag{R1}
$$
La estimación sirve también con $1-\chi$.
Como el primer sumando de $\partial A_0$ cuesta $O_h(\sqrt{nw})$,
el cambio en el cuadrado de la norma dividido por $n$ cuesta
$O_h(\sqrt w)+o_h(1)$. Esta prueba de (23) da el mismo error en norma
$L^1$ normalizada entre los cuadrados de los módulos. Esto será necesario
al insertar fases.

En cada semirrecta $\xi<-t$ la multiplicación por $B$ es contractiva tras
proyectar la entrada a la misma semirrecta. Integrar la desigualdad de
normas cuadradas contra $2t\,dt$, $t\ge0$, da
$\|P_{<0}\partial f\|_2^2\le\|\partial\chi\|_2^2=O(1/L)$.
Para $\partial A_0$ en $\xi<-R$ se agrega el término de (20). En
$|\xi|\le R$ se aplica (22). Sobre $\xi>R$ reponer $U$ cuesta
$O_h(1/R)$ en la energía por Cauchy. Si $Rw\le1$ se puede absorber
$Rw$ en $\sqrt{Rw}$ y para $Rw>1$ basta la cota uniforme de la energía
completa. Esto demuestra (16) con el pequeño orden independiente de $R$.
De (3), (16) y (17) se sigue (18) en toda sucesión
$R\to\infty$, $Rw\to0$. Una separación uniforme estricta por debajo
de $s^2/(2\pi h)$ a partir de un umbral fijo ya contradiría (18) por
monotonía.

Verifiqué (24) por la derivada logarítmica $\lambda=\partial B\,\overline B$.
En $\partial f$ las contribuciones de $\chi'$ y $\lambda$ no tienen
término cruzado real. Las medias de $\lambda_p$, $\lambda_p^2$ y
$\lambda_p\lambda_q$, $p\ne q$, sobre sus períodos son
$1/p$, $p^{-2}\coth(2\pi h/p)$ y $(pq)^{-1}\coth(2\pi h)$.
Para la tercera intervienen todos los enteros de frecuencia común, cuyas
fases son uno. Cada función es no negativa y su masa en un período es
$O_h(1)$. Reemplazar por medias y quitar bordes cuesta en total
$O_h(L+n^{2v})$, además del término de $\chi'$ ya controlado.
Usar $\coth(2\pi h/p)=p/(2\pi h)+O_h(1/p)$ recupera los tres límites de
(24). Una masa espectral pequeña sin el peso $\xi^2$ puede sostener una
parte positiva del segundo momento.

### 3.2. Reconstrucción de (25)–(27) y (30)

Para cualquier $t\in[0,m+1]$ con $m$ fijo, la porción $\xi>R$ de
$(\xi+t)\widehat f(\xi+t)\overline{\xi\widehat f(\xi)}$ se evalúa
reemplazando $f$ por $A_0$ en ambos factores. Por (20) cuesta
$O_{h,m}(1/R)$ después de dividir por $n$. Extender a toda la recta usa
la energía de $\partial A_0$ hasta $R+m+1$, acotada tras normalizar por
$O_{h,m}(Rw+R^{-2})+o_h(1)$. Plancherel inserta $e(-tx)$, con signo
negativo. Se puede aplicar la comparación $L^1$ de §3.1 a esta fase.

El factor $e(-mx)-r^m$ se anula en $j-ih$ para $j$ entero y $m\ge1$
entero. Multiplicado por $e(-\theta x)$, $0\le\theta\le1$, sigue
acotado en el semiplano inferior. Los dos polos inferiores simples de
$P_h(x-j)P_h(x-k)$ desaparecen si $j\ne k$. Si $j=k$, el residuo
restante es $(-1/(2\pi i))^2(-2\pi i m)r^{m+\theta}e(-\theta j)$.
El cierre horario aporta $-2\pi i$. Queda
$m r^{m+\theta}e(-\theta j)$ sobre la diagonal. Esto prueba (27),
incluido el signo, y (25) al tomar $\theta=0$. El error al suprimir
$m\widehat f(\xi+m)$ en el primer factor es $O_{h,m}(1/R)$ por (24).
La simultaneidad de (26) es para cada entero fijo en la misma sucesión.

Para (30) queda $E g^2e(-\theta j)$. Cambiar $g^2$ por $D(D-1)$ cuesta
a lo sumo $w$. El término constante de los pares ordenados es
$s_n^2-\sum_Ap^{-2}$, que al trasladar se multiplica por
$D_n(\theta)=E e(-\theta j)$. Los coeficientes agrupados en denominador
reducido $p$ o $pq$ tienen módulo a lo sumo $2s_n/p$ o $2/(pq)$.
En denominadores $P\le d<2P$ distintos de uno, las fracciones están
separadas en el círculo por $1/(4P^2)$. Tras la traslación, la primera
cuesta $O(1/P)$ y la $j$-ésima siguiente $O(P/(jn))$ por suma
geométrica. Hay $O(P^2)$ fracciones por escala y basta sumar las escalas
hasta $n^{2v}$. Da $O(n^{-u}+n^{2v-1}\log n)$ uniformemente, incluso
a distancia $O(1/n)$ de cero. No se suprime $D_n(\theta)$ en ese
entorno. Esto comprueba el uso de B-273 sin hipótesis de velocidad sobre
$w$.

### 3.3. La cota de grados y las potencias de (28)–(29)

Revisé el insumo de B-253 (1) directamente. Para $m$ primos en
$(P,2P]$, $P\ge2$, $n<P^3$, $K_0=\lceil n/P^2\rceil$ y
$B_*=\sqrt{mK_0}$ se cuentan como máximo $2K_0$ terceros primos por
índice de una fila de pareja. Cada tercer primo aparece a lo sumo una
vez en la fila por la desigualdad estricta de los productos. La suma de
marcas duplicada es el momento truncado. Para $K_0\ge m$ o $B_*<5$
basta la cota de $m$ marcas por fila. En otro caso
$K_0<B_*<m\le P$. En las filas de más de $23B_*$ marcas las $K_0$
copias $(pq,z+jpq)$ usan etiquetas $(r,t-j)$ y coordenadas a lo sumo
$P^5$. Para $l=\lfloor B_*/5\rfloor$ y
$J=(l+1)(l+2)/2$, un menor no nulo de evaluación de tamaño $J$ tendría
logaritmo base $P$ por fila a lo sumo $5l+4$. El defecto de rango
módulo cada $r$ da divisibilidad por la potencia correspondiente,
restando combinaciones de las filas de una base. Cada recta cuesta rango
$\le l+1$. Resultaría un logaritmo por fila mayor que
$23B_*-4B_*^2/(l+2)>3B_*$, imposible.

El polinomio resultante y sus $K_0$ traslaciones tienen un máximo común
divisor. Fuera de sus ceros hay a lo sumo $l^2$ filas altas por Bézout
aplicado a dos combinaciones coprimas de los cocientes. Se elige la
segunda evitando los finitos factores de la primera. El cambio lineal que
separa abscisas permite usar el resultante de grado a lo sumo el producto
de grados, como en la prueba de B-253. Los factores verticales cuestan
otras $l$ filas. Solo los factores del **máximo común divisor** que
dependen de la segunda coordenada obligan a bloques de $K_0$
traslaciones. Elegir la clase de índices menos poblada de cada órbita
da una copia por fila superviviente sobre una curva de grado
$d\le l/K_0$. Con los múltiplos de esta curva en el núcleo de evaluación
a grado $2d$ la razón rango/nulidad es menor que tres.
El conteo de valores enteros de B-253 §5 da una relación de grado
$\le2d$ y altura $\le P^{48d}$. Al evaluar su parte principal en
$(1,-\tau)$ hay a lo sumo $2d$ ceros enteros, y en cada dirección
restante a lo sumo $52d$ primos excepcionales porque el valor absoluto
no supera $P^{52d}$. Las excepciones cuestan $\le108l<23B_*$ por fila.
En las demás etiquetas hay a lo sumo $2d$ residuos de $pq$ y a lo sumo
$m/2$ parejas por residuo, al fijar un primo y usar la longitud $P<r$.
Se cuenta una sola copia. El total de marcas es a lo sumo
$(23/2+2/25+2/5)m^2 B_*=11{,}98m^2 B_*$. Duplicar da la cota 24.
Aquí no se usa el supuesto adicional $m\le K_0^2$ de B-253 (2).

En los bloques $P_i=2^{-i-1}n^v\ge n^u/2$ el número de primos es
$O(P_i/\log n)$, $P_i^3>n$ y $K_i=\lceil n/P_i^2\rceil\asymp n/P_i^2$.
Sustituir en la cota finita y dividir por $n$ da
$O(2^{-3i/2}G_n)$, $G_n=n^{(3v-1)/2}/(\log n)^{5/2}$.
Para $T_i=2^{-i}T G_n/4$, $1\le T\le\log n$, el mínimo es
$\gg n^{(v+2u-1)/2}/(\log n)^{5/2}$ y
$$
 \max_i\frac{T_i}{K_i}
      \ll \frac{n^{(7v-3)/2}}{(\log n)^{3/2}}.                         \tag{R2}
$$
En particular $4\le T_i\le K_i$ eventualmente en el rango del autor.
Para $d_i>T_i$, $d_i(d_i-1)\gg d_i^2$ y el factor recortado es
$\ge T_i/2$. Se obtiene norma cuadrática normalizada
$O(2^{-i/4}/\sqrt T)$ para $d_i1_{d_i>T_i}$. Los términos por debajo
del umbral suman a lo sumo $TG_n/2$, de modo que en $D>TG_n$ basta
duplicar la suma de las partes grandes. La serie de normas converge. Se
recupera (29) uniformemente hasta $\log n$, como afirma B-279 (37).

Con $T=\sqrt{\log n}$, la parte $\lambda_1$ de los sitios interiores de
grado $>T G_n$ tiene norma cuadrada $O_h(n/T)$ por (17). El resto
$\lambda_0$ y su derivada cuestan $O_h(TG_n)$ puntualmente en el
soporte de $\chi$, por (13)–(14). En
$\partial f=(\partial\chi)B+f\lambda_1+f\lambda_0$
los dos primeros sumandos tienen norma $o_h(\sqrt n)$ y el último tiene
derivada de norma $O_h(TG_n\sqrt n)$ por (24). Por Plancherel, la
porción por encima de $R_n=G_n\log n$ de este último cuesta
$O_h(\sqrt n/\sqrt{\log n})$. Así se verifica (28) aun sin pérdida
pequeña. El mismo razonamiento sirve a partir de cualquier múltiplo fijo
positivo de $R_n$. Con (18) se deduce $R/R_n\to0$ siempre que
$R\to\infty$ y $Rw\to0$. Si se usa (26) restringiendo la variable de
integración a $(R,R_n]$, el primer argumento desplazado puede superar
$R_n$ hasta en $m$. También se puede suprimir ese borde por (28) aplicado
a $R_n/2$. La extensión del rango de $v$ que permite (R2) figura en el
anexo y no se atribuye al original.

## 4. Falsaciones y alcance de las listas

**Dos pruebas deterministas.** Al recorrer todos los residuos de un período
una vez, la identidad de producto sobre las raíces de la unidad da $B=Z$.
Entonces $F=1$ y la energía periódica restante viene de la ventana.
Integrar $|\widehat W(\xi)|^2\le(\pi\xi)^{-2}$ fuera del umbral da
$O(1/(an))$ tras normalizar. Para los primos reales con clase cero
se tiene $D\le2$ en $[1,n]$ por $3u>1$. En particular $g^2=g$ y
$2w=ED(D-1)\to s^2$. Alinear esos centros produce pérdida positiva.

**Primera lista, (31).** Sea $k=\lfloor\log n\rfloor$,
$L_0=\lceil k^2/s^2\rceil$ y tome grado $k+1$ en los múltiplos de $L_0$
de $I$. Al periodizar con paso $n$, incluso el último hueco cíclico entre
esos múltiplos es $\ge L_0>k$. Las demás posiciones llevan indicadores
independientes de media $s$. Para un desplazamiento cíclico fijo no nulo
de módulo $\le k$, cada producto de dos indicadores comparte variables
con a lo sumo otros dos. Por ello la varianza de su suma es $O(n)$.
La probabilidad de fallar el umbral normalizado $n^{-1/4}$ en alguno
de los $k$ desplazamientos o en la media es $O((k+1)/\sqrt n)$.
Imponer los grados grandes cuesta $O(k/L_0)$ en cada media desplazada,
al no tocar dos de ellos a la vez. A desplazamiento cero,
$k^2\lfloor n/L_0\rfloor/n\to s^2$ y
$w=k\lfloor n/L_0\rfloor/n\sim s^2/k$. Quedan (31) y los límites
de las correlaciones.

En la realización con $D(j)$ copias de $j\bmod n$ hay eventualmente
menos de $n$ factores porque $s<1$. La masa recíproca es la media de
$D$. La suma cuadrática en los bordes es $O((k+1)^2 n^{3/4})=o(n)$.
Bastan estas propiedades para (10), (16) y (25), y para (28) en el
rango declarado basta $k+1<G_n$. Para (24), integrar en un período
completo y sumar las réplicas da
$\sum_{d\in\mathbb Z}P_{2h}(d)\,E D(j)D(j+d)$ para la media de
$\lambda^2$. Cauchy e integrabilidad de la suma de $P_{2h}$ justifican
el límite bajo la suma, y retirar bordes cuesta
$O_h(n^{-1/4}(k+1)^2)$. En cambio, tomando
$\theta=1/L_0$ y $R=\sqrt k$, se cumple $Rw\to0$ y
$E g^2 e(-\theta j)\to s^2$ pero $D_n(\theta)=O(L_0/n)$.
El cálculo de residuos muestra una discrepancia límite $m r^m s^2$
en (30). No se invoca B-273 para esta lista.

**Segunda lista, (32).** Si $D(j)=k+1$ con probabilidad
$\rho=s^2/k^2$ y, en los demás casos, es Bernoulli de parámetro $s$,
independientemente por sitio, entonces
$\mathbb E g=s^2/k$, $\mathbb E g^2=s^2$ y
$\mathbb E D(D-1)=s^2(1+1/k)$. Los momentos y los desplazamientos
anteriores se obtienen juntos, pues la probabilidad total de error es
$O((k+1)^5/\sqrt n)$. Para $X_j=1_{D(j)=k+1}-\rho$ y pesos reales
$|c_j|\le1$, la serie exponencial, $|X_j|\le1$ y el centrado dan
$\mathbb E\exp(\lambda c_jX_j)\le\exp(2\lambda^2)$ para
$|\lambda|\le1$. Con $\lambda=t/(4n)$ y los dos signos se obtiene
$2\exp(-t^2/(8n))$ por componente. Para
$t=8\sqrt{n\log n}$ la unión sobre ambas componentes y $n^2+1$ puntos
cuesta $O(n^{-6})$. La derivada de la suma normalizada es $O(n)$,
de modo que extender fuera de la malla cuesta $O(1/n)$. Se multiplica
por $k^2$ o por $k$ para las dos afirmaciones del autor. En particular
(30) sí puede darse con error $o(1)$ en esta lista sin primos distintos.

Estos ensayos reproducen las condiciones asintóticas indicadas.
No garantizan el error de potencia de (3), la geometría de los primos ni
el sistema de una clase por cada primo genuino.

## 5. Muestreo simultáneo y elección posterior

### 5.1. Prueba adversaria de (33)–(37)

Conservo $h>0$ fijo y considero cualquier sucesión $R\to\infty$,
$Rw\to0$. La función $\phi$ se fija real, par y $C^\infty$, entre cero y
uno, igual a uno en $[-1,1]$ y cero fuera de $[-2,2]$. Sea
$f_{<}=\mathcal F^{-1}(\phi(\cdot/R)\widehat f)$, $f_{>}=f-f_{<}$.
Pruebo la estimación contra
$Q(x)=\sum_{\theta\in\mathcal F} c_\theta e(-\theta x)$,
$\sum|c_\theta|^2\le1$, para **todos** los coeficientes complejos y
conjuntos en $[0,1]$ con separación en la recta $\ge1/n$.
No se identifica $0$ con $1$ en esta prueba continua.

1. Al mayorar un intervalo de longitud $n$ por una dilatación de una
   función $C^2$ de soporte compacto, la entrada $\theta,\theta'$ del
   Gram vale en módulo a lo sumo $Cn/(1+n^2|\theta-\theta'|^2)$.
   Ordenar por distancia da suma por fila y columna $O(n)$, y por
   $2|ab|\le |a|^2+|b|^2$ resulta (34), con cualquier traslado.
2. El núcleo $R\check\phi(Rx)$ tiene norma $L^1$ acotada
   independientemente de $R$.
   Puesto que $|f|\le W$, $\|f_{<}\|_\infty\ll1$ y en franjas a
   distancia $\ge jn$, $j\ge1$, se gana $O((jn)^{-2})$ por la cola
   del núcleo. Al sumar (34) en esas franjas se obtiene (35) para
   ambos factores sin derivar.
3. De (7), (20) y (22),
   $\|f_{<}-U\|_2/\sqrt n\ll_h\sqrt w+R^{-2}$ y
   $\|\partial f_{<}-\partial U\|_2/\sqrt n \ll_h\sqrt{Rw}+R^{-1}$.
   La norma de $f_{>}$ dividida por $\sqrt n$ tiende a cero. En
   $R<|\xi|\le 2R+2$ la derivada de $f$ admite la misma cota que
   la segunda diferencia porque $2R+2\le4R$ para $R\ge1$.
   Esto prueba (36).
4. En $\int Q\,\partial f_{<}\,\bar f_{>}$ se reemplaza la derivada por
   $\partial U$ usando (35). Después bastan el soporte, la cota
   puntual de (19), (34) y la norma pequeña de $f_{>}$. Para
   $\int Q\,\partial f_{>}\,\bar f_{<}$, el soporte de
   $\widehat{Q\bar f_{<}}$ impone $R<|\xi|\le 2R+1$ a la derivada.
   Aplicar (35) y (36) cuesta $o_h(n)$. El cambio de los dos
   factores en (37) se obtiene en ese orden, primero la derivada y
   después el factor sin derivar.
5. Plancherel identifica la suma ponderada de las correlaciones con
   $n^{-1}\int Q\,\partial f_{>}\,\bar f_{>}$. Restando (37) queda
   $n^{-1}\int Q\chi^2P[g]+o_h(1)$, pues
   $\partial f\,\bar f-\partial U\,\bar U=\chi^2P[g]$.
   En $I^\circ$ y sus dos vecinos de longitud $n$ basta (R1) y (34)
   para quitar $\chi^2$. En la franja alejada $jn$ quedan
   $P[g]\ll_h M/(jn)^2$ y $\int |Q|\ll n$. Tras dividir por $n$ y
   sumar se gasta $O_h(M/n^2)=o_h(1)$. La transformada de $P_h$ da
   entonces $r^\theta E g(j)e(-\theta j)$ por frecuencia.

El error final es uniforme en los vectores de la bola unidad, lo que
prueba (33) por dualidad compleja. No se ha estimado un sumando para
luego multiplicar el error por el número de frecuencias. El corte en ambos
factores es el de la prueba original. El anexo propone una variante distinta.

### 5.2. La frecuencia cero, los máximos y (38)–(40)

Tomo $\mathcal Q$ cualquier subconjunto de primos **ajenos** a $A$,
$n^c<q\le\sqrt n$ con $0<c<1/2$ fijo, y
$t_n=\sum_{\mathcal Q}1/q=O_c(1)$. La franja puede ser vacía. Para
$1\le l<q$, las fracciones $l/q$ son distintas y están separadas por
al menos $1/n$, incluso cuando un primo es exactamente $\sqrt n$.
Sea $\epsilon_{ql}$ el error de (33) en $l/q$ multiplicado por
$r^{-l/q}$, factor de módulo $\le e^{2\pi h}$. La identidad de las
raíces de la unidad da, con el $Z_q$ original,
$$
  e_{qb}:=Z_q(b)+w-q E(g\,1_{j\equiv b\ (q)})
      =\sum_{l=1}^{q-1}\epsilon_{ql}e(lb/q).
$$
La corrección $+w$ repone el coeficiente cero de la transformada discreta
de $g$. En consecuencia
$$
 \sum_q\frac1q\sum_b|e_{qb}|^2=\sum_{q,l}|\epsilon_{ql}|^2=o_h(1),
 \qquad
 \sum_q\frac1q\max_b|e_{qb}|
 \le\sqrt{t_n}\left(\sum_q\frac1q\sum_b|e_{qb}|^2\right)^{1/2}.
 \tag{R3}
$$
La suma sobre los residuos en el primer miembro no lleva otro divisor.
Esto prueba (38) y controla todos los empates y todas las subfamilias.
Un ataque al argumento con error $1/(q-1)$ en cada coeficiente no nulo
da $1$ en el residuo cero y $-1/(q-1)$ en los demás. El error puntual en
frecuencia tiende a cero para primos crecientes, pero la suma de máximos
ponderada vale $t_n$. La energía de esos errores es
$\sum_q1/(q-1)$, incompatible con (33) si $t_n$ no tiende a cero.
El control usa esta falsación y altera la normalización en la prueba
negativa.

Para una elección por primo de $\mathcal Q$ escribo $D_Q$, $U_Q$,
$g_Q$ y $w_Q$ con las mismas definiciones que en $A$. Denoto por
$m=E U_A D_Q$ el coste de atravesar la unión.
La suma de los términos sin error en (R3) es $E gD_Q-wt_n$ tras
dividir por $q$ y sumar. El término $-wt_n$ es $o(1)$ por hipótesis.
La cuenta de pares da uniformemente
$$
 E DD_Q=s_nt_n+o(1),\qquad Eg_Q^2=t_n^2-w_Q+o(1),
$$
pues el redondeo cuesta a lo sumo
$\pi(\sqrt n)^2/n=o(1)$ y $\sum_{\mathcal Q}q^{-2}\le n^{-c}t_n$.
Así $d_n=m+o_h(1)$ y
$$
 w_{A\cup\mathcal Q}=w+w_Q+E U_AU_Q,\qquad
 m=E U_AU_Q+E U_Ag_Q\le E U_AU_Q+w_Q.                                \tag{R4}
$$
El sentido inferior de (39) es inmediato. Para el superior,
$E gU_Q\le w$ y la identidad de pares implican
$s_nt_n-d_n=E gg_Q+o_h(1)$. Como $E gg_Q\ge0$ y está acotado, elevar
al cuadrado cuesta $o_h(1)$ aun si el lado izquierdo es ligeramente
negativo. Cauchy y (3) dan
$$
 w_Q\le 2(t_n/s_n)d_n-d_n^2/s_n^2+o_h(1).
$$
Aquí solo se divide por $s_n\to s>0$. Con (R4) se deduce (39), y queda
también la estabilidad, para $\alpha=t_n/s_n$,
$$
 \|g_Q-\alpha g\|_{2,I}^2
       =2\alpha d_n-w_Q+o_h(1).                                       \tag{R5}
$$
Para controlar (R5) exactamente a tamaño finito, si se cambia $d_n$ por
$m$, al lado derecho $2\alpha m-w_Q$ hay que añadir
$$
 -\alpha^2w+2\alpha E gU_Q
 +[E D_Q(D_Q-1)-t_n^2]+\alpha^2[E D(D-1)-s_n^2]
 -2\alpha[E DD_Q-s_nt_n].
$$
Esta es una de las igualdades ensayadas. La casi igualdad por Cauchy en
B-266 tiene la misma causa. En B-196 §1 ya interviene el coste $m$ con
bandas ordenadas bajo la raíz. Aquí la reconstrucción a partir de $Z_q$
funciona sin exigir ese orden.

Minimizar $d_n$ permite elegir cada **máximo de la parte real** por
separado, con una única clase por primo. Si hay una extensión con pérdida
$o(1)$ el mínimo es $o(1)$ por (39) y $m\ge0$. Si se cumple (40), todo
desempate de máximos da pérdida $o(1)$ por la otra desigualdad de (39).
Cuando $t_n\to0$, la condición carece de fuerza para excluir una
extensión. En general $qE g\,1_{j\equiv b\ (q)}$ se encuentra en
$[0,s_n+O(n^{v-1/2})]$ porque $g\le D$ y cada cruce con una fila de $A$
tiene error absoluto $\le1$ antes de normalizar. (R3) y Markov permiten
hablar de proximidad a $s_n$ para todos los primos salvo masa recíproca
$o(1)$, por cada tolerancia fija. No se afirma un error pequeño en cada
opción individual.

**Precisión para el 688.** En §7.4 la comparación con $s\log(d/c)$
para una franja plena $(n^c,n^d]$ presupone que los primos del contraste
real son ajenos a $A$. Si se intersectan las franjas hay que retirar los
comunes y sustituir esa masa por la de los primos restantes.
En el ejemplo final $(u,v,c,d)=(0{,}368,0{,}37,0{,}48,0{,}49)$ las
bandas son disjuntas y ambas están por encima de $1/e$. La restricción
$c>0$ de (38)–(40) por sí sola no asegura que los nuevos primos estén
disponibles en un corte próximo a $1/e$. Por ejemplo, con masa de
$\mathcal Q$ mayor que uno por una constante fija se tendría ya pérdida
proporcional por pura capacidad, lo que no mejoraría el corte crítico si
los primos necesarios quedan por debajo de él.

### 5.3. Segundo contraste y corte superior (41)

En §6.3, $(1/n)\sum(g-\mathbb E g)e(-\theta j)$ está uniformemente
acotada por $O(k\sqrt{\log n/n})$. Al sumar las $q-1$ frecuencias no
constantes y reponer la media teórica $s^2/k$, cuyo redondeo cuesta
$O(q/(nk))$, se recupera la cota de §7.4 para toda opción. Tiende a
cero si $q\le n^d$, $d<1/2$ fijo. Las hipótesis analíticas de
(33)–(38) sobreviven por los bordes y $Eg^2=O(1)$ de §4 de esta
revisión. Por (R3) el lado izquierdo de (40) tiende a cero.
Se usa una prueba espectral de fallo del modelo. La identidad de pares
para $E DD_Q$ de (39) no se supone en él.

En (41), $v<3/8$ y $R<R_n$ finalmente, con $R_n$ de §3.3.
La diferencia de las dos transformadas es exactamente
$(1-\phi(\xi/(2R_n)))\widehat f(\xi)$, por la separación de los
cortes. Denoto por $a$ su inversa y por $\widetilde f=f_{>}-a$ la
señal restante. Por (35), $\|Qa\|_2+\|Q\widetilde f\|_2\ll\sqrt n$.
Por (28) y el control sin umbral de las frecuencias negativas,
$\|\partial a\|_2=o_h(\sqrt n)$. En
$\int Q\,\partial\widetilde f\,\bar a$ solo cuenta la derivada a
$|\xi|\ge2R_n-1$, también de norma $o_h(\sqrt n)$. Se recupera el
error dual $o_h(1)$ y por tanto (33), (38) y la transferencia de
(39)–(40) con ambos factores soportados en $R\le|\xi|\le 4R_n$.
Este argumento no autoriza a imponer gratuitamente cortes bruscos
iguales en ambos factores.

**Primer paso pendiente.** Para la unión de las dos bandas del ejemplo,
excluir (40) en toda subsucesión con $w\to0$ forzaría
$\liminf\min w_{A\cup\mathcal Q}>0$ por extracción de minimizadores
y daría el margen de §1.1. La información de pares fija $Eg^2$ y
limita la puntuación individual, pero admite en las desigualdades
anteriores el caso extremo $g_Q\simeq(t_n/s_n)g$, $m\simeq0$.
Las construcciones de §6 impiden deducir una incompatibilidad desde los
momentos y las correlaciones puntuales citados. Ninguna construcción de
§6 alcanza (40) con la aritmética exigida para la extensión. Queda por
descartar la alineación para las asignaciones reales.

## Anexo A. Propuesta del revisor para el ensayo por grupos

Esta parte es una aportación separada del dictamen sobre el texto de autor.
Doy una prueba que permite comparar intervalos de longitud uno con grupos
diádicos en el ensayo final de B-282. En lugar de estimar cada grupo con su
propio error de borde, se controla una suma de discrepancias cuadráticas
para todos los grupos. La elección de clase es la misma en todos ellos.

### A.1. Rango, techo y variante unilateral de (33)

Mantengo $1/e<u<v<1/2$, el $h>0$ fijo y $w\to0$. Tomo $R\to\infty$ con
$Rw\to0$. En lo que sigue basta un techo $T_n\to\infty$ tal que, para
todo $\delta>0$ fijo,
$$
          \mathcal T_n(\delta T_n)\longrightarrow0.                    \tag{A1}
$$
Por (18), $R/T_n\to0$ necesariamente, pues en cualquier subsucesión con
$R\ge\delta T_n$ se violaría (18). Hay las siguientes elecciones.

* Para $v\le3/7$ se puede tomar
  $T_n=G_n\log n=n^{(3v-1)/2}/(\log n)^{3/2}$. En efecto (R2) tiende a
  cero incluso en la igualdad gracias al logaritmo. El extremo inferior
  de los $T_i$ sigue creciendo. La argumentación de (29) y (28) de §3.3
  conserva todas sus hipótesis y permite $\delta T_n$. Esta parte de la
  cota superior vale sin suponer $w\to0$. Para $v>3/7$ el cociente
  $T_0/K_0$ del bloque inicial con $T=\log n$ ya crece y ese argumento
  no alcanza la misma conclusión.
* Más generalmente, si existe un $a$ fijo con
  $u<a\le\min(v,3/7)$, se puede usar
  $T_n=G_{n,a}\log n$, $G_{n,a}=n^{(3a-1)/2}/(\log n)^{5/2}$,
  bajo $w\to0$. Sea $A_0'$ la subfranja $(n^u,n^a]$ de masa $s_0'$,
  y $g_0$ su exceso. Si $a<v$, con $A_1'=A\setminus A_0'$ la cuenta de
  pares y $w\to0$ dan $E g_0g_1=s_0's_1'+o(1)$.
  En efecto la diferencia respecto a $E D_0 D_1$ se acota por
  $E g_0+E g_1+E U_0U_1=w$. Además
  $Eg_i^2=(s_i')^2+o(1)$ y
  $g=g_0+g_1+U_0U_1$ con $\|U_0U_1\|_{2,I}\le\sqrt w$.
  Por expansión del cuadrado,
  $\|g-(s_n/s_0')g_0\|_{2,I}=o(1)$, también trivialmente si $a=v$.
  El cociente $\alpha_0=s_n/s_0'$ está acotado. Por (29) aplicado a
  $A_0'$ con $T=\sqrt{\log n}$, el grado de $A$ admite una
  aproximación no negativa
  $$
  D'=U_A+\alpha_0g_0\,1_{D_0\le \sqrt{\log n}\,G_{n,a}},
    \quad \|D-D'\|_{2,I}=o(1),
    \quad \|D'\|_\infty\ll\sqrt{\log n}\,G_{n,a}.
  $$
  La parte interior de la fase que usa $D-D'$ cuesta $o_h(\sqrt n)$
  por el límite superior de (17), válido con signos por valores
  absolutos. Para $D'$ y los ceros exteriores se repite la regla del
  producto de §3.3. Da (A1) con el techo anunciado, incluso si
  $v>3/7$. La hipótesis de pérdida pequeña se usó en la comparación de
  excesos.
* Para cualquier $v<1/2$ siempre sirve $T_n=n^v$, pues hay
  $O(n^v/\log n)$ primos, lo que acota simultáneamente $D$ y
  $\lambda, \lambda'$ en el soporte de $\chi$, con constante que
  depende de $h$. Aplicar la regla del producto a $f\lambda$ y usar
  $\|\partial f\|_2=O_h(\sqrt n)$ da (A1).

Sea $S=(R,T_n]$ y $P_J$ la proyección de Fourier al conjunto medible $J$.
De (20), (22), la cota de la derivada a frecuencias negativas y (A1),
$$
 P_S\partial f=\partial f-\partial U+o_{L^2}(\sqrt n)
               =fP[g]+o_{L^2}(\sqrt n).                               \tag{A2}
$$
En efecto la parte de $\partial A_0$ hasta $R$ se estima como en §3.2,
la cola más allá de $T_n$ de $\partial f$ por (A1), y la porción de
$\partial U$ por encima de $R$ por (20). El término
$(\partial U)V$ tiene norma $O_h(\sqrt{nw})$. En (A2) se puede cambiar
$S$ por $S'=(2R,T_n/2]$ con idéntica conclusión. Las constantes en las
estimaciones pueden depender de los exponentes fijos y de $h$.

Una primera simplificación de (33) es utilizar
$$
      L_S^\sharp(\theta)
       =\frac1n\int_{\eta\in S}\eta\,Y_\chi(\eta)
                           \overline{Y_\chi(\eta-\theta)}\,d\eta .
$$
El segundo factor no se recorta de nuevo. Para el $Q$ de §5.1, la
suma ponderada es $n^{-1}\int Q(P_S\partial f)\bar f$. En (A2) cambiar
$P_S\partial f$ por $fP[g]$ cuesta $o_h(1)$ por $|f|\le W$ y (34).
La retirada de $\chi^2$ y la dualidad de §5.1 dan exactamente (33)
con $L_S^\sharp$ en lugar de $\mathcal L_R$. Por (R3) se recuperan
(38)–(40) y solo se usan frecuencias de $(R-1,T_n]$. Este argumento
se aplica a la suma total. Para comparar los grupos propongo otra
lectura lineal.

### A.2. Una interpolación que conserva la norma

Defino el perfil
$$
 \beta(t)=
 \begin{cases}
 (1-|t|)/(1-|t|+it),& |t|<1,\\
 0,&|t|\ge1,
 \end{cases}
 \qquad \Psi(x)=\int_\mathbb R\beta(t)e(xt)\,dt .
$$
Se tiene $\beta(-t)=\overline{\beta(t)}$. Para $0\le t\le1$,
$\beta(t-1)=it/(1-t+it)$, y por tanto
$$
   \beta(t)+\beta(t-1)=1,\qquad
   |\beta(t)|^2+|\beta(t-1)|^2=1.                                     \tag{A3}
$$
Plegando la integral y aplicando Plancherel, $\Psi$ es real,
$\Psi(j)=1_{j=0}$ en los enteros y sus traslados por enteros son
ortonormales en $L^2(\mathbb R)$. Tanto $\beta$ como $t\beta$ son
continuas, de soporte compacto, suaves a trozos y con derivadas de
variación acotada. Integrar dos veces por partes en los trozos, incluidos
los saltos de las derivadas, da
$$
              |\Psi(x)|+|\Psi'(x)|\ll(1+x^2)^{-1}\ll_h P_h(x).
$$
Para listas sobre $I$ uso
$\Psi[a]\,(x)=\sum_{j\in I}a(j)\Psi(x-j)$, de norma cuadrada
$\sum_I|a(j)|^2$. Para clases enteras prolongadas periódicamente, uso
$$
 \Lambda_{p,b}(x)=\sum_{j\equiv b\;(p)}\Psi(x-j)
    =\frac1p\sum_{|l|<p}\beta(l/p)e(l(x-b)/p),\qquad
 \Lambda_A=\sum_{p\in A}\Lambda_{p,z_p},\quad
 \Lambda_Q=\sum_{q\in\mathcal Q}\Lambda_{q,b_q}.                       \tag{A4}
$$
La serie espacial converge absolutamente. Integrar contra los caracteres
de un período y usar $\widehat\Psi=\beta$ da exactamente el polinomio
trigonométrico de (A4), con ambos signos de $l$.

En el soporte de $\chi$, la diferencia entre $\Lambda_A$ y $\Psi[D]$
es $O_h((1+s_n)/L+|A|/L^2)=o_h(1)$ por la mayoración con $P_h$.
Lo mismo vale para $\Lambda_Q$ y $\Psi[D_Q]$, pues
$|\mathcal Q|\le\sqrt n$ y $t_n=O_c(1)$. Estas estimaciones y la
isometría implican $\|f\Lambda_Q\|_2=O_h(\sqrt n)$ uniformemente.
Por (R1), $\|(1-\chi^2)\Psi[g]\|_2=o_h(\sqrt n)$.

**Lema de proyección.** Se cumple
$$
        P_S(f\Lambda_A)=f\Psi[g]+o_{L^2}(\sqrt n).                    \tag{A5}
$$
En efecto $\Psi[U_A]$ y su derivada están acotadas por la suma sobre
la retícula de $O_h(P_h)$ porque $U_A\le1$. En $f\Psi[U_A]$ cambiar
$f$ por $U$ cuesta $O_h(\sqrt{nw})$. La derivada de $U\Psi[U_A]$
tiene norma $O_h(\sqrt n)$, así que su proyección por encima de $R$
cuesta $O_h(\sqrt n/R)$. Esta parte de la prueba sirve también para
$U_Q$, cualquiera que sea su elección.

Para $\Psi[g]$ pongo $b(x)=\Psi[g]\,(x)/P[g]\,(x)$ cuando $g$ no es
idénticamente cero. El denominador es estrictamente positivo. Por la
mayoración anterior, $|P'_h|\le P_h/h$ y $g\ge0$, tanto $b$ como $b'$
son $O_h(1)$ en toda la recta. Si $g=0$ basta poner $b=0$.
Elijo un núcleo de Schwartz $\rho$ de integral uno con transformada
soportada en $[-1/2,1/2]$. Para
$b_R=b*(R\rho(R\,\cdot))$ se tiene
$\|b_R-b\|_\infty\ll_h 1/R$ por el primer momento absoluto de $\rho$.
Por (A2) con $S'$,
$$
      f\Psi[g]=b_R P_{S'}\partial f+o_{L^2}(\sqrt n).
$$
El término principal tiene espectro en
$[2R-R/2,T_n/2+R/2]\subset S$ finalmente. Para justificar el soporte
aunque $b$ no pertenezca a $L^2$, se trunca $b$ primero a $[-M,M]$,
se convoluciona, se aplica la regla de soporte de la transformada del
producto y se hace $M\to\infty$ por convergencia dominada en la norma
cuadrática del producto. El subespacio es cerrado. Esto demuestra
(A5), incluidos los errores de los ceros exteriores.

### A.3. Comparación de todos los grupos con las mismas clases

Sea $\mathcal J$ una partición medible finita de $S$. El número de partes
es arbitrario y la partición puede elegirse después de conocer las clases.
Pongo $H_A=\widehat{f\Lambda_A}$ y
$$
 E_J=\frac1n\int_J |H_A|^2,\qquad
 Z_{q,J}^\circ(b)=
 \sum_{|l|<q}\overline{\beta(l/q)} e(lb/q)
 \frac1n\int_J H_A(\xi)\overline{Y_\chi(\xi-l/q)}\,d\xi,\qquad
 C_J=\sum_{q\in\mathcal Q}\frac{Z_{q,J}^\circ(b_q)}q .
$$
En particular $H_A$ se calcula con $Y_\chi$ por (A4), a partir de las
clases de $A$. Todas las frecuencias de $Y_\chi$ utilizadas pertenecen a
$(R-1,T_n+1]$. A diferencia del $Z_q$ original, aquí se incluye el
coeficiente $l=0$. Plancherel da
$C_J=n^{-1}\langle P_J(f\Lambda_A),f\Lambda_Q\rangle$.

Por (A5), la isometría y el control del borde en §A.2,
$$
 \sum_J E_J=s_n^2+o_h(1),\qquad
 \sum_J C_J=E gD_Q+o_h(1).                                             \tag{A6}
$$
Para la segunda igualdad se pasa primero a
$n^{-1}\int\chi^2\Psi[g]\Psi[D_Q]$. Se quita $\chi^2$ por el error
de borde de $\Psi[g]$ y $\|\Psi[D_Q]\|_2=O(\sqrt n)$. Al integrar en
toda la recta, (A3) da la suma discreta. La primera igualdad usa el mismo
paso y (3). Todo es uniforme en las opciones. Por (R3) y $w\to0$, el
total de $C_J$ difiere del total complejo original con las mismas
elecciones en $o_h(1)$.

Con $\alpha=t_n/s_n$ defino la discrepancia
$$
 \mathcal B(\mathcal J)=
   \sum_{\substack{J\in\mathcal J\\ E_J>0}}
                  \frac{|C_J-\alpha E_J|^2}{E_J}.
$$
Si $E_J=0$, también $C_J=0$. Por Cauchy en cada $J$ y ortogonalidad,
$$
 \begin{split}
 \mathcal B(\mathcal J)
 &\le n^{-1}\|P_S(f\Lambda_Q-\alpha f\Lambda_A)\|_2^2\\
 &\le \|g_Q-\alpha g\|_{2,I}^2+o_h(1)
 =2\alpha d_n-w_Q+o_h(1).
 \end{split}                                                          \tag{A7}
$$
Para la segunda desigualdad las dos partes simples se eliminan por
§A.2 y las exteriores por la cota allí demostrada. La parte restante
es la proyección de $f\Psi[g_Q-\alpha g]$. Su norma se acota usando
$|f|\le1$ y la isometría, sin necesitar (A5) para la familia
$\mathcal Q$. La última igualdad es (R5). En sentido inverso,
$$
 |d_n|\le \sum_J |C_J-\alpha E_J|+o_h(1)
 \le (s_n+o_h(1))\sqrt{\mathcal B(\mathcal J)}+o_h(1)                  \tag{A8}
$$
por (A6) y (R3). Por tanto, para cualquier sucesión de tales particiones,
$$
 w_{A\cup\mathcal Q}\to0
 \quad\Longleftrightarrow\quad \mathcal B(\mathcal J)\to0
 \quad\Longleftrightarrow\quad\sum_J|C_J-\alpha E_J|\to0 .
$$
La equivalencia vale con la **misma opción por primo en todas las partes**.
En una sucesión de éxito el supremo de la discrepancia sobre las particiones
también tiende a cero. No hay un multiplicador que crezca con el número de
partes. Para decidir existencia se maximiza por primo la parte real del
total $\sum_J Z_{q,J}^\circ(b)$, por la misma minimización que en (40).
Maximizar separadamente en cada $J$ cambiaría el orden de las elecciones.
Incluso en un modelo de dos tablas, $(1,-1)$ y $(-1,1)$, la suma de los
máximos es dos y el máximo de la suma es cero.

**Ensayo siguiente.** En las franjas numéricas del §8 original se puede
tomar, por ejemplo, $a=0{,}369$ en §A.1. El techo es
$n^{0{,}0535}/(\log n)^{3/2}$. Partir $S$ en intervalos de longitud uno,
con los extremos cortados, y estudiar
$$
 \sum_{J:E_J>0}\frac{|\Im C_J|^2}{E_J}.
$$
Una cota inferior fija a lo largo de una subsucesión de toda hipotética
sucesión de éxito, incluso solo para algún desempate de los maximizadores
del total, contradiría (A7). Las identidades de norma y los momentos no
dan esa cota. Una familia abstracta con
$P_S(f\Lambda_Q)=\alpha P_S(f\Lambda_A)$ tendría discrepancia
cero. La pregunta concreta es si las fases de las fracciones $l/q$ de
(A4) permiten aproximar esa proporcionalidad con las mismas clases en
todos los grupos. No he excluido esa posibilidad para las clases reales.

### A.4. Extender el rechazo de la lista de §6.3 hasta la raíz

Esta observación solo usa la cota análoga a (32) para $g$, el segundo
momento acotado y la aproximación analítica (38). Para
$q\le\sqrt n/(\log n)^2$ la cota de §7.4 original aún es uniforme
$o(1)$, pues $k\le\log n$. Para los demás primos hasta la raíz, Mertens
da una masa total $O(\log\log n/\log n)$. Defino
$G(\xi)=E g(j)e(-j\xi)$. Las fracciones no nulas $l/q$ en esa familia
están separadas por $1/n$ también en el círculo. En cada arco de longitud
$1/n$ centrado en una de ellas el valor central de $|G|^2$ es a lo sumo
su media más la integral de $2|GG'|$. Sumando los arcos de interiores
disjuntos y aplicando Cauchy y Parseval se obtiene
$$
 \sum_{q,l}|G(l/q)|^2
       \le n\|G\|_{L^2(\mathbb T)}^2+
                2\|G\|_{L^2(\mathbb T)}\|G'\|_{L^2(\mathbb T)}
       \le (1+4\pi)E g^2.
$$
Esta es la forma elemental de la criba aditiva. Por Parseval módulo $q$
es también una cota para
$\sum_q q^{-1}\sum_b |q E g1_{j\equiv b\ (q)}-w|^2$.
Usar Cauchy en la masa de los primos restantes da $o(1)$ para la suma
ponderada de máximos absolutos. Con (R3) queda probado el fallo de la
lista artificial en cualquier familia de masa separada de cero hasta
$\sqrt n$, con extremo inferior $n^c$ fijo en exponente. Esta cuenta
no aplica el resto chino a la lista artificial.

## 6. Auditoría del cálculo y reproducción

**Programa de autor.** Las operaciones de `Z` son racionales sobre dos
componentes. La eliminación de la matriz aumentada de `matrix_energy`
calcula el complemento de Schur de (2). En `pole_energy`, retirar el
factor $b_j$ de $C$ tras restar $C(j+ih)k_j$ elimina el polo en
$j+ih$ y el posible polo en $j-ih$. El residuo anterior de un hueco
$y-ih$ se multiplica por $(y-j)/(y-j-2ih)$, que es el signo del
programa. Las fracciones retiradas quedan ortogonales al multiplicar por
el producto completo y usar (5). Los 528 cambios de orden se hacen
cuando la lista de excesos difiere de su reverso. El valor mostrado en la
salida negativa como `1` corresponde a $t=2h=1$.

En `harmonics` el parámetro `t` también es $2h$. Para
$d=j-k\ne0$, al retirar $r^{m+\theta}$ el tramo central de la
convolución de Poisson aporta
$(e(-\theta j)-e(-\theta k))/(-2\pi i d)$, y en la diagonal aporta
$(m+\theta)e(-\theta j)$. Los dos tramos exteriores llevan
$1/(2\pi)$ y denominadores $2h\pm id$. La verificación separa
exactamente ambos coeficientes con fases de cuarto de vuelta. En
`readings` el acumulador de exponentes implementa la fase
$e(l(b-j)/q)$ y resta el coeficiente común de los exponentes no
nulos. `rows` compara con la suma directa, descuenta la media y hace
la búsqueda exhaustiva de las extensiones. Sus 210 casos de período
completo corresponden a $n=210$. La aritmética discreta de (38) se
comprueba después de sustituir la transformada de $g$. El programa no
evalúa el error analítico de (33) ni la implicación asintótica de (40).

**Programa independiente.** El [control propio](control.py), SHA-256
`4c838d4f0e784ec506b62935a1d422ed745b2a76be99455e1228d49ceb7ae2cb`,
usa solo la biblioteca estándar y fracciones de componentes reales e
imaginarias. No importa archivos de autor. Estos son los contrastes.

* En 192 casos, con 64 listas de tres sitios no necesariamente consecutivos,
  tres alturas y grados $0,1,2,4$, se calcula $E_{h,0}$ por la parte polar
  superior $N$ de $F-1$. Se obtiene cada serie de Laurent local por
  división truncada. En
  $\int N(x)\overline{N(x)}\,dx/(4\pi h)$, un par de polos de órdenes
  $m,l$ aporta el producto de coeficientes, conjugando el segundo, por
  $i(-1)^{m-1}\binom{m+l-2}{m-1}(j-k+2ih)^{1-m-l}/(2h)$.
  Es el residuo en el polo superior. Se compara contra el cociente
  de determinantes de (2) calculados por permutaciones. Hay 111
  configuraciones con polo de orden mayor que uno, 54 además con huecos.
* En 120 pruebas se periodiza la velocidad de fase a paso cuatro. Su coeficiente
  de índice $l$ es $a^{|l|}\widehat D(l)/4$ para
  $a=\exp(-2\pi h/4)$ racional y transformada discreta sin normalizar.
  Se suman exactamente las dos colas geométricas de la convolución y se
  compara $c_{k+4m}-a^{4m}c_k$ para los coeficientes del cuadrado con
  $m a^{k+4m}\widehat{D^2}(k)/4$. Es la versión periódica del cálculo
  de polos de (27) con $\theta=k/4$.
* El error coherente de §5.2 se ensaya en 143 residuos. En 2.736
  extensiones se comprueban la lectura discreta descontando la media, las
  desigualdades de unión de (R4), el desarrollo exacto de (R5), el
  máximo del total frente a la enumeración y la cota de Cauchy. Hay 2.310 extensiones con un primo en la raíz y seis con
  $\mathcal Q$ vacía. En 63 listas de partida hay empate en el máximo.
* Se prueban las dos réplicas en (A3) para 943 entradas racionales y
  las igualdades de interpolación en período cuatro. Se ensayan los
  64 agrupamientos consecutivos de siete modos para cada uno de seis
  pares de listas, incluida proporcionalidad exacta. La comparación
  de discrepancias de (A7) tiene 384 casos. Esto ensaya el álgebra
  del anexo, sin simular el paso al límite. Para la cifra de §1.1 se
  usa $\log(25/9)=2\sum_{j\ge0}(8/17)^{2j+1}/(2j+1)$ con 25 sumandos
  y cota geométrica del resto. Se contrastan las potencias de (R2)
  incluyendo $v=3/7$ y $v=0{,}43$ fuera del rango.

**Comandos.** En Python 3.12.14 ejecuté cada script de ambas rutas
siguientes en los cuatro modos, con límite de ocho segundos y
2.000.000.000 bytes de espacio de direcciones por proceso, comparando
los bytes de salida y el código normal con los de `-O`.

```sh
for path in research/reviews/lectura_analitica/control.py \
  research/packets/{producto_analitico,proceso_colores,giros_comunes,espectro_farey,operador_filas,operador_suave,copias_filas,energia_breve,cuadrado_uniforme,signos_primos,choque_entre_bandas,adversaria}/verificar.py
do
  python3 "$path"
  python3 -O "$path"
  python3 "$path" --self-test
  python3 -O "$path" --self-test
done
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_analitica/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_analitica/control.py
python3 tools/check_public.py
```

Los trece programas dieron `CONTROL_OK` y código 0, y sus pruebas
negativas `VIOLATION:` en salida estándar y código 10. En cada pareja
las salidas fueron idénticas con y sin optimización, sin salida de
error. Para B-282 y el control propio, por ese orden, las líneas fueron

```text
CONTROL_OK proyecciones (768, 525, 243, 528) polos (3645, 405, 3240) lectura (1785, 1782, 41, 526, 210)
VIOLATION: multiplicidad (0, 0, 0, 3) 1 1297/2500 9/25
CONTROL_OK Laurent (192, 111, 54) fase 120 errores (143, '259729/383295', '249/275') opciones (2736, 2310, 6, 63) grupos (943, 384) umbral y exponentes
VIOLATION: (38) Parseval 3 divisor 9 1/6 1/2
```

La mutación independiente divide por $q^2$ en vez de $q$ en (38).
Para $q=3$ el valor erróneo $1/6$ difiere de la energía $1/2$.
El control propio empleó menos de un segundo por modo en la primera
ejecución y un máximo de 17.280 KiB residentes en la medición del grupo.
El comando `git diff --check` pasó sin avisos. Los dos `--no-index`
comparan archivos nuevos con el vacío y devuelven 1 por diferencias,
sin avisos de espacios. El control público detectó inicialmente la
notación de evaluación como si fuera un enlace local. Separé los
corchetes de los paréntesis en las fórmulas. El resultado fue
`2597 archivos, 482 módulos, 272 lemas y objetivos, 142 investigaciones y 4 reservas. Control local OK.`

Al cotejar la referencia local `main` en
`7cee50954024c6d7ff1ff976b1b5998e8852e354`, versiones 101/13/198, no
había cambios en los informes ni en los programas de los doce paquetes
contrastados frente a la copia de revisión, que sigue en **100/13/197**.
La comparación no cambia la base de este dictamen. No modifiqué las
fuentes, el catálogo ni los relevos. Los controles son finitos y la
revisión es escrita. La decisión sobre el estado y la evaluación
independiente del anexo quedan fuera de este encargo.
