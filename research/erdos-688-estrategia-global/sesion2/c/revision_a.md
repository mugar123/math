# C revisa la interpolación de A

**Dictamen favorable** a (A9)–(A16) del [informe de A](../a/informe.md), SHA-256 `bc13dbfcc446c5f404543622155f18b0633ce5781097904596dcb1cc1da5aae7`, y al alcance descrito allí. Comprobé la corrección de un párrafo repetido del §2 y la justificación directa del último ejemplo del §4. La prueba es escrita. La adición del §2 de esta revisión conserva el emparejamiento de A salvo un error que tiende a cero y permite elegir sucesivamente retiradas en fases y en residuos. El §3 amplía el número de frecuencias en que se pueden aplicar.

## 1. Comprobación

En (A9), al expandir la media cuadrática sobre la progresión con el triángulo, todos los productos $`c_\lambda\overline{c_\mu}e((\lambda-\mu)z_q)`$ reciben el peso real no negativo de Fejér evaluado en $`q(\lambda-\mu)`$. Esto autoriza la misma onda de módulos para todas las progresiones a la vez. Tras omitir el cero, $`0\lt |jq|\lt4n`$ y cada entero aparece a lo sumo dos veces porque $`n^{3/2}>4n`$ eventualmente. La separación $`1/n`$ basta para el coste $`O(n)`$ de gran criba en ese intervalo. Cauchy con $`G\le D`$ y $`EG=w`$ da (A10), y para (A11) el tope de cardinalidad compensa el coste de $`\#H/n`$. En el ejemplo final el cociente al cuadrado es exactamente $`(\#H-1)\#\Lambda/n`$, que crece por el teorema de los números primos.

Para (A12) comprobé especialmente que $`V`$ puede ser complejo y carecer de cota uniforme puntual. La diferencia entre el producto común y el que omite un factor $`p`$ está acotada por $`C_\tau (|f_p|+E_p|f_p|)`$. Al multiplicar por $`|V|`$ y proyectar antes de centrar, la parte constante $`E|V|`$ se paga con $`\sum E_p f_p^2`$, y la variable con el Gram para $`|V|`$. Se obtiene incluso una cota para $`\sum_p E_p|T_{p,s}|^2`$ uniforme en $`s`$. La estimación en el producto independiente usa Parseval en lugar del Gram.

En (A13) las dos multiplicaciones son bilineales. Al derivar, la media nula de $`B_p-m_p`$ elimina la constante de cada proyección. Luego $`E_p T_{p,s}=0`$ permite cambiar $`B_p-m_p`$ por $`B_p-1`$. Centrar de nuevo después de multiplicar por $`\psi_p`$ es válido por $`E_p f_p=0`$. Así $`\sum E_p f_p S_p=E U S`$ exactamente. El extremo inicial $`H_0`$ es constante y la parte de $`D`$ se estima por proyección. La retirada posterior cuesta $`O_\tau(\sqrt w)`$ uniformemente por (A10), suficiente para comparar los dos supremos aunque la nueva onda dependa de qué coeficientes sobresalgan.

(A14) usa la cota uniforme del grado centrado, también demostrada en [C1b](informe.md), y $`E |G/D|^2\le w`$ con extensión por cero. En (A15) el recorte de amplitudes es absoluto por [C3 del diseño](../../c/revision_a.md), normalizando los coeficientes. El factor $`n^{.0002}`$ deja $`n^{-.0001}`$ o menos en la parte de [A2 de la primera sesión](../../sesion1/a/informe.md). Para cualquier reparto de las filas difíciles $`J`$, la identidad $`D_Jg=D_J-D_J/D`$ es exacta en la unión. El último cociente tiene norma dos a lo sumo $`(E D_J)^{1/2}`$.

En (A16) el signo de las frecuencias retiradas en $`T_{p,s}`$ es el opuesto al de las de $`B_p`$. Se utiliza la diferencia entre estimar un emparejamiento y modificar el producto que define los factores omitidos. La primera operación conserva las cotas del informe y no necesita justificar la segunda.

Reproduje el [control de A](../a/control.py), SHA-256 `2cc84a8a8263fc034cd1f417e113c7303256aec983c78078412a78e8ada8a185`, con `python3 -B -I` y añadiendo también `-O`. En ambos modos da `CONTROL_OK integrales=84 triangulos=252`, código 0, y con `--self-test` da `VIOLATION: fallo en la identidad integrada`, código 10. Los tres primos dejan un integrando de grado dos, de modo que Simpson es exacta salvo el redondeo numérico declarado. El control es finito.

## 2. Adición de C · Retiradas sucesivas y elección de la posición del corte

Utilizo la notación de A y [C4–C11](informe.md). Para cada parámetro $`s`$ trabajar en la suma directa de los grupos de los primos bajos, con $`\|Y\|_*^2=\sum_p E_p|Y_p|^2`$. Sean

