# B-345 · Revisión independiente de la predicción por muestras de primos

**Dictamen favorable a (1)–(17) como prueba escrita en su dominio.** Leí la demostración completa y su verificador. Los dos bloques independientes de cada ronda bastan incluso cuando un solo encuentro concentra muchas parejas. El presupuesto de uno vale para las listas completas. La conclusión sobre la pérdida conjunta requiere recortarlas, y la tercera salida admite un umbral externo. La mejora estricta de $1/e$ sigue supeditada a (17) o a otra obstrucción. Quedan abiertas las dos preguntas del #688.

**Reserva sobre la novedad.** El pago acotado, el aprendizaje del conjunto $H$ mediante actualizaciones multiplicativas y el orden exacto de llenado ofrecen otra construcción. La predicción desde un prefijo con pocas etiquetas ya era posible en [B-190](../../packets/recuperacion/informe.md). En el anexo A explico cómo adaptar sus estimaciones finitas incluso al presupuesto exacto y a la ley de entrada de B-345. [B-197](../../packets/penalizacion/informe.md) conserva una garantía lineal con constante explícita cuando se entrena en toda la banda. No trasladaría esa constante a B-345 ni consideraría la potencia de (1) una nueva barrera.

## 1. Fuente y plan de contraste

Codex, revisión matemática independiente de `lectura_muestra345`, lote 241, 28 de diciembre de 2026 UTC. Productor `semilla_global`, lote 239. Rama `r20/lectura_muestra345`, reserva `597afb4a427e08c9074152b6bedba84b69ef7c1b`, copia `9f85575f8720bd3a06f3f1f853bbe0f8c945d0af`, versiones 143/15/302, sin remoto. La clave de la reserva y del relevo de autor es `6e9eed1923ca751e084aeea47b645c1faa716b7155fb7ba42261c61d1032bdb7`. Cotejé la fuente `6eea4f03eec233301fd854301c45d6523a31ea78` con mi copia y con las nueve huellas de antecedentes y las dos de entrega. Coinciden. Los números de fórmulas sin otra indicación remiten al informe de autor.

Al comparar con `main` en `40e21bee33a6453cee5306a6e8448115c6f4b87c` (143/15/305), los cambios afectan al catálogo, al control conjunto y a B-346. Las fuentes matemáticas de esta revisión permanecen idénticas. Consulté allí el planteamiento y el §6 de la nueva entrega `etiquetas_previas`. También considera un prefijo de entrenamiento y distingue la lectura literal de un perfil previo de la representación sobre etiquetas comunes. B-345 solo precisa la primera. En la referencia posterior `61b4d0abdf10fa42443f23d8ae4edd462df26415` (143/15/306) cotejé de nuevo las once huellas y el comienzo de B-344 §§1–2. La actualización allí se refiere a dos lados y enfrenta cada clase con una muestra del lado contrario, en un intervalo donde ya las parejas tienen a lo sumo un cruce. No dictamino sobre B-344 o B-346 ni los uso como premisas.

| Fuente | SHA-256 |
|---|---|
| [B-345, informe](../../packets/semilla_global/informe.md) | `38e0da39773461a4211e630dbd5eca7643c7b69d8d22198a8076680c8f072d02` |
| [B-345, programa](../../packets/semilla_global/verificar.py) | `c3da34bf5cd25568d76f33c07ba622de6e6d8c1dabc8c04bdbdaff632478713b` |
| [B-196, informe](../../packets/choque_entre_bandas/informe.md) | `76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59` |
| [Revisión de B-196](../choque/informe.md) | `08e086997a758272e7f88f880a99e0f2fc4bddbc32a5c08715cf11c75bc4ec2c` |
| [B-190, informe](../../packets/recuperacion/informe.md) | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |
| [Revisión de B-190](../puntuacion/informe.md) | `4071ee622e6eafa637e47b713f0dbc628e194d59fe828a4bd59073c56182830d` |
| [B-197, informe](../../packets/penalizacion/informe.md) | `40e289824d774c18b8393d0caf386fe15dc535fe3f1cf02456d581c67f4aa71b` |
| [Revisión de B-197](../penalizacion/dictamen.md) y [aclaración](../penalizacion/precision.md) | `a1ffc694d86722d4383eed34436ec5592ca059ea686475b5859ad53b0a87345e` y `f37bd34a2e82dbd997487dea1dc15785a21b6da0fd97bcea73a70a37822d196c` |

Mi primer ensayo fue buscar simultáneamente $B_*>1$ y $\mathbb E(A/K)<1$. Esto separa truncar cada realización de truncar la esperanza. Después forcé dos grados altos distintos en una clase, una terna baja, etiquetas repetidas y listas muy desiguales cuya diagonal no se puede descartar. El criterio de cierre era justificar cada cota uniforme o localizar el primer fallo y conservar la parte válida. Las construcciones adversas del §7 refutan simplificaciones tentadoras.

## 2. Hipótesis y entradas aritméticas

En $I=\{1,\ldots,n\}$, $E$ promedia los sitios y $\mathbb E$ las extracciones. Fijos $1/e<u<v<1/2$, sean $L=\lceil\log_2 n\rceil$, $\gamma=(3v-1)/2$ y sean $\mathcal P,\mathcal Q,\mathcal Q_0$ los primos **estrictamente** mayores que $n^u$ y a lo sumo $n^v,\sqrt n/L,\sqrt n$, respectivamente. Para todo $n$ suficientemente grande son anidados. Fijada una clase $z_q$ por primo de $\mathcal Q_0$, sean $D,Z,Z_0$ los grados respectivos y $s,\sigma$ las dos primeras masas recíprocas. Uso $X_{q,b}$ para una clase, $X_q=X_{q,z_q}$, $g_V=(V-1)_+$, $w=E g_{Z_0}$ y $\mu=D(D-1)$. Todas las pérdidas de esta revisión se dividen por $n$.

Rehice la entrada de masa sin necesitar constantes explícitas. Cada potencia $p^i\in(m,2m]$ aporta al menos un $\log p$ a $\log\binom{2m}m$, por la fórmula de los pisos, y las contribuciones de las demás potencias son no negativas. La suma diádica usando $\binom{2m}m\le4^m$ da $\sum_{p^i\le y}\log p=O(y)$, de donde $\pi(y)=O(y/\log y)$ separando en $\sqrt y$. En la factorización de $\lfloor y\rfloor!$ quitar los pisos cuesta $O(y)$. La integral de $\log t$ y la convergencia de $\sum_{j\ge2}\log j/(j(j-1))$ para las potencias superiores dejan
$$
 \sum_{p\le y}\frac{\log p}{p}=\log y+O(1).
