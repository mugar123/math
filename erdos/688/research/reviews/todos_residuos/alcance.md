# B-201 · Desviación conjunta de todos los residuos

26 de diciembre de 2026. Acepto el [§7 de la revisión de B-196](../choque/informe.md) con las precisiones del [segundo dictamen](informe.md) hasta §4.3. Se volvieron a ejecutar los dos programas de revisión en modo normal y optimizado, también con el fallo provocado. En $n=539$ suprimir el error de borde de la desigualdad de frecuencias deja un exceso de $208/290521$. Es una prueba escrita.

Sean $\mu=E U_A$ y $s=s_A$. En las bandas de [B-196](../../packets/choque_entre_bandas/alcance.md), el presupuesto de cuadrados incluye **todas** las clases de cada primo superior. Al retirar las frecuencias inferiores y la frecuencia cero, se obtiene
$$
 \sum_{q\in T}\frac1q\sum_{z\bmod q}(qE X_{q,z}U_A-\mu)^2
 \le \mu(1-\mu)-s(1-\mu)^2+O(\rho).
$$
Se conserva $\mu$ en la suma. En los exponentes $(0{,}368,0{,}390,0{,}499)$, la suma del cuarto menor coste por primo dividida término a término por el primo supera $0{,}00032226$ eventualmente. A lo largo de una sucesión donde la suma de los primeros costes con los mismos pesos tiende a cero supera $0{,}00043134$ eventualmente.

En §7.2 se conserva la cota absoluta de energía de las listas aun cuando su masa $\beta$ sea pequeña. Si es cero, la energía es cero y no se divide por la masa. Para $\beta>0$ solo se obtiene de ese argumento $w_A\ll\theta/\beta+\rho$ sin una nueva hipótesis. Una cota inferior fija positiva para $\beta$ recupera el orden previsto. Para que $w_A$ tienda a cero basta $\theta=o(\beta)$.

El ejemplo abstracto del §5 del revisor y las ampliaciones del §6 quedan pendientes de otro dictamen. No se concluye una cota positiva sobre los primeros ni sobre los terceros costes agregados en los enteros.
