# Dictamen B-200 · Revisión independiente de `research/packets/sustitucion/informe.md`

## 0. Encargo, fuentes y cobertura de la lectura

Reviso como agente distinto del autor la copia `4a409500e837fcc5f38c8d3289d6d6a132f25c94` sobre base `76df0dda…`, versiones 42/6/72. **Discrepancia de encabezado:** el informe declara base `3720ddad…`, copia `6c21a4af…` y versiones 40/6/69. El cotejo de huellas y versiones corresponde al orquestador; yo acepto como dadas las SHA-256 citadas y no puedo calcularlas (no ejecuto nada).

Leí íntegramente: el informe B-200, `verificar.py` de B-200 y su recibo, B-180 (informe, alcance, `verificar.py`), el alcance de B-190, el alcance y el `verificar.py` de B-197, el obstáculo actual, AGENTS, autoresearch y el procedimiento. **No** tuve acceso a `penalizacion/informe.md` (de donde se cita la «cota de capacidad»), a `recuperacion/informe.md`, a los dictámenes previos, a STATE ni al catálogo: la cota de capacidad la verifiqué solo contra el enunciado equivalente del obstáculo actual. Ventaja relevante: **B-200 no depende lógicamente de B-180**; su estimador es otro (cola binomial truncada frente a la función entera $h_A$) y se demuestra de cero, de modo que la laguna de cobertura no afecta al núcleo.

## 1. Veredicto

**Acepto §§1–7 como demostración correcta**, reconstruida paso a paso, y acepto §8.2. **Acepto §8.1 con una precisión obligatoria**: el paso de $\liminf R_n\ge\rho$ a $\limsup\varepsilon_n\le e^{-1-\rho}$ supone tácitamente que toda cobertura con corte $c$ asigna clase a **todos** los primos de la franja; con familias que omiten primos el argumento necesita un renglón adicional que doy en §5 y que sí cierra el hueco. No hallé contraejemplo ni paso inválido en el resto. El informe delimita correctamente lo que **no** prueba.

## 2. Ley de los coeficientes del estimador (§2)

Reconstruido y correcto.

- $W_0=1$ y $W_j=0$ para $j>k$ son inmediatos.
- $|W_j|\le\mathbb E(r/\theta)^Z$ exige $r/\theta\ge1$, que se cumple por $\theta<1/2$; entonces $(r/\theta)^j\mathbb P(Z\ge j)=\sum_{m\ge j}\mathbb P(Z=m)(r/\theta)^j\le\mathbb E(r/\theta)^Z$. La función generatriz da $(1-t+tr/\theta)^k=(r^2+(2-\theta)r)^k\le3^k$. Con $k\le\kappa L/32$, $3^k\le n^{\kappa\log_23/32}=n^{0{,}0495\kappa}<n^{\kappa/16}$: el margen es real, no ajustado.
- $q_d=r^d\,\mathbb E\sum_{j\le Z}(-1)^j\binom dj=r^d\mathbb E(-1)^Z\binom{d-1}{Z}$: verifiqué la cancelación $\binom dj\theta^jr^{d-j}(-r/\theta)^j=(-1)^j\binom dj r^d$ y la suma parcial alternada.
- La generatriz: $\sum_{m\ge Z}\binom mZ y^m=y^Z/(1-y)^{Z+1}$ da $\frac r{1-rz}\mathbb E\big(\tfrac{-rz}{1-rz}\big)^Z=\frac r{1-rz}\big(1-\tfrac t{1-rz}\big)^k$, y con $t=1-r^2$ el paréntesis es $r(r-z)/(1-rz)$: coincide exactamente con la forma anunciada $r^{k+1}(r-z)^k/(1-rz)^{k+1}$. El factor de Blaschke tiene módulo uno en $|z|=1$ y $|1-rz|\ge\theta$, luego Cauchy da $|q_d|\le r^{k+1}/\theta$.
- $r^k\le e^{-\theta k}=e^{-8\ell}\le L^{-8/\ln2}=L^{-11{,}5}$ y $1/\theta=k/(8\ell)\le L$, luego $|q_d|\le L^{-10{,}5}\le L^{-6}$, con holgura. El sesgo normalizado $p\,|\mathbb E\widehat A-A|\le2L^{-6}$ usa $pEX_{p,z}\le1+p/n\le2$, correcto.

## 3. Concentración de las consultas (§3)

Correcta, con dos observaciones de redacción.