$$
Por partes contra $1/\log t$ en $(X,Y]$, las dos fronteras del error y su integral cuestan $O(1/\log X)$ en total. Esto da $\log(\log Y/\log X)$ como principal, uniformemente en $Y\ge X\ge2$, de acuerdo con [B-244](../../packets/suma_prima/alcance.md) y [B-245](../../packets/abel_primos/alcance.md). Así $s\to\log(v/u)>0$, $\sigma\to\log(1/(2u))<1$, y el extremo retirado pesa $O(\log L/L)$. Las incidencias medias en él cuestan a lo sumo esa masa y $n^{-1/2}$ más.

Para una o dos etiquetas distintas el resto chino da una única clase módulo el producto, con error $\le1/n$ en media. Tres etiquetas distintas de $\mathcal P$ aciertan juntas como máximo una vez porque $3u>1$. Quedan $E\mu\le s^2+n^{2v-1}\le2$, $E Z^2\le\sigma+\#\mathcal Q/n+\sigma^2+L^{-2}\le4$ y $w\le E Z_0\le 2$. Rigen para clases arbitrarias.

También verifiqué el enlace con B-196 §§1–3.2. Para bandas disjuntas $A,T$, sea $U_B=1_{D_B>0}$ y $g_B=D_B-U_B$. En su notación $F=D_T-(1-U_A)U_T$ satisface $Fg_A=D_Tg_A$ y $F^2-g_T^2=U_A(2D_T-U_T)$. Usar $g_B^2+g_B=D_B(D_B-1)$ da la igualdad de §1.1 de B-345 con $M=EU_A D_T$ y $h=EU_AU_T$. El error firmado del resto chino tiende a cero para masas fijas positivas bajo la raíz, incluso con extremo $\sqrt n$ por $\pi(\sqrt n)^2/n=o(1)$. Una lista de $k_q$ clases distintas resta del principal cuadrático todo el término $(k_q/q)^2$ de cada primo. Para B-345 se vuelve a contar directamente en el §5, sin invocar las fases de B-196 ni requerir su hipótesis de masa mínima de (10a).

## 3. Dos muestras por ronda y desigualdades (2)–(6)

La ley de cada extracción es $1/(sp)$, con reposición, leyendo siempre la clase fijada. Para cada $2\le j\le L$ son $R=jL$ rondas con $m=\lceil n^\gamma\rceil$ entradas por lado y $K=j^2$. Condiciono solo en las rondas anteriores de esa ejecución. Entonces los pesos normalizados $h_{q,b}$ y $Y=\sum h_{q,b}X_{q,b}$ ya están fijados. La ley de las dos nuevas listas es producto. Los pesos iniciales son uno por clase de cada $q\in\mathcal P$. Cada pareja de índices $i,l$ usa los primos $p_i,r_l$ y sus clases registradas. El incremento de (2) es
$$
 A_{q,b}=\frac{s^2q}{m^2}\sum_{\substack{i,l\\p_i,r_l,q\ {\rm distintos}}}
          p_i r_l E[1_{Y<j}X_{q,b}X_{p_i}X_{r_l}],\qquad
 G_{q,b}=\min(1,A_{q,b}/K).
$$
Se excluyen coincidencias de primos dentro de cada terna, manteniendo las repeticiones de términos entre celdas.

En $\mathcal E=\{Y<j,\ D\ge K+2\}$, para una clase verdadera de $q$, la pareja ordenada $p,r$ de otras etiquetas se pondera en la prueba por
$$
 B(p,r)=s^2qpr E[X_qX_pX_r 1_{\mathcal E}/(D-2)] .
$$
Vale cero al coincidir etiquetas y el cociente se anula fuera de $\mathcal E$. La media $B_*$ sobre las $m^2$ celdas es $\le A_{q,z_q}/K$ pues $D-2\ge K$ en el soporte. Esta comparación deja libre al algoritmo de calcular $D$. En una intersección con $X_q$ se cuentan $(D-1)(D-2)$ parejas. Al fijar además $p\ne q$ quedan exactamente $D-2$ elecciones de $r$. Cancelando las probabilidades salen
$$
 \alpha=\mathbb E B=qE[X_q1_{\mathcal E}(D-1)],\qquad
 b(p)=\mathbb E_r B(p,r)=sqp E[X_qX_p1_{\mathcal E}]\le s(1+pq/n)\le2
$$
para $p\ne q$, con $b(q)=0$. También $\alpha\le2$. La unicidad de la terna da $B\le n^{3v-1}/K\le m^2/K$.

El recuento exacto por una celda fijada es
$$
 m^2\mathbb E B_*^2
  =\mathbb E B^2+2(m-1)\mathbb E_p b(p)^2+(m-1)^2\alpha^2.
$$
Los índices en lados diferentes representan extracciones independientes aun si en una realización aparece el mismo primo. La coincidencia de **valores** solo interviene dentro de la función $B$. Coincidir en un **índice** deja un cuadrado de media condicional. Con $\mathbb E b^2\le2\alpha$ y $\mathbb E B^2\le m^2\alpha/K$ resulta (4), inclusive si $m=1$. No basta comparar $G$ con $B_*$ sin tope. Sí se tiene
$$
 G_{q,z_q}\ \ge\ \min(1,B_*)\ \ge\ B_* /(1+B_*).
$$
Cauchy aplicado a las raíces de $B_* /(1+B_*)$ y $B_*(1+B_*)$ da $\alpha^2\le\mathbb E G_{q,z_q}\cdot 8\alpha$. Si $\alpha=0$ basta positividad. La suma de $\alpha/q$ es $E1_{\mathcal E}\mu$, como exige (5).

Para una clase candidata arbitraria se quita el tope **por arriba**. La media de $A_{q,b}$ es $qE[1_{Y<j}X_{q,b}(D-X_q)(D-X_q-1)]$. Se retira la clase verdadera de la etiqueta, aun cuando $b\ne z_q$. El factorial restante es no negativo y $\le\mu$. Multiplicar por $h_{q,b}/(qK)$ y sumar da (6) porque $Y<j$ sobre el soporte y $E\mu\le2$.

En cada trayectoria la suma de pesos del primo se multiplica por $1+\sum_b h_{q,b}G_{q,b}$ y la clase verdadera por $1+G_{q,z_q}$. La primera empieza en $q$ y domina siempre a la segunda, que empieza en uno. Aplicar $x/2\le\log(1+x)\le x$ a los incrementos en $[0,1]$ y sumar con peso $1/q$ deja coste inicial $\le s\log n\le L$. Por (5)–(6), la media temporal de $\mathbb E E1_{\mathcal E_t}\mu$ es a lo sumo $16(L/R+2/j)=48/j$.

El conjunto $H_j=\{R^{-1}\sum_{t=1}^R Y_t\ge j/2\}$ usa los $Y_t$ **anteriores** a cada pago. Su densidad es $\le4/j$ por $EY_t\le2$. Fuera de él, se alcanza $j$ en menos de la mitad de las rondas. Para $D\ge K+2$ pagamos así $\le96/j$ en esperanza. Para $D\le K+1$ vale $\mu\le(K+1)g_{Z_0}$, también en grados cero y uno. Esto da (3) con el coeficiente y el sumando declarados.

