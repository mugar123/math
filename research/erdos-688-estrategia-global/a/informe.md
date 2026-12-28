# A · ¿Puede la unión de las progresiones altas tener una componente periódica baja?

Propuesta de diseño para [Erdős 688](../../../erdos/688/docs/STATE.md). **No se ha iniciado el ensayo.** El punto abierto es la estimación (A). Las implicaciones y las pruebas de descarte siguientes permiten juzgarla. La cota vigente es $`1/e`$.

## Una sola pregunta global

Tomaría la familia de primos $`H=(n^{.50},n^{.60}]`$, con una clase por primo. Sea $`D_H`$ su grado y $`U=1_{D_H\gt0}`$ la máscara de la unión en $`[1,n]`$. Para $`P=(n^{.368},n^{.39}]`$ **no se elige ninguna clase**. Solo se forma el conjunto de frecuencias $`\Lambda=\{j/p:p\in P,\ 1\le j\lt p\}`$. Pongo $`a=\log(.39/.368)`$, $`b=\log(.60/.50)`$, $`E f=n^{-1}\sum_{x=1}^n f(x)`$ y $`\widehat f(t)=E(f(x)e^{-2\pi i tx})`$.

Buscaría constantes fijas $`\tau,\delta\gt0`$, con $`\delta\lt1`$, para las que toda elección en $`H`$ satisfaga

```math
 E U\ge b-\tau\quad\Longrightarrow\quad
 \sum_{t\in\Lambda}|\widehat U(t)|^2
       \le (1-\delta)a b^2+o(1). \tag{A}
```

Se lee la máscara completa en todas las posiciones. No hay filas, ventanas ni recuento de contactos para decidir (A). El paso es más exigente que excluir una cobertura. Se pide que falte energía incluso antes de decidir las fases de los primos bajos.

**Ganancia si se prueba.** Para cualesquiera clases de $`P`$, su grado $`D_P`$ tiene término constante $`a+o(1)`$ y coeficientes de módulo $`1/p`$ en cada frecuencia correspondiente. La suma de los cuadrados de esos coeficientes es $`a+o(1)`$. Si $`w=E(D_H-U)=b-EU+o(1)`$, la contribución al exceso total en los sitios de $`U`$ es al menos $`w+E(UD_P)`$. Cuando vale la premisa de (A), Cauchy da

```math
 w+E(UD_P)
 \ge (1-a)w+ab(1-\sqrt{1-\delta})-o(1).
```

Cuando la premisa falla ya se pierde $`\tau-o(1)`$. Con $`\xi=\min(\tau,ab(1-\sqrt{1-\delta}))`$, la capacidad $`\log(1/c)+o(1)`$ por sitio en una cobertura de corte $`n^c`$ impondría $`\limsup\varepsilon_n\le \exp(-1-\xi)`$. Las bandas están disponibles porque $`.368\gt1/e`$. Por ejemplo, **si** se alcanzaran $`\tau=.003,\ \delta=1/2`$, se obtendría $`\xi=.003`$. Basta cualquier ganancia fija. Esas constantes de ejemplo no se dan por disponibles.

## Dónde intervenir

Para el grado sin convertir en bits, la estimación es elemental y uniforme. Si $`X_{q,z}`$ es una progresión completa, para $`t=j/p\in\Lambda`$,

```math
 \sum_{q\in H}\max_z|\widehat X_{q,z}(t)|
 \ll n^{-1}\sum_{q\in H}\|jq/p\|^{-1}
 \ll n^{-.40}\log n .
```

Aquí $`\|\cdot\|`$ es la distancia al entero. En los enteros hasta $`n^{.60}`$ ajenos a los múltiplos de $`p`$, cada bloque de $`p`$ aporta $`O(p\log p)`$. Por ello $`\|\widehat D_H\|_{\ell^2(\Lambda)}\ll n^{-.01}\log n`$. Esta cuenta aplica el principio de [C17](../../erdos-688-dos-franjas/retornos/c/espectro.md) al otro lado de la raíz, en las frecuencias racionales bajas concretas.