- Separación de grado alto: si $d>L^3$ el integrando de $A$ es nulo, y $\mu=\theta d>\theta L^3=8\ell L^3/k\ge8\ell L^2\gg k$. La cola inferior por Markov sobre $2^{-K}$ da $e^{-\mu(1-\ln2)/2}=e^{-0{,}153\mu}\le e^{-\mu/8}$: la constante anunciada es válida.
- **Precisión (defecto menor):** el texto une sobre los $n$ puntos pero el suceso depende también de $p$ al quitar la etiqueta propia. Se repara sin coste controlando $D^a_S(x)>k+1$, que implica $D^a_{S\setminus p}(x)>k$ para todo $p$ simultáneamente; la unión sigue siendo sobre $n$ puntos.
- Diferencias acotadas: $c_q\le2B(1/q+p/n)$ por el resto chino es correcto; $\max c_q\le4Bn^{-\kappa}$ usa $q\ge n^\kappa$ y $p\le n^{1-\kappa}$; $\sum c_q\le4BL^3$ usa $\sum_q X_{q,a_q}=d\le L^3$ en la parte truncada. Con incrementos en intervalos de longitud $c_q$ y momento exponencial $e^{y^2c_q^2/8}$, la tolerancia $1/(2L^2)$ da exactamente $2\exp(-2t^2/\sum c_q^2)=2\exp(-n^{\kappa}/(32B^2L^7))$, y $B^2\le n^{\kappa/8}$ deja $n^{7\kappa/8}$ en el exponente: la unión sobre $\le n^2$ consultas es holgada. El sesgo $2L^{-6}$ más $1/(2L^2)$ cabe en $L^{-2}$.
- Es esencial —y está bien hecho— que la marca propia se excluya siempre y que la muestra sea nueva: (4) vale **condicionada al pasado**, sin unión sobre historias. Intenté refutar aquí construyendo una historia adaptada a sus propias observaciones (el fallo que el propio §1 anticipa) y no es posible: $R_j$ y $f_j$ son medibles respecto del pasado y las marcas son monedas frescas.

## 4. Propuestas, perfil fraccional, coste binario (§§4, 7)

- $\Phi$ es cóncava; la expansión a lo largo del segmento es **exacta** (el único término no lineal es cuadrático), de modo que $u_{j+1}\le(1-\lambda_j)u_j+\tfrac12\lambda_j^2n^2$ con $|F_v-F_y|\le|R|\le n$ y $\alpha\le1$. Comprobé la inducción: $u_1\le n^2/2\le2n^2/3$ y $\frac{2n^2(j+1)}{(j+2)^2}\le\frac{2n^2}{j+3}$ por $(j+1)(j+3)\le(j+2)^2$. Tras $2n^3$ pasos, $u\le1/n$.
- El redondeo: bajo ley producto, $\mathbb E\binom{D^z_R}2=\tfrac12(F_y^2-\sum_p(\sum_zy_{p,z}X_{p,z})^2)\le\tfrac12F_y^2$, luego la media de $\widehat A(z)-\alpha J(z)$ es $\ge\Phi(y)$; las esperanzas condicionadas conservan la cota y $a$ es un vértice factible. (5) queda probada tal como se enuncia, válida contra **cualquier** vector admisible.
- Coste: denominador que divide $\prod_{i<j}(i+2)$, $O(j\log j)$ bits con $j=2n^3$; todo es racional y poli en $n$. Advierto que «polinómico en $n$ y en el tamaño binario» significa poli en $n$, no en $\log n$: es inevitable porque $E$ ya recorre $n$ puntos, pero conviene no leerlo como coste polilogarítmico.
- Presupuesto (§7): $m=\lceil\sqrt{HL/\ell}\rceil$, $\beta=H/m$ dan $8s/(m\beta)=8s/H$ y $\beta\le1$ por $H\le L/\ell$. $\beta+m\theta=\sqrt{H\ell/L}+O_\kappa(\sqrt{H\ell/L})$: el reparto es el óptimo del compromiso longitud–error. Con $\theta\asymp\ell/L$ salen $O_\kappa(N\sqrt{H\ell/L})$ clases y $O_\kappa(N\sqrt{HL\ell})$ bits; con control previo, $O_\kappa(NH\ell/L)$ y $O_\kappa(NH\ell)$. El sumando $O(N\log 2m)$ de las etapas queda dominado en ambos casos. Con $H=\ell$ se recuperan $N\sqrt{\log n}\log\log n$ y $N(\log\log n)^2$, y las fracciones $\ell/\sqrt L$ y $\ell^2/L$ tienden a cero.
- Casos extremos: con $N\le n^{\kappa/2}$, la maximización por primo pierde a lo sumo $E\binom{D}2\le(s^2+N^2/n)/2\le sNn^{-\kappa}$ usando $s\le Nn^{-\kappa}$ y $N\le sn^{1-\kappa}$, y $Nn^{-\kappa}H\le n^{-\kappa/2}L\to0$. Con $N>n^{\kappa/2}$, $\mathbb E2^{X}\le e^\mu$ da $\mathbb P(X\ge2\mu)\le e^{(1-2\ln2)\mu}\le e^{-\mu/3}$ y $\mu\gg_\kappa n^{\kappa/2}\ell/L\gg\log n$. La **sustitución por la palabra por defecto** está bien tratada: como $0\le V\le1$, solo cuesta $n^{-10}$ en esperanza, y el informe advierte con razón que no reclama conservar la ley de etapas tras esa modificación —no la necesita, porque (10) se deriva para el proceso sin modificar.

