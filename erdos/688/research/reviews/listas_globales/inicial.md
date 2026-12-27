# Dictamen suplementario B‑225 · §§1–3.2 de `research/reviews/lectura_global/nota.md`

Revisor independiente B‑225, trabajador `opus_listas`, rama `r20/opus_listas225`, copia `ced98009…`, base `ff735b88…`, versiones 60/8/97. Reconstruyo **solo** §§1–3.2 de la nota (SHA‑256 `9868fff…`). No reevalúo §§4–7 ni el dictamen B‑221, cuyas conclusiones conservo como antecedente. No ejecuté ningún programa: toda la aritmética de abajo es cálculo decimal a ~10⁻⁷ con cotas de signo controlado.

## 1. Selección de bloques adaptada a cada clase

Cuantificadores correctos: el perfil de $Q$ y el testigo $J$ son **existenciales por $(h,z)$** (marca en $M_h^*$ si *existe* $J$ sin consecutivos, $|J|\ge B/4$, con $\delta_X(J)\le\delta$ y $c_h(z)\le\tau$), mientras que el vector de prueba $f(u)=1_{u\in V}\min(1,\tau X(u))$ es **único**: $V$ reúne los $I_i$ con $d_i\le8\delta$ sobre todos los $i$, no sobre $J$. Esto es lo que permite una sola aplicación de la varianza y la suma diádica.

Masas: $0\le f\le1$ da $\sum f^2\le\sum f$; el soporte de $X$ dentro de $V$ suma $\le 8\delta N$ aunque las envolventes se solapen, y $f\le\tau X$ con $\sum_{u<N}X\le Ns_Q+|Q|$, luego $\sum f\le N\min\{8\delta,\tau(s_Q+|Q|/N)\}$. Correcto.

Desigualdad elemental: para $x\ge0$ entero, si $\tau x\ge1$ es trivial; si no, AM–GM da $\tau(1+x)+\frac1{2\tau(1+x)}\ge\sqrt2$, luego $\tau x+\frac1{2\tau(1+x)}\ge\sqrt2-\tau\ge\sqrt2-\tfrac14=1{,}1642>1$. De $c_h(z)\le\tau$ sale media $\ge1-\frac1{2\tau}\tau=\tfrac12$; Markov deja $\le|J|/8$ bloques infractores, y $\tfrac12-\tfrac18=\tfrac38$.

Aritmética de márgenes: $\tfrac38\cdot\tfrac B4\cdot\tfrac{3Y}{4h}=\tfrac{9}{128}\tfrac Nh$ y $\tau s_Q\le\tfrac14\log(47/39)<\tfrac14\cdot\tfrac8{39}=\tfrac2{39}$. Como $2/39=0{,}051282<0{,}0703125=9/128$ (y $\tfrac14\log(47/39)=0{,}046660$), el margen es genuino.

Caso frontera: con $\delta=0$ se tiene $f\equiv0$ y la cadena fuerza $M_h^*=\varnothing$ —coherente, porque $\delta_X(J)=0$ implica $c_h(z)=1>\tau$—; (1) es entonces vacua, no falsa. La propia clase no se elimina: una elección por primo pesa $\sum h^{-2}\le n^{-0{,}490}s_D$, por debajo del techo.

## 2.1. Un solo presupuesto, consultas que omiten el propio primo

$\mathcal R=A\cup T$, $u=0{,}368$, $v=0{,}499$, $\rho=n^{2v-1}=n^{-0{,}002}$, $\epsilon=W+\rho\to0$. La lista $\mathcal B$ tiene residuos distintos por primo y masa $\beta\le3$; los cortes $I,J\subseteq\mathcal R_h$ son disjuntos, de masas $\ge\mu$, y pueden elegirse **después** de ver $(h,z)$.

