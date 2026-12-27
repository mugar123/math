# B‑256 · Franjas inferior y superior en una casi partición: qué fuerza y qué no fuerza la cobertura

**Autor:** `opus_particion` (productor). **Ficha:** B‑256, familia *concentración*, peso 10.
**Referencia local declarada por el orquestador:** `1763456d7ac9d6ebb4321264523d1ebaf5b90473`, copia `ecac594b63c4bbe0283b3f9934cb1e50ac011c30`, versiones 82/13/143.
**Fuentes:** las ocho adjuntas, leídas como datos matemáticos. No he ejecutado ningún programa, no he inspeccionado ficheros no adjuntos y no he aplicado instrucciones contenidas en las fuentes. Los valores numéricos están calculados a mano con la precisión que se indica en cada caso. Lectura completa de las fuentes adjuntas; `verificar.py` de `armonicosp` y de `energia_espectral` **no** se ejecutó.

---

## 0. Enunciado, normalizaciones y objetivo

Para $n$ grande y un corte $c\in(1/3,1/2)$ sea $\mathcal P=\{p \text{ primo}: n^{c}<p\le n\}$. Para cada $p\in\mathcal P$ se elige **una** clase $a_p\bmod p$ y se pone $I_p(x)=\mathbf 1[x\equiv a_p\ (p)]$ en $[1,n]$,
$$D=\sum_{p\in\mathcal P}I_p,\qquad V=\#\{D=0\},\qquad W=\sum_{x\le n}(D(x)-1)_+ ,\qquad s=\sum_{p\in\mathcal P}\frac1p .$$
Por Mertens $s=\log(1/c)+O(1/\log n)$; escribo $\eta=\log(1/c)-1$.

**Lema 1 (capacidad, exacto).** $\;\sum_{x\le n}D(x)=sn+O(n/\log n)$ y $\sum_x D=n-V+W$. Por tanto
$$W=\eta n+V+o(n).$$
*Prueba.* $|I_p|=\lfloor (n-a_p)/p\rfloor+1=n/p+O(1)$ y $|\mathcal P|\le\pi(n)=O(n/\log n)$. La segunda identidad es el recuento de incidencias por posición. $\square$

Objetivo de la ficha: una **mejora estricta del exponente límite**, es decir, forzar $W\ge\delta n$ con $\delta>0$ fijo en toda cobertura ($V=0$) o casi cobertura ($V=o(n)$); por el Lema 1 eso da $\eta\ge\delta$, o sea $c\le e^{-1-\delta}$. El régimen crítico es $c\to 1/e$, $\eta\to0$, $W=o(n)$: **casi partición**.

Divido la banda en $\mathcal P'=\mathcal P\cap(n^c,n^{1/2}]$ (franja inferior) y $\mathcal P''=\mathcal P\cap(n^{1/2},n]$ (franja superior), con
$$\sigma=\sum_{p\in\mathcal P'}\frac1p=\log\frac1{2c}+o(1),\qquad \sum_{p\in\mathcal P''}\frac1p=\log 2+o(1).$$
En $c=1/e$: $\sigma=1-\log 2=0{,}3068528$, $\sigma^2=0{,}0941587$. Escribo $D'=\sum_{p\in\mathcal P'}I_p$, $D''=D-D'$.

---

## 1. Rigidez exacta de los momentos y dónde termina