## 4. Validación, coste de las consultas y (1), (7)–(9)

Los primeros $2mL^2$ pares bastan para todos los $j$ porque cada ejecución vuelve a empezar y usa solo su prefijo. La prueba de cada una nunca condiciona en las demás. Se reservan luego $2L^4$ pares para validar y otros $L^4$ para puntuar. Son $2mL^2+3L^4$ en total, lo que prueba (1).

Una vez dados todos los $H_j$, para una pareja nueva $p,r$ el valor $s^2pr1_{p\ne r}E[1_{H_j^c}X_pX_r]$ está en $[0,2]$ y tiene esperanza $\ell_j=E1_{H_j^c}\mu$. Las medias de $L^4$ parejas tienen varianza $\le4/L^4$. El cuadrado del máximo de los errores no excede la suma de cuadrados, por lo que la esperanza del máximo es $\le2L^{-3/2}$. La misma validación puede utilizarse para todas las escalas.

La escala elegida minimiza $\widehat\ell_j+1/j$. Su valor con $\ell_j$ verdadero excede al de cualquier competidor en a lo sumo dos veces ese error máximo. Para el conjunto elegido $H$, escribo $\ell=E1_{H^c}\mu$, $\delta=E1_H$. Se tiene $\ell+\delta\le4(\ell+1/j)$. Si $w>0$ comparo con $j_0=\min(L,\max(2,\lceil w^{-1/3}\rceil))$. Entonces $j_0^2 w=O(w^{1/3})$ por $w\le2$, y $1/j_0\le w^{1/3}+1/L$. Si $w=0$ tomo $L$. Usar (3) con el comparador fijo da (7), $\mathbb E(\ell+\delta)=O(a)$ con $a=w^{1/3}+1/L$.

Sea $D^{(q)}=D-1_{q\in\mathcal P}X_q$. El redondeo en $qE X_{q,b}D^{(q)}$ cuesta $\le q\#\mathcal P/n$ y omitir el mismo primo cuesta $\le n^{-u}$, de donde el error $\xi=n^{-u}+n^{v-1/2}$ respecto a $s$. Para el nuevo bloque independiente de $L^4$ pares, una observación es $spq\,1_{p\ne q}E[1_H X_{q,b}X_p]$. Está en $[0,2]$ por el recuento en dos primos. Su media condicional al fijar $H$ es $B_{q,b}=qE[X_{q,b}1_H D^{(q)}]$, al cancelar $sp$ con la probabilidad. Escribo $\widehat B_{q,b}$ para la media del bloque y $e_*$ para el máximo error absoluto. Para una variable de ese rango, la varianza bajo cualquier inclinación exponencial no excede $E_{\rm incl}(V-1)^2\le1$. Integrando dos veces la segunda derivada de la función generadora logarítmica centrada se obtiene la mayoración $t^2/2$. Markov con $t=\pm1/L$ para las sumas da probabilidad $\le2e^{-L^2/2}$ por consulta. Hay $\sum_{\mathcal Q}q\le n$ consultas. Así (8) y $0\le e_*\le2$ dan $\mathbb E e_*=O(1/L)$. La simultaneidad permite elegir los residuos después.

El déficit $\Delta=\sum_{q\in\mathcal Q}(s-\widehat B_{q,z_q})_+/q$ requiere identificar las columnas verdaderas y se usa **solo en el análisis**. Su coste por discrepancias es $\le\sigma(\xi+e_*)$. Al calcular lo que las consultas pierden fuera de $H$, la contribución de $\mathcal P$ es $\ell$ porque allí se descuenta cada etiqueta propia. Sumando la de $\mathcal Q\setminus\mathcal P$ se obtiene
$$
 \ell+J,\qquad J=E1_{H^c}D(Z-D).
$$
El término de $1_{D>0}$ en $D$ cuesta $\le w$ por $1_{D>0}(Z-D)\le g_{Z_0}$. El de $g_D$ cuesta $\le2\sqrt\ell$ por $g_D^2\le\mu$ y $\|Z-D\|_2\le2$. Sale (9) y, por Cauchy en la ley de los datos, $\mathbb E\Delta\ll_{u,v}\sqrt a$.

## 5. Familias elegidas después de observar los datos

Sea $\mathcal B$ cualquier familia de clases **distintas** en $\mathcal Q$, con $k_q$ en el primo $q$, grado $V$, masa $b_0=\sum k_q/q\le2$ y $d_0=\sum(k_q/q)^2$. El número de clases es $\le b_0\sqrt n/L$. La diagonal por primo se retira antes de sumar los errores de redondeo. Así
$$
 |EV-b_0|\le b_0/(\sqrt nL),\qquad
 |E[V(V-1)]-b_0^2+d_0|\le b_0^2/L^2 .
$$
Esto justifica (10) aunque casi toda la masa esté en un solo primo. Con el extremo $\sqrt n$ y multiplicidades libres el mismo método solo controla el último error por $O(1)$.

Pongo $X=1_H D$ y $\Delta_{\mathcal B}=\sum_{(q,b)\in\mathcal B}(s-\widehat B_{q,b})_+/q$. Como $D\le1+g_{Z_0}$ y $D^2=\mu+D$,
$$
 EX\le\delta+w,\qquad EX^2\le s^2+F,\qquad
 F=\delta+w+n^{2v-1}.
$$
Además, $D\ge D^{(q)}$ da $E[XV]\ge sb_0-\Delta_{\mathcal B}-b_0 e_*$ sin coste por eliminar una clase propia. Esto comprueba (11).

Escribiendo $\epsilon=b_0/(\sqrt n L)$, (10) da $\operatorname{Var}V\le b_0+J_0$ con $J_0=b_0^2/L^2+\epsilon(1+2b_0+\epsilon)$. Para $b_0\ge1$ Cauchy sobre las variables centradas y la tangente de la raíz en $s^2b_0$ dan
$$
 \frac s2(b_0-1)
 \le s(b_0-\sqrt{b_0})
 \le \Delta_{\mathcal B}+b_0e_*+(\delta+w)EV+
       \frac{F b_0+(s^2+F)J_0}{2s}.
$$
El $s$ del denominador está separado de cero y $n^{2v-1}=O(L^{-2})$ para la banda fija. Si $b_0<1$ la cota superior de (12) ya es automática.

Para (13), sean $c=b_0/s$, $T=E[1_H(V-cD)^2]$ y $U=E[1_{H^c}V(V-1)]$. Se tiene exactamente
$$
 T+U+d_0=E[V(V-1)]+d_0+E[1_H V]-2cE[XV]+c^2 EX^2 .
$$
La suma principal a la derecha es $b_0^2-2cb_0s+c^2s^2=0$. El error superior restante es
$$
 E[1_HV]+A,\qquad A=b_0^2/L^2+2c(\Delta_{\mathcal B}+b_0e_*)+c^2 F.
