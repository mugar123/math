# Revisión independiente de B-190 · Puntuación y recuperación

Lote 48, 26 de diciembre de 2026. Revisor de IA `lectura_puntuacion`, distinto del orquestador autor de B-190. Base `00697bbdd348558f2691ec9766be717efb8fba91`, rama `r20/lectura_puntuacion` en `b57b56748cc3768b674e6c7c6f282a5b78af1ad7`, versiones 34/6/58. En la copia solo cambia la reserva del lote respecto de la base.

**Pregunta y plan de contraste.** En $P=\{p\text{ primo}:n^u<p\le n^v\}$ con $1/e<u<v<1/2$, ¿la familia que se calcula sin conocer los perfiles recupera para cada uno la cota con factor cinco en todo $P$ y, a partir de un prefijo, menús de pérdida pequeña con el exponente $(3u-1)/2+o(1)$? Rehago la concentración de las consultas, intento romper la comparación de anclas y el paso de mínimos, y compruebo subfamilias de clases de un mismo primo. El criterio de cierre es justificar o acotar por separado (1)–(19), incluida la transferencia al 688, o aislar el primer fallo con su parte válida. Un perfil siempre elige una clase por primo. La hipótesis de pérdida pequeña en la banda no se presupone para una cobertura general.

**Dictamen.** Considero válidas como prueba escrita las implicaciones de B-190 con la precisión de §3 de esta revisión sobre las anclas. No encuentro una refutación de (1)–(19).

| Parte del autor | Qué queda justificado |
|---|---|
| §§1–3 | (1)–(4) valen para todo conjunto de entrenamiento no vacío prefijado. La probabilidad de éxito se acota uniformemente para cada perfil. |
| §4 | (5)–(8) dan el factor 5 en el tramo de entrenamiento, incluido $A=P$. Tanto el ascenso fijo como el acelerado tienen coste polinómico **por palabra** con los datos y la precisión indicados. |
| §§5–6 | (9)–(16) permiten puntuar perfiles completos y calcular menús. Para todo perfil admisible hay alguna palabra. Una misma salida sirve simultáneamente para cuantos perfiles cumplan las condiciones de esa palabra. No se afirma que exista una sola palabra para todos. |
| §7 | (17) compara mínimos a constante fija. El prefijo adaptado a una tolerancia conserva el exponente del extremo inferior. Con el prefijo más estrecho de (18) la constante crece y (19) es condicional. §7.3 propone una prueba aún pendiente. |
| §8 | Se reproducen las salidas. Las pruebas finitas no garantizan una pérdida mínima positiva ni la mejora de $1/e$. |

## 1. Fuentes cotejadas y alcance

La clave de la reserva es `41179d8870ce987b386b6bf359efd3369450700d0c56e7e7c0f9a3b4f3a27be4`. El relevo del autor consigna 30/6/53. Las dos huellas de su entrega y las cuatro de la ficha B-190 coinciden byte a byte con la copia de revisión.

| Documento y parte utilizada | SHA-256 |
|---|---|
| [B-190, informe completo](../../packets/recuperacion/informe.md) | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |
| [B-190, programa completo](../../packets/recuperacion/verificar.py) | `eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e` |
| [Recibo](../../packets/recuperacion/gate0_receipt.json) | `e6d55f33d9c9d6b2afecb49be235686d2a891b21a0a5d6ef990469c662155306` |
| [B-52, argumento logarítmico completo](../../packets/global/logaritmica.md) | `dcc2d0fd2c3e2e9dd4901bc8152748d430cc1f2f79c3384c014b0062302e7390` |
| [B-102, informe completo](../../packets/distancia/informe.md) | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| [B-166, §1, §§5.1–5.4 y §7](../../packets/poisson_minimo/informe.md) | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| [B-189, alcance](../../packets/soporte_critico/alcance.md) | `081045f353743a51bb0d37ae55d07373f83fb16319430f0b2daf956f3210af41` |
| [B-189, planteamiento y §6](../../packets/soporte_critico/informe.md) | `8f9f72932fe03030b313ce84c184f164663a51807f5cc942c5e13ed23e602598` |
| [B-72, comienzo del §1](../../packets/adversaria/informe.md) | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |
| [B-162, recuentos en §1](../ley_grado/informe.md) | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |

Leí el estado, el obstáculo y el procedimiento. Consulté selectivamente el diario, el mapa, los intentos y los relevos. La comparación usa el potencial de B-52, la agrupación de B-102 y las dos listas de B-166 §5.2. Reconstruyo aquí la prueba necesaria de cada paso. De B-189 se usa la comparación de capacidad y se distingue la escala de la muestra. No hace falta su teorema sobre ternas, ni la hipótesis de densidad de B-166, ni el recuento de familias separadas de B-102.

## 2. Media aritmética y muestreo ponderado

