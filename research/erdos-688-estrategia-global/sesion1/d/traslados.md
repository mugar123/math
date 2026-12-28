# D · Reconocer una parte del espectro elegida a posteriori

**Resultado restringido D12.** El perfil de referencia se fija antes de elegir sus traslaciones. La máscara genuina y el subconjunto de primos donde se la compara con el perfil pueden elegirse después. Trabajo de los cuatro participantes del 28 de diciembre de 2026 a partir de [A8](../a/informe.md), [B8](../b/informe.md), [los traslados de C](../c/revision_a.md) y [D11](fases.md).

## 1. Enunciado

Fijar $`0\lt a_*\lt a`$, $`\beta=8/(a_* b)`$, una constante $`T`$ y funciones reales de media nula $`v_p`$ en los grupos $`\mathbb Z/p`$, para los primos de la misma franja baja $`P`$, con

```math
 v_p\le1/(2\beta),\qquad |\widehat v_p(j)|\le T/p\quad (j\ne0).
```

Aquí se usa la transformada normalizada del grupo finito. En particular $`|v_p|\le T`$ y $`E_p v_p^2\le T^2/p`$. Las retiradas de B2 con los parámetros correspondientes a $`\beta`$ producen perfiles de este tipo. Sean $`s_p`$ uniformes e independientes, $`v_p^s(z)=v_p(z-s_p)`$. Con probabilidad al menos $`1-\exp(-\Omega(n^{.368}))`$, se tiene la siguiente implicación simultánea.

Sea $`U`$ cualquier máscara alta genuina con $`w=o(1)`$. Si existe $`S\subset P`$ con

```math
 a_S=\sum_{p\in S}\frac1p\ge a_*,\qquad
 \sum_{p\in S}\frac1p\sum_{j=1}^{p-1}
       |\widehat U(j/p)-\widehat {v_p^s}(j)|\le a_* b/8,
 \tag{D12a}
```

entonces para alguna subfamilia de primos altos enteros $`J`$,

```math
 a_S E U_J-C_S(U_J)\ge c-o(1),\qquad W/n\ge c-o(1)
 \tag{D12b}
```

con $`c\gt0`$ fijo. Aquí $`C_S`$ es el coste R1 con solo los primos de $`S`$ y su masa exacta $`a_S`$. Los errores de selección son uniformes, de orden $`O(\sqrt w+n^{-.11})`$, aparte del paso a las masas límite. Ninguno de los primos de fuera de las dos franjas interviene en la prueba.

## 2. Casi todas las traslaciones pasan el test

Construir las funciones de [D11](fases.md) reemplazando $`f_p`$ por $`v_p^s`$. La aproximación por $`h`$, la masa $`M`$, las frecuencias y la tolerancia $`\eta`$ se pueden fijar uniformemente porque $`\sum_p E_p v_p^2\le T^2 a_n`$ y los factores están entre $`1/2`$ y $`1+\beta T`$. Para una de las frecuencias fijas $`t`$, el producto $`\prod_p(1-\beta v_p)^{it}`$ tiene coeficientes indexados por caracteres $`h'/d`$ en forma reducida. Para cada primo el término constante tiene módulo a lo sumo uno. Los restantes coeficientes son $`O(1/p)`$ por Taylor a primer orden con resto $`O(v_p^2)`$ y la cota de las transformadas. Los coeficientes de denominador $`d`$ están acotados por $`C^{\omega(d)}/d`$, con $`C`$ fijo.

Por [AB2](../a/revision_b.md), $`\mathbb E_s\rho_s(t)^2\ll n^{-.22}\exp(C^2 a_n)`$. En efecto, por ortogonalidad de traslaciones quedan los cuadrados individuales, a los que se aplica B8 con $`\sum_{d\mid\prod p} C^{2\omega(d)}/d\le\exp(C^2a_n)`$. Por Markov y unión finita, el conjunto $`\mathcal G`$ de errores menores que $`\eta/2`$ en toda la lista tiene probabilidad al menos un medio para $`n`$ grande.

Medir la distancia por $`d(s,s')=\sum_{p:s_p\ne s'_p}1/p`$. Las diferencias de los logaritmos tienen media nula en cada primo y energía $`O(1/p)`$ por la cota de la derivada. Por ortogonalidad en el producto y gran criba en el intervalo,

```math
 \mathbb E|R_s-R_{s'}|^2+E|R_s(x)-R_{s'}(x)|^2\ll d(s,s').
```

Por la desigualdad del valor medio para la fase y las normas de análisis de D11, $`|\rho_s(t)-\rho_{s'}(t)|\le C'\sqrt{d(s,s')}`$ en toda la lista. La distancia $`d(s,\mathcal G)`$ cambia a lo sumo en $`1/p`$ al tocar una coordenada. Puesto que se anula con probabilidad al menos un medio, por diferencias acotadas su media es $`O((\sum_p p^{-2})^{1/2})=o(1)`$. Aplicar ahora la cola superior a un radio fijo $`r\gt0`$ con $`C'\sqrt r\lt\eta/2`$. La probabilidad de salir del radio es $`\le\exp(-\Omega(n^{.368}))`$, ya que $`\sum_p1/p^2\ll n^{-.368}`$. Dentro se cumplen todos los test de D11 con tolerancia $`\eta`$.

## 3. Elegir los primos después del sorteo

Para una traslación buena, la prueba de D11 da $`0\le G\le M`$ con

```math
 |EG-1|+\sum_{p,j}\frac{|\widehat G(j/p)+\beta\widehat {v_p^s}(j)|}{p}\le1/2+o(1).
```

Restringir la suma a $`S`$ y usar D12a añade a lo sumo uno al miembro derecho al sustituir el perfil por los coeficientes de $`U`$. Se obtiene $`|EG-1|+\mathcal B_S(G+\beta U)\le3/2+o(1)`$. Aplicar D10 con $`\theta=\beta/(\beta+M)`$ y relleno $`G/(\beta+M)`$, usando solo las frecuencias de $`S`$. Como $`a_S\beta EU\ge8-o(1)`$, queda margen al menos $`5/(\beta+M)-o(1)`$. D6 sobre esas dos subfamilias prueba la afirmación para el exceso total.

El mismo conjunto de traslaciones buenas sirve para todas las máscaras y todos los subconjuntos, porque el producto siempre usa la franja completa. El resultado deja abierta la dificultad esencial. No hay motivo probado para que el perfil de una máscara adversaria coincida en una masa positiva de primos con un perfil trasladado al azar. Tomar las formas tras conocer las traslaciones invalidaría el argumento.
