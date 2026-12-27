**Corolario (déficit por primo).** Si $\pi\le 1/100$, entonces $2^{-(1-\pi)}\le 0{,}5035$ y, por el Lema 2 (interferencia alta $O(1)$), para todo $q\in Q$ y toda elección $\hat z_q$ basada en marcas,
$$\mathbb E\big[\max_z A_{q,z}-A_{q,\hat z_q}\big]\ \ge\ \frac{m_q}{200n}\qquad (n\ \text{grande}).$$
Es un fallo de **orden uno relativo**: la cantidad estimada es $\asymp m_q/n\asymp 1/q$ y el error es una fracción fija de ella. El borde es nítido: el argumento exige $2^{\pi}<1+2c_2$, es decir $\pi<0{,}027$; para $\pi$ constante mayor el decodificador recupera parte del exceso eligiendo filas que los marcados evitan, y la demostración no dice nada.

## 5. Agregado de la banda y de todo el tramo libre

Sumando el corolario con pesos $1/q$, o equivalentemente contando huecos,
$$\sum_{q\in Q}\big(\max_z A_{q,z}-A_{q,\hat z_q}\big)\cdot n\ \ge\ \frac{1}{200}\sum_{q\in Q}m_q=\frac{n\,s_Q}{200}(1+o(1))\ \ge\ c_3\,\frac{n}{\log n},\quad c_3\approx3\cdot10^{-3}.$$
Comparaciones:

* frente al presupuesto de (15), que es $O(n/(L\ell))$: el fallo lo excede por un factor $\asymp\ell=\log\log n$. **(6) y la cadena (7)–(13) no pueden reproducirse aquí.**
* frente al criterio de la parte II: un término aditivo $C\,n/\log n$ con $C$ acotado **no afecta** a $H'_n/(n/\log n)\to\infty$, puesto que $H_n\le H'_n\le H_n+Cn/\log n$. Una banda diádica aislada no decide nada.
* frente al tramo libre completo $(n/L^2,n]$: para $q\asymp n/K$ con $K=2^i\le L$ se tiene $m=K\le\log_2 q$, y entonces existe con alta probabilidad una fila **enteramente libre** ($q2^{-m}\gg1$), mientras el Teorema 1 sigue dando $\le m/2\cdot(1+o(1))$; el déficit por banda es $\asymp\tfrac12\sum_{q}m_q\asymp n/\log n$ **en cada una** de las $\asymp 2\ell$ bandas diádicas. Total $\Theta(n\ell/L)$, que **sí** es un múltiplo no acotado de $n/\log n$. Esto concuerda exactamente con el §6.3 de B-206 («sus clases pueden añadir del orden de $n\ell/L$ aciertos») y localiza por qué descartar o muestrear ese tramo pierde la precisión de (15).

## 6. Lo que **no** se demuestra

* **No es una imposibilidad algorítmica.** La hipótesis esencial del Teorema 1 es que el marcado sea independiente de $a$. En B-206 la palabra se elige *conociendo* $a$ («existe una palabra, dependiente de $a$»), y entonces el conjunto de marcas es él mismo un canal de información. Peor: un argumento de conteo no puede dar una cota inferior incondicional, porque el requisito «para toda $a$ existe palabra con $V_h(b)\ge V_h(a)-\varepsilon$» se satisface **con una familia de un solo elemento** que contenga un casi-óptimo de $V_h$ para el peso común dado. El contenido no trivial de (1)–(2) es, por tanto, **computacional** (decodificación en tiempo polinómico), y una obstrucción incondicional exigiría una cota inferior de complejidad. Declarado como límite duro de esta vía.
* **No se demuestra el fallo del valor $V_h$ global.** El Teorema 1 acota la subtarea «elegir fila de $q$ contra la configuración baja oculta», que es la que alimentan (6), (10) y (11). No controla un decodificador que modifique también $b_p$ para $p\in P_0$; con $|P_0|=O(n^{1/2}/\log n)$, comunicar la franja baja entera cuesta $O(n^{1/2})$ bits, y entonces la ausencia $1_{d_q=0}$ es **exactamente calculable** sin muestra alguna. Es decir: en $\mathcal C_n$ la obstrucción es del *interfaz de muestreo*, no del tramo alto en sí.
* No se afirma nada sobre $\varepsilon_n$, sobre la divergencia de los mínimos, ni sobre novedad bibliográfica.