$$
Por (10), $EV^2=O(1)$, así $E[1_H V]\ll\sqrt\delta$. Fuera de $H$ se usa $g_V\le V(V-1)/2$ para el grado entero. Como $T,U,d_0$ son no negativos, se obtiene (14). En ninguna de estas cuentas se exige independencia entre la lista y la muestra.

### Preferencia, parada y recorte

* Una clase de puntuación máxima por primo de $\mathcal Q$ produce $\Delta_{\mathcal B_*}\le\Delta$ y masa $\sigma$. Aplicar (14), (7)–(9) y $\mathbb E\sqrt\delta\le\sqrt{\mathbb E\delta}$ da pérdida esperada $O_{u,v}(\sqrt a)$. La clase cero en cada primo del extremo cuesta como máximo $O(\log L/L)=O(\sqrt a)$ más.
* Las listas empiezan con las preferentes y añaden las demás por puntuación decreciente, con desempate determinista. Paran **antes del primer exceso**, de modo que pesan a lo sumo uno en toda realización. Los empates se resuelven por orden creciente de $(q,b)$ y la preferente se conserva en cabeza. Para $\tau>0$, las verdaderas de puntuación $<s-\tau$ en $\mathcal Q$ pesan a lo sumo $\Delta/\tau$. Si falta una de puntuación $\ge s-\tau$, el saldo al parar es $<n^{-u}$ y todas las añadidas superan o igualan el umbral. Al unir las omitidas altas a la lista se llega a masa $\le1+\sigma\le2$ con coste $\le\Delta+2\tau$. Por (12), la masa omitida alta es $\ll_{u,v}\Delta+\tau+e_*+\delta+w+L^{-2}+n^{-u}$. Sin ninguna omisión alta basta la primera cota. Añadiendo el extremo sale (15), y elegir $\tau=a^{1/4}$ solo en la prueba da esperanza $O_{u,v}(a^{1/4})$.
* El recorte de las no preferentes de puntuación $<s-\tau$ pierde a lo sumo otras $\Delta/\tau$ unidades de masa verdadera. Retiene la preferente en cada primo de $\mathcal Q$ y el déficit del conjunto completo restante es $\le\Delta+\tau$. Con $\tau=a^{1/4}$, (14) da pérdida conjunta esperada $O_{u,v}(a^{1/4})$. Para el límite cualitativo basta $\tau\to0$, $\sqrt a/\tau\to0$. Añadir las clases verdaderas ausentes cuesta su masa más a lo sumo $\#\mathcal Q_0/n$. La monotonía de $g_V$ da el control simultáneo de toda selección interior y Markov permite exigir los errores decrecientes juntos en probabilidad si $w=o(1)$.

Las listas completas podrían gastar el saldo en puntuaciones muy bajas. La lista por primo puede tener longitud no acotada. Las omisiones se controlan por masa recíproca y la longitud media ponderada en $\mathcal Q$ es $b_0/\sigma\le1/\sigma$. Ni la identificación de una clase única ni un enunciado por fracción de primos se siguen de aquí.

## 6. Alcance para Erdős 688 y coste

En (16) hay tres elecciones distintas. Primero se fija un perfil global minimizante en $\mathcal Q_0$, que existe por finitud. Después se sortean etiquetas $\omega$. Por último se permite minimizar sobre **todos** los residuos coherentes en las repeticiones de $\omega$. La restricción del minimizante inicial es admisible para cada palabra. Por ello, con $g(n,\omega)$ definido por el autor,
$$
 w_{\min}\le\min_\omega g(n,\omega)\le\mathbb E_\omega g(n,\omega)
 \le C_{u,v}\left(w_{\min}^{1/6}+L^{-1/2}\right).
$$
El primer paso usa que toda salida preferente es un perfil entero sobre $\mathcal Q_0$. En el último se usa la garantía probabilística únicamente para la asignación fija. Sería incorrecto sustituir el mínimo de residuos por una media sobre clases aleatorias.

Si $\Pr_\omega(g(n,\omega)\ge\delta_0)\ge\pi_0$ eventualmente como pide (17), con $\delta_0,\pi_0>0$ fijos, la esperanza es $\ge\pi_0\delta_0$, de donde $\liminf w_{\min}\ge(\pi_0\delta_0/C_{u,v})^6$. A la inversa una cota positiva de ese límite inferior da (17) con probabilidad uno al reducir el margen. Para $w_{\min}\ge d>0$ eventualmente y $c=\exp(-1-d/2)$, las clases de $\mathcal Q_0$ son parte de cada asignación del corte $c<u$. El exceso medio es $\ge d$ y las incidencias medias son $\le-\log c+O(1/\log n)$ por §2. Los huecos por sitio son uno menos las incidencias medias más el exceso, así quedan $\ge d/2-o(1)$. Por monotonía aun para un supremo no alcanzado se obtiene $\limsup\varepsilon_n\le c$. El medio margen gastado por el autor es suficiente. Como en B-190 §7.1, repetirlo para todo $\exp(-1-d)<c<1/e$ daría incluso $\limsup\varepsilon_n\le\exp(-1-d)$, pues $1+\log c+d>0$ en cada corte fijo de ese intervalo. En particular, una sucesión de casi coberturas en cortes $c_n\to1/e$ con $o(n)$ huecos exigiría $w=o(1)$ en las restricciones. En efecto la masa total es $\le-\log c_n+o(1)=1+o(1)$ uniformemente por §2 y las clases de $\mathcal Q_0$ están incluidas eventualmente. Las salidas pueden cambiar los sitios cubiertos y no hay garantía de que sirvan para sustituir clases en una cobertura dada.

La inversa de la suma de la serie de $e$ hasta grado nueve es $36288/98641<36788/100000$. Con $v=36789/100000$ resulta $\gamma=10367/200000$. Cada par admite $\le\sum_{\mathcal P}p\le n^{2v}$ posibilidades. La cuenta de palabras de (1) da logaritmo $O(n^\gamma(\log n)^3)$, sin necesidad de ignorar el coste de identificar las etiquetas. Únicamente para la comparación con los perfiles libres se usa el teorema de los números primos en la forma $\sum_{p\le y}\log p\sim y$, que deja $(1+o(1))\sqrt n$ tras quitar los primos $\le n^u$.

Con extremos racionales fijos, los cortes y techos se comparan por potencias enteras. Para parámetros reales arbitrarios se entiende que se dispone de las bandas y de las comparaciones de tamaños necesarias. El decodificador no necesita realizar el sorteo. Si $P_0=\prod_{\mathcal P}p$, cada incremento de (2) tiene denominador divisor de $n m^2 K P_0^2$, también si queda truncado a uno. Son $O(L^2)$ factores por peso, de longitud en bits polinómica en $n$, y las sumas normalizadas y las comparaciones con $j$ siguen teniendo ese tamaño. La comparación solo realimenta un indicador. El orden, las otras medias y los saldos son racionales. Para la tercera salida hay que disponer también de un umbral comparable, por ejemplo una tolerancia racional de longitud polinómica con el régimen indicado. Si se conoce $w$, la comparación con $a^{1/4}$ para un déficit positivo $d$ se hace comparando $(d^4-1/L)^3$ con $w$. No hay promesa de computar $w$ a partir de la muestra. La cota de tiempo es polinómica en $n$ por palabra, sin garantía para la enumeración conjunta o en función de $\log n$. Las constantes no son uniformes al hacer $v-u\to0$.