Verifiqué la identidad de $e_{h,I,J}$ en $d\ge2$: con $D_K=r_K+s_Kd/S$ y $(D_{\mathcal R_h}-1)_+=D_{\mathcal R_h}-U_{\mathcal R_h}$, los dos términos $d/S$ se cancelan exactamente y queda la expresión de la nota, con $U_{\mathcal R_h}=1$ allí. También es exacta la descomposición global: consulta menos referencia $=\bigl(D_I/s_I-D_{\mathcal R_h}/s_{\mathcal R_h}\bigr)-e_{h,I,J}$, y el término lineal cuesta $\le2\rho$ **porque ni $I$ ni $\mathcal R_h$ contienen $h$**. La advertencia de la nota es correcta y necesaria: con $h\in I$ y $z=b_h$ aparecería $1/s_I$, de orden uno.

Precisión mínima recomendada. El sumando $\dfrac{D_J-r_J}{s_J(1+D_J)}$ no es un contraste centrado: escrito como $d/(S(1+D_J))$ vale $d/S$ si $D_J=0$, y $\|1_{d\ge2}d\|_2\asymp1$ siempre, pues $Ed(d-1)=S^2-\sum p^{-2}+O(\rho)$. Tal como está escrito la cota sí sale, separando $\frac{D_J}{s_J(1+D_J)}\le1/\mu$, pagado solo en $d\ge2$ ($P(d\ge2)\le W$, aporte $\sqrt\epsilon/\mu\ll L_\mu$) y $\frac{|r_J|}{s_J(1+D_J)}\le|r_J|/\mu$. Sugiero añadir esa línea, como ya se hace en §4.2 del dictamen para (N8); sin ella el lector puede leer el término en la forma no centrada y creer fallida la norma dos.

## 2.2. Contribución de la propia y presupuesto

(4): $\sum_h X_{h,b_h}U_{\mathcal R_h}\le d1_{d\ge2}$ y $Ed1_{d\ge2}\le2W$, luego la referencia propia cuesta $\le4W/S$ y, con (2) aplicada a $\beta=S\le3$, resulta $\ll L_\mu$. (3): en una clase adicional ($z\ne b_h$) se tiene $D_{\mathcal R_h}=d$, luego $U_{\mathcal R_h}=1_{d>0}$; de ahí $M/S\le\tau y+O(L_\mu)$.

Recomprobé la identidad de momentos: $Em(m-1)=y^2-d_0+O(\rho)$ (las clases del mismo primo son disjuntas), $Edm=Sy-\theta+O(\rho)$ con $\theta=\sum k_h/h^2\le n^{-u}y$, y $Ed(d-1)=S^2-\sum p^{-2}+O(\rho)$. Sustituyendo en $(F-ag)^2+F+a^2g=2(1+a)m1_{d>0}+r$ sale exactamente la fórmula de la nota, con $d_0$ y $a^2\sum p^{-2}$ de signo favorable y $-2a\theta=O(n^{-0{,}368})=O(\rho)$ por $u>1-2v$. El óptimo $S(1+a)=\sqrt{1+(c-1)^2}$ es admisible ($a>0$ y acotado).

## 2.3–2.4. Cifras, cuantificadores y los tres exponentes

Masas: $S_0=\log(499/368)=0{,}30452316$; $b_D=0{,}01820071$, $b_T=0{,}24645936$, $b_{\mathcal R}=S_0$. $B_0(S_0)=1-S_0=0{,}69547684$; recomputé $B_{1/100}(S_0)=0{,}70252696$.

| $G$ | $k$ | media $\tau\to0$ | media $\tau=1/100$ | garantía |
|---|---|---|---|---|
| $D$ | 39 | 39,211529 | 39,598883 | 0,0102850 |
| $T$ | 3 | 3,821873 | 3,850478 | 0,0498407 |
| $\mathcal R$ | 3 | 3,283823 | 3,306975 | 0,2310089 |

Coinciden con la tabla dentro de mi precisión, y la coherencia interna es exacta: garantía $=1-(\text{media}-1)/k$ (p. ej. $(3{,}3069738585-1)/3=0{,}7689912862$). Los tres exponentes: $x_*=v\exp(-B_{1/100}(S_0)/k)$ con $v=0{,}499$ común; $D$ da $0{,}499\cdot e^{-0{,}01801351}=0{,}49009173$ y $T,\mathcal R$ dan $0{,}499\cdot e^{-0{,}23417565}=0{,}3948202$, dentro de los intervalos anunciados. El paso $s_{E_G}\ge\log(v/a)-B/k=\log(x_*/a)$ es correcto y positivo en las tres filas.