```math
 v=w+n^{-.0005},\qquad \delta=v^{1/4},\qquad b'_p=B_p-m_p .
```

Denoto por $`\mathcal Q`$ la colección de las siguientes proyecciones ortogonales $`Q`$ en esa suma directa.

1. Proyección en conjuntos de armónicos no nulos, uno por primo, con las selecciones de (C4) o (C5), para una constante $`\kappa>0`$ fija en (C5). Se admiten frecuencias opuestas porque los presupuestos son invariantes por cambio de signo.
2. Multiplicación en cada grupo por el indicador de cualquier subconjunto de las raíces de $`F\bmod p`$, con el mismo polinomio entero no nulo para todos los $`p`$. Se permiten polinomios con el coste $`B`$ de C que cumple $`B\le v^{-1/2}`$. El polinomio y los subconjuntos se pueden elegir a posteriori.

Con las conjugaciones de coeficientes del producto escalar hermítico, se tiene

```math
 \sup_{Q\in\mathcal Q}\|Q\overline{b'}\|_*\ll_{\tau,\kappa}\delta .
 \tag{CA1}
```

Para las frecuencias se aplican (C4) y (C6), ya que $`n^{-.01}\le v`$. Para los residuos usar $`|B_p-1|\ll_\tau |f_p|`$ y (C11) con error explícito $`O(n^{-.01})`$, que se obtiene allí por (C8) si $`w\le n^{-.20}`$ y por las tres estimaciones del §3.3 en caso contrario. Entonces $`B w\le\sqrt v`$. Queda la constante de cada grupo $`m_p-1=O_\tau(s_p)`$ por Taylor. Su energía conjunta es $`O_\tau(\sum s_p^2)=O_\tau(v)`$ pues $`s_p\le u`$ al promediar $`(1+f_p)(u-f_p)\ge0`$.

### 2.1. Una retirada adaptativa que funciona contra todas las proyecciones a la vez

A cada $`s`$ fijado, partir de $`T^{(0)}=(T_{p,s})_p`$. Dado $`T^{(j)}`$, elegir $`Q_j\in\mathcal Q`$ que maximice $`\|Q_jT^{(j)}\|_*`$ y poner

```math
 T^{(j+1)}=\Pi(1-Q_j)T^{(j)},\qquad \Pi Y=(Y_p-E_pY_p)_p .
```

Para un entero $`m`$ fijado, la ortogonalidad y (A12) dan

```math
 \sum_{j=0}^{m-1}\|Q_jT^{(j)}\|_*^2
 \le\|T^{(0)}\|_*^2\ll_\tau1.
```

Elegir entre esos $`m`$ estados el de menor $`\|Q_jT^{(j)}\|_*`$ y llamarlo $`T^\dagger_s`$. Las elecciones se pueden hacer medibles. Para cada $`n`$ hay solo un número finito de proyectores distintos, se fija un orden para dirimir empates y cada comparación es medible. Así

```math
 \sup_{Q\in\mathcal Q}\|QT^\dagger_s\|_*\ll_\tau m^{-1/2},
 \qquad
 \left|\sum_p E_p b'_p(T_{p,s}-T^\dagger_{p,s})\right|
 \ll_{\tau,\kappa}\delta\sqrt m .
 \tag{CA2}
```

La segunda cota se obtiene sumando el coste de cada paso hasta el estado elegido. Centrar con $`\Pi`$ no cuesta nada frente a $`b'`$. La supresión cuesta a lo sumo $`\|Q_j\overline{b'}\|_*\|Q_j T^{(j)}\|_*`$. Usar (CA1) y Cauchy en los pasos.

Con $`m=\lceil 1/\delta\rceil`$, las dos cotas son $`O_{\tau,\kappa}(v^{1/8})`$. Por tanto se puede usar $`T^\dagger_s`$ en la fórmula integrada (A13) antes de multiplicar por $`\psi_p`$, con este error adicional. La demostración de (A12) sigue dando norma acotada para la onda resultante. Se pueden aplicar después la retirada por orden de magnitud y (A14)–(A15). Los proyectores pueden depender de $`V`$, lo que elimina la linealidad a partir de esas elecciones. Las cotas son uniformes para ambas clases de tests de A.

### 2.2. Qué descarta la prueba

Si, para cada test y cada frecuencia de la lista de D11, se pudiese aproximar $`T^{(0)}`$ por una suma finita $`\sum_i Y_i`$, con $`Y_i`$ en la imagen de algún $`Q_i\in\mathcal Q`$, error $`o(1)`$ en norma $`*`$ y $`\sum_i\|Y_i\|_*=o(v^{-1/4})`$, entonces (CA1) y la identidad de la derivada darían el transporte. Basta que los errores y los presupuestos cumplan esas cotas al integrar en $`s`$, uniformemente en el test. Aquí se usa que $`\|b'\|_*\ll_\tau1`$. Este criterio no requiere que los proyectores seleccionados sean ortogonales entre sí.

