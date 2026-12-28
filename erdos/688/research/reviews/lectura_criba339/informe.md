# B-339 · Revisión independiente de la gran criba para uniones trasladadas

**Dictamen favorable como prueba escrita de (1)–(27)** con los dominios del autor. En particular las traslaciones comunes admiten colisiones de restos y las listas libres de (18) y (26) requieren restos distintos en cada primo. En §4.3 doy un contraejemplo a retirar esa condición, y en §3.2 compruebo (4) por una segunda vía. Sigue abierta la densidad de una sola copia y se mantiene la cota general $1/e$ para Erdős 688. No se verificó en Lean.

Lote 233. Lectura de Codex en `r20/lectura_criba339`. Reserva `892eaea59da734a65234c5b8e8079ead007976a2` y copia `97087c87c0e7adf68e0aaaf53d6ff4841e47bbc8`, versiones 138/15/293. El único cambio de la reserva a la copia afecta al catálogo.

## Objeto y condiciones de contraste

Examino el [informe de union_escalas](../../packets/union_escalas/informe.md) y su [control](../../packets/union_escalas/verificar.py), revisión `2c9057490e57fc28293cf4a8132a782734b2fe09`. Sus SHA-256, en ese orden, son

```text
6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7
6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793
```

Para $M$ entero que crece, $1/2<a<1$ fijo, $P=M^a$, $K=M/P$, $D=P/K$ y $H>1$ fijo, tomo los primos $P<p\le HP$. Escribo $\mathcal P$ para esa franja. En $I=[1,M]\cap\mathbb Z$ se elige libremente una clase $X_p$ de resto $z_p$ por primo $P<p\le M$ y se llama $U$ a su unión. El objetivo es determinar si las cotas cuadráticas (4) y (19) implican las densidades (1) y (18) y el descuento de visitas (26) con $c_a=2a/(2a-1)$, también si las clases, traslaciones y listas dependen unas de otras. El enlace con el problema 688 es la hipótesis de densidad de [B-336](../../packets/umbral_filas/informe.md), que pide una sola copia en el cubo.

Mi primer ensayo busca arcos con un vector muy corto común a muchas subredes. Compruebo después si una entrada distinta por primo puede concentrarse en las frecuencias excluidas, y si las colisiones o el recorte de los traslados cambian la constante. El criterio de parada es aislar el primer fallo irreparable con su dominio válido o completar la reconstrucción con los órdenes de los límites y un contraste finito adversario.

## 1. Geometría y criba local

Las referencias numeradas sin prefijo corresponden a B-339. Sean $B=\sum 1/p$ y $S=\sum p$ en la franja. El insumo externo de (3) es el teorema clásico de los números primos $\pi(x)\sim x/\log x$. En concreto, para $g$ continua en $[1,H]$,
$$
  \frac{\log P}{P}\sum_{P<p\le HP}g(p/P)\longrightarrow \int_1^H g(u)\,du.
$$
Basta aplicarlo en los extremos de una partición fija y aproximar $g$ por escalones. Con $g=1,u,1/u$ se obtienen las tres equivalencias y, en particular,
$$
 S\asymp_H P^2/\log P,\quad B\asymp_H1/\log P,\quad
 S/(BP^2)\longrightarrow q(H)=\frac{H^2-1}{2\log H}.
$$
Aquí y en adelante $HP\le M$ para $M$ suficientemente grande. No uso uniformidad del teorema en $H$ decreciente. Para la franja completa, sumación parcial del mismo teorema da $\sum_{P<p\le M}1/p=-\log a+o(1)$ por integración de $dt/(t\log t)$ y extremos $O(1/\log P)$.

### 1.1. El centro del arco y los vectores cortos

Fijo $\omega>0$ y $0<\eta<\min(2a-1,1-a)/10$. Una frecuencia $\beta=h/p$, $p\in\mathcal P$, $0<h<p$, es excepcional si existen enteros $s,l$ con $1\le s\le KM^{2\eta}$ y $|s\beta-l|\le M^{2\eta}/P$. Las demás se llaman regulares. El objetivo de (9) es contar las regulares sin perder un factor logarítmico.

Las frecuencias no constantes de denominador primo son distintas como puntos del círculo. Un arco de centro $\alpha$ y longitud $\omega/M$ se levanta a un intervalo real. Para un punto $h/p$ hay que permitir cambiar $h$ por $h+kp$. El representante en el intervalo es único cuando $M>\omega$. Para $m>0$ la condición de pertenencia se escribe
$$
 |K(m\alpha-h)|\le \frac{\omega m}{2P}.
$$
Se usa la red $\{(m/P,K(m\alpha-h)):m,h\in\mathbb Z\}$ y el trapecio $\Omega=\{(u,v):1<u\le H,\ |v|\le\omega u/2\}$. Su intersección puede contar también frecuencias cero y enteros compuestos. El exceso es admisible para la mayoración. El determinante en valor absoluto es $K/P=1/D$, y el área es $\int_1^H\omega u\,du$. El área ya incluye ambas mitades del arco.

Si existe **alguna** frecuencia del arco que falla (8), la mínima longitud euclídea $\lambda$ de la red es al menos $M^\eta/D$. En efecto, los vectores verticales no nulos miden al menos $K>1$. Un vector más corto, tras el posible cambio de signos, tendría $0<m<KM^\eta$ y $|m\alpha-h|<M^\eta/P$. Para cada frecuencia $\beta$ del arco se tendría
$$
  |m\beta-h|\le(1+\omega/2)M^\eta/P\le M^{2\eta}/P
$$
eventualmente, usando el representante adecuado. Esto contradice la hipótesis. Si todo el arco es excepcional, se usa cero en (9). Aplicar (10) a todo centro sería incorrecto, como muestra $\alpha=0$ con $\lambda=1/P$.