**Lema 2 (los dos primeros momentos de la franja inferior están fijados).** Para toda elección de clases,
$$\sum_{x\le n}D'(x)=\sigma n+O\!\Big(\frac{n}{\log n}\Big),\qquad
\sum_{x\le n}D'(x)\big(D'(x)-1\big)=\sigma^2 n+O\!\Big(\frac{n}{\log^2 n}\Big).$$
*Prueba.* La primera es el Lema 1 restringido. Para la segunda, $\sum_x D'(D'-1)=\sum_{p\ne q\in\mathcal P'}|I_p\cap I_q|$; como $pq\le n$, el teorema chino da que $I_p\cap I_q$ es una clase módulo $pq$, luego $|I_p\cap I_q|\in\{\lfloor n/pq\rfloor,\lceil n/pq\rceil\}=n/(pq)+O(1)$. Sumando, $n(\sigma^2-\sum_{p\in\mathcal P'}p^{-2})+O(|\mathcal P'|^2)$, con $\sum p^{-2}=O(n^{-c})$ y $|\mathcal P'|^2=\pi(n^{1/2})^2=O(n/\log^2n)$. $\square$

En consecuencia también $\sum_x (D'-\sigma)^2=\sigma n+o(n)$: media, varianza y segundo momento factorial coinciden **exactamente** con los de una Poisson de parámetro $\sigma$, sea cual sea la asignación.

**Lema 3 (el tercer momento es libre en el corte crítico).** Si $c>1/3$ no existen ternas $p<q<r$ en $\mathcal P$ con $pqr\le n$; en particular $\sum_x D'(D'-1)(D'-2)$ **no** está determinado por la aritmética de las clases, y la intersección de tres clases cualesquiera tiene a lo sumo un punto de $[1,n]$.
*Prueba.* $pqr>n^{3c}>n$. $\square$

Este par de lemas explica estructuralmente el corte $1/e$ para todo método de momentos: en $c\in(1/3,1/2)$ **se pinzan exactamente los momentos 1 y 2 y ninguno más**. Toda distribución empírica de grados compatible con esos dos momentos está, a este nivel, permitida; la concentración (que infla los momentos $\ge3$) es justamente lo que queda libre. Conviene notar que $3c>1$ también en $c=0{,}36$ ($3c=1{,}08$), de modo que el método de momentos no adquiere información nueva en la banda que se quiere conquistar: habría que bajar hasta $c<1/3$ para pinzar el tercer momento, muy por debajo del objetivo.

---

## 2. Teorema A: barrera para toda prueba acotada **lineal** (el primer ensayo de la ficha)

La ficha propone proyectar la casi identidad $1=\sum_p I_p$ en $L^1$ contra pruebas acotadas, mirando diferencias finitas y los sitios de grado cero y uno. El siguiente resultado liquida esa familia completa con una prueba de dos líneas.

Para $\varphi:[1,n]\to\mathbb R$ pongo $\Phi_p(a)=\sum_{x\le n,\;x\equiv a\,(p)}\varphi(x)$ y
$$\Gamma(\varphi)=\sum_{p\in\mathcal P}\min_{a\bmod p}\Phi_p(a)\;-\;\sum_{x\le n}\varphi(x).$$

**Teorema A.** Sea $\varphi\le 1$ puntualmente (en particular, cualquier $|\varphi|\le1$). Entonces:
1. para toda elección de clases, $\sum_x(D(x)-1)\varphi(x)\ \ge\ \Gamma(\varphi)$;
2. en toda cobertura, $W\ \ge\ \Gamma(\varphi)$;
3. $\Gamma(\varphi)\ \le\ (s-1)\sum_x\varphi(x)\ \le\ \eta\,n$.

*Prueba.* (1) $\sum_x D\varphi=\sum_p\Phi_p(a_p)\ge\sum_p\min_a\Phi_p(a)$. (2) En una cobertura $D-1\ge0$ y $\varphi\le1$, luego $W=\sum_x(D-1)\ge\sum_x(D-1)\varphi$. (3) Promediando sobre las $p$ clases, $\min_a\Phi_p(a)\le p^{-1}\sum_x\varphi$; sumando, $\Gamma(\varphi)\le(s-1)\sum_x\varphi$, y $\sum_x\varphi\le n$. $\square$

El punto (3) es la dualidad lineal del problema: la asignación **fraccionaria uniforme** $\mu_p=\mathrm{unif}(\mathbb Z/p)$ cubre con densidad $s=1+\eta\ge1$ en cada punto, luego el programa lineal relajado es factible con holgura $\eta$ y ningún certificado lineal puede superarla. Además la cota se alcanza: $\varphi\equiv1$ da $\Gamma(1)=\sum_p(\lfloor n/p\rfloor+O(1))-n=\eta n-O(n/\log n)$, que es exactamente el Lema 1.

**Corolarios (ensayos refutados).**
* Cualquier diferencia finita $\varphi(x)-\varphi(x+k)$, o combinación $\sum_k c_k\varphi(\cdot+k)$ con $\sum|c_k|\le1$, es otra prueba lineal acotada: queda bajo el mismo techo $\eta n$.
* Pesos por primo: si se usa $\sum_p w_p\sum_{x\equiv a_p}\varphi_p(x)$ con $\|\varphi_p\|_\infty\le1$ y $w_p\ge0$, el mismo promedio da un máximo forzado $\le n\sum_p w_p/p$, otra vez la capacidad.
* **Sitios de grado cero y uno de la franja inferior.** Son estadísticas no lineales, pero están determinadas por $W'=\sum_x(D'-1)_+$ y por $h=\#\{D'\ge2\}$:
$$\#\{D'=0\}=n-\sigma n+W'+o(n),\qquad \#\{D'=1\}=\sigma n-W'-h+o(n),$$
por el Lema 2 (primer momento) y el recuento $\#\{D'\ge1\}=\sum_xD'-W'$. Es decir: **los sitios de grado 0 y 1 de la franja inferior no contienen información más allá de $W'$ y $h$**, y $h$ sólo está acotado por $h\le W'$ y $h\ge\sigma^2n/\max D'^2$. El ensayo primero de la ficha, en su forma lineal, está cerrado.

Esto responde a la falsación «no proyectar una igualdad $L^1$ sobre pruebas grandes sin justificar el coste»: el coste no es que las pruebas sean grandes, es que la relajación fraccionaria es factible. Toda mejora estricta debe ser **no lineal** en el perfil de incidencias.

---

## 3. Lema B: los extremos de las progresiones viven en la escala $n/\log n$

**Lema B.** El número de incidencias $(p,x)$ en que $x$ es el primer o el último elemento de $I_p\cap[1,n]$ es $\le 2|\mathcal P|\le 2\pi(n)=O(n/\log n)$. Más generalmente, las incidencias a distancia $\le k$ de un extremo son $O(k\,n/\log n)$.

*Consecuencia.* Toda estadística soportada en extremos de progresiones, o en ventanas de longitud acotada alrededor de ellos, está acotada en valor absoluto por $O_k(n/\log n)=o(n)$ y **no puede certificar $W\ge\delta n$**. El fenómeno real de los extremos —que una clase con $a_p\le n-p\lfloor n/p\rfloor$ aporte $\lfloor n/p\rfloor+1$ puntos en vez de $\lfloor n/p\rfloor$— vive exactamente en la escala $n/\log n$: la capacidad fina es $\sum_p\lfloor n/p\rfloor+L=sn-(\tfrac12+o(1))\pi(n)+L$ con $L$ el número de clases largas, $0\le L\le\pi(n)$. Esa es la escala de B‑220 (que obtiene $(1-\gamma-o(1))n/\log n$ clases largas bajo $V=o(n/\log n)$) y es precisamente una separación que se desvanece respecto del objetivo $\delta n$. Como el encargo excluye afinar separaciones evanescentes, **la rama «distribución de los extremos» de la pregunta de la ficha queda cerrada por el Lema B**, no por falta de técnica sino por falta de masa.

---

## 4. La prueba de vecinos: la predicción local de la etiqueta tiene margen exactamente cero

Supongamos cobertura con $W=o(n)$ y sea $G=\{x:D(x)=1\}$, $|G|\ge n-W-V=n-o(n)$; sobre $G$ está definida la etiqueta $\ell(x)=$ el único $p$ con $x\in I_p$. Para $x,x+1\in G$ se tiene $\ell(x)\ne\ell(x+1)$ (si no, $p\mid 1$).

**Lema 4 (rigidez de pares con desplazamiento).** Para $p\ne q$ con $pq\le n$, $\;\#\{x\le n: x\equiv a_p\,(p),\,x+1\equiv a_q\,(q)\}=n/(pq)+O(1)$, **independientemente de las clases**; si $pq>n$ el conjunto tiene a lo sumo un punto. Además
$$\#\{(p,q)\in\mathcal P^2: p\ne q,\ pq\le n\}=O(n/\log n).$$
*Prueba.* Lo primero es el teorema chino. Para el recuento: $\sum_{n^c<p\le n^{1-c}}\pi(n/p)\sim(n/\log n)\int_c^{1-c}\frac{du}{u(1-u)}=2\log\frac{1-c}{c}\cdot\frac{n}{\log n}$, que en $c=1/e$ vale $1{,}082\,n/\log n$. $\square$

Sea $\kappa(c)=\iint_{u,v\ge c,\;u+v\le1}\frac{du\,dv}{uv}$, de modo que $\sum_{p\ne q,\,pq\le n}\frac1{pq}=\kappa+o(1)$. Con $c=1/e$,
$$\kappa=\int_{1/e}^{1-1/e}\frac{1+\log(1-u)}{u}\,du=0{,}1726\pm0{,}001$$
(Simpson con cinco nodos; el integrando vale $1{,}4715$, $0{,}9931$, $0{,}6137$, $0{,}2920$, $0$).

**Consecuencia.** $\#\{x: x,x+1\in G,\ \ell(x)\ell(x+1)\le n\}\le\kappa n+o(n)=0{,}173\,n$, luego para al menos el $82{,}7\%$ de las posiciones $u(x)+u(x+1)>1$, donde $u(x)=\log\ell(x)/\log n$.

**Por qué esto no sirve.** Bajo el modelo de independencia (densidad de etiquetas $du/u$ en $[c,1]$, masa total $s=1$), la probabilidad de $u+v\le1$ vale exactamente $\kappa/s^2=\kappa$. Es decir: **la distribución conjunta de etiquetas de vecinos está pinzada en el valor del modelo producto, con holgura nula**. La desigualdad obtenida es unilateral y su recíproca no existe: nada impide que *todas* las parejas consecutivas tengan $\ell(x)\ell(x+1)>n$, porque para $pq>n$ la intersección desplazada no está forzada.

El punto exacto de fallo al intentar la recíproca es éste. Para cada par con $pq\le n$ hay $n/(pq)+O(1)$ posiciones con $I_p(x)=I_q(x+1)=1$; esas posiciones dan etiquetas $(p,q)$ **salvo** que $x\notin G$ o $x+1\notin G$. Sumando,
$$\sum_{pq\le n}N_{pq}\ \ge\ \kappa n-o(n)-\sum_{x\ \text{malo}}D_{\le}(x)\,D_{\le}(x+1),$$
y el término sustraído, con $D_\le$ el grado restringido a primos con producto admisible, **no está controlado por $W$**: un punto de grado $d$ contribuye $\asymp d^2$ y cuesta sólo $d-1$. Éste es exactamente el obstáculo registrado en el informe de obstáculo («un punto con muchas incidencias puede soportar una multitud de cruces y costar poco en $W$»). La prueba de vecinos no lo evita: lo reencuentra en el primer paso en que se usa la casi cobertura.

---

## 5. Lema C: concentración forzada, con constantes explícitas (resultado positivo)

**Lema C.** Sea una cobertura (o casi cobertura con $V=o(n)$) al corte $c\in(1/3,1/2)$. Entonces
$$\max_{x\le n}D'(x)\ \ge\ \frac{\sigma^2 n}{W}-o\!\Big(\frac nW\Big),\qquad \sigma=\log\frac1{2c}.$$
*Prueba.* Puntualmente $D'(D'-1)\le (\max D')\,(D'-1)_+$. Sumando y usando el Lema 2 y $\sum_x(D'-1)_+\le W$. $\square$

Con el Lema 1 ($W=\eta n+o(n)$ en cobertura) esto da $\max D'\ge\sigma^2/\eta-o(1/\eta)$. Valores:

* $c=0{,}36$: $\eta=0{,}0216512$, $\sigma=\log(1/0{,}72)=0{,}3285$, $\sigma^2=0{,}10792$, luego **$\max D'\ge 4{,}98$**, es decir alguna posición está cubierta por al menos $5$ clases de primos $\le\sqrt n$.
* $c\to1/e$: $\max D'\ge (0{,}09416-o(1))/\eta\to\infty$.

**Corolario C′ (soporte escaso).** El conjunto $H=\{D'\ge2\}$ cumple $|H|\le W$ y soporta toda la masa $\sigma^2n$. Si los grados en $H$ son del orden común $d$, entonces $d\asymp\sigma^2/\eta$, $|H|\asymp\eta^2n/\sigma^2$ y $\sum_H D'\asymp\eta n$. Es decir: **los cruces forzados de la franja inferior deben concentrarse en un conjunto de densidad $\asymp\eta^2$**, con grado típico $\asymp1/\eta$.

Conviene registrar la versión con pares mixtos: $\sum_{p\ne q,\,pq\le n}|I_p\cap I_q|=\kappa n+o(n)$ y, puntualmente, el número de tales pares por posición es $\le D'(D-1)$, de donde $\max D'\ge \kappa n/(2W)=0{,}0863\,n/W$: algo peor que el Lema C, pero muestra que también los cruces franja‑inferior/franja‑superior están pinzados en masa total.

**Importante (prueba de estrés).** El modelo de `campoTernas` **satura** el Lema C y el Corolario C′: allí $H$ tiene densidad $1/q^2$, grado $q-1$, redundancia $W\asymp n/q$ y masa de cruces $\asymp n/2$; en efecto $|H|\asymp (W/n)^2n$ y $\max D\asymp n/W$. Luego ningún argumento que use sólo (i) recuentos exactos de parejas, (ii) unicidad de ternas y (iii) pequeñez $L^1$ puede cerrar el problema: el modelo satisface las tres y no es una cobertura entera. Toda mejora debe usar propiedades ausentes en el modelo —módulos primos distintos, diferencia de la intersección exactamente $pq$, denominadores primos coprimos en las fases— tal como ya señala el §5 de esa fuente.

---

## 6. La vía del tamiz grande y su déficit exacto (segundo ensayo refutado)

El Corolario C′ sugiere atacar directamente la concentración: un conjunto $H$ de densidad $\asymp\eta^2$ no debería poder capturar masa $\sigma^2n$ de cruces. La herramienta natural, respetando la prohibición de segundos momentos uniformes por encima de la raíz, es el tamiz grande **restringido a $\mathcal P'\subset(n^c,n^{1/2}]$**.

Con $h=|H|$, $Z_p=|I_p\cap H|$ y $S(\alpha)=\sum_{x\in H}e(x\alpha)$ se tiene $\sum_{a\bmod p}|Z_p(a)-h/p|^2=p^{-1}\sum_{h'\ne0}|S(h'/p)|^2$, luego el tamiz grande con $Q=n^{1/2}$ da
$$\sum_{p\in\mathcal P'}p\,\big(Z_p-h/p\big)^2\ \le\ (n+Q^2)h=2nh,$$
y por Cauchy–Schwarz con pesos $1/p$,
$$A:=\sum_{x\in H}D'(x)=\sum_{p\in\mathcal P'}Z_p\ \le\ \sigma h+\sqrt{2\sigma n h}. \tag{$\ast$}$$

**Proposición D (déficit cuantificado).** En el perfil equilibrado de $C'$ —grado común $d$ en $H$, $h=\sigma^2n/(d(d-1))$, $A=\sigma^2n/(d-1)$— la desigualdad $(\ast)$ equivale a
$$1\ \le\ \frac{\sigma}{d}+\sqrt{\frac2\sigma}\sqrt{1-\frac1d}.$$
Como $\sqrt{2/\sigma}=2{,}553$ en $c=1/e$, $(\ast)$ se cumple holgadamente para todo $d$. Una contradicción por esta vía exigiría $\sqrt{2/\sigma}<1$, es decir $\sigma>2$, o sea $c<e^{-2}/2=0{,}0677$; incluso con la constante ideal $n$ en lugar de $2n$ haría falta $\sigma>1$, es decir $c<1/(2e)=0{,}1839$.

Es decir: el tamiz grande falla por un **factor $6{,}5$ en forma cuadrática**, no por constantes afinables. La razón es estructural: el ejemplo extremal del tamiz grande es precisamente la concentración de todas las clases en pocos puntos, es decir la configuración del adversario. (El régimen opuesto, toda la masa en un punto, da $\max D'\le\pi(\sqrt n)$, $h\gtrsim\sigma^2\log^2n/4$ y $A\gtrsim\sigma^2\sqrt n\log n/2$ frente a la cota $(\ast)$ de orden $\sqrt n\log n$: de nuevo el mismo orden y sin contradicción.) Reducir $Q$ por debajo de $n^{1/2-\epsilon}$ mejora la constante a $(1+o(1))n$ pero reduce $\sigma$ a $\log(\beta/c)$, y la condición $\sigma>1$ obligaría a $\beta>ec=1$: imposible. La vía está cerrada con cuenta exacta.

---

## 7. Respuesta a la pregunta de la ficha y conexión con B‑227/B‑231

**Respuesta.** No, en el alcance examinado. La obligación de completar la unión de las clases pequeñas con las grandes **no** contradice la hipótesis de casi partición mediante una prueba acotada en valor absoluto que haga visible la distribución de extremos o de vecinos:

1. toda prueba **lineal** acotada está limitada por la capacidad (Teorema A), por factibilidad de la relajación fraccionaria uniforme;
2. los **extremos** y sus vecindades acotadas tienen masa $O(n/\log n)$ (Lema B), insuficiente por dos órdenes respecto de $\delta n$;
3. los **sitios de grado 0 y 1** de la franja inferior son función de $W'$ y de $|\{D'\ge2\}|$ (Corolario del Teorema A), sin información adicional;
4. la **predicción de la etiqueta por vecinos** reproduce con holgura nula el modelo producto (constante $\kappa=0{,}1726$ en $c=1/e$) y su recíproca tropieza exactamente con $\sum_{x\ \text{malo}}D_\le(x)D_\le(x+1)$, el obstáculo ya catalogado;
5. en $c\in(1/3,1/2)$ sólo los momentos 1 y 2 de la franja inferior están pinzados (Lemas 2 y 3), y ambos coinciden con los de Poisson$(\sigma)$: la concentración no está restringida a este nivel.

**Lo que sí queda.** El Lema C y el Corolario C′ convierten la meta en un enunciado limpio y falsable:

> **Afirmación S.** Para todo $\varepsilon>0$ existe $\delta>0$ tal que, para todo $n$ grande, todo $H\subseteq[1,n]$ con $|H|\le\delta n$ y **toda** elección de una clase por primo en $\mathcal P'$,
> $$\sum_{p<q\in\mathcal P'}\big|I_p\cap I_q\cap H\big|\ \le\ \varepsilon\,n .$$

Si S es cierta con $\varepsilon<\sigma^2/2$, entonces $W\ge\delta n$ en toda cobertura y el exponente baja estrictamente de $1/e$ a $e^{-1-\delta}$. Si S es falsa, su contraejemplo entero es el primer candidato serio a construcción de casi coberturas. Nótese que S es ajustada: el valor «aleatorio» del miembro izquierdo es $\delta\sigma^2n/2$, de modo que la concentración requerida por el adversario es un factor $\delta^{-1}\asymp\eta^{-2}$ sobre lo esperado.

Dos avisos sobre S, ambos verificados arriba: (a) el tamiz grande no la demuestra (Proposición D); (b) la elección «natural» $a_p\equiv0$ da $|H|\approx0{,}045n$, muy lejos de $\delta\to0$, luego el adversario necesita una construcción genuinamente concentrada. Por la vía de pares, S es la marca que falta en el programa de B‑227/B‑231: la estimación disponible allí para una marca $\phi$ exige matrices **centradas** $M^0$, y la matriz constante —la que detecta concentración— se anula al centrar; la versión no centrada de la misma estimación no admite marca. Esta coincidencia es informativa: la pregunta de B‑256, llevada a su núcleo, **es** el objeto no construido de B‑227.

---

## 8. Límites

* Todo es condicional a cobertura o casi cobertura con $V=o(n)$ y a $c\in(1/3,1/2)$ fijo (o $c_n\to1/e$); no se usan asintóticas más finas que Mertens y $\pi(n)=O(n/\log n)$.
* Los valores $\kappa=0{,}1726$ y las constantes derivadas se calcularon con Simpson de cinco nodos; estimo $\pm0{,}001$. $\sigma$, $\sigma^2$ y los cocientes son exactos a las cifras dadas.
* No hay verificación en Lean, ni revisión independiente, ni ejecución de programas. El Lema C y la Proposición D son pruebas escritas; el contraste con `campoTernas` y `armonicosp` se hizo sólo sobre los recuentos declarados en esas fuentes, no reproducidos.
* El Teorema A no excluye pruebas no lineales; el Lema B no excluye estadísticas de extremos con ventanas de longitud $\gg\log n$, pero éstas dejan de ser «extremos» y se diluyen en la banda.

## 9. Siguiente acción concreta

Atacar S en su primera instancia discriminante: **decidir si el modelo de `campoTernas` (variante reparada) viola S**, calculando en él $|H|$, $\sum_{p<q}|I_p\cap I_q\cap H|$ y $A=\sum_HD'$, y comparando $A$ con la cota $(\ast)$ del tamiz grande. La predicción de este informe es que el modelo viola S con $|H|\asymp n/q^2$ y masa $\asymp n/2$, y que satura $(\ast)$ salvo constante. Si se confirma, queda establecido que toda demostración de S debe usar, en un paso imprescindible, que los módulos son productos $pq$ de **dos primos distintos y coprimos con el resto** —propiedad ausente del modelo— y el siguiente paso es la variante bilineal de S con esa restricción, formulada como marca no centrada en el marco de B‑227. Es un cálculo finito y acotado, sin dependencia de fuentes nuevas.