## 7. Ensayos adversos, reproducción y relevo

El [control independiente](control.py), SHA-256 `bbb7b08d352342cfbe805fe9b58c21a2fecb847ec8e68a2c7789da15a79a3aaf`, usa enteros y fracciones. No importa el programa de autor.

1. En $n=10000$, $u=3/8$, $v=199/400$, $m=10$, $j=2$ examino la primera etapa. Los seis primos mayores de $\mathcal P$ pasan por 1 y los ocho menores por 98. En la clase verdadera de 97 aparecen grados 6 y 9 en esos sitios y grado 3 en 8052. Así $\alpha=1261/10000$ y $\mathbb E(A/K)=3783/20000$. Comparé el segundo momento por cuatro etiquetas contra el cálculo por medias condicionales. La contribución del índice común es estrictamente mayor que la de índices disjuntos.
2. En la primera ronda hay exactamente **22 palabras ordenadas** entre $14^{20}$ con $A/K>1$ para esa clase. Un lado son diez copias de 89 y el otro diez de 83 o nueve de 83 y una de 79, en cualquiera de las orientaciones. Para localizar todas, la poda concede a cada entrada el mejor compañero posible, y después cuenta multiconjuntos, multiplicidades y probabilidades exactas. En las dos listas constantes también $B_*>1$. La mutación intercambia el tope con la esperanza y falla aunque la media bruta sea menor que uno.
3. Repetir los bloques constantes de 83 y 89 durante las 28 rondas da seis actualizaciones activas y $H_2=\{1,7388\}$. Validar sobre esos mismos bloques daría cero. La esperanza con una pareja fresca es $544/10000$. Se cotejan además las cuentas por parejas y por grado sin la etiqueta consultada, para todos los residuos. En este tamaño de prueba de las rondas no se presupone la inclusión asintótica $\mathcal P\subset\mathcal Q$.
4. En $n=(44\cdot85400)^2=14119557760000$, $u=3/8$, $v=4502/12005$ se tienen literalmente $L=44$, $\mathcal P=\{85361,85363,85369\}$ y $\mathcal Q=\mathcal P\cup\{85381\}$. Para comprobar la parte determinista posterior fijo $H=\{n-85361i:0\le i<85381\}$, sin afirmar que lo devuelva la primera etapa. Las clases verdaderas usan $i=0,100,200,500$ por orden de primo. Con un bloque coherente de $44^4$ observaciones calculo las puntuaciones empíricas y exactas de todas las clases. Basta la pérdida de la restricción a $\mathcal Q$ como cota en estas comprobaciones.
5. La parada deja longitudes $(1,19,13,85347)$, $d_0>99/100$ y dos omisiones de masa conjunta $170732/7287353947$. Al unir las omitidas se supera uno. El recorte justo por encima de la primera puntuación rechazada deja $(1,19,13,2)$, con pérdida estrictamente menor. Recalculé los histogramas de grados por intersecciones de congruencias e inversión de momentos binomiales, usando el complemento del menú denso. Quitar $d_0$ ya viola el error de (10). El control comprueba también la desigualdad del anexo A para una mezcla de dos vértices y las estimaciones del anexo B. Para el anexo C contrasta una marca artificial que contiene filas completas con el tope de un supernivel. En el caso de la marca inicial cuenta la unión exterior por inclusión y exclusión. La codificación asintótica del anexo C no se presupone en el ejemplo finito.

El programa de autor prueba identidades en $n=2500$ con $m=2$, y detecta la sustitución del momento de un índice común por el de índices disjuntos. Su comprobación de la ronda fija no promedia por sí sola el pago sobre todas las muestras. La justificación de (6) está en el argumento condicionado.

Ejecuté desde la copia con Python 3.12.14 y Git 2.56.1, para cada fichero $f$ indicado debajo, ambos modos y sus mutaciones.

~~~sh
python3 -B "$f"
python3 -B -O "$f"
python3 -B "$f" --self-test
python3 -B -O "$f" --self-test
~~~

Verifiqué los programas `research/packets/` de `semilla_global`, `recuperacion`, `penalizacion`, `choque_entre_bandas`, `traslado_unico` y `emparejadas`, cada uno en `verificar.py`, y los de `research/reviews/` de `lectura_muestra345`, `puntuacion` y `choque` en `control.py`. Todos devolvieron 0 y 10 respectivamente con salidas idénticas entre modos. Los procesos tuvieron límite de 7 segundos y 2 000 000 000 bytes. En la ejecución de los dos controles de B-345 el máximo de memoria residente registrado fue 99 812 KiB y el máximo de tiempo del nuevo control, 1,932 s. Estas son sus dos salidas.

~~~text
CONTROL_OK (22, '1261/10000', 83668255425284801560576, (6, 2, 544)) ((1, 19, 13, 85347), (1, 19, 13, 2), '170732/7287353947')
VIOLATION: truncar después de promediar ignora 22 palabras saturadas de 83668255425284801560576
~~~

También pasaron `python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_muestra345/control.py`, `git diff --check`, el cotejo de blancos en los dos ficheros nuevos y `python3 -B tools/check_public.py`. Sin ejecución de Lean ni cambios de coordinación. Los cálculos finitos discriminan pasos, no prueban los límites.

**Siguiente ensayo.** Para el índice validado $j$ y la puntuación máxima por primo defino la cantidad observable
$$
 \widehat M=\sum_{q\in\mathcal Q}\frac{(s-\max_b\widehat B_{q,b})_+}{q}.
$$
Una cota inferior fija para $\min_{\rm restos}(1/j+\widehat M)$ con probabilidad separada de cero sobre las etiquetas bastaría. En efecto el argumento de (7) da también $\mathbb E(\ell+1/j)\ll a$. Además $\widehat M\le\Delta$ sobre las restricciones de cualquier perfil fijo. Si $w_{\min}\to0$ por una subsucesión, (7)–(9) aplicadas a un minimizante darían que ese mínimo tiende a cero en probabilidad. El anexo C descarta una relajación de esta vía y precisa qué propiedad conservar para buscar una cota. Falta demostrar la cota o (17).

## Anexo A. Contraste de novedad con B-190 y B-197

