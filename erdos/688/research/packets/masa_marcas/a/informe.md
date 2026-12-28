# A · Reconstrucción de las marcas desde los minimizadores de T

**B-385, séptima sesión.** Base `b1f4166203d7b87a5892f7216102de7505311381`, versiones 179/16/380 previas a la reserva común. Prueba escrita. Usamos [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md) y el argumento de [B-384 A, §1](../../ciclos_centros/a/universal.md).

**Resultado.** Todas las alternativas de todas las listas se pueden contrastar con perfiles calculados desde las clases minimizadoras de $T$ quitando el primo que se consulta. Un fallo de (D4) con $M=O(1/\sqrt{\log n})$ exige divergencia de las marcas así reconstruidas, incluso si se ponderan dividiendo por la talla de una lista interior reconstruida. Sin tasa en $M$ identificamos el intervalo de grados y el coste precisos de la posible excepción. No hemos probado que (D4) sea positiva.

## 1. Dos perfiles para cada columna

En $[1,n]$, $n=5^j$, tomamos los primos $P,T,S$ en los intervalos de exponentes $(.368,.369]$, $(.490,.493]$ y el bloque $(n^{.4975},2n^{.4975}]$. Sus masas recíprocas son $a,b,\sigma$, respectivamente, con $a,b\asymp1$ y $\sigma\asymp1/\log n$. Las clases de $P,S$ son arbitrarias, con grados $d,s$. Sean $\mathbb E$ la media uniforme, $U=1_{d>0}$ y $X_{qz}=1_{x\equiv z\bmod q}$. Para cada $q\in T$ elíjase un minimizador $z_q$ de $\mathbb E U X_{qz}$. Ponemos
$$
 t=\sum_q X_{q z_q},\qquad M=\mathbb E Ut,\qquad
 \rho=M+n^{-.014},\qquad \mu(x)=\frac{d(x)s(x)}{\sum d s}.
$$

Por el resto chino $\mathbb E ds=(1+o(1))a\sigma$, uniformemente. Con $f(v)=v1_{v\le3}$, definimos
$$
 h_q(z)=\frac q a\mathbb E X_{qz} f(d),\qquad
 k_q(z)=\frac q b\mathbb E X_{qz} f(t-X_{q z_q}).
$$
En particular el segundo perfil solo necesita las clases de los **otros** primos de $T$. En adelante suponemos $M=o(1)$. Para todo $\delta$ fijo positivo obtenemos
$$
 \sum_{q\in T}\frac1q\#\{z:|h_q(z)-k_q(z)|\ge\delta\}
      \ll_\delta \rho .                                                  \tag{A1}
$$
La estimación incluye la opción $z_q$ y permite muchas discrepancias por un mismo primo.

**Prueba.** (D1) de B-381 aplicado a $t$ da, con $G=d-U$,
$$
 \mathbb E G+\mathbb E(t-1)_+
       +\mathbb E\left(\frac G a-\frac{t-1_{t>0}+U1_{t>0}}b\right)^2
 \ll\rho .
$$
El error del resto chino es $O(n^{-.014})$ porque solo se usan $P,T$. Para $v=d,t$, $v-f(v)$ difiere de $(v-1)_+$ en cuadrado a lo sumo $4(v-1)_+$ punto a punto. Además $\mathbb E U1_{t>0}\le M$. Por tanto
$$
 R=\frac{d-f(d)}a-\frac{t-f(t)}b,\qquad \mathbb E R^2\ll\rho .           \tag{A2}
$$

Para los propios $z_q$ se tiene
$$
 \sum_q\frac{h_q(z_q)}q\le 3M/a,\qquad
 \sum_q\frac{k_q(z_q)}q
   =b^{-1}\mathbb E[t(t-1)1_{t\le4}]\ll\rho .
$$
En lo demás separamos las discrepancias por signo. Para un signo, sean $J$ las columnas discrepantes, $Y=\sum_{(q,z)\in J}X_{qz}$ y $\beta=\sum_J1/q$. Por el resto chino
$$
 \mathbb EY^2\ll\beta+\beta^2,\qquad
 \left|\mathbb E Y(d/a-t/b)\right|
 \ll(n^{-.014}+n^{-.490})\beta .
$$
En la última cuenta falta en cada alternativa el único contacto esperado con la clase del mismo primo, de coste $1/(bq^2)$. El redondeo entre primos distintos cuesta a lo sumo $1/n$ por pareja, con $\#J\le n^{.493}\beta$. En cada alternativa $f(t-X_{qz_q})=f(t)$ en su soporte. Luego
$$
 \delta\beta\le O(n^{-.014}\beta)+|\mathbb E YR|
            \ll n^{-.014}\beta+\sqrt{\rho(\beta+\beta^2)} .
$$
Para $\rho$ suficientemente pequeño en función de $\delta$ resulta $\beta\ll \rho/\delta^2$. Esta es la situación que se usa en adelante, donde $M=o(1)$.