## 5. Sustitución orientada, pasado aleatorio, etapas y fase inicial (§§5, 6)

- (6) la verifiqué caso por caso. En $d=0$, Bonferroni con selecciones independientes; y, crucialmente, en ese punto $D^a_{R\setminus p}=0$ para todo $p$, así que **todas** las filas propuestas que aciertan figuran en $A(z)$. En $d=1$ la contribución de $A(a)$ es $f$ y la de $A(z)$ es $fX_{p,z_p}$ exactamente, porque solo $q=p$ tiene $D^a_{R\setminus q}=0$: la identificación es exacta, no una mayoración. En $d\ge2$ la pérdida es $\le\alpha^d\le\alpha^2\le\alpha^2\binom d2$ y ambos términos $A$ se anulan. El pago simultáneo de parejas es imprescindible: el propio modo `--self-test` lo fuerza con $1-(1-3/4)^2=15/16<3/2$.
- (7) sale de (5) y (6) con $|\widehat A(z)-A(z)|\le L^{-2}s_R$ para **todo** $z$ (incluido el verdadero y el dependiente de la muestra, por ser (4) uniforme en $(p,z)$); al sumar $\tfrac{\alpha^2}2Ef(D^a)^2+\tfrac{\alpha^2}2Efd(d-1)\le\alpha^2Ef(D^a)^2$ se obtiene literalmente la cota del informe. El orden «primero las marcas, luego la selección» es lo que legitima condicionar $z$ y aplicar (6).
- Fase inicial: $\mathbb E Ef_0(D^a_{R_0})^2=Eh(D^a_P)^2(1-\beta)^{D^a_P}$ es una identidad exacta (el peso muere si se marca cualquiera de los aciertos), y $d(1-\beta)^d\le1/\beta$ con $ED^a_P\le s+N/n\le2s$ da $2s/\beta$. Para $p\le\sqrt n$, $E(D)^2\le2s+s^2+N^2/n\le2s+2s^2=O_\kappa(s)$ usando $N/\sqrt n\le s$ y Mertens.
- Calendario: $\mathbb P(J_p\le j)=j^2/m^2$, $\alpha_j=(2j-1)/j^2\le\min(1,2/j)$, $\alpha_1=1$; $\sum_j\alpha_j(j/m)^2=m^{-2}\sum(2j-1)=1$ y $\sum_j\alpha_j^2(j/m)^2=m^{-2}\sum(2-1/j)^2\le4/m$. En (9) la mayoración $f_j\le f_0$ y la supervivencia $(j/m)^4$ de las parejas son correctas condicionando a $S_0$, pues los $J_p$ son independientes de todo lo demás. Sumando sale (10) tal cual.
- **Ocultar información:** la palabra contiene la etapa de cada primo, lo que revelaría el futuro; el algoritmo está definido para no usarla antes de tiempo y la demostración solo necesita que, dado el pasado y la muestra, $\{J_p=j\}$ sean Bernoulli($\alpha_j$) independientes. Es correcto. El telescopaje $V(a)\to V(b)$ es legítimo porque $V_{\rm nuevo}^{(j)}=V_{\rm viejo}^{(j-1)}$ y porque $b$ coincide con $a$ en $S_0$.

## 6. Qué implica y qué no para Erdős 688 (§8)

**(11)** es correcta: $E(D^a_P-1)_+=ED^a_P-V(a)$ con $h=1$, $ED^a_P=s+O(N/n)$ para todo perfil, y $s=O_\kappa(1)$ en banda fija, de donde $w_*\le R_n\le w_*+O_\kappa(s/\ell+N/n)$. La equivalencia de umbrales entre las salidas y el mínimo libre es, pues, exacta.