Esta adaptación es del revisor y queda separada del dictamen de las fórmulas del autor. Leí completos los dos informes. Para las comparaciones de procedencia consulté también [B-52](../../packets/global/logaritmica.md), [B-166 §5.2](../../packets/poisson_minimo/informe.md) y las precisiones de los dos dictámenes. Los resultados sobre [estrellas activas de B-184](../../packets/emparejadas/alcance.md), [B-332](../../packets/reciprocidad_cruces/informe.md) y [B-334](../../packets/traslado_unico/alcance.md) con traslado y emparejamientos, y [B-340 §5](../../packets/ciclos_cubos/informe.md) con ternas dirigidas, son comparaciones de dominios. Revisé esas secciones de modo selectivo. No dependo de la validez de sus demás resultados ni de B-344. En B-334 el extremo superior $0{,}368$ se llama $b$ y la escala es $n^{0{,}052}$.

### A.1. La ley de entrada del prefijo

En [B-190 §§2–6](../../packets/recuperacion/informe.md) tomo como conjunto objetivo $\mathcal Q$ y como entrenamiento $A$ el menor prefijo de $\mathcal P$ de masa $t\ge s/2$. Es una elección previa a conocer las clases. Escribo $q_0=\max A$, $r=\sigma/t$, $R_0=|\mathcal Q|^2/n+\sum_{\mathcal Q}1/q^2$ y $\lambda=(\max\mathcal Q)^2/n$. Tenemos $r=O_{u,v}(1)$, $R_0=O(L^{-2})$ y $\lambda\le L^{-2}$. Estas son las hipótesis finitas usadas en las cuentas de B-190, aunque el extremo superior de $\mathcal Q$ varíe.