### 1.2. Error por subred e integral de los mínimos

El grupo de índices $(m,h)$ tiene subgrupo $d\mathbb Z\times\mathbb Z$ de índice $d$. No se impone divisibilidad sobre $h$. Sean $A_d$ la cuenta en $\Omega$ y $\lambda_d$ la longitud mínima no nula en esa subred. Un vector más corto es primitivo en ella. Completándolo a una base y reduciendo la segunda coordenada paralela al vector corto a $[-\lambda_d/2,\lambda_d/2]$, la separación normal $h_d=d/(D\lambda_d)$ satisface $h_d\ge\sqrt3\,\lambda_d/2$.

Para un convexo de diámetro $\Delta$ las rectas activas son a lo sumo $1+\Delta/h_d$. Cada una cuesta a lo sumo uno de error en el recuento por su cuerda, también para intervalos semiabiertos o un único punto. La longitud de cuerda como función de la coordenada normal es cóncava en el interior de la proyección. Su extensión por cero tiene variación a lo sumo $2\Delta$, incluidos los saltos de las caras extremas. Comparar una muestra por celda de ancho $h_d$ con la integral da
$$
 \left|A_d-|\Omega|D/d\right|\le 1+\Delta/h_d+2\Delta/\lambda_d .
$$
Esto prueba (11). Para un disco de radio $r$ en la red inicial se puede restar el origen, quedando a lo sumo $4Dr^2+7r/\lambda$ vectores no nulos, y ninguno si $r<\lambda$.

Escribo $Q=Z^2=DM^{-\eta}$ y $N(r)=\#\{d\le Q:\lambda_d\le r\}$. Si $r\le1$, cada vector contado tiene $0<|m|\le P$ y solo puede justificar índices divisores de $|m|$. Por $\tau(|m|)=M^{o(1)}$ uniformemente en ese rango se tiene
$$
 N(r)\le M^{o(1)}\left[\min(Q,Dr^2)+r/\lambda\right],\qquad N(r)=0\ \ (r<\lambda).
$$
La estimación del divisor también vale para alturas $\le M^{O(1)}$. En la factorización de $m$, dado $\epsilon>0$, cada $p^j$ grande en el sentido $p\ge 2^{1/\epsilon}$ aporta $j+1\le p^{\epsilon j}$ y los restantes primos requieren solo constantes por primo. No hace falta independencia entre los mínimos.

Para cada $d$ se tiene $1/\lambda_d\le 1+\int_0^1 1_{\lambda_d\le r}\,dr/r^2$. Separando el primer término de $N(r)$ en $r=\sqrt{Q/D}$ resulta
$$
 \sum_{d\le Q}(1+1/\lambda_d)\le
  2Q+M^{o(1)}\left(2\sqrt{QD}+\frac{\log^+(1/\lambda)}{\lambda}\right).
$$
Con (10) el último sumando entre paréntesis es $O(Q\log M)$. Se obtiene (12) incluso si las longitudes mínimas coinciden en muchos índices. De hecho en el ejemplo de §6 se tiene $\lambda_2=\lambda$, con frecuencias regulares presentes. La regla $\lambda_d\ge d\lambda$ fallaría ya ahí.

### 1.3. Pesos y constante

Rehice el cálculo con la normalización de [B-209 §5.1](../../packets/cola_exacta/informe.md). Para $d\le Z$ los pesos se definen por
$$
 G=\sum_{j\le Z}\frac{\mu^2(j)}{\varphi(j)},\qquad
 y_d=\frac{\mu(d)}{\varphi(d)G},\qquad
 b_d=d\sum_{j\le Z,\,d\mid j}\mu(j/d)y_j .
$$
Para un radical libre de cuadrados $d$ la suma de $1/j$ sobre todos los enteros positivos con ese radical es $\prod_{p\mid d}1/(p-1)=1/\varphi(d)$, incluido $d=1$. Por tanto $G\ge\sum_{j\le Z}1/j\ge\log Z$ también para $Z$ real. La inversión sobre múltiplos da $b_1=1$ y $\sum_{d\le Z,\,i\mid d}b_d/d=y_i$. Para $d$ libre de cuadrados,
$$
 b_d=\frac{\mu(d)d}{G\varphi(d)}
      \sum_{\substack{m\le Z/d\\(m,d)=1}}\frac{\mu^2(m)}{\varphi(m)} .
$$
Los demás pesos son cero y siempre $|b_d|\le\tau(d)$. Con $1/[d,e]=\gcd(d,e)/(de)$ el término principal del cuadrado es $|\Omega|D\sum_i\varphi(i)y_i^2=|\Omega|D/G$. Los primos de la franja superan $Z$, luego pesan uno en el cuadrado. Para cada $l=[d,e]\le Q$ el error de $A_l$ aparece con coeficiente de valor absoluto $\le\tau(l)^4$. Por (12) la suma de errores es $O_{H,\omega}(DM^{-\eta/2+o(1)})$ para parámetros fijos, despreciable frente a $D/\log M$.

En (13) la referencia $\omega S/M$ es asintótica a $|\Omega|D/\log P$. El cociente de los principales usando $\log Z$ es $\log P/\log Z=2a/(2a-1-\eta)$. Se verifica (9) uniformemente en el centro. No se reemplaza aquí $\log Z$ por $\log Q$.

## 2. Reconstrucción de la estimación común

### 2.1. Normalizaciones y factor regular

Tomo un intervalo $A$ de a lo sumo $M$ enteros, $f$ compleja soportada en $A$ y $v$ compleja de soporte de diámetro a lo sumo $M$, con $\|v\|_1^2\le CD\|v\|_2^2$ para $C$ fijo. La estimación que reviso es
$$
 \sum_{x\in A}\left|\sum_{p\in\mathcal P}\xi_p\sum_t v(t)
 \left(1_{x-t\equiv z_p\ (p)}-1/p\right)\right|^2
 \le (c_a+o(1))SB\|v\|_2^2.