Fijo $I=[1,n]\cap\mathbb Z$ y uso $E$ para la media sobre $I$. Defino $s_S=\sum_{p\in S}1/p$, $s=s_P\le1$, $Q=\max P$, $\Delta=Q^2/n<1$, $R=|P|^2/n+\sum_P p^{-2}$. Se fija $\varnothing\ne A\subseteq P$ antes de las clases, $t=s_A$, $r=s/t$, $q_0=\max A$. Para un grado $B$ escribo $U_B=1_{B>0}$, $g_B=B-U_B$, $w_B=Eg_B$ y $C(B)=E[B(B-1)]$. Denoto $g=g_D$, $w=w_D$ y $g_S=g_{D_S}$. El producto escalar lleva el factor $1/n$.

La identidad $g_B^2+g_B=B(B-1)$ incluye $B=0$. El resto chino da $1/(ph)$ con error a lo sumo $1/n$ en cada par ordenado distinto. Para $C(D_S)$ y $\langle D_S,g\rangle=E[D_S(D-1)]$ falta también la diagonal $\sum_{p\in S}p^{-2}$. Quedan $s_S^2$ y $s_S\,s$ con error $\le R$. Para varias clases distintas del mismo primo su intersección es vacía. Por $1/n\le\Delta/(ph)$ la cota $C(B)\le(1+\Delta)c'^2$ vale para cualquier familia de clases distintas de masa $c'$, sin límite adicional de multiplicidad. Esto justifica (1).

Descontar $\langle U_{D_S},g\rangle$ cuesta $\le w$. Para $a=s_S/s$ se obtiene al expandir
$$
 \|g_S-ag\|^2\le (1+a)^2R+(2a-a^2)w-w_{D_S}.
$$
Esto implica (2). Sustituir $S=A$, multiplicar por $r^2$ y conservar las dos pérdidas da exactamente (3).

En (4), sean $\mu_p=1/(tp)$, $X_p$ la fila verdadera y $B_0=q_0^3/n>1$. Se hacen $2m$ extracciones independientes con esa ley, reutilizando la clase fija si se repite el primo. Para dos entradas distintas de etiqueta el peso sin $m^{-2}$ es $t^2phX_pX_h$. Al promediar en las etiquetas se cancelan ambos factores y se suman los pares ordenados de aciertos distintos. Por ello la esperanza de $F$ es $D_A(D_A-1)$ y la de $F/D_A$ es $g_A$, con $0/0=0$. Cada una de las dos medias espaciales antes de dividir por $m^2$ está en $[0,2]$ por el recuento de pares. Dos celdas que no comparten índice de extracción son independientes, aunque sus etiquetas puedan coincidir. Cada celda comparte índice con a lo sumo $2m-1$ celdas incluida ella misma. La covarianza por par es a lo sumo 4. Resultan varianzas $\le8/m$ y coste total de fallo $\le16/(m\delta^2)$ por Chebyshev.

Fijo ahora $q\in A$ y cualquiera de sus residuos $z$. A la matriz $H$ de §3 del autor se le anulan diagonal, fila y columna de $q$. Cada terna restante corta $I$ a lo sumo una vez porque $phq>n$, de modo que $0\le H\le B_0$. Para $p\ne q$,
$$
 \sum_h\mu_h H(p,h)
 \le tpq\,E[X_pX_{q,z}]\le t(1+\Delta)\le2.
$$
La primera desigualdad usa $\sum_{h\ne p,q}X_h\le D_A$ donde hay algún término. Lo mismo vale en la otra dirección. La media ponderada doble es $\le q E[X_{q,z}g_A]$ por positividad de las entradas omitidas. En B-166 (19) se dejó fuera $t^2$ para comparar palabras de masas distintas. Aquí se incorpora al estimador porque $A$ está fijado. El tope 2 no se deteriora cuando $t$ tiende a cero.

Para $0\le Y\le M$ de media $b$, $\lambda=x/(2M(b+x))$ y $x>0$, la serie exponencial da $E_{\rm az}\exp(\lambda Y)\le \exp(\lambda b+\lambda^2 Mb)$. Al multiplicar $m$ copias y usar Markov se obtiene el exponente negativo $-mx^2/(4M(b+x))$ como cota superior. Con $0<\delta\le1$ racional, $L=\lceil10\log_2(2n)\rceil$ y $m=\lceil256\sqrt{B_0}\,L/\delta^2\rceil$ se aplican tres controles.

1. En la primera lista la media de las medias de fila sube a lo sumo $\delta$ salvo error $\le e^{-L}$, pues $m\delta^2\ge24L$.
2. En cada columna el incremento permitido $x=2+8B_0L/m\ge b$ da exponente en módulo al menos $mx/(8B_0)\ge L$. La columna promediada queda acotada por $M'=4+8B_0L/m$.
3. Condicionada la primera lista satisfactoria, las extracciones de la segunda siguen independientes. La media a comparar es $\le2+\delta$ y el nuevo incremento es $\delta$. Basta $m\delta^2\ge16LM'$, ya que $16LM'=64L+128B_0L^2/m\le64L+\sqrt{B_0}\,L/2$.

En total la probabilidad de fallo es a lo sumo
$$
 \frac{16}{m\delta^2}+n^2(n+2)e^{-L}
 \le \frac{1}{16L}+\frac{n^2(n+2)}{(2n)^{10}}<1
$$
y tiende a cero. La unión es sobre las consultas y columnas. Para cada perfil existe por tanto una palabra extraída de él, con todas sus consultas válidas a la vez. No se ha tomado una unión probabilística sobre todos los perfiles.

