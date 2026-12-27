# B-156 · Una misma lista y una brecha entera por encima de 1/2

El [informe](informe.md), SHA-256 `77bf6c36cc4e942150c8a756822dc921b3a28bd1384093efe02fce0c93b6ae50`, queda admitido como prueba escrita en el alcance del [dictamen independiente](../../reviews/cuatroimpactos/informe.md), rama `2f500ebd`. Se usan [B-155](../mascaras_mixtas/alcance.md), [B-151](../dosintrusos/alcance.md) y sus dependencias externas. En B-155 se controla cada marginal por separado. La prueba de B-156 justifica el emparejamiento conjunto.

Para cada constante fija $0<\kappa<55/108$, sean $\rho(u)=\kappa/\log n$ con $\rho$ de Dickman, $y=n^{1/u}$ y $g=\lfloor n\exp(-5\sqrt{\log n})\rfloor$. Para todo entero $n$ suficientemente grande existen una clase por cada primo impar $p\le n/2$ y una lista $H$ de posiciones de $[1,n]$ con estas propiedades.

* Para **todo** corte real $2\le z\le y$, las clases de los primos $z<p\le n/2$ dejan exactamente $H$ sin cubrir. La distancia de cada una de esas posiciones a $\lfloor n/2\rfloor$ es coprima con cada primo impar hasta $y$.
* Sobre esa lista, con las clases inferiores ya elegidas y libres solo las de los primos $n/2<p\le n$, los óptimos fraccional y entero valen $F(H)=|H|$ e $I(H)=|H|-g$.

En el §1 del informe, «una única elección» significa **una misma elección para todos los cortes**. La unicidad literal es falsa. El §7 del dictamen describe elecciones distintas que dejan la misma lista. Se incluye $\kappa=1/2$ y no se incluye $55/108$. Ampliar el soporte de los pasos que llegan a $\pm2\ell$ permitiría poner a prueba el límite del certificado del §10 del dictamen. No se ha acotado el óptimo después de volver a elegir todas las clases, ni se ha deducido una nueva cota general para $\varepsilon_n$.

Se conservan los [controles de autor](verificar.py) y [de revisión](../../reviews/cuatroimpactos/control.py). El segundo detecta en particular el fallo de la lista exacta si se omite el quinto salto en el caso $n=700701$.