$$
Uso normas de conteo para las sucesiones y medida de Haar de masa uno para el círculo. Escribo $e(t)=\exp(2\pi it)$. Con $\widehat v(\theta)=\sum_t v(t)e(-t\theta)$, el sumando de la forma bilineal de (4) en $p,h$ es
$$
 \frac{\xi_p e(-hz_p/p)}p\widehat v(h/p)\overline{\widehat f(h/p)},\qquad 0<h<p,\quad |\xi_p|=1.
$$
Se aplica la fase $\xi_p$ al sumando **centrado** completo. El módulo de la forma queda acotado por (6). Esto también permite alinear las contribuciones de cada primo contra una misma $f$. No se afirma una cota para elegir las fases en función del sitio $x$.

Defino $w_p(r)=\sum_{t\equiv r\bmod p}v(t)$. La suma en (7), al reponer el cero, es exactamente $\sum_p\|w_p\|_2^2/p$. Para $t\ne t'$ del soporte, la diferencia tiene módulo a lo sumo $M<P^2$. A lo sumo un primo de la franja puede dividirla. Expandiendo en pares ordenados se obtiene
$$
 \sum_p\|w_p\|_2^2/p\le
 B\|v\|_2^2+\frac{\|v\|_1^2-\|v\|_2^2}{P}
 \le (B+C/K)\|v\|_2^2.
$$
El cociente $C/(KB)$ tiende a cero. La posible cancelación de $w_p$ por signos no invalida el mayorante.

Trasladar cualquiera de las funciones cambia su transformada por una fase, de modo que para estimar módulos traslado $f$ y $v$ por separado. Para $f$ en $[0,M-1]$ se tiene por Parseval $\|\widehat f'\|_{L^2}^2\le(2\pi M)^2\|f\|_2^2$. Así la variación de $|\widehat f|^2$ no excede $4\pi M\|f\|_2^2$. Para $n_0=\lceil M/\omega\rceil$ arcos iguales, tomando la media y la variación en cada uno, la suma de sus supremos es a lo sumo $(n_0+4\pi M)\|f\|_2^2$. Multiplicar por (9) da (17), ya que $\omega n_0/M=1+O(\omega/M)$. Para todas las frecuencias se puede usar en su lugar la separación $(HP)^{-2}$, también a través de cero, integrando en arcos de esa longitud con interiores disjuntos. El coste cuadrático es $((HP)^2+4\pi M)\|f\|_2^2$.

### 2.2. Supremos en los arcos excepcionales

Sea $Y_0=KM^{2\eta}$ y $R\le Y_0$ una potencia de dos. Al desarrollar la suma de (15), la contribución para la diferencia $m=t-t'$ está multiplicada por $e(-mu)\sum_s c_s(m)$, hasta un posible cambio de signo de $m$. La diagonal suma $\sum_s\varphi(s)\ll R^2$. Para $m\ne0$, al insertar $\sum_{d\mid (l,s)}\mu(d)$ en el carácter completo se recupera la expresión indicada en (15) y
$$
 \sum_{R\le s<2R}|c_s(m)|
 \le\sum_{\substack{d\mid |m|\\d<2R}}d\#\{s<2R:d\mid s\}
 \le 2R\tau(|m|).
$$
Vale para el bloque truncado y para $s=1$. Es crucial que $u$ sea común en este cálculo.

