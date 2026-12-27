# B-227 · Alcance de las estimaciones de energía de las filas

Acepto los resultados de la [prueba escrita](informe.md) para los parámetros fijos que declara. La lectura independiente de Claude Code quedó separada en [§§1–6.3](../../reviews/energia_espectral/dictamen.md) y [§§6.4–8](../../reviews/energia_espectral/pruebas.md). Se cotejaron los [primeros archivos](../../reviews/energia_espectral/dictamen.sha256) y [los de la continuación](../../reviews/energia_espectral/pruebas.sha256) y se comprobó aparte el [programa](verificar.py). Los registros [primero](../../reviews/energia_espectral/registro.json) y [segundo](../../reviews/energia_espectral/pruebas.json) identifican las ejecuciones solicitadas a Opus 5.6. Claude Code registra también otros modelos. El primer intento del primer encargo venció por tiempo antes de obtener texto y se repitió con el mismo enunciado.

## 1. Qué aporta al problema

En la banda de primos de exponentes $1/e\le u<v<1/2$ fijos se permite **una clase arbitraria por primo**. En la fila de $p$, cada posición tocada $x$ tiene índice $(x-a_p)/p$ módulo $p$. Se permiten particiones en a lo sumo $H_p\le n/p^2$ intervalos cíclicos de esa malla. Para dos grupos disjuntos $A,B$ de masas recíprocas separadas de cero, los índices con primo y celda son $i,j$, con probabilidades de referencia $\alpha_i=|J_i|/(s_Ap^2)$ y $\beta_j=|J_j|/(s_Bq^2)$. Escribo $I_i,I_j$ para sus indicadores de incidencia.

Sean $\theta=\min(3u-1,1-2v)/1000$, $\lambda=\max(n^{-\theta},\max H_p p^2/n)$ y $L=\log(2/\lambda)$. Para una representación $M_{ij}=\langle u_i,v_j\rangle$ el coste $C_M$ es el producto de las dos normas máximas de sus vectores. La marca $\phi$ es una misma función de las posiciones con $|\phi|\le1$. Con $M^0$ centrada en los dos lados según $\alpha,\beta$, $\delta=\sum_{ij}\alpha_i\beta_j M_{ij}$ y $w_*=\mathbb E(D_A+D_B-1)_+$, se obtienen

$$
 \left|\mathbb E\,\phi\sum_{ij}I_iI_jM^0_{ij}\right|
 \ll C_M(w_*+\lambda L^3),\qquad
 \left|\mathbb E\sum_{ij}I_iI_jM_{ij}-s_As_B\delta\right|
 \ll C_M\lambda L^3 .
$$

Son (19c) y (19f). La segunda vale sin marca incluso si $w_*$ no es pequeño. La primera no permite eliminar en general el término de pérdida, como muestra (23). La restricción del coste concierne a la representación escogida y se puede tomar ínfimo sobre ellas. No se presupone que cualquier matriz acotada tenga coste acotado uniformemente. Las cotas individuales de (1)–(3) detallan el control de las máscaras y las frecuencias.

Por tanto una marca que fuerza un sesgo fijo con coste acotado y $\lambda=o(1)$ bastaría para obtener una pérdida positiva uniforme. No se ha construido en el caso $w_*\to0$. La cota general $1/e$ se mantiene.

## 2. Comprobación de las reservas de lectura

* **Uniformidad.** El §1.1 fija $u,v$ y admite que las constantes dependan de ellos. El número de bloques de anchura $\theta$ y el orden de los descendimientos dependen de esa elección. La uniformidad en clases, subfamilias y pruebas no autoriza acercar los extremos a $1/3$ o $1/2$ con $n$. El enunciado fijo no necesita reparación. El §6.5 impone además $u\ge1/e$. La desigualdad $11u-4>140\theta$ usada allí sigue de $11u-4>1/30$ y $140\theta\le140/5000$.
* **Primer caso del §6.5.** La objeción del segundo dictamen para $c=Q/p<1$ cae fuera de este caso. Aquí $Q^3\ge n^{1+20\theta}p$, por tanto $c^3\ge n^{1+20\theta}/p^2\ge n^{1+20\theta-2v}>1$. El número de términos de longitud $Q$ y paso $pD_0$ es a lo sumo $1+c/D_0\le 2c$. La cota del mínimo sí se aplica. El segundo caso usa otro recuento.
* **Error en (23).** El segundo dictamen propone un error solo aditivo. En el texto la estimación de la pérdida al condicionar se hace **en cada posición de grado $d\ge2$**, donde $O(d\,n^{-u})=O((d-1)n^{-u})$. Para $d=0,1$ el producto se anula exactamente antes y después de condicionar. El promedio del error está pues acotado por $O(n^{-u})w$, sin invocar el §6.2. Una estimación solo aditiva junto a $n^{-u}=o(w)$ no habría dado la tasa multiplicativa anunciada.
* **Criba de §3.4.** Como $|\mu(l)|=\mu(l)^2$, se tiene $|b_d|\le d\sum_{l\le z}|y_l|=d$. La suma se extiende a todos los índices al pasar al valor absoluto.
* **Diagonal del §5.3.** Por (17), $|\psi_p-b|^2\ll1+|e_p|^2$. Basta una mayoración puntual, aunque $\nu_p$ sea compleja. La diagonal restringida se acota por $\mathbb E1_{\mathcal C}D_A+\sum_p\mathbb E I_p|e_p|^2\ll w_*+n^{-\omega/2}$. No hace falta una igualdad entre la convolución compleja y la mayorante positiva.
* **Variación y vectores.** Con $m=\lceil p/J\rceil$, el coste medio de las diferencias cuadráticas de una máscara vectorial de norma a lo sumo uno es $\le 4(2H_p+1)(m+1)/(2p)\ll H_p/J$. Para $J\le|h|\le p/2$, el módulo de la media de la progresión de fases es $\le p/(2m|h|)\le1/2$. El peso de Parseval es por lo menos uno. En la versión vectorial de (19a) se suma la energía de las coordenadas antes de usar la cota, con los mismos presupuestos de norma cuadrática, diferencias y bordes. Para las partes bilineales se usa Cauchy con la norma euclídea. Sumar una estimación final distinta por coordenada introduciría una dependencia injustificada de la dimensión.

## 3. Siguiente prueba

[El análisis de la tercera familia](../marca_alta/informe.md) permite restringir la búsqueda de un margen con marca a recortes por grado alto. Siguen separados el recuento uniforme de B-227 y la existencia del sesgo necesario.