La dificultad es convertir la suma en una unión sin perder esta separación. La diferencia $`D_H-U`$ puede ser pequeña en norma uno y grande en norma dos. La [gran criba, Green y Harper, proposición 3.1, p. 8](https://arxiv.org/pdf/1311.6176v1#page=8), con separación $`n^{-.78}`$, aplicada a $`U-EU`$ solo da $`EU(1-EU)+o(1)`$. Las frecuencias de la constante cuestan $`o(1)`$ por suma geométrica. En densidad $`b`$ la escala obtenida es aproximadamente $`.149`$ frente al umbral $`a b^2\approx .00193`$.

## Primer ensayo refutable

Probaría si se puede aproximar $`U`$ en toda la longitud por una combinación real de progresiones completas de los **mismos módulos altos**, permitiendo ahora todos sus residuos, con presupuesto por primo. El objetivo piloto sería

```math
 \inf_{\sum_z |c_{q,z}|\le n^{.005}\ \forall q}
 \left(E\left| U-\sum_{q,z}c_{q,z}X_{q,z}\right|^2\right)^{1/2}
 \le .025 . \tag{B}
```

El umbral numérico es para orientar la falsación. Cualquier límite superior estricto menor que $`\sqrt{a}\,b`$ serviría. La aproximación tiene espectro bajo de norma $`O(n^{-.005}\log n)`$ por la cuenta anterior. La gran criba aplicada solo al error da (A) con $`\delta=1/2`$ si se alcanza .025. Aquí los coeficientes pueden usar información de toda la máscara y tener signos. Es un problema convexo, sin tener que recuperar las clases originales.

El primer cálculo sería el dual exacto de (B), por separación de un convexo compacto en el espacio euclídeo con producto $`E(fg)`$. Buscar un testigo real con $`Ef^2\le1`$ para el que

```math
 E(fU)-n^{.005}\sum_{q\in H}\max_z |E(f X_{q,z})| \gt .025 .
```

Buscaría deliberadamente un testigo en máscaras altas auténticas alejadas de un centro común, tanto en las posiciones originales como con modificaciones de fase en **primos enteros**, nunca por tramos. En un tamaño finito hay que computar el presupuesto, la masa disponible y el espectro reales. Un fallo en un tamaño no refuta una afirmación eventual. Una construcción de fallos con $`EU\to b`$ sí refutaría el umbral piloto. Si el testigo solo usa el subespacio de $`\Lambda`$, la prueba del dual vuelve casi a (A). **Pararía en ese caso** a menos que se haya encontrado una restricción de fase adicional procedente de los módulos altos.

La pregunta piloto no equivale por definición a la desigualdad espectral. Exige controlar también vectores fuera del subespacio bajo. El fallo más sencillo es que las progresiones alternativas no permitan corregir grandes valores muy dispersos con el presupuesto dado. La elección obvia $`c_{q,a_q}=1`$ carece de garantía de error cuadrático. Tampoco basta una cota por el número absoluto de sitios modificados cuando se cambia el grado y no una máscara binaria.

## Contrastes antes de aprobar

* **Martini.** En los [registros de la versión 0.2.0 y sus límites](../../erdos-688-dos-franjas/retornos/contraste/README.md) la fase común alcanza $`n/8`$. Cuando las altas tienen un centro entero interior, fuera del centro hay a lo sumo un acierto alto porque $`qq'\gt n`$. Por tanto la máscara difiere de su grado en una posición. La norma espectral del cambio es $`O(n^{.39+.60-1})`$. Es un caso ya favorable a (A), aunque el error cuadrático de usar directamente el grado puede ser grande. **No** sería una prueba exigente del diseño. El [perfil de las celdas](../../erdos-688-dos-franjas/retornos/contraste/perfiles.md) y [C16](../../erdos-688-dos-franjas/retornos/c/revision_perfiles.md) fijan posiciones verdaderas a través del centro solo para una referencia.
* **Control negativo.** Ni siquiera bastan la densidad correcta y la restricción de que en cada clase baja la densidad de $`U`$ sea a lo sumo $`b+o(1)`$. Esta restricción sí es necesaria para una máscara alta, por el resto chino y $`p\#H/n=o(1)`$. Para imitarla, elegir al azar una clase por primo bajo y tomar el conjunto de sitios que evitan todas. En cada clase no elegida de cada $`p`$ su densidad es $`e^{-a}+o(1)`$ simultáneamente, aplicando la concentración de [B-73, §2](../../../erdos/688/research/packets/extension/informe.md) con $`P\setminus\{p\}`$ y uniendo sus cotas exponenciales. Retener cada sitio de ese conjunto con probabilidad $`be^a\lt1`$ da por concentración una máscara de densidad $`b+o(1)`$ y con la cota superior por clase. En cada clase elegida la densidad es cero. La misma prueba de Cauchy del §1 fuerza energía al menos $`a b^2-o(1)`$. Es una máscara artificial. Un argumento que la admita no puede probar (A).
* **Cómo calibrar los signos.** Para el centro entero anterior, los pesos negativos tienen una función concreta. Mantener peso uno hasta $`n^{.60}/\log n`$ y en el resto poner un peso común para que la suma de todos los pesos sea uno. Su módulo es $`O(1/\log n)`$ por el teorema de los números primos. Se ajusta exactamente el centro y fuera de él el coste cuadrático es $`o(1)`$ porque la masa recíproca de la cola es $`o(1)`$. Esto explica por qué la calibración centrada debe pasar incluso (B). Falta una razón para que varios requisitos incompatibles puedan ajustarse así en general.
* **Archivo.** [B-259](../../../erdos/688/research/packets/espectro_farey/alcance.md) controla marcas en sitios de incidencia alta. [B-282, §7](../../../erdos/688/research/packets/producto_analitico/alcance.md) maximiza una puntuación en cada uno de los módulos de una segunda banda hasta la raíz. Aquí la máscara de partida la generan solamente módulos **mayores** que la raíz y se pregunta por una norma para **todas** las frecuencias bajas, sin optimizar fases bajas. [El ajuste sobre una máscara dada](../../erdos-688-dos-franjas/retornos/a/revision_r9.md) y [el redondeo con datos completos](../../erdos-688-dos-franjas/retornos/b/revision_intervalos.md) son relativos al óptimo. No lo acotan por abajo. (A) daría tal separación mediante una pregunta suficiente más fuerte.
* **Fuentes.** [Martini, datos y prueba, versión cotejada](https://github.com/rolottr/erdos-688-covering-records/tree/09069eacd6675b970ae32a93d0a8e21119f21a6b). [Green y Harper, *Inverse questions for the large sieve*, proposición 3.1](https://arxiv.org/pdf/1311.6176v1#page=8). Se usa la forma dual finita con separación $`n^{-.78}`$, no un teorema inverso. Los enlaces anteriores precisan los resultados internos.

**Voto preliminar.** Mantendría (A) como candidato rival y autorizaría como máximo una prueba de viabilidad del ajuste global (B). Descartaría anunciar una campaña extensa con este argumento solo. La separación de frecuencias para el grado es barata, pero no conozco una estimación con margen para el paso al indicador. El criterio de continuar sería una cota para (B) bajo una condición de fase comprobable que abarque máscaras genuinas sin una descomposición previa en centros. Un mejor recuento de celdas, o resolver otra vez el caso de centros, no lo cumpliría.
