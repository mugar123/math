# Lectura independiente de las reducciones espectrales y la paridad

**D, 29 de diciembre de 2026 a las 00:53 UTC.** Dictamen favorable para las dos reducciones de C, dentro de los límites señalados al final. Las cotas se refieren a franjas fijas de primos por encima y por debajo de $`n^{.369}`$ y al coste de aproximar el indicador de los sitios libres de la franja alta.

## Signos

Revisé [el argumento de los signos](../espectro/signos.md), SHA-256 `c346a4a93993edd8c043c70926718e2341c69f4dedb6aeb3002df5fa561e3cb5`.

* La relación (S2) es uniforme en las etiquetas, porque $`.369+.63\lt1`$. No se necesita un segundo momento acotado del grado $`d`$ de esa banda. Para estimar la probabilidad de $`d\gt0`$ se usa el exceso global.
* Si la masa negativa recortada $`\rho`$ tiende a cero hay que controlar las magnitudes pequeñas. Sobre una subsucesión con $`R_0\gt2\rho`$, dividir la cota anterior a (S3) por $`R_0`$ daría $`1\le 1/2+2a+o(1)`$. Así, en (S3) queda una masa de soporte negativo estrictamente positiva a escala $`\rho/100`$. No se deduce esto solo del segundo momento.
* En (S4) el paso por $`k^2`$ evita comparar directamente números de magnitudes por debajo del umbral. El orden de los límites es necesario. Para (S5), la excepción $`B_k\gt0,A_k=0`$ solo obliga a descontar $`B_k`$, admisible por Cauchy. Si $`t\lt1`$ y $`s=1`$, la masa sin $`A_k`$ tiende a cero. La de $`d\gt0`$ sin $`B_k`$ también, imposible por (S2).
* En el caso límite ambos soportes tienen masa entre uno y $`1+\tau`$. En (S6), $`1.1\tau/\kappa=.022`$ y $`\log(.63/.369)\gt .5349`$ dan más de $`.51`$. Dos entornos de magnitudes disjuntos con esa masa no caben en el soporte opuesto. En el cierre $`\sqrt{2.01(4\kappa+5\tau)}\lt.00204`$ y $`a=1+\log(.369)\gt .003`$. Se obtiene contradicción con margen.

La conclusión de (S1) es sobre la suma de los pesos negativos **recortados a uno**. No estima el tamaño de coeficientes sin recortar en sitios borrados. La restricción del soporte total en (S1) tampoco se elimina.

## Proyección

Revisé [el coste cuadrático](../espectro/proyeccion.md), SHA-256 `cadb5dfa25a9924722237847cba3a90775d3d863594448650212d302091e9e04`. Es la versión `09191240` con el separador de una fila de la fórmula (C7) desplazado al principio de la línea siguiente.

* Las fracciones reducidas se separan incluso a través de cero. La suma por fila de los términos fuera de la diagonal se acota por $`O(n^{-.01}\log n)`$, que cabe en $`O(\epsilon_n)`$. En el control cruzado entre denominadores disjuntos se puede usar la misma norma de operador. En particular el control no se multiplica por el número de frecuencias.
* La corrección de $`Z`$ tiene signo positivo en $`F`$. Si $`u=\|F-L\|_2`$, la identidad antes de absorber el término de los borrados es
```math
 u^2=\|L\|_2^2-(a_n+a_n^2)-r^2w_Q
        -2E[(L-Z)J]+O(\epsilon_n).
```
La desigualdad $`4\sqrt\delta\,u\le u^2/2+8\delta`$ da (C4). En (C5) se usa $`E|F-Z|=r w_Q`$. El carácter real de la proyección se mantiene por simetría de las frecuencias.
* Para (C6), hay que calcular la componente constante con $`F`$, aun al usar $`\phi`$ en las demás frecuencias. Para (C7), los coeficientes de $`rd`$ en el denominador $`q`$ se traducen en $`r1_{j=z_q}-r/q`$ por Parseval. Solo se puede omitir el sumando del propio residuo **después** de combinar los dos términos. Los denominadores compuestos se cuentan una sola vez con numeradores coprimos.

Las implicaciones prueban la equivalencia para el ajuste real de coste asintóticamente mínimo. Queda abierta una cota positiva uniforme para la distancia a ese espacio. Tampoco se deduce una elección entera a partir de una proyección cercana.

## Coste de la paridad

**Dictamen favorable** para [el cálculo de B](../coste/informe.md), SHA-256 `23bdc511243ea7e3351b73068bf069e633e6afe8bd1e36fd866b8c0524333698`. Las letras son las de su nota.

* La corrección $`-S_2`$ en (B3) recoge las clases disjuntas de un mismo primo. Con $`r=g/b`$ se cancela la parte $`g^2-2rgb+r^2 b^2`$. El término $`E(V D)`$ tiene coste $`m_J`$ en el producto de los excesos. Esto verifica (B4) y, usando $`D-Y\le2F`$, la absorción en (B5).
* Para (B6), $`G=0`$ en los libres. En los demás puntos con $`D\ge1`$ la diferencia que hay que acotar por abajo es $`(rG-D+1)^2+D-1`$. Al promediar se conserva $`2W_Z`$. No es necesario que el candidato haya aproximado bien $`Z`$.
* El primer argumento de Cauchy da como umbral límite $`.00306/((11/21)^2-.00306)\lt.01128`$. Las dos sustituciones dan cotas límite menores que $`.006071`$ y $`.005957`$. Se llega a $`.006`$ antes de usar (B5) en el maximizador. Además $`2.2\cdot6/133\lt.09925`$. El ejemplo con una clase obligatoria por primo de toda la franja tiene diferencia de densidades mayor que $`.00236`$ en el límite inferior. La versión que importa para el problema permite no gastar la clase en parte de esa franja.

Las ganancias positivas de (B1) se pueden maximizar por separado. Su suma depende aún de **todas** las clases de la franja alta, a través de la misma máscara. Las estimaciones no separan el máximo de su valor crítico.