## 3. Ascenso, alcance de las anclas y factor cinco

Para una palabra coherente cualquiera $EF\le t^2(1+\Delta)\le2$. Escribo $N=|A|$, $z$ para el producto de distribuciones, $f_q(x)=z_{q,x\bmod q}$ y $f^\iota=\sum_{q\ne p,h} f_q$. A lo largo de un segmento hacia otro punto admisible, cada $f^\iota$ es afín con pendiente de módulo $\le N$. Por tanto la segunda derivada de $E\sum_\iota F_\iota\log(2+f^\iota)$ está en $[-N^2/2,0]$, incluso en el borde. Elegir un maximizador por primo maximiza la derivada lineal sobre todo el producto. Si la brecha supera $\delta$, con $\lambda=\delta/(2N^2)$ la mejora es al menos $\lambda\delta/2$, aun usando la cota más holgada $2N^2$ del autor. El recorrido del potencial es $\le2\log(2+N)$. Hay a lo sumo $8N^2\log(2+N)/\delta^2$ actualizaciones.

Para la aceleración se evalúa la derivada **en la misma dirección $y-z$**, al llegar a cada candidato diádico mayor que $\lambda$. Si allí es no negativa, también lo es en todo el segmento anterior por concavidad. Se conserva la mejora en el primer tramo. De hecho hay un candidato en $(\lambda,2\lambda]$ y en él la derivada es $>\delta/2$ por la cota $N^2/2$. La alternativa fija prevista en el algoritmo también sería válida.

Con $P,A$ dados o calculables en tiempo polinómico en $n$, $1/\delta$ y la longitud binaria de $\delta$ polinómicos, hay un número polinómico de pares y de evaluaciones. Los extremos racionales fijos se comparan por potencias enteras. Para $L$ basta comparar potencias de dos con $(2n)^{10}$, y para $m$ comparar cuadrados. Los denominadores de las sumas de inversos dividen productos de primos de longitud $O(n\log n)$ en bits. Si $d$ es el denominador de $\lambda$ y $j_0=\lceil\log_2(1/\lambda)\rceil$, tras $j$ pasos los denominadores comunes de las coordenadas y coeficientes pueden tomarse divisores de $(d\,2^{j_0})^j$. Las sumas de gradientes contienen un número polinómico de fracciones de longitud polinómica. Incluso el producto de sus denominadores tiene longitud polinómica y no se reutiliza como denominador del paso siguiente. Se pueden comparar derivadas y escoger el vértice de menor pérdida exactamente sin evaluar logaritmos. La cota es por palabra y en función de $n$. Si se dieran exponentes reales sin algoritmo de comparación, habría que suministrar los conjuntos de primos.

**Precisión sobre «sirve» en §§3–4.** Para la palabra extraída de $D$, en el soporte de $F_\iota$ valen las dos clases de $D$ registradas y la contribución del competidor verdadero es exactamente $D_A-2$. Si se interpreta «sirve» solo por las desigualdades (4), la igualdad literal puede fallar. En $n=512$, $u=3/8$, $v=49/100$, $A=\{11,13\}$ y $\delta=1/32$, tómense listas constantes en $(11,1)$ y $(13,1)$ de la longitud prescrita. El perfil en $A$ usa $(11,1)$ y $(13,2)$. El soporte de $F$ es $\{1,144,287,430\}$, de grado uno en el perfil. Allí $F=576/143$. Se tiene $EF=E(F/D_A)=9/286$, $C(D_A)=8/512$ y $w_{D_A}=4/512$ porque las dos clases del perfil coinciden en $67,210,353,496$. Se cumple (4), con la tercera consulta nula. La contribución al omitir ambas etiquetas es cero, mientras que $D_A-2=-1$.

La prueba subsiste en esta lectura si los cocientes de (4) están definidos y son finitos, como exige el único convenio $0/0=0$. En efecto $D_A>0$ en $F>0$ y en el competidor
$$
 D_A-X^D_p-X^D_h\ \ge\ D_A-2 .
$$
Al detenerse, la derivada hacia el competidor es $\le\delta$, así que
$$
 E\sum_\iota F_\iota\frac{D_A-2-f^\iota}{2+f^\iota}\le\delta .
$$
Basta esta desigualdad. No se asigna cero a un numerador positivo dividido por cero.

Poniendo $C_A=C(D_A)$, $w_A=w_{D_A}$ y aplicando $a/b+b/a\ge2$ con $a=D_A$, $b=2+f^\iota$ en el soporte,
$$
 E\sum_\iota F_\iota f^\iota/D_A
 \ge EF-\delta-2E(F/D_A)\ge C_A-2w_A-4\delta .
$$
La tercera consulta con pesos $z_{qb}/q$ acota esa misma cantidad por $\langle g_A,f\rangle+2t\delta$. Se permite usar el punto de parada porque (4) vale para todos los residuos. En su descomposición convexa $f=\sum_B\lambda_B B$, la parte $f-G=\sum_B\lambda_B U_B$ está entre 0 y 1, con $G=\sum_B\lambda_Bg_B$. Queda (7), $\langle g_A,G\rangle\ge C_A-3w_A-6\delta$. Para $e=EG$,
$$
\begin{aligned}
 \|G-g_A\|^2+\sum_B\lambda_B\|g_B-G\|^2+e
 &=\sum_B\lambda_B C(B)+C_A-w_A-2\langle g_A,G\rangle\\
 &\le \sum_B\lambda_B C(B)-C_A+5w_A+12\delta\\
 &\le 5w_A+2R+12\delta.