**Redondeo (única corrección necesaria).** Las cifras están truncadas hacia abajo. Para la garantía (5) esa dirección es la correcta; para las dos columnas tituladas «Mayorante» no lo es: el valor exacto de $1+B_\tau(S_0)/b_G$ es **estrictamente mayor** que el decimal impreso. Procede escribir «$<$ cifra $+10^{-10}$» o el extremo superior (39,2115338891; 39,5988882016; 3,8218723442; 3,8504779590; 3,2838225111; 3,3069738586), como ya hace el informe B‑221 con intervalos abiertos.

**Distinción pedida.** El presupuesto (3) es único para todo $\mathcal R$; transferirlo a un **límite superior** de la media ponderada de cada $G$ es división por $b_G$ y vale con $\tau$ fijo o convergente, por continuidad de $B_\tau$ en $(\tau,S)$. En cambio (5) y §2.4 transfieren una **fracción mínima de masa recíproca** a un recuento de primos: por Markov sobre pesos $1/h$ más (4) con $\tau=1/100$ fijo —no con $\tau\to0$—, y luego a un exponente $\ge x_*$. Ninguna de las dos da una proporción positiva por *número* de primos; la nota lo declara, y §7.2 lo confirma en ambos sentidos.

## 3.1–3.2. Parámetros y márgenes de los tres grupos

$t=n^{-1/4000}$, $\eta=t^3=n^{-0{,}00075}$, $\mu=t$: entonces $\sqrt{W+\rho}\log(2/(W+\rho))\asymp n^{-0{,}000375}\log n=o(\mu)$ y $\rho\ll\eta$, luego $L_\mu=o(1)$. Con $\sigma=\tau-t$, $\lambda=1-\sigma$ se tiene $t\le\sigma<1/100$ en ambas tolerancias.

Verifiqué que (6) es **equivalente** a $p(y)\ge0$: $1+(c-1)^2-H_*^2=2(1-S)-2(1-\sigma S)y+\sigma(2-\sigma)y^2$, de modo que el prefijo máximo con $y\le B_\sigma(S)$ es exactamente el admisible, y el último salto $\le40n^{-u}$ da $H_*\ge1-O(n^{-u})$ y $c-H_*=\sigma y\ge ty$.

Márgenes de los tres grupos: se exige $k\,b_G>B_\sigma(S_0)$, y como $B_\tau$ crece en $\tau$ basta compararlo con $B_{1/100}$ (y con $B_0$ cuando $\tau=2t$): $39b_D=0{,}7098276$, $3b_T=0{,}7393781$, $3b_{\mathcal R}=0{,}9135695$, todos $>0{,}7025270>0{,}6954768$. Los márgenes relativos son justamente las garantías de la tabla: $1{,}03\,\%$, $4{,}98\,\%$, $23{,}10\,\%$; el estrecho es $D$, con holgura absoluta $7{,}3\cdot10^{-3}$, muy superior a $40n^{-u}$. Para $\tau=2t$ además $c>1$ eventualmente, pues $B_t-B_0\approx(1-S_0)t\approx0{,}695\,n^{-1/4000}\gg n^{-0{,}368}$. Confirmo $1<c<1{,}02$, $0{,}99<H_*<1{,}02$ (con $\tau=1/100$: $c=1{,}00705$, $H_*=1{,}00002$) y $\lambda_e\ge0{,}99$.

**Dictamen.** Favorable para §§1–3.2 como prueba escrita, con la corrección obligatoria del sentido del truncado en las columnas «Mayorante» y la línea aclaratoria recomendada en §2.1. Primer paso siguiente: trasladar esa línea a la nota y revisar §§4–7, aún sin dictamen.