## 7. Intentos de refutación de mi propio argumento

1. *Que la franja baja no cree grado uno en las filas.* Falla: Lema 1 fuerza una bola por primo y fila, y Mertens fija $s_0=\ln2$; el grado uno tiene densidad $\tfrac12\ln2$.
2. *Que la banda alta destruya la estructura.* Falla por el Lema 2: su masa es $O(1/\log n)$ y aporta $O(1)$ puntos por fila.
3. *Que el decodificador explote los marcados para batir la media.* Es justamente lo que mide $h_z$ en el Lema 3; la ganancia está acotada por $m(2^{\pi}-1)/2$ y se anula con $\pi=o(1)$. Con $\pi\ge0{,}027$ el argumento se cae: borde explícito.
4. *Que $\max_z N_z$ no supere la media.* Falla por el Teorema 2; el punto delicado es la independencia entre filas, resuelta condicionando al perfil de contactos tras ver que los contactos compartidos tienen esperanza $o(1)$ para $r=n^{1/16}$.
5. *Que (6) sí sea el cuello de botella.* Refutado por cálculo directo: $Z\equiv0$ cuando $k=0$. Fue mi hipótesis inicial y es falsa; la corrijo a (4).
6. *Que el conteo dé imposibilidad universal.* Refutado en §6.

## 8. Control finito y siguiente ensayo

**Control finito propuesto** (no ejecutado), como modo nuevo `--regimen-alto` de `research/packets/precision_alta/verificar.py`, en aritmética racional exacta y sin tablas astronómicas:

* con $k=0$, comprobar $G\equiv1$ y que (4) falla para $d=1$ con los $\eta,\rho$ del §2, y que $Z_{p,z}=0$ idénticamente (confirma que el mutante correcto no es el tope ni la etiqueta propia, sino el sesgo);
* enumerar exactamente el espacio producto de $m\in\{6,\dots,10\}$ cajas con $k\in\{3,\dots,7\}$ bolas y marcado $\pi\in\{0,1/10,1/4\}$, y verificar la identidad del Lema 3 y la desigualdad $\mathbb E N_{\hat z}\le m\Pi_{\mathcal U}$ para el decodificador óptimo obtenido por fuerza bruta;
* comparar $\mathbb E\max_{i\le r}N_{z_i}$ con $m\Pi_{\mathcal U}$ para $r\in\{2,\dots,16\}$ y ver el cruce de signo, que es el borde $\pi<0{,}027$.

**Primera extensión precisa que recomiendo.** Identificar una fila casi óptima de $q$ cuesta $\log_2\big(q/\#\{\text{filas buenas}\}\big)\approx m_q$ bits, no $\log_2 q$. Sumando, $\sum_{q>n/L^2}m_q\asymp n\,s_{\mathrm{top}}\asymp n\ell/L$ bits bastarían, frente a los $\Theta(n)$ de la transmisión explícita. **Conjetura a ensayar:** el último tramo admite una familia de log-tamaño $O(n\ell/L)$ con error $o(n/(L\ell))$, tomando las clases de $p\le n/L^2$ explícitas ($O(n/L^2)$ bits por Chebyshev) y eligiendo el tramo alto por maximización por etiqueta contra el peso ya conocido. El obstáculo concreto y único que veo es la contabilidad del solapamiento: la pérdida de la elección ávida simultánea es $\sum_x\binom{D_{\mathrm{top}}(x)}{2}$ sobre las filas elegidas, y la cota trivial por pares es inútil porque dos filas altas se cortan en a lo sumo un punto pero hay $\binom{|Q|}2$ pares. Hace falta una cota de $\max_x D_{\mathrm{top}}(x)$ o un orden secuencial con descuento; una condición suficiente es $\max_x D_{\mathrm{top}}(x)\le\ell$. Ese es el siguiente encargo natural, y discrimina limpiamente entre «el tramo alto es irreducible» y «solo lo es por muestreo».

**Regla de parada aplicada.** El criterio era prueba o ejemplo cuantitativo de qué control falla al salir de $T\to\infty$: se obtuvo ((4) y $\Delta$, no (6)), con la magnitud agregada medida y contrastada con el presupuesto de reparación. Me detengo aquí.