\end{aligned}
$$
La menor pérdida entre los vértices registrados no excede $e$. Si $A=P$, una palabra extraída de cada minimizante da la aproximación de §4. Los vértices elegidos pueden diferir del perfil del que se extrajo la palabra.

**Comparación con B-52.** Con $\log(1+f^\iota)$ el numerador del competidor es $D-2$ y el desplazamiento solo repone una unidad. La tangente de B-52 descuenta $5E(F/D)\le20w_D$. Tras pasar a los excesos se pierde otra unidad de $w_D$, se duplica y se resta $w_D$ en la identidad cuadrática, llegando a 41. En B-190 se combinan el desplazamiento 2 y la mejora aditiva $E(F/D_A)\le w_A+\delta$ por varianza. El coeficiente resulta $2(2+1)-1=5$. Con $A=P$, $\delta=1/L$ mantiene incluso la cota $O(n^{(3v-1)/2}\log^4 n)$ en el logaritmo del número de palabras. El §7 del autor adopta otra precisión para el prefijo estrecho.

## 4. Puntuación y menús en toda la banda

Sean $\Psi=rG$ y
$$
 X=(2r-1)w+(1+r)^2R+r^2(3R+12\delta)/5,\qquad
 x=r^2w_A+r^2(3R+12\delta)/5 .
$$
Por convexidad y (1), $\|\Psi\|^2\le s^2(1+\Delta)$ para cualquier palabra. En una palabra que sirve al perfil, (3) da $\|rg_A-g\|^2\le X-x$ y (8) da $r^2(\|G-g_A\|^2+e)\le 5x$. Sumo los vectores $(rg_A-g,0)$ y $(rG-rg_A,r\sqrt e)$. Su norma al cuadrado es $\|\Psi-g\|^2+r^2e$, a lo sumo $(\sqrt{X-x}+\sqrt{5x})^2\le6X$ por Cauchy. La segunda dirección de (9) usa
$$
 \|\Psi\|^2\ge r^2(2\langle g_A,G\rangle-\|g_A\|^2)
 \ge r^2(C_A-5w_A-12\delta)\ge s^2-5x\ge s^2-5X .
$$
Así se controla el coste cuando $t$ es pequeño sin reemplazar $r^2w_A$ por $r^2w$.

Para un perfil completo $B$ el término variable de $\mathcal V_\Psi(B)$ es $-2\langle\Psi,B\rangle$. Las elecciones son libres en cada primo, incluso en los registrados, de modo que minimizar equivale a tomar por separado los máximos de (10). Al escribir $B=g_B+U_B$ obtengo
$$
 \mathcal V_\Psi(B)-w_B
 =s^2+R-C(B)+\|\Psi-g_B\|^2+2E[\Psi\,1_{B=0}].
$$
Todos los sumandos a la derecha son no negativos, para cualquier palabra. Un perfil de máximos tiene pérdida $\le V(\Psi)$ y por tanto $w_*\le V(\Psi)$. En $B=D$ el primer término es $\le2R$ y el último es $\le 2re=(2/r)r^2e$. Con (9) queda (11). Dado $w_0$, el umbral superior se calcula en $w=w_0$ y el mismo catálogo de puntuaciones sirve para todos los perfiles con $w\le w_0$. Cada perfil que pasa esa prueba tiene pérdida a lo sumo **el umbral**, que puede ser mayor que $w_0$.

Para (12) uso $\|g\|^2\ge s^2-R-w\ge s^2-X$. Polarizando con (9) resulta incluso $\langle\Psi,g\rangle\ge s^2-6X$, suficiente para ambas desigualdades del autor, ya que $\|g\|^2\le s^2+R$. Para $T\subseteq P$, $d=s_T$, $a=d/s$, se tiene
$$
 \langle\Psi,D_T\rangle\ge\langle\Psi,g_T\rangle
 =\langle g,g_T\rangle+a\langle\Psi-g,g\rangle
 +\langle\Psi-g,g_T-ag\rangle .
$$
Por (2), (9) y (12) el déficit frente a $ds$ es a lo sumo
$R+w+8X+\sqrt{6X(4R+2w)}\le(9+\sqrt{24})X<16X$.
La desigualdad rige para todo $T$, incluido el conjunto de primos cuya clase verdadera cae fuera de $M_p=\{z:p\langle\Psi,X_{p,z}\rangle\ge s(1-\theta)\}$. En ese conjunto la puntuación conjunta no supera $ds(1-\theta)$. Esto prueba (13) y (14) con la masa de cada fallo contada una sola vez.