## 2. Un indicador de masa baja sin calcular las listas originales

Denotamos por $L_q$ la lista de (D4), $h_q\le .05$, y por $I_q,O_q$ las listas $k_q\le .025$ y $k_q\le .10$, respectivamente. Para cada $x$ escribimos
$$
 m(x)=\sum_q\frac{1_{x\bmod q\in L_q}}{\max(1,|L_q|)},\qquad
 v(x)=\sum_q\frac{1_{x\bmod q\in O_q}}{\max(1,|I_q|)} .
$$
$v$ se calcula con $t$ y las clases que lo definen. La diferencia de umbrales evita suponer que los perfiles tienen poca masa cerca de $.05$. En particular $v$ no está normalizada a una opción por etiqueta.

Se tiene $\sum |O_q|/q=O(1)$. En efecto por (A1), salvo una familia de masa $O(\rho)$, todas estas columnas tienen $h_q\le .125$. El presupuesto de [B-384 A](../../ciclos_centros/a/universal.md) sigue valiendo con ese umbral, pues en la cota de covarianza se cambia $.70$ por $1-.125-1/4=.625$. Así $\mathbb E sv\ll\sigma$ por el resto chino.

Existe una suma $e$ de indicadores de columnas no negativamente ponderados tal que
$$
 m\le v+e,\qquad \mathbb E se\ll\sigma\rho .                             \tag{A3}
$$

Para verlo, en cada primo con $|I_q|>|L_q|$ cargamos a $e$ el término de $m$ completo correspondiente al primo. Cada uno tiene alguna columna en $I_q\setminus L_q$. En los restantes cobramos a $e$ solo los términos de $m$ en $L_q\setminus O_q$. Ambas familias de columnas tienen discrepancia de al menos $.025$, y la suma de coeficientes del error divididos por los primos es $O(\rho)$ por (A1). El resto chino con $S$ prueba (A3).

**Cota para todas las elecciones de $S$.** Si $0\le K<L$, entonces
$$
 \boxed{\quad
 \mu(v\le K,\ m\ge L)
 \ll \frac{(1+K)\rho}{L-K}+\sqrt{\rho}
             +\frac{\rho}{\sqrt{\sigma(L-K)}} .
 \quad}                                                               \tag{A4}
$$
La constante no depende de $K,L,n$ ni de las elecciones de clases.

En efecto, escojamos entre los minimizadores solo los $q$ con $z_q\in O_q$ y $|I_q|\le C$, para una constante absoluta grande. Su masa $\theta$ es al menos $b/2$ para $n$ grande, por la segunda cuenta de (A1) en los $z_q$ y el presupuesto anterior. Sea $y$ su grado, de modo que $y\le C v$. Por el resto chino y la no negatividad,
$$
 \mathbb E(Uy)^2\le\mathbb E y(y-1)+\mathbb E Uy
                  \le\theta^2+M+O(n^{-.014}),
 \quad \mathbb E G y=a\theta-\mathbb E Uy+O(n^{-.014}),
 \quad \mathbb EG^2\le a^2+O(n^{-.014}).
$$

Por expansión del cuadrado,
$$
 R_0=G-(a/\theta)Uy,\qquad \mathbb E R_0^2\ll\rho .
$$
Es la misma cuenta que en [D de esta sesión](../d/informe.md), aquí con la lista interior reconstruida. En el suceso $F=\{v\le K,m\ge L\}$ se tiene $d\ll1+K+|R_0|$ y $e\ge L-K$. Por (A3) y el resto chino,
$$
 \mathbb E s1_F\ll\sigma\rho/(L-K),\qquad
 \mathbb E s^2 1_F\le\mathbb E s(s-1)+\mathbb E s1_F
   \ll\sigma^2+\sigma\rho/(L-K).
$$
Aplicar Cauchy a $\mathbb E s|R_0|1_F$ y dividir por $\mathbb E ds$ da (A4).

Por consiguiente, en una sucesión con $\mathcal D_n(P)\to0$ de (D4), tomando las clases de $S$ que realizan sus mínimos, $m$ diverge en probabilidad para $\mu$. Si $M=O(\sqrt{\sigma})$, entonces **también $v$ diverge en probabilidad** para cualquier elección de minimizadores. Para cada $K$ fijo basta usar (A4) con $L$ fijo y después hacer $L\to\infty$.

Aun sin esa tasa, si $H\ge 1$ se tiene
$$
 \mu(F,\ d\le H)\ll H\rho/(L-K).
$$
Para $H\ge C_1(1+K)$ con $C_1$ suficientemente grande, en $\{v\le K,d>H\}$ se tiene $d\le 2|R_0|$. Separando $s=1$ y $s\ge2$,
$$
 \mu(v\le K,d>H)\ll\rho/(H\sigma)+\sqrt{\rho}.
$$