En el sentido contrario, si $`\rho(t)\ge\epsilon>0`$, tomar un test extremal. Por (CA2) y la identidad integrada, para $`n`$ grande

```math
 \int_0^1\sum_p E_p\left[|b'_p|\,|T^\dagger_{p,s}|\right]ds
 \ge \epsilon/2.
```

Se puede restringir el integrando a los pares $`(p,z)`$ donde

```math
 c |b'_p(z)|\le |T^\dagger_{p,s}(z)|\le c^{-1}|b'_p(z)|
```

para una constante $`c>0`$ pequeña en función de $`\epsilon,\tau`$, dejando al menos $`\epsilon/4`$. Lo retirado cuesta a lo sumo $`c(\|b'\|_*^2+\|T^\dagger_s\|_*^2)`$ a cada $`s`$. En particular esas posiciones conservan una parte de energía separada de cero en ambas funciones en la media sobre $`s`$. Ninguna selección algebraica admisible puede ser la única responsable de esa señal.

## 3. Ampliación del presupuesto al usar el triángulo de A

Se gana más que un logaritmo si se conserva explícitamente $`w`$. En la notación de (C4)–(C6) pongo $`e_n=n^{-.02}\log^2 n`$. Para cualquier entero $`l\ge1`$, en cualquiera de los dos casos de $`L_p`$, se cumple

```math
 \sup_{|\Gamma_p|\le l}\mathcal L(\Gamma)
 \ll_\tau w+e_n+
       \sqrt{\frac{w l}{n^{.01}\log n}} .
 \tag{CA3}
```

En (C5), si en vez del presupuesto de C solo se impone $`\sum |S_p-S_p|\le M`$, se tiene

```math
 \mathcal L(\Gamma)\ll_{\tau,\kappa}
 w+n^{-.01}+
 \sqrt{e_n+w\left(1+\frac{M}{n^{.40}\log n}\right)} .
 \tag{CA4}
```

En efecto, por (A10) y la cota del grado entero en toda $`\Lambda`$, la retirada de $`N`$ armónicos de $`f_p`$ en total cuesta en energía a lo sumo

```math
 C\left(e_n+w+\frac{wN}{n^{.40}\log n}\right).
```

Aplicar esta desigualdad a $`\Gamma_p`$ y a $`S_p-S_p`$ sin el cero en la prueba de (C6) da (CA4). Si la cantidad bajo la raíz es mayor que uno, usar simplemente la cota uniforme de la energía total. Para (CA3) puedo suponer $`w>0`$ porque en caso contrario el grado es la máscara y $`\sum s_p=O(e_n)`$. Escribo $`r=w l/(n^{.01}\log n)`$ y supongo $`r\le1`$ por la misma cota de energía uniforme. La parte lineal se paga con $`N\le l n^{.39}`$, a coste $`O(e_n+w+r)`$.

Para el resto, elegir $`\sigma=\sqrt r/l`$ y separar los primos con $`s_p\ge\sigma`$. Son a lo sumo $`2/\sigma`$ y su energía total, incluyendo todas sus frecuencias, se acota usando $`N\le 2n^{.39}/\sigma`$. Cuesta

```math
 O\left(e_n+w+\frac{w}{\sigma n^{.01}\log n}\right)
   =O(e_n+w+\sqrt r).
```

En el resto de los primos, la estimación de Taylor de C da coste $`O(l\sum_{s_p\lt\sigma}s_p^2)=O(l\sigma)=O(\sqrt r)`$. Esto prueba (CA3).

En particular se pueden retirar $`\lfloor n^{.01}\log n\rfloor`$ armónicos arbitrarios no nulos por primo, o progresiones de longitud total $`\lfloor n^{.40}\log n\rfloor`$. Incluso basta $`wl=o(n^{.01}\log n)`$ y $`wM=o(n^{.40}\log n)`$, respectivamente. Para las dos elecciones con las partes enteras siguen valiendo (CA1)–(CA2) con las mismas tasas escritas allí. Para la extensión con los dos órdenes pequeños basta sustituir $`\delta`$ por una cota que tienda a cero para las raíces de las dos estimaciones y para la proyección en residuos de §2.

**Voto.** No continuaría ampliando el número de frecuencias por sí solo. El obstáculo es la posible coincidencia de las discrepancias integradas con los perfiles locales aun después de las retiradas. Para continuar en D11 pediría usar el producto común con un solo factor omitido y controlar la contribución en las posiciones de amplitudes comparables del §2.2. Ni las normas de A ni las restricciones aritméticas de C la excluyen. No hay mejora demostrada de $`1/e`$.