Para (15) fijo cualquier subfamilia de esas clases distintas de grado $B$ y masa $c'$. Puede tener muchas clases en un primo. Sumando las puntuaciones y usando (1) y $0\le U_B\le1$,
$$
 s(1-\theta)c'\le \langle\Psi,B\rangle
 \le re+s\sqrt{1+\Delta}\sqrt{(1+\Delta)c'^2-w_B}.
$$
Antes de elevar al cuadrado hay que tomar la parte positiva de $(1-\theta)c'-re/s$. Con $(a-b)_+^2\ge a^2-2ab$ y
$$
 2(\theta+\Delta)-\frac{(1+\Delta)^2-(1-\theta)^2}{1+\Delta}
 =\frac{(\theta+\Delta)^2}{1+\Delta}
$$
resulta (15) para **toda** palabra, aun si no tiene perfil compatible.

Preciso la uniformidad de (16). Pongo $h=\theta+\Delta+X/s$ y supongo $r^2e\le6X$. Si $h<1/38$ y la masa total $c$ llega a 2, puedo sumar clases sueltas hasta una masa $2\le c'\le3$. El redondeo de cada clase cuesta $\le1/n\le\Delta/p$, así que $w_B\ge(1-\Delta)c'-1\ge1-2\Delta$. Por (15) sería $w_B\le18(\theta+\Delta)+36X/s\le36h$, imposible. Con $c<2$ sale $w_{\rm unión}\le24h$ y luego $c\le1+26h$. Rellenar cada lista vacía con cero aumenta la pérdida en a lo sumo $(1+\Delta)$ veces la masa de tales primos. Toda selección tiene pérdida acotada por la de la unión rellena.

Con $X_0=X(w_0)=o(1)$ y $\sqrt{X_0}\le\theta\le2\sqrt{X_0}$ se admite un umbral diádico calculable comparando cuadrados. Para todas las palabras que sirven a algún perfil con $w\le w_0$, (9) y (14) garantizan $r^2e\le6X_0$ y masa de menús vacíos $\le16X_0/(s\theta)$. Los dos filtros del autor conservan esas palabras y dan para toda palabra que quede pérdida de la unión rellena $O_s(\sqrt{X_0}+\Delta)$. Cada perfil original se aproxima cambiando clases de masa $O_s(\sqrt{X_0})$ en alguna palabra que queda. Si no existen tales perfiles, no se exige que sobreviva ninguna palabra.

**Comparación con B-102.** En §§1–3 de B-102, dos perfiles de la misma palabra tienen excesos próximos por las consultas cruzadas y la igualdad de las anclas. El producto de grados menos el de excesos controla el coste de las intersecciones entre clases diferentes. En una unión de $k$ perfiles el coste se limita por las pérdidas individuales y un error por cada par. Elegir $k$ lento permite mantener pérdida $o(1)$ y masa $\le1+o(1)$. Si se añaden perfiles que aportan cada vez más de $2/k$ de masa nueva, se para antes de llegar a $k$. Esta última operación depende de saber qué perfiles existen. En B-190 el umbral de puntuación genera directamente las listas y cada filtro se calcula sin buscar perfiles. Sigue habiendo libertad de cambiar una masa pequeña y puede empeorar la pérdida. No se ha deducido la identificación única de las clases ni revisado en este dictamen el teorema de recuento de B-102.

## 5. Límites y repercusión para el problema 688

### Masa de primos y extremos variables

Explicito la entrada de Mertens utilizada en §7. Al sumar diádicamente la aportación de las potencias de primos de $(m,2m]$ al logaritmo de $\binom{2m}{m}$ se obtiene $\psi(y)=\sum_{p^j\le y}\log p=O(y)$. Cada potencia en ese intervalo aporta una unidad de su valoración en la fórmula de los factoriales. Separar en $\sqrt y$ da $\pi(y)=O(y/\log y)$. La factorización de $\lfloor y\rfloor!$ y la comparación integral para $\log x$ implican
$$
 y\sum_{p^j\le y}\frac{\log p}{p^j}
 =\log(\lfloor y\rfloor!)+O(\psi(y))=y\log y+O(y).
$$
La parte $j\ge2$ de la suma sin $y$ está acotada por $\sum_{\ell\ge2}\log(\ell)/(\ell(\ell-1))<\infty$. Queda $\sum_{p\le y}(\log p)/p=\log y+O(1)$. La sumación parcial contra $1/\log y$ en $(Y,Z]$ da
$$
 \sum_{Y<p\le Z}\frac1p=\log\frac{\log Z}{\log Y}+O(1/\log Y)
$$
uniformemente para $2\le Y<Z$. En efecto el error del término integral es a lo sumo un múltiplo constante de $\int_Y^\infty dx/(x\log^2 x)$. Así se incluyen el corte inferior estricto y el límite superior inclusivo, incluso cuando los extremos son potencias variables.

En particular $s\to s_\infty=\log(v/u)>0$, $\Delta\le n^{2v-1}$ y $R\le n^{2v-1}+sn^{-u}$. Las hipótesis finitas valen eventualmente. Por (1) y $(d-1)_+\le d(d-1)/2$ las pérdidas de todos los perfiles son $O(1)$. Con $\delta=L^{-4}$, el número de entradas es $2m=O(\sqrt{q_0^3/n}\,L^9)$ y el logaritmo del número de palabras es $\le2m\log(\sum_{p\in A}p)=O(m\log n)$, aun ignorando la coherencia para esta cota superior. La generación de palabras coherentes puede extender las entradas en orden y reutilizar el residuo de cada etiqueta ya elegida. No se presupone que una enumeración completa sea polinómica.

### Banda fija y tolerancia común

Para $A=\{p\in P:p\le n^a\}$, $u<a\le v$ fijo, la razón $r$ tiende a $r_0=\log(v/u)/\log(a/u)$. Por (11) aplicado a una palabra extraída de un minimizante y por la cota inferior para todas las palabras,
$$
 w_*\le V_n\le [1+6\max(1,2/r_0)(2r_0-1)]w_*+o(1).
$$
El reemplazo de $r$ por $r_0$ se justifica por continuidad y la acotación de $w_*$. Se obtiene (17) con logaritmo del número de palabras $O(n^{(3a-1)/2}\log^{10}n)$. La positividad del límite inferior de $V_n$ equivale en este régimen a la de $w_*$. En B-189 la muestra de primos tiene otra función. Allí se acota un máximo de registros en una proporción de las muestras y la potencia de su escala es $(3v-1)/2$. Aquí hay que controlar el mínimo sobre **todas** las palabras. El uso del prefijo cambia esa potencia a $(3a-1)/2$.

Para tolerancia común $w_0(n)\ge0$ que tiende a cero, el prefijo más corto con $t\ge\max(\sqrt{w_0},1/L)$ existe eventualmente. Para todo $a>u$ fijo con $a\le v$, la masa hasta $n^a$ tiende a un número positivo, así que $n^u<q_0\le n^{u+o(1)}$. Las desigualdades $r\le L$ y $rw_0\le\sqrt{w_0}$ implican $X_0=o(1)$ por $L^2(R+\delta)=o(1)$. En consecuencia el logaritmo del número de palabras para esos menús está acotado por $n^{(3u-1)/2+o(1)}$. Cuando $w_0$ es racional de longitud polinómica, el prefijo es calculable comparando cuadrados. Se elige antes de las clases y funciona uniformemente para todos los perfiles de esa tolerancia.

### Prefijo estrecho sin tolerancia de entrada

Para $k\ge1$ fijo y $A$ hasta $n^uL^k$ el extremo superior queda por debajo de $n^v$ eventualmente. La fórmula uniforme da
$$
 t=\log\!\left(1+\frac{k\log L}{u\log n}\right)+O(1/\log n)
 \sim\frac{k\log\log n}{u\log n},\qquad
 r\sim \frac{s_\infty u}{k}\frac{\log n}{\log\log n}.
$$
Así $r\ge2$ eventualmente, $r^2(R+\delta)=o(1)$ y $\sqrt{q_0^3/n}\le n^{(3u-1)/2}L^{3k/2}$. La cota (11) con la razón **finita** da
$$
 w_*\le V_n\le(12r-5)w_*+o(1)
$$
con logaritmo del tamaño $O(n^{(3u-1)/2}(\log n)^{10+3k/2})$, como en (18). No se puede absorber el crecimiento de $r$ en una constante fija ni sustituirlo por su equivalente con un resto aditivo $o(1)$ para pérdidas arbitrarias.

### Capacidad de la cobertura y límites de la conclusión

En las fórmulas de capacidad $e$ denota la base de los logaritmos naturales. Para cualquier corte $0<c<u$ separado de cero, una cobertura con una clase por cada primo $n^c<p\le n$ incluye las clases de $P$. Su pérdida normalizada es $\ge w_*$ por monotonía. En una cobertura hay por lo menos $n(1+w_*)$ incidencias y a lo sumo $n\sum_{n^c<p\le n}1/p+\pi(n)$. Por la estimación anterior
$$
 1+w_*\le -\log c+O(1/\log n).
$$
Si $\liminf w_*\ge w_1>0$, cada $c$ fijo entre $\exp(-1-w_1)$ y $u$ queda excluido eventualmente. Todo corte superior también se excluye, pues una cobertura en él se extendería añadiendo una clase arbitraria por primo faltante. El supremo $\varepsilon_n$ no necesita alcanzarse. Esto da $\limsup\varepsilon_n\le\exp(-1-w_1)$. En (17) podemos aproximar la potencia $(3/e-1)/2$ por arriba eligiendo $u,a$ fijos cercanos a $1/e$. La banda y el margen exigido se fijan para cada ensayo.

Para (19) pongo $\ell_n=\log\log n/\log n$. Si $\liminf V_n\ge b>0$ en (18), elijo $0<c<b k/(12e\,s_\infty u)$. Una cobertura en $c_n=1/e-c\ell_n$ tendría $w_*\le ec\ell_n+O(\ell_n^2+1/\log n)=(ec+o(1))\ell_n$ por expansión de $-\log(1-ec\ell_n)$. En cualquier subsucesión con esas coberturas, (18) daría $\limsup V_n\le12e c\,s_\infty u/k<b$, contradicción. Luego $\varepsilon_n\le c_n$ eventualmente y al tomar el supremo de esos $c$ se obtiene (19)
$$
\limsup_n\frac{\varepsilon_n-1/e}{\ell_n}\le-\frac{bk}{12e\,s_\infty u}.
$$
En sentido inverso, la existencia de coberturas en cortes $1/e+O(1/\log n)$ a lo largo de una sucesión implica $w_*=O(1/\log n)$ y $V_n=o(1)$ en ella.

El obstáculo numérico de §7.1 es real. Incluso ampliando la banda hasta $0{,}36\le u<v<1/2$, todo vértice satisface $w_B\le(\log^2(25/18)+o(1))/2<0{,}0541$ eventualmente. Para obtener $\limsup\varepsilon_n\le0{,}36$ mediante la sola aproximación multiplicativa de (8), haría falta una cota inferior del mínimo devuelto de al menos $5(\log(25/9)-1)>0{,}108$ en el límite. El segundo orden de (19) tampoco es una mejora de constante fija. No se prueba una cota positiva sobre los mínimos, el límite cero ni el orden de magnitud pedido por el 688.

Para §7.3, si $V_n\to0$ sobre una subsucesión, los perfiles que realizan (10) en palabras minimizantes cumplen $w_B\to0$ y $\|\Psi-g_B\|\to0$ por la identidad de §4 de esta revisión. Por (1), $\|\Psi\|=s+o(1)$ y $E\Psi=o(1)$ por Cauchy. Volver a (10) fuerza la suma de máximos $s^2+o(1)$. El criterio propuesto es suficiente si la separación de norma o de puntuación tiene un margen fijo uniforme para esas palabras. Ese margen sigue abierto.

## 6. Observación adicional del revisor

Esta variante queda aparte de las afirmaciones del autor y pendiente de otra revisión. En (13) y (14) propongo sustituir 16 por 6 sin cambiar $X$.

Para cada vértice $C$ de las clases de $A$ y cada $q\in P$, $g_C$ está acotado punto a punto por el grado de las clases de $C$ en $A\setminus\{q\}$. En efecto, quitar una etiqueta resta a lo sumo uno donde $C>0$. Por el resto chino y la combinación convexa, para todo residuo $z$ y aun en una palabra equivocada,
$$
 \langle\Psi,X_{q,z}\rangle
 \le r\sum_{p\in A\setminus\{q\}}\left(\frac1{pq}+\frac1n\right)
 \le \frac{s}{q}+\frac{r|A|}{n}.
$$
Si la palabra sirve a $D$, polarizar con (9) da
$$
 2\langle\Psi,D\rangle\ge2\langle\Psi,g\rangle
 \ge 2s^2-11X-R-w .
$$
Al restar la cota superior de las clases elegidas en $P\setminus T$ obtenemos
$$
 2\langle\Psi,D_T\rangle\ge 2s\,s_T-11X-R-w-2r|A||P\setminus T|/n
 \ge 2s\,s_T-12X ,
$$
ya que $w+(1+2r)R\le X$. Aplicado al conjunto de fallos da masa $\le6X/(s\theta)$. La estimación no mejora el exponente ni responde al problema de la pérdida mínima.

## 7. Verificación reproducible y relevo

Trabajé con Python 3.12.14, sin importar el programa revisado desde [mi control](control.py), SHA-256 `7d120423cf119d3713bb56e5e628c430a53b590ac8e37d70f58c8571809ea0a8`. Revisé de nuevo la referencia local. Al inicio `main` coincidía con la copia. En `41c575209f11f49026f1951138caa4ab285b8aa3`, versiones 36/6/58, se habían incorporado B-188 y B-193 sin cambio en las fuentes de §1 ni en la reserva B-190. No había remoto.

### Resultados del autor y antecedentes

* B-190 da `CONTROL_OK` y código 0, con SHA-256 de la salida `f228e7ee729f7bc03cf3fc5c99d7c634f5c31d969ff914f02a360b4a6fca0b40`, igual al recibo. El fallo provocado cambia el desplazamiento a 1 y vulnera la comparación con $D_A$ del argumento nuevo. Da `VIOLATION` y código 10. En ambos casos se repite con `-O`. En las ocho ejecuciones del ascenso hay de 2 a 5 pasos. El programa comprueba mezclas y puntuaciones, sin implementar la selección final del mejor vértice entre todos los registrados. El ejemplo $n=313$ usa $7^3>313$ y $17^2<313$ pero $7<313^{1/e}$. Sirve para las hipótesis finitas, fuera de la banda asintótica declarada. Las proporciones exactas de la ley en las dos listas dan las medias esperadas y no prueban concentración para el $m$ prescrito.
* [B-52, control](../../packets/global/verificar.py), SHA-256 `32dd9ffa59c2b4e0b34cdaa94a8f30d34504c960e52f7e9f30d53f60307fbbfa`, reproduce `CONTROL_OK`. Su `--self-test` termina en 0 tras comprobar los errores intencionados de sus procesos hijos, entre ellos `logaritmica_cota_inferior` con código 10.
* [B-102, control](../../packets/distancia/verificar.py), SHA-256 `c37caa971a742afcbeccdb7b044b5c145f87c4f3d52c9755dc39cdda9c07c125`, reproduce 7.371 familias, 144 grupos y el fallo de distancia $6/35>3/35$ con código 10. Se repitieron ambos programas con y sin optimización.

### Control independiente

En $n=512$, $u=3/8$, $v=49/100$ se obtienen exactamente $P=(11,13,17,19)$ y $L=100$. El control calcula $m$ por cuadrados, redondea las frecuencias con dos órdenes de reparto del resto y comprime las repeticiones por multiplicidades enteras. Verifica por separado la esperanza ponderada de las parejas, las cotas de filas y las consultas empíricas. Con $A=(11,13,17)$, centro 1 y $\delta=1/5000$, hay $1\,982\,523\,644\,248$ entradas por lista. Para esta palabra se comparan los máximos por primo con las 46.189 elecciones enteras, contando la unión mediante bits. En ese tamaño $w_*=10/512$. Se recorren también las 19 extensiones del prefijo de tres primos y las 323 del de dos con centro cero. En los casos pequeños se revisan todos los subconjuntos de etiquetas de cada perfil ensayado para (13). Se incluyen los menús vacíos, varias clases por primo, masa total por encima de 2, subfamilias, relleno, una palabra diagonal que viola (4), el ejemplo de anclas ajenas del §3, un solo primo de entrenamiento y toda la banda con $\delta=L^{-4}$. En $n=16384$ con tres primos de entrenamiento se tiene $r>2$. En la variante del §6 se comprueba la cota superior para cada clase, además de (13) y (14) con la constante 6. Los umbrales de §5 se acotan con series racionales de resto geométrico.

Un sondeo de ascenso fijo agotó mi límite exploratorio de mil pasos. Para verificar la causa, en el caso $n=512$, $A=(11,13,17)$, centro 1, $\delta=15621/4000000$, cada coordenada $q$ ve al menos tres residuos distintos no nulos, todos con idéntico peso $h_q$ tras incluir $1/n$. Llamo $S=\sum_q h_q$ y $Z_j=1-(1-\lambda)^j$ a la masa ya enviada en cada coordenada a esos residuos tras $j$ pasos fijos. Cada dirección elegida apunta a un residuo activo de masa mínima. Esta masa es a lo sumo $Z_j/3$, y sobre los activos $Z_j/3\le\sum_z z/(2+z)\le Z_j/2$ si $z$ recorre sus masas. La brecha está entre
$$
 S\left(\frac1{2+Z_j/3}-\frac{Z_j}2\right)
 \quad\text{y}\quad S\left(\frac12-\frac{Z_j}3\right).
$$
Con $Z_j\le j\lambda$ hasta $j=1000$ la primera cota supera $\delta$. Con $Z_j\ge j\lambda/(1+j\lambda)$ en $j=5000$ la segunda queda por debajo de $\delta$. El control certifica esos extremos sin desarrollar los denominadores de miles de iteraciones y reproduce una sola actualización acelerada. La parada temprana de aquel sondeo era una limitación del ensayo. La prueba general de coste sigue siendo la de §3.

La salida ordinaria es `CONTROL_OK perfiles 46189 mínimo 5/256 extensiones 19 323 m 1982523644248`, código 0. Al cambiar únicamente la ley de extracción a la uniforme manteniendo los pesos, en $x=1$ la esperanza pasa de 6 a $334568302/53187849$. La salida es `VIOLATION: esperanza de F 1 334568302/53187849 6`, código 10. Ambos resultados se repiten con `-O`.

### Comandos desde la raíz de la copia

```sh
git status --short
git remote -v
git rev-parse HEAD main
sha256sum research/packets/recuperacion/* research/reviews/puntuacion/*
f=research/reviews/puntuacion/control.py
g=research/packets/recuperacion/verificar.py
for script in "$f" "$g" research/packets/distancia/verificar.py research/packets/global/verificar.py
do
  python3 -B "$script"
  python3 -B "$script" --self-test
  python3 -B -O "$script"
  python3 -B -O "$script" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$f" "$g"
python3 -B tools/verification/packet_gate.py check-receipt --script "$g" --receipt research/packets/recuperacion/gate0_receipt.json
git diff --check
git diff --no-index --check /dev/null "$f"
git diff --no-index --check /dev/null research/reviews/puntuacion/informe.md
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
```

El control estático y el del recibo dieron cero errores y cero avisos. No hubo incidencias de espacios en los cambios ni en los dos ficheros nuevos. El control local dio 1.831 archivos, 344 módulos, 178 lemas y objetivos, 52 investigaciones y 5 reservas. Los ensayos no sustituyen las demostraciones ni cubren todas las palabras. No se modificó ni se ejecutó Lean. La entrega es una revisión matemática escrita con un control finito independiente.

**Siguiente ensayo.** En el criterio de §7.3 del autor, separar la suma de máximos de (10) entre el prefijo y $P\setminus A$. Para palabras con $V_n=o(1)$ en banda fija, comprobar si la restricción de que $\Psi$ venga solo del ascenso sobre $A$ fuerza un déficit fijo en la segunda suma respecto a $s(s-t)$. La cota por clase del §6 limita el superávit del prefijo a $r|A|^2/n=o(1)$ en este régimen. La dificultad pendiente es un límite uniforme sobre las palabras con media pequeña y norma próxima a $s$.