En efecto para $s=1$ se usa $d\le d^2/H$, y para $s\ge2$ se usa $s^2\le2s(s-1)$ y Cauchy. Si $F$ retiene masa fija para $K$ fijo y $L\to\infty$, una parte fija debe tener
$$
 s=1,\qquad c(L-K)/\rho\ \le d\le\ C_2\rho/\sigma                     \tag{A5}
$$
con constantes dependientes de la masa retenida y de $K$. Así quedan delimitadas tanto la necesidad de muchas discrepancias como la ventana de grados donde podrían ocultarse.

**Qué habría que añadir sin tasa.** En (A3) los primos con algún término de error tienen masa $O(\rho)$. En una sucesión con $m\to\infty$ en probabilidad se pueden cambiar los minimizadores solo en esos primos de forma que el nuevo grado $t'$ satisfaga
$
 \mathbb E Ut'=M+O(\rho),\qquad v+t'\to\infty
                      \quad\text{en probabilidad para }\mu .
$
Aquí $v$ se conserva calculada con los minimizadores anteriores. En efecto, en esos primos con lista original no vacía, sortear una opción uniforme e independiente en $L_q$ produce una suma de indicadores con esperanza en cada sitio al menos $e$ y varianza a lo sumo su esperanza. Elegir $L\to\infty$ con $\mu(m<L)=o(1)$. Si $m\ge L$ y $v<L/2$ entonces $e\ge L/2$. La probabilidad de $t'<L/4$ es a lo sumo $8/L$ allí, por lo que existe un sorteo admisible integrando en $\mu$. El coste de los cambios se acota por la masa de los primos afectados más su número dividido por $n$. El dato adicional sigue dependiendo de $P$.

## 3. Cuánto comparten las columnas listadas

Una segunda consecuencia de la definición original de las listas no requiere reconstrucción. Para $Y=\sum c_{qz}X_{qz}$ con $0\le c_{qz}\le1$ nulos fuera de las listas $L_q$, sean $\beta=\sum c_{qz}/q$ y $\lambda=\sum c_{qz}h_q(z)/q$. Por tanto $\beta=O(1)$ y $\lambda\le .05\beta$. Sea $Z$ otra familia semejante de masa $\gamma$. Escribimos $Y_q,Z_q$ para las partes de cada primo. Si $J\to\infty$ con $J\rho\to0$, entonces uniformemente en todas las familias
$$
 \mathbb E 1_{d\ge J}\sum_{q\ne q'} Y_q Z_{q'}
     \ge .805\,\beta\gamma-o(1).                                      \tag{A6}
$$
Si $Z$ es el grado de cualquier subfamilia de los minimizadores originales, incluso con algunas clases no listadas, el lado izquierdo es $(\beta-\lambda)\gamma+o(1)$.

Para probarlo, sean $B=\{d\ge J\}$, $D=1_B d/a$. De $\mathbb EG=O(\rho)$ resulta $\mathbb E d^2 1_{2\le d<J}\ll J\rho$ y $\mathbb E d1_B=O(\rho)$. Por la cuenta de parejas en $P$ se tiene $\|D\|_2^2=1+o(1)$.

Por el resto chino $\mathbb E Y^2\le\beta^2+\beta+o(1)$. La parte diagonal en $B$ es $o(1)$ porque $\sum Y_q^2\le Y$ y $\mathbb E 1_B Y\le\sqrt{\mathbb P(B)}\,\|Y\|_2$. Lo mismo vale para la diagonal entre dos familias. Por ello
$$
 \|1_B Y\|_2^2\le\beta^2+o(1),\qquad
 \mathbb E DY=\beta-\lambda+o(1),
$$
donde se usa $\mathbb E dY=a\beta+o(1)$ y se descartan con Cauchy los grados de cuatro a $J-1$. El resto $1_B Y-(\beta-\lambda)D$ tiene cuadrado de norma a lo sumo $\beta^2-(\beta-\lambda)^2+o(1)$ y producto con $D$ de orden $o(1)$. La misma descomposición para $Z$ y Cauchy producen el factor $.95^2-(1-.95^2)=.805$. Para los minimizadores el parámetro análogo a $\lambda$ es $O(M)$ y desaparece el resto.

**Límite.** (A6) fuerza a todas las subfamilias de masa fija a compartir contactos en grados altos. Su error es absoluto y las clases de $S$ tienen masa $\sigma\to0$. Ni esta constatación ni (A4) acotan $v$ en una fracción fija de las visitas. La estimación que falta para (D4) sigue siendo de naturaleza aritmética. No se ha mejorado la cota de #688.

**Control.** [El programa](control.py) ensaya las cuentas de perfiles para módulos primos pequeños, el cuadrado de sincronía, el coeficiente de (A6) y mil listas sintéticas de tres columnas para la desigualdad puntual de (A3). La mutación cambia el divisor interior por el exterior. Puede fallar incluso cuando no hay discrepancias. Estos ensayos finitos no certifican las afirmaciones asintóticas.