Después de trasladar el soporte de $v$ a $[0,M]$, sustituir sus coeficientes por $-2\pi itv(t)/M$ cuesta como mucho $2\pi$ en ambas normas. Así, con $A_R=R^2\|v\|_2^2+R M^{o(1)}\|v\|_1^2$, se acotan simultáneamente por $O(A_R)$ las sumas cuadráticas de valores y de derivadas divididas por $M$. Para un intervalo $E$ de longitud $1/M$ y $F_{s,l}(u)=\widehat v(l/s+u)$,
$$
 \sum_{s,l}\sup_E |F_{s,l}|^2
 \le M\int_E\sum |F_{s,l}|^2
    +2M\int_E\left(\sum |F_{s,l}|^2\sum |F'_{s,l}/M|^2\right)^{1/2}
 \ll A_R .
$$
El supremo se toma por separado para cada par. Sustituir simplemente la suma de supremos por el supremo de la suma invertiría la desigualdad necesaria.

Cada racional reducido del bloque precisa $O(1+Y_0/R)$ celdas, que se pueden tomar iguales en la variable $u$. En cada celda trasladada hay a lo sumo $1+(HP)^2/M=O_H(D)$ frecuencias. Se puede sobrecontar por todos los testigos de (8). Tras usar $\|v\|_1^2\le CD\|v\|_2^2$ y sumar los bloques, el coste dividido por $P^2\|v\|_2^2$ es
$$
 \ll_{C,H} M^{o(1)}\frac{D Y_0(Y_0+D)}{P^2}
 = M^{o(1)}\left(M^{4\eta-(2a-1)}+M^{2\eta-(1-a)}\right).
$$
Para (14) sirve, por ejemplo, $\nu=\min(2a-1-4\eta,1-a-2\eta)/2>0$. Por Cauchy con la separación simple del lado de $f$ y $1/p\le1/P$, la parte excepcional de la forma cuesta $O(PM^{-\nu/2})\|f\|_2\|v\|_2$, despreciable frente a $\sqrt{SB}\|f\|_2\|v\|_2$.

En el resto se combinan (17) y (7). El límite superior del cuadrado de la forma, dividido por $SB\|f\|_2^2\|v\|_2^2$ para entradas no nulas, es a lo sumo
$$
  \frac{2a}{2a-1-\eta}(1+4\pi\omega).
$$
Este argumento vale para el supremo sobre todos los datos admisibles con $a,H,C$ fijos. Tomar $\omega,\eta$ positivos arbitrariamente pequeños **después** del límite superior y dualizar en $f$ prueba (4). No se invoca dualidad sobre el conjunto no lineal de $v$ admisibles.

## 3. Las listas libres

### 3.1. Auditoría independiente de (20)–(23)

Sea $\sigma=\min(1-a,(2a-1)/2)$ y $0\le\kappa<\sigma$ fijo. En (19) las funciones complejas $b_p$ sobre $\mathbb Z/p\mathbb Z$ se eligen con $\|b_p\|_1^2\le DM^\kappa\|b_p\|_2^2$ por separado. Con $A$ como en §2, se ha de comprobar
$$
 \sum_{x\in A}\left|\sum_{p\in\mathcal P}
 \left(b_p(x\bmod p)-\frac1p\sum_{r\bmod p}b_p(r)\right)\right|^2
 \le (c_a+o(1))S\sum_p\frac{\|b_p\|_2^2}p.
$$
Añado a la condición de (9) la restricción $7\eta<\sigma-\kappa$. Con $Y=\lfloor KM^{2\eta}\rfloor$ se tiene $2Y<p$ para $M$ grande, pues $Y/P\le M^{2\eta}/D$. Para $0<h<p$ excepcional, $j=sh-lp$ es no nulo, $|j|\le HM^{2\eta}<p$ y $h\equiv js^{-1}\pmod p$. Una frecuencia puede tener varios testigos. Se suman cuadrados no negativos sobre todos ellos.

En (21), $R_*$ es el máximo número de pares ordenados $1\le s,t\le Y$ con suma de inversos dada módulo $p$. Fijado un valor $u$ de $s^{-1}+t^{-1}$, se descarta $u=0$ por $2Y<p$. Para $u\ne0$, tomo $L_0=\lceil\sqrt{p/Y}\rceil<p$ y dos de los $L_0+1$ múltiplos iniciales de $u^{-1}$ en el mismo intervalo de una partición de $[0,p)$ en $L_0$ partes iguales. La diferencia de índices $d$ se orienta positiva y la de residuos $r$ puede ser negativa. Se cumple
$$
 0<|r|\le p/L_0,\qquad d\le L_0,\qquad r\equiv d u^{-1}\pmod p.
$$
Estos dos enteros sirven para todas las representaciones del mismo $u$. Multiplicar la ecuación por $st$ y luego por $du^{-1}$ da $dst-r(s+t)=kp$. Como $L_0\le 2\sqrt{p/Y}$, se tiene $|k|\le 4Y^{3/2}/\sqrt p$. Para cada $k$,
$$
 (ds-r)(dt-r)=r^2+dkp\equiv r^2\not\equiv0\pmod p.
$$
El entero de la derecha tiene altura $M^{O(1)}$. Cada divisor con signo para el primer factor determina ambos índices por ser $d>0$. Contar los posibles enteros $k$, **incluido el cero**, da $R_*\ll M^{o(1)}(1+Y^{3/2}/\sqrt p)$.

Para el operador $E_j c(x)=\sum_{s\le Y} c_se(js^{-1}x/p)$, la transformada del cuadrado agrupa pares ordenados por $u$ porque $j$ es invertible. Por ortogonalidad y Cauchy en cada fibra,
$$
 \|E_j c\|_4^4=p\sum_u\left|\sum_{s^{-1}+t^{-1}=u}c_sc_t\right|^2
       \le pR_*\|c\|_2^4 .
$$
En normas sin normalizar $E_j^* b=(\widehat b(js^{-1}))_{s\le Y}$, de modo que
$$
 \|E_j^*b\|_2^2\le(pR_*)^{1/2}\|b\|_{4/3}^2
             \le(pR_*)^{1/2}\|b\|_1\|b\|_2 .
$$
El cociente entre la masa excepcional y $p\|b_p\|_2^2$, omitiendo entradas nulas, es por tanto
$$
 \ll_H M^{2\eta+\kappa/2+o(1)}
       \left(\frac D P+\frac{D K^{3/2}M^{3\eta}}{P^{3/2}}\right)^{1/2}
 \ll M^{-(\sigma-\kappa-7\eta)/2+o(1)}.
$$
El segundo sumando entre paréntesis es $M^{3\eta}/\sqrt D$. El exponente $7\eta$ reúne el número de valores de $j$ y el aumento del intervalo de los inversos. Para $a=2/3$, $\sigma=1/6$ y $D=M^{1/3}$, luego se admiten soportes de cardinal $\le M^{1/2-\epsilon}$ para cada $\epsilon>0$ fijo. No se cubre el borde $\kappa=\sigma$ con este argumento.

### 3.2. Deducción de (19) y prueba cruzada de (4)

En la expansión de la suma de clases centradas de (19) aparece $\widehat b_p(h)/p$. Por Parseval el coste cuadrático completo del factor de entrada está acotado por $B_b=\sum_p\|b_p\|_2^2/p$. El de las frecuencias excepcionales es $\le M^{-\xi}B_b$ para cualquier $\xi$ positivo fijo menor que $(\sigma-\kappa-7\eta)/2$ y $M$ suficientemente grande. Su contribución al cuadrado de la forma queda acotada por $O_H(P^2 M^{-\xi})B_b\|f\|_2^2=o(S)B_b\|f\|_2^2$. Para la parte regular se usa (17). Se suman primero los módulos de las dos formas y se eleva después al cuadrado. Al hacer $\omega,\eta$ arbitrariamente pequeños se obtiene (19). Es uniforme aunque cada $b_p$ se elija tras las demás.

Hay una segunda manera de comprobar (4) que evita usar (15). Para $v\ne0$ tomo $b_p(r)=\xi_p w_p(r-z_p)$ y $0<\kappa<\sigma$ fijo. Si la entrada de un primo viola $\|b_p\|_1^2\le DM^\kappa\|b_p\|_2^2$, entonces $\|b_p\|_2^2\le C M^{-\kappa}\|v\|_2^2$, pues $\|w_p\|_1\le\|v\|_1$. Juntas, esas entradas cuestan en el cuadrado de la forma a lo sumo
$$
  O_{H,C}(P^2 B M^{-\kappa})\|v\|_2^2\|f\|_2^2
       =o(SB)\|v\|_2^2\|f\|_2^2
$$
por separación simple y Parseval. A las restantes se aplica (19) con cero en las descartadas y el mayorante de $\sum\|w_p\|_2^2/p$ de §2.1. Los dos costes reunidos dan (4), también si una cancelación exacta anula alguna entrada. Esta comprobación usa (19), cuya prueba solo necesita la estimación regular de §1 y (16)–(17) junto con (20)–(23).

### 3.3. Dualidad y listas elegidas después de observar $V$

Para soportes fijados $E_p$ de tamaño $\le DM^\kappa$ todas las entradas en esos soportes son admisibles por Cauchy. Si $g=1_V-\delta$ en $I$, escribo $d_{p,r}=\sum_{x\in I,\ x\equiv r\ (p)}g(x)$. Tomo $b_p(r)=p\,d_{p,r}$ en $E_p$ y cero fuera. La forma probada contra $g$ y el valor de $B_b$ coinciden con $\sum_p p\sum_{r\in E_p}|d_{p,r}|^2$ porque $\sum_I g=0$. Si son positivos, (19) y Cauchy permiten cancelar uno de esos factores. Si son nulos, (24) es inmediata. Esto da el peso $p$ y la norma $M\delta(1-\delta)$, con las mismas constantes para cualquier elección posterior de los soportes.

Para una clase entera contenida en $V$, $d_{p,r}\ge (1-\delta)(M/p)(1-HP/M)$. Tomando hasta $\lfloor DM^\kappa\rfloor$ de tales clases en cada primo, (24) da (25) tras dividir por $(1-\delta)^2M^2(1-HP/M)^2$ si $\delta<1$. El error es relativo incluso cuando $\delta$ se aproxima a cero o uno. No se descarta una segunda opción por primo cuando $\delta=o(1)$.

## 4. Del cuadrado a las uniones y a las visitas

### 4.1. Longitud, centro y orden de los límites

En (1), $T$ es un conjunto finito no vacío porque es de enteros y su diámetro es menor que $M$. Entonces $J=[1+\max T,M+\min T]\cap\mathbb Z$ tiene $L=M-\operatorname{diam}T$ sitios. No hace falta que $J$ esté en $I$. Supongo $L\ge\lambda_0 M$ con $\lambda_0>0$ fijo. Para (18) se toma una lista de al menos $l$ restos distintos por primo, con $l$ entero positivo. Su versión sobre otro intervalo cuenta las clases **en ese intervalo**. Para medir una unión ya recortada a $I$ se usa un subintervalo de $I$.

Sea $m=|T|$ en (1) o $m=l$ en (18), y supóngase primero $m\le CD$. En el primer caso, sobre $J$, $x-t$ pertenece siempre a $I$. En el segundo se retienen $m$ restos distintos por primo. En ambos, llamando $F$ al conteo de visitas de la franja sobre la ventana de longitud $L$,
$$
 \overline F=mB+O(m\#\mathcal P/L)=mB(1+O_H(P/L)),\qquad
 \sum |F-\overline F|^2\le\sum|F-mB|^2\le (c_a+o(1))SBm.
$$
Para (1) se usa (4) con $v=1_T$, sin descontar las colisiones. Para (18) se usa (19) con indicadores, pues $CD\le DM^\kappa$ para algún $\kappa>0$ admisible y $M$ grande. El cociente por Cauchy es
$$
 \frac{\#\{F>0\}}{L}\ge
 \frac{\overline F^2}{\overline F^2+L^{-1}\sum |F-\overline F|^2}
 \ge \frac{1}{1+(c_a q(H)+o(1))P^2/(Lm)} .
$$
El soporte de $F$ está en $J\cap(U+T)$ para (1) y en la unión de las clases retenidas sobre la ventana para (18). Si hay más primos, solo se amplía la unión.

Para precisar la uniformidad, sea $H_0>1$ la razón de la franja disponible. Se puede trabajar con cualquier $1<H\le H_0$. Para $r>0$ y $s\ge0$, el error al cambiar $1/(1+rs)$ por $1/(1+c_as)$ es a lo sumo $|r-c_a|/c_a$. Esto permite quitar $q(H)$ por límite desde arriba incluso para $s=P^2/(Lm)$ no acotado. Para $m>CD$ se retienen $\lfloor CD\rfloor$ elementos sobre **la misma ventana**. La pérdida frente a uno tiene límite superior a lo sumo $c_a q(H)/(\lambda_0 C)$. Así se fija primero $C$ grande y una razón disponible próxima a uno, luego $M$ suficientemente grande en función de esos parámetros. Se obtiene el error aditivo uniforme de (1) y (18) sin escoger una razón de franja que tienda a uno con $M$. Si $|T|/D\to\infty$ se ocupa $1-o(1)$ de $J$.

En $M=N^3$ se tiene $P=N^2$, $D=K=N$, $c_a=4$. Si $L/M\to1$, el cociente da $1/5-o(1)$ con $|T|\ge N$ y $1/7-o(1)$ con $|T|\ge\lceil2N/3\rceil$. Esto confirma (2). Si $0\in T$, entonces $J\subset I$ y, bajo $|U|\le (1/7+o(1))M$, quedan al menos $(1/5-1/7-o(1))M=(2/35-o(1))M$ nuevos sitios en $I$ para $|T|\ge N$.

### 4.2. Borde y constantes en (26)–(27)

Aquí $cD\le l\le CD$ para $0<c\le C$ fijos y cada $T_p$ contiene $l$ traslaciones. Para $V\subseteq I$ de densidad $\delta$, el parámetro observado es
$$
 \rho=\frac{\sum_{p\in\mathcal P}\sum_{t\in T_p}\sum_{x\in X_p}1_V(x+t)}
 {l\sum_{p\in\mathcal P}|X_p|}.
$$
Escribo $\Delta_T=\max_{p,t\in T_p}|t|$. La hipótesis es $\Delta_T=o(M)$, más fuerte que controlar solo el diámetro en (1). Sobre $I$ sea $G(y)$ el número de pares $(p,t)$ tales que $y-t\equiv z_p\bmod p$. Frente a la cuenta genuina para $\rho$, cada par añade como mucho $|t|/p+1$ visitas, por el extremo de $I$ del que procede el punto. La cuenta total de visitas genuinas antes del recorte es $lBM+O(l\#\mathcal P)$ y $\sum_I G=lBM+O(l\#\mathcal P)$. Se sigue, uniformemente en $V$, que
$$
 \rho-\delta=\frac{\sum_{y\in I}(1_V(y)-\delta)(G(y)-lB)}{lBM}
    +O_H\left(\frac{\Delta_T+P}{M}\right).
$$
Este término explícito evita presuponer una rapidez de convergencia para el diámetro o para $\delta$.

Si los $T_p$ coinciden como conjuntos de enteros, se usa (4) con diámetro $\le2\Delta_T\le M$ eventualmente. Para $T_p$ libres pero con $l$ restos distintos en cada uno se usa (19) con los indicadores de $z_p+T_p$. En ambos casos $\sum_I|G-lB|^2\le(c_a+o(1))SBl$. Como $\sum_I(1_V-\delta)^2=M\delta(1-\delta)$, resulta
$$
 |\rho-\delta|\le \sqrt{c_a q(H)\frac{D}{l}\delta(1-\delta)}+o(1).
$$
En (26) se mantiene $q(H)$ porque tanto el numerador como el denominador de $\rho$ dependen de la franja elegida.

Para los cubos con $l=N$ y $\delta\le1/7+o(1)$, la función $\delta+\sqrt{4q(H)\delta(1-\delta)}$ es creciente hasta $1/2$. El límite superior de $\rho$ para cada $H$ fijo es a lo sumo $(1+\sqrt{24q(H)})/7$. Después se puede tomar $H\downarrow1$, obteniendo $(1+\sqrt{24})/7<0.843$. Un margen explícito para el $15\%$ del autor sale de $\log H\ge(H-1)/H$. Para $1<H\le 101/100$ se tiene $24q(H)\le12H(H+1)<(7\cdot 0.85-1)^2$. El primer tamaño suficiente puede depender de $H$. Si $\delta=o(1)$, (26) da $\rho=o(1)$ para cualquier $H>1$ fijo.

### 4.3. Ensayo adverso de la hipótesis de restos distintos

No se puede extender (26) a traslaciones libres por primo pidiendo solamente enteros distintos. En el cubo tomo $s=\lceil\sqrt{\log M}\rceil$, $U_0=\bigcup_{P<p\le HP}X_p$ y
$$
 T_p=\{ip+r:i\ge0,\ 0\le r<s,\ is+r<N\},\qquad
 V=(U_0+\{0,\ldots,s-1\})\cap I.
$$
Cada $T_p$ tiene exactamente $N$ enteros distintos porque $s<p$. El máximo es $\le HM/s+s=o(M)$. Se tienen solo $s$ restos por primo. Como $|U_0|\le BM+O(\#\mathcal P)=O_H(M/\log M)$, se obtiene $\delta=o(1)$. Si $x\in X_p$ y $x+ip+r\in I$, el intermedio $x+ip$ sigue en $X_p$ y la llegada pertenece a $V$. Solo se pierden las visitas de borde acotadas en §4.2. Por tanto $\rho=1-o(1)$. Esto contradice la extensión y deja intactos ambos supuestos del original. Es un contraste de esta revisión, independiente de la validez de (26).

## 5. Alcance en el problema 688

### 5.1. La copia única

Para verificar la obstrucción tomé $v=1_{\{0\}}$ y un centro común $x_0\in I$. Ese solo sitio aporta $(\#\mathcal P-B)^2$ en (4) con $A=I$. El cociente con $SB$ tiende a
$$
 \frac{2(H-1)}{(H+1)\log H},
$$
que tiende a uno al estrechar la franja. Por ello no se puede sustituir el factor constante de (4) por $O(1/D)$ para todas las clases, ni siquiera para una sola traslación. En la franja completa $P<p\le M$, todo sitio salvo el centro pertenece a lo sumo a una fila, pues dos primos no dividen la misma diferencia no nula de módulo menor que $M$. El tamaño de la unión es $1+\sum_{P<p\le M}(|X_p|-1)=(-\log a+o(1))M$. A la vez, para una sola franja de razón fija, incluso el total de incidencias es $O_H(M/\log M)$. El ejemplo separa la altura de un pico de una pequeña densidad de la unión completa.

En (5) para $|T|=1$ queda un factor del orden de $D$, creciente. Una decisión independiente y uniforme por primo en la franja completa tiene densidad esperada $1-\prod_{P<p\le M}(1-1/p)=1-a+o(1)$ por el mismo cálculo de recíprocos y $\sum_{p>P}p^{-2}=o(1)$. Esta esperanza acota el mínimo por arriba. Ninguna de las dos elecciones sirve de cota inferior uniforme.

### 5.2. Qué exige la transferencia

Reconstruí el enlace de B-336 §§1 y 5.1. Sea $f_M(a)$ la menor densidad que ocupan las clases sin trasladar en $(M^a,M]$ y $f(a)=\liminf_M f_M(a)$. Para $m_j=2^{3j}$, el último $m=m_j\le M/\log M$ tiene $m/M\to0$ y $\log m/\log M\to1$. En bloques consecutivos de $m$ enteros se conservan las clases de $M^a<q\le m$ y se completan las de $m^a<q\le M^a$. Cuestan $o(m)$ sitios por la suma de recíprocos y el error $\pi(m)=o(m)$. Queda un resto de menos de $m$ enteros. Esto prueba $f(a)\ge\liminf_j f_{m_j}(a)$ y la inversa se sigue por restricción. Es esencial mantener una clase por primo.

Para $n^{9/25}<p\le n^{7/16}$ dentro del problema original, sea $p=n^t$ y sea $M=n/p+O(1)$ la longitud de su fila. En orden decreciente, los primos $q>p$ ya presentes inducen una clase de índices cada uno porque $p$ es invertible módulo $q$. En la franja auxiliar $M^{2/3}<q\le M$ se pueden completar los ausentes $q\le p$ con una clase aleatoria independiente solo en esa fila. Si $u$ es la fracción de índices ocupada por los presentes, la fracción media restante es
$$
  (1-u)\prod_{\text{ausentes}}(1-1/q)\le 1-f_M(2/3).
$$
El producto es $\min(1,2(1-t)/(3t))+o(1)$ uniformemente, con los extremos redondeados y los cortes inferiores estrictos. Si se tuviese $f(2/3)\ge1/7$, las dos contribuciones al exceso normalizado darían
$$
 W/n\ge \frac17\log(10/9)+
   \int_{2/5}^{7/16}\left(1-\frac{9t}{7(1-t)}\right)\frac{dt}t-o(1)
 = \frac17\log(10/9)+\log(35/32)+\frac97\log(15/16)-o(1).
$$
Se cuentan sitios ya ocupados en cada fila, una vez por sitio de esa fila. Se integra con $dt/t$ por la suma de recíprocos de los primos y el error total del redondeo en las longitudes de las filas es $O(\pi(n)/n)$. La suma completa de los descuentos es $W=\sum_x(D_{\rm total}(x)-1)_+$. Añadir primos al bajar el corte no disminuye $W$. Con el número de huecos dividido por $n$ igual a $1+W/n+\log c+o(1)$ en el corte $c$, el margen resultante para $c=0.35999$ superaría $0.000006536$ en el límite. Por monotonía se seguiría $\limsup\varepsilon_n\le0.35999$, incluso si los supremos finitos no se alcanzan.

**La premisa sigue abierta.** Para el cálculo de $u$ cada primo anterior aporta una clase a los índices de la fila. El número de índices es $M$ y no se dispone de $N=M^{1/3}$ copias por primo. Para una mejora estricta en $1/e$ bastaría una sola unión de densidad uniformemente positiva para todo tamaño grande y todas las elecciones en alguna franja $(M^a,M]$ con $a>1/(e-1)$. En efecto, se retendría un intervalo de exponentes compacto dentro de $(1/e,a/(1+a))$ con masa recíproca positiva. B-339 tampoco establece esta premisa. Las expansiones de [B-324 §6](../../packets/descuento_general/informe.md) y [B-330 §§2–3](../../packets/vecinos_fijos/informe.md) utilizan segmentos de filas de partida y otros conjuntos de compañeros. Son comparaciones de alcance. Ninguna se necesita en los pasos de la criba.

### 5.3. Primer paso siguiente

Para $V=U$ defino por primo el número $k_p$ de restos cuyo segmento en $I$ tiene al menos la mitad de sus sitios en $V$. Si $\delta=|U|/M=o(1)$, la aplicación de (24) a esos restos da
$$
 \frac{1}{BD}\sum_p\frac{\min(k_p,\lfloor D\rfloor)}p
 \ \le\ (c_a q(H)+o(1))
      \frac{\delta(1-\delta)}{(1/2-\delta)^2}
 \ \longrightarrow\ 0 .
$$
En efecto, cada discrepancia elegida vale al menos $(1/2-\delta)(M/p)(1-HP/M)$ y basta $\kappa=0$. El ensayo que propongo es contar estos restos en los cubos a partir de las visitas de otras franjas, tras suprimir en cada primo el sitio de mayor grado, y exigir que los restos **módulo ese primo** sean distintos. Bastaría forzar que $k_p$ alcance una fracción fija de $D$ en primos de masa recíproca comparable con $B$. Un único resto por primo aporta solo $1/D$ al promedio. Queda por probar la multiplicación de alternativas a partir de la hipótesis de unión pequeña.

## 6. Reproducción y controles del dictamen

Cotejé los dos archivos del autor con el commit indicado y los SHA-256 del relevo. Los cinco SHA-256 de antecedentes de la tarjeta y los dos de evidencia coinciden. El informe de B-336 tiene SHA-256 `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756`. La normalización de B-209 se consultó en `9eb173ed8aff02377de9fab0a9b172ccdf566a3652ab17b5a7a5cf41ff2d629b`. La lectura del informe y el verificador de B-339 es completa. Usé el enunciado clásico del teorema de los números primos, sin auditar su demostración. No se depende de B-338.

La referencia local `main` coincidía al comienzo con la copia. En el cotejo con `7fa922817476508b68a5eec2a85a4af0e1fbc62b`, versiones 140/15/295, cambiaron el estado y el catálogo al incorporarse B-337 y B-338. Se conservaron las dos fuentes de B-339, sus antecedentes usados y la reserva. No hay un remoto configurado. Los controles se ejecutaron en la copia de revisión, con Git 2.56.1 y Python 3.12.14.

~~~sh
git status --short --branch
git remote -v
git rev-parse HEAD main
head -4 docs/research/priority-state.json
git show main:docs/research/priority-state.json | head -4
git diff --name-only HEAD main
a=research/packets/union_escalas
r=research/reviews/lectura_criba339
git diff --exit-code 2c9057490e57fc28293cf4a8132a782734b2fe09 -- "$a/informe.md" "$a/verificar.py"
sha256sum "$a/informe.md" "$a/verificar.py" "$r/control.py"
sha256sum docs/research/bottleneck-brief.md research/packets/{umbral_filas/informe.md,rectas_digitos/alcance.md,descuento_general/alcance.md,vecinos_fijos/informe.md,cola_exacta/informe.md}
export PYTHONDONTWRITEBYTECODE=1
ulimit -v 2097152
for f in umbral_filas descuento_general vecinos_fijos
do
  timeout 7s python3 "research/packets/$f/verificar.py"
done
for f in "$a/verificar.py" "$r/control.py"
do
  for opt in '' -O
  do
    time timeout 7s python3 $opt "$f"
    printf 'codigo=%s\n' "$?"
    time timeout 7s python3 $opt "$f" --self-test
    printf 'codigo=%s\n' "$?"
  done
done
python3 tools/verification/packet_gate.py check --packet-dir "$a" --require-receipt --strict-warnings
python3 tools/verification/packet_gate.py check --packet-dir "$r" --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Los tres controles previos dieron `CONTROL_OK` y código 0. En el del autor obtuve, con y sin `-O`, `CONTROL_OK` y código 0 con 106 frecuencias, 63 excepcionales, 1423 productos y ventanas de longitudes 647, 563 y 641. Ambas negativas dieron `VIOLATION:` y código 10 por las dos alteraciones declaradas. Su control de arcos usa un corte excepcional ilustrativo. Los parámetros finitos no pretenden verificar el régimen límite.

El [control independiente](control.py), SHA-256 `edabeab5a749a094a9eea8be5c65ae343e961cfd7a4c6a2507189f927d753d61`, usa solo la biblioteca estándar y verificaciones activas también en modo optimizado.

* En $M=4067$, $P=581$, $K=7$, $D=83$, $H=2$, $\omega=2/5$, $M^\eta=6/5$ se tiene $(6/5)^{10}<7$. El diámetro del trapecio es menor que $6/5$, así que en §1.2 basta un error $1+4/\lambda_d$. Se contrastan los mínimos de todas las subredes $d\le69$ por reducción de Gauss de bases enteras y por divisores de vectores enumerados. El programa obtiene los pesos resolviendo el sistema con matriz $1/[d,e]$, antes de comprobar su inversión. Hay 131 arcos con 905 incidencias de frecuencias, 237 excepcionales y 26 en extremos. Hubo 24 arcos de vector corto, 9039 mínimos cotejados y 680 discos. En la primera versión del control usé distancia cero como prueba de que el numerador era nulo módulo $p$. El arco que envuelve cero detectó la diferencia. Se usa el numerador levantado reducido módulo $p$.
* El primer contraste negativo impone $\lambda_2=2\lambda$ en $\alpha=1/20$. Dan frecuencias del arco los primos 1019, 1021, 1039 y 1061. Para $m$ no múltiplo de 20 la segunda coordenada tiene módulo al menos $7/20$. El vector de $m=20,h=1$ prueba $\lambda_2=\lambda=20/581$. Como $s\le 10$, para esos cuatro puntos $\|s\beta\|_{\mathbb T}\ge 1/20-10/(5M)>36/(25P)$ y son regulares. El error al duplicar la longitud se detecta por la reconstrucción con divisores.
* El programa comprueba 24 bloques de (15) por resta de conductores propios, con y sin el factor de derivada. Se comprueba (7) por 16 colisiones ordenadas en 23 primos. Para las sumas de inversos se reconstruyen las representaciones despejando $t$ y se comparan las energías de sumas y de diferencias. Los cinco máximos fueron 7, 15, 6, 10 y 3.
* En $M=16^3$ se ensayan un conjunto común de traslaciones lejos de $I$ con colisiones, listas libres inyectivas y una variante de §4.3 con $s=4$. Las ventanas dieron respectivamente 3322, 3916 y 3250 sitios, de los que 932, 1234 y 284 se ocuparon. En la tercera lista los 16 desplazamientos dan cuatro restos de multiplicidad cuatro en cada primo. La energía es $4lB$. Exigir $lB$ es el segundo contraste negativo. Se prueba el adjunto con las mayores discrepancias elegidas al final y con $|V|=360$ y $M-1$. Para la constante de B-336 se acota cada logaritmo por la serie de $2\operatorname{atanh}((x-1)/(x+1))$ con 24 términos y resto geométrico.

Las dos ejecuciones ordinarias independientes terminaron con código 0 en 0.447 y 0.577 segundos. Las dos negativas terminaron con código 10 en 0.071 y 0.169 segundos. Las salidas respectivas fueron

~~~text
CONTROL_OK (131, 905, 237, 26, 24, 9039, 680) (24, 23, 16) [(7, 2005), (15, 14154), (6, 1826), (10, 24957), (3, 1965)] (360, 22522010760192, 26944382688, [(3322, 932, 1196), (3916, 1234, 1399), (3250, 284, 1168)]) 6536625
VIOLATION: mínimos de subred por divisores / energía de las listas sin colisiones
~~~

Ambas comprobaciones de `packet_gate.py` dieron cero errores y cero avisos. Se comprobó el recibo del autor. El control de revisión se ejecutó directamente, sin generar otro recibo. `git diff --check` terminó sin diagnósticos y `tools/check_public.py` informó de 3008 archivos, 515 módulos, 310 lemas y objetivos, 198 investigaciones y 3 reservas, con control local correcto. Estas comprobaciones cubren identidades finitas y consistencia documental. Los pasos asintóticos y la uniformidad se justifican en la prueba escrita.