**Precisión obligatoria en §8.1.** La cadena «pérdida de la franja $\le\log(1/c)-1+o(1)$» usa $1+W/n=\sum_{p\in U}1/p+o(1)$, con $U$ el conjunto realmente usado; si la cobertura omite primos de la franja, su pérdida en la franja es un mínimo sobre **subfamilias**, que puede ser menor que $w_*(P)$ (para $Q=\varnothing$ es cero). El renglón que falta es: añadir una clase incrementa la pérdida en a lo sumo $EX_{p,z}\le1/p+1/n$, por $(x+y-1)_+\le(x-1)_++y$; luego $w_*(P)\le w_*(Q)+\sum_{P\setminus Q}1/p+N/n$. Como además $W/n\le\log(1/c)-1-\sum_{P\setminus U}1/p+o(1)$, el término $\sum_{P\setminus U}1/p$ **se cancela** y queda $w_*(P)\le\log(1/c)-1+o(1)$. La conclusión se sostiene, pero el informe debe incluir ese paso o declarar el convenio de que toda cobertura asigna clase a cada primo por encima del corte. La monotonía descendente de los cortes factibles, invocada para usar el supremo, es correcta.

**Aritmética.** $\ln(25/9)=\ln25-\ln9=3{,}2188758248682-2{,}1972245773362=1{,}021651247531981$, luego la diferencia decisiva es $0{,}021651247531981\ldots$, coherente con el obstáculo y con el umbral $0{,}021651248$ pedido (estrictamente mayor). La certificación por $\ln(25/9)=2\operatorname{atanh}(8/17)$ es válida y el resto truncado $2x^{45}/(45(1-x^2))$ con $x=8/17$ es del orden de $5\cdot10^{-17}$, muy dentro de la ventana de $10^{-12}$ declarada. La comparación con B-197 es honesta: potencia $n^{0{,}48}/\log n$ frente a $n^{0{,}22}$, umbral exacto $0{,}0216512$ frente a $\tfrac{39}{25}\cdot0{,}0216512=0{,}033776$. La franja $(0{,}36,0{,}48]$ está bajo $\sqrt n$, luego aplica legítimamente la variante con segundo momento automático.

**§8.2** es correcta: $H_n-h_*\to0$ con $h=1$ (y con $h$ indicador de un subconjunto fijado de antemano), la cola aporta $\log(1/v)+o(1)$ por Mertens, y el encaje con monotonía en $v$ da la igualdad de límites inferiores. Las reservas declaradas (no acredita cobertura exacta; no da la escala $1/\log n$) son exactas y necesarias.

**Alcance global:** no hay nueva cota inferior de pérdida, ni mejora de $1/e$, ni dispersión de cruces; el aporte es un **criterio** con umbral exacto y coste de enumeración reducido en el exponente. Así está dicho en §8.3.

## 7. Refutaciones ensayadas que fallaron

Historia adaptada a las propias observaciones (el estimador falla si la muestra es reutilizada): bloqueada por muestras nuevas por etapa. Propuestas que colisionan en un mismo hueco: bloqueada por el término $\alpha J(z)$ y por el redondeo con ley producto. Perfiles de segundo momento explosivo en la zona alta: bloqueado por (8). Palabras largas que se podrían aprovechar: el reemplazo por la palabra por defecto cuesta $n^{-10}$ y no realimenta la ley de etapas. Reparto uniforme de etapas: daría suma armónica, como advierte el informe.

## 8. Coherencia del control de autor (sin ejecutarlo)

Por inspección del código: `inversion` recorre $4\times84=336$ casos, `allocations` $55\times4=220$ y `stages` $5\times10\times3=150$, coincidiendo con el recibo `CONTROL_OK 336 220 150 …`; la identidad del coeficiente de $z^{d-1}$ programada corresponde a la generatriz de §2; el mutante de `variations` suprime $\binom b2$ y debe disparar código 10, y el `--self-test` termina en 11 si no salta. Es consistente, pero **solo cubre identidades finitas**: la asintótica y toda la uniformidad probabilística son prueba escrita, como el propio §9 reconoce.

## 9. Mejoras posibles (no son objeciones)

1. Relajar $|q_d|\le L^{-6}$ y la tolerancia $1/(2L^2)$ a precisión $\asymp1/H$ solo mejora constantes: sigue exigiendo $\theta k\gtrsim\log L\asymp\ell$, lo que **confirma** que el obstáculo señalado en §8.3 (bajar $\theta$ por debajo de $\asymp\ell/L$) es el correcto y no un artefacto de las elecciones.
2. Reducir $2n^3$ pasos de Frank–Wolfe explotando que basta error $1/n$ frente a un objetivo de orden $s$.
3. Enunciar (11) y §8.1 directamente para subfamilias $Q\subseteq P$, incorporando la desigualdad de extensión del §6 de este dictamen.

## 10. Siguiente paso concreto

Incorporar en §8.1 el renglón de omisión de primos (o el convenio equivalente) y la corrección de la unión en $p$ de §3; después, estudiar si el segundo momento condicionado permite sustituir la fase inicial por una estimación directa, que es lo que gobierna el factor $\sqrt{\cdot}$ en la zona alta.