Para cualquier $\sqrt{uv}<v'<v$ fijo se tiene eventualmente $q_0\le n^{v'}$ por $\log(v'/u)>\tfrac12\log(v/u)$. Póngase $L'=\lceil10\log_2(2n)\rceil$, $\eta=L^{-4}$ y
$$
 m'=\left\lceil256\sqrt{q_0^3/n}\, L'/\eta^2\right\rceil=o(n^\gamma).
$$
De $8m'$ extracciones con la ley original sobre $\mathcal P$, retengo las primeras $2m'$ en $A$. Si faltan, devuelvo la clase cero por primo, listas unitarias en $\mathcal Q$ y vacías fuera. Como la aceptación tiene probabilidad $t/s\ge1/2$, el fallo cuesta $\le1/(2m')$ por Chebyshev. Condicionado en los indicadores de aceptación que permiten completar la muestra, las etiquetas retenidas son independientes con ley $1/(tp)$. Es importante no dar al algoritmo clases adicionales de $A$.

### A.2. Reconstrucción de las entradas de B-190

Reproduzco el argumento para comprobar la uniformidad de la adaptación. En dos listas retenidas de longitud $m'$ cada par $\iota$ de etiquetas distintas $p,h$ da $F_\iota=t^2phX_pX_h/(m')^2$. Sean $D_A=\sum_A X_p$, $g_A=g_{D_A}$, $w_A=Eg_A$, $C_A=E[D_A(D_A-1)]$, $F=\sum_\iota F_\iota$. La esperanza de $F$ es el factorial de orden dos de $D_A$ sitio a sitio. Para $EF$ y $E(F/D_A)$, con cociente nulo fuera del soporte, el rango por celda antes de promediar está en $[0,2]$. Hay a lo sumo $2(m')^3$ pares de celdas que comparten índice. Así salvo probabilidad $\le16/(m'\eta^2)$ se tiene $EF\ge C_A-\eta$ y $E(F/D_A)\le w_A+\eta$.

Para cada $q\in A,b\bmod q$ la matriz $t^2phqE[X_pX_hX_{q,b}/D_A]$, cero si hay etiquetas repetidas, tiene tope $B=q_0^3/n$ por unicidad de la terna. Las medias por fila y columna tienen tope dos al cancelar una probabilidad y usar $\sum X_h\le D_A$ para las etiquetas permitidas. Su media total es $\le qE X_{q,b}g_A$. Para variables independientes de la misma ley en $[0,M]$ y media $d$, Markov exponencial con parámetro $y/(2M(d+y))$, segundo momento $\le Md$ y $e^x\le1+x+x^2$ en $[0,1]$ da cola $\exp(-m'y^2/(4M(d+y)))$ para el exceso $y>0$ de una media. Se aplica a las medias de fila con $y=\eta$, a cada columna sobre la primera lista con $y=2+8BL'/m'$ y a la segunda lista condicionando en la primera satisfactoria, con $y=\eta$ y tope $4+8BL'/m'$. Cada fallo cuesta $\le e^{-L'}$, pues $m'\eta^2\ge16L'(4+8BL'/m')$. Hay a lo sumo $n^2(n+2)$ sucesos. De aquí sale la tercera consulta de B-190 (4) con error $2\eta$, omitiendo $q$ en ambas anclas. El fallo total, incluida la aceptación, es $o(L^{-k})$ para cada $k$ fijo, usando $q_0>n^u$.

En el ascenso de B-190 parto del vértice de ceros, maximizo por primo con preferencia por el menor residuo y registro la combinación convexa de los vértices recorridos. Se escribe $f=\sum_q f_q$ para el grado de las probabilidades del estado en $A$, $f^\iota=f-f_p-f_h$, y se usa $E\sum F_\iota\log(2+f^\iota)$. La segunda derivada a lo largo de un segmento está acotada en módulo por $2|A|^2$. Si la mejor derivada hacia un vértice supera $\eta$, el paso $\eta/(2|A|^2)$ gana al menos $\eta^2/(4|A|^2)$. El potencial es $\le2\log(2+|A|)$. Los gradientes son racionales, los denominadores del estado dividen potencias del denominador del paso y el tiempo por palabra es polinómico.

En la parada comparo con $D_A$. Ambas anclas son verdaderas, luego aportan dos sobre $F_\iota>0$. Así $E\sum F_\iota D_A/(2+f^\iota)\le EF+\eta$. Por $x+1/x\ge2$,
$$
 E\sum F_\iota f^\iota/D_A\ge C_A-2w_A-4\eta .
$$
La tercera consulta ponderada por las probabilidades del estado divididas por $q$ acota lo mismo por $E[g_A f]+2t\eta$. Sea $G$ la mezcla de excesos de los vértices cuya combinación da $f$, de modo que $0\le f-G\le1$. Resulta $E[g_A G]\ge C_A-3w_A-6\eta$. Usar $\|g_B\|_2^2+Eg_B=E[B(B-1)]$ y el error $R_0$ de las parejas en cada vértice da
$$
 \|G-g_A\|_2^2+EG\le5w_A+2R_0+12\eta .
$$

Escribo $\Psi=rG$ y $X_0=w+L^{-2}$. Para todo subconjunto $S\subset\mathcal Q$ de masa $d$, con grado $D_S$ y exceso $g_S$, el resto chino da $E[D_Sg_Z]=d\sigma+O(R_0)$, porque $D_Sg_Z=D_S(Z-1)$. Así $E[g_Sg_Z]\ge d\sigma-R_0-w$. Desarrollar el cuadrado da $\|g_S-(d/\sigma)g_Z\|_2^2\ll X_0$. Con $S=A$, la comparación anterior, la convexidad de la norma cuadrática y $r=O_{u,v}(1)$ dan en el suceso favorable
$$
 E\Psi+\|\Psi-g_Z\|_2^2\ll_{u,v}X_0,\qquad
 \sigma^2-O_{u,v}(X_0)\le\|\Psi\|_2^2\le\sigma^2(1+\lambda).
$$
La inferior se obtiene de $\|G\|^2\ge2E[g_AG]-\|g_A\|^2\ge C_A-5w_A-12\eta$. Para la superior, por pareja de primos el error $1/n$ es $\le\lambda/(pq)$.

Incluso se obtiene una marca calculable $H'=\{\Psi\ge1/2\}$ con $E1_{H'}+E[1_{(H')^c}\mu]\ll_{u,v}X_0$. En efecto la densidad es $\le2E\Psi$ y fuera de $H'$ donde $D\ge2$ se tiene $\mu\le2g_Z^2\le8(g_Z-\Psi)^2$.

### A.3. Presupuesto exacto y puntuaciones

Con la puntuación $qE[\Psi X_{q,b}]$ y objetivo $\sigma$ sea
$$
 D'_{\mathcal B}=\sum_{(q,b)\in\mathcal B}(\sigma/q-E[\Psi X_{q,b}])_+ .
$$
Por polarización $E[(\Psi-g_Z)g_Z]\ge-O_{u,v}(X_0)$. Para cualquier $S$, al sustituir $g_S$ por $(d/\sigma)g_Z$ en $E[(\Psi-g_Z)g_S]$ el error es $O_{u,v}(X_0)$ por las dos cotas cuadráticas. Luego
$$
 E[\Psi D_S]\ge E[\Psi g_S]\ge d\sigma-O_{u,v}(X_0).
$$
Tomar $S$ formado por los déficits positivos de las clases verdaderas da $D'_{\rm propias}\ll_{u,v}X_0$, como en B-190 (13). Lo mismo vale para la selección de máximos, que desconoce $w$.

Para comparar con el presupuesto rígido de B-345 conviene conservar la **suma** de los déficits en B-190 (15). Con $b_0,d_0,V$ del §5,
$$
 \sigma b_0-D'_{\mathcal B}\le E[\Psi V]
 \le E\Psi+\sigma\sqrt{1+\lambda}
       \sqrt{(1+\lambda)b_0^2-d_0-Eg_V}.
$$
Aquí se separó $1_{V>0}$ y se aplicó el resto chino al factorial de $V$, omitiendo los términos del mismo primo. Tomando parte positiva antes de elevar al cuadrado y usando $(x-y)_+^2\ge x^2-2xy$ para $x,y\ge0$, resulta
$$
 Eg_V+d_0\le 2\lambda b_0^2+
             \frac{2b_0}{\sigma}(D'_{\mathcal B}+E\Psi).
$$
Para $b_0\le2$, combinarlo con $Eg_V\ge b_0-b_0/(\sqrt nL)-1$ da $b_0\le1+O_{u,v}(D'_{\mathcal B}+X_0)$.

Ahora se puede llenar en ese orden hasta el primer exceso, exactamente como en §5. En el suceso favorable, la pérdida preferente en $\mathcal Q$ es $O_{u,v}(X_0)$. La omisión total en $\mathcal Q$ es $O_{u,v}(\sqrt{X_0})$ comparando a distancia $\sqrt{X_0}$ de $\sigma$, y el recorte a esa distancia tiene pérdida conjunta $O_{u,v}(\sqrt{X_0})$. El umbral solo es dato externo para el recorte. Para listas completas la masa queda $\le1$ incluso en palabras malas. Su pérdida y las otras cantidades estimadas están acotadas por una constante también en el fallo, por la masa y el redondeo. Incluyendo el extremo y promediando se llega a
$$
 \mathbb E w_{\rm preferente}\ll_{u,v}w+\frac{\log L}{L},\qquad
 \mathbb E(\text{masa omitida}+\text{pérdida recortada})
        \ll_{u,v}\sqrt w+\frac{\log L}{L}
$$
con $o(n^\gamma)$ entradas. En particular se recuperan las garantías de §1 del autor por otra vía. La adaptación añade a B-190 el llenado por orden y el control por déficit total. Lo que permite ahorrar potencia aquí es que $v-u$ es fijo y se acepta una subbanda con masa separada de cero. No se mejora la escala del extremo inferior que ya discute B-190 §7. No identifica palabra a palabra los algoritmos ni obtiene un margen uniforme. En B-345 se controla directamente una trayectoria con pagos acotados y $R=O(L^2)$ rondas por escala, frente a la garantía polinómica más larga del ascenso de B-190.

### A.4. Qué conserva B-197

En el [alcance de B-197](../../packets/penalizacion/alcance.md) se entrena sobre todo el conjunto objetivo. Los dos bloques de anclas se extraen de él y los cambios de una etiqueta en la derivada usan la ley producto de los residuos del estado. Su cota $w_{\rm salida}\le(39/25)w_D+4\eta+|P|(|P|-1)/n$ para alguna palabra del perfil fija el exponente en el extremo superior, $1/4$ si se llega a la raíz. Con un prefijo propio ya no se estiman los términos con anclas de fuera, que intervienen en la comparación de su derivada con el perfil verdadero. B-345 no recupera esa constante. Tampoco cubre literalmente $u=0{,}36$ ni el umbral suficiente $0{,}033776$ de B-197 en $(0{,}36,0{,}48]$. Las cuentas de muestreo y listas de B-345 usarían igualmente $1/3<u<v<1/2$ porque $3u>1$ y $\log(1/(2u))<1$. En esa aplicación, para excluir algún corte $c<0{,}36$ por capacidad se requeriría una cota sobre la pérdida mínima estrictamente mayor que $\log(25/9)-1$. La mera positividad ya no bastaría. Respeté la [aclaración de la tabla](../penalizacion/precision.md) y el recuento por el logaritmo del primorial. Las tres reducciones siguen necesitando excluir salidas de pérdida pequeña.

## Anexo B. Dos ajustes para la propia salida de B-345

Propongo por separado una mejora de tasas, sin cambiar los datos ni las decisiones de los puntos 1 y 2. Sea $A_2=\{Z\ge2\}$, $r_1=(\sigma-s)/s$, $U_1=Z-D$. Al cuadrar $U_1-r_1D$, los coeficientes $c_q$ son $1$ o $-r_1$ y $\sum c_q/q=0$. Los productos de etiquetas distintas están soportados en $A_2$. Sus principales suman $-\sum c_q^2/q^2\le0$, y la diagonal restringida se paga con $1_{A_2}Z\le2g_Z$. Así
$$
 E1_{A_2}(U_1-r_1D)^2\le
  2\max(1,r_1^2)w+(\#(\mathcal Q\setminus\mathcal P)+r_1\#\mathcal P)^2/n
  =:C_2.
$$
Esta cuenta es la del inicio de [B-334 §2](../../packets/traslado_unico/informe.md) adaptada al extremo recortado. En el término $J$ del §4, los sitios con $D=1$ cuestan $\le w$. En los de $D\ge2$ vale $D^2\le2\mu$, por lo que
$$
 J\le w+2r_1\ell+\sqrt{2\ell C_2}\ll_{u,v} w+\ell+L^{-2}.
$$
En (9) queda $\mathbb E\Delta\ll_{u,v}a$.

En (13) con $T,U,A,c$ del §5 se tiene
$$
 E[1_HV]\le c(\delta+w)+\sqrt{\delta T}
             \le B+T/2,\qquad B=c(\delta+w)+\delta/2.
$$
Así $T/2+U+d_0\le A+B$ y $Eg_V\le B+T/2+U/2$. Se deduce
$$
 Eg_V+d_0+T\le3A+4B
 \ll_{u,v}\Delta_{\mathcal B}+e_*+\delta+w+L^{-2}.
$$
La pérdida preferente esperada sobre $\mathcal Q_0$ queda $O_{u,v}(w^{1/3}+\log L/L)$. Tomando $\tau=\sqrt a$ en (15) y en el recorte externo, tanto la omisión esperada como la pérdida recortada son $O_{u,v}(\sqrt a)$. La consecuencia de (17) para esta salida tendría potencia tres en lugar de seis, con otra constante sin explicitar. Tampoco estos ajustes dan (17).

## Anexo C. Una relajación falsa del obstáculo de §7.2

El peligro es cambiar el orden de los cuantificadores al buscar una obstrucción. Incluso conservar la exigencia de que la marca se calcule antes de validar, junto a la densidad $\le4/j$ y la cota (3), permite el ejemplo siguiente **si se cambia la regla concreta que produce la marca**.

En la palabra de etiquetas hay $3L^4$ posiciones finales, las de validación y puntuación. Les asigno residuo cero y llamo $C$ a la unión de sus clases. La densidad de $C$ es $\le3L^4(n^{-u}+1/n)=o(1/L)$. Si se admite una marca que contiene $C$, toda validación empírica da cero. Sea $f_q$ la frecuencia relativa de $q$ en el bloque de puntuaciones. Para cualquier $b$, el resto chino da
$$
 \widehat B_{q,b}\ge s(1-f_q)(1-n^{v-1/2}),\qquad
 \widehat M\le s(n^{-u}+\sigma n^{v-1/2}).
$$
La segunda cota usa $\sum_q f_q/q\le n^{-u}$. Por tanto se consiguen a la vez densidad y déficit pequeños.

Para realizar esto mediante una regla previa, tomo las primeras $6L^4$ posiciones, eventualmente incluidas ya en las $2m$ de la primera ronda. Con probabilidad $1-O_{u,v}(L^8 n^{-u})$ sus etiquetas son distintas entre sí y disjuntas de las finales, por la cota $1/(s n^u)$ en una colisión. La nueva regla agrupa esas primeras posiciones en parejas $p,r$, lee $z_p+pz_r$ y si resulta ser un primo $a\in\mathcal P$ incorpora $X_{a,0}$ a todas las marcas originales $H_j$ por unión. Es una regla determinista que ignora las posiciones de validación y puntuación. La ampliación preserva (3) por inclusión. Como $EY_t<1$ eventualmente, la densidad inicial es $\le2/j$ y la adición cuesta $o(1/L)$ en toda palabra.

En el mínimo sobre residuos coherentes es lícito **elegir** esas primeras clases después de ver todas las etiquetas. Dado que $pr>n^{2u}>n^v$, cada pareja puede codificar cualquier etiqueta final. En el suceso descrito se codifican todas ellas, se les da residuo cero y se completan todas las repeticiones coherentemente. Ahora las marcas contienen $C$, la validación escoge $j=L$ y $1/j+\widehat M=o(1)$. Esta refutación afecta a la relajación del ensayo, no a (17) ni a la marca prescrita en B-345. Tampoco impugna la concentración para perfiles fijados antes del sorteo.

### Una propiedad que sí conserva la marca original

Para $p\in\mathcal P$ y cualquier clase $z$ se cumple simultáneamente
$$
 pE[X_{p,z}1_{H_j}]
 \le \frac2j\big(1+s+(\#\mathcal P+1)n^{v-1}\big).
$$
En efecto $1_{H_j}\le 2\sum_t Y_t/(jR)$. En $pE[X_{p,z}Y_t]$ la propia etiqueta cuesta a lo sumo $1+p/n$, y cada otra a lo sumo $1/q+p/n$ al sumar probabilidades. Esta cota excluye contener una fila completa cuando $j\to\infty$.

Para las posiciones finales de puntuación $p_i$ tomo $b_q$ maximizante por primo, **común a todas las posiciones**, y defino
$$
 V_i=\sum_{q\in\mathcal Q,\,q\ne p_i}X_{q,b_q},
 \qquad R_i=p_i E[X_{p_i}1_{\{V_i>0\}}].
$$
Escribiendo $\operatorname{av}_i$ para la media sobre ellas, se tiene
$$
 p_i E[X_{p_i} V_i]\le\sigma+\#\mathcal Q\,n^{v-1},\qquad
 \operatorname{av}_i p_i E[X_{p_i}1_H V_i]
   =\sum_q\frac{\widehat B_{q,b_q}}{s q}\ge\sigma-\widehat M/s .
$$
Al restar, la media de la unión exterior queda acotada por $\widehat M/s+\#\mathcal Q\,n^{v-1}$. Dentro de $H$ se aplica el tope por fila. Así
$$
 \operatorname{av}_i R_i\le
 \frac2j\big(1+s+(\#\mathcal P+1)n^{v-1}\big)+\widehat M/s+\#\mathcal Q\,n^{v-1}.
$$
Cada fila tiene $M_i=n/p_i+O(1)$ sitios $x_i+p_i k$ y las clases satisfacen $x_i+p_i k\equiv b_q\bmod q$. Para los exponentes concretos de §6, todos los primos en $(M_i^{2/3},M_i^{3/4}]$ están en $\mathcal Q\setminus\mathcal P$ eventualmente, pues $2(1-v)/3>v$ y $3(1-u)/4<1/2$. Es un intervalo de masa recíproca separada de cero en cada fila. Un ensayo más restrictivo sería excluir uniones simultáneamente pequeñas para estos residuos ligados, utilizando el supernivel real. Para las clases originales la necesidad de uniones pequeñas ya se deduce directamente de $\mathbb E_\omega\operatorname{av}_iR_i\le E[D1_{\{Z\ge2\}}]/s\le2w/s$ al poner $b_q=z_q$ en vez de las maximizantes. La cuenta de filas sola no da una cota inferior.

Los anexos A, B y C son propuestas del revisor, pendientes de contraste independiente.
