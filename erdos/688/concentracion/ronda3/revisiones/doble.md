# Revisión de doble.md y doble.py

Dictamen favorable. Reproduje la fracción exacta $4499094293730186489/3630000037812500000$ en 6787 tramos.

La demanda compara las sumas sobre los índices positivos y negativos de igual paridad. Al prolongar los pesos por cero, las partes de signo alternado dan dos prefijos de la misma serie convergente y se cancelan casi en todas partes. El logaritmo domina las diferencias de sumas armónicas también cuando uno de los prefijos está vacío. El argumento de superniveles da el signo anunciado. El límite en $\delta$ se usa después de uniformizar el paso de sumas a integrales, así que basta la convergencia para cada $a$ fijo.

La variación del origen en cada retícula lleva a un anclaje en un nudo entero, incluidos los dos extremos. La reflexión conserva las etiquetas de paridad después de invertir el índice. Los extremos de cada tramo se evalúan con los índices del interior, tal como hace extremo. El redondeo por exceso se aplica antes de normalizar.

Para la parte continua la diferencia de dos sumas es a lo sumo $u\operatorname{Var}(f')/8$ porque los dos factores $\alpha(1-\alpha)$ pertenecen a $[0,1/4]$. Con $u=2t$ e integración hasta $1/H$ resulta $V/(8H^2)$. El cálculo de $V$ incluye el salto central y la prolongación por cero en ambos extremos. Para la parte constante comparé los números de términos pares e impares en las dos retículas. En los cuatro residuos de $h$ la diferencia es $c_1-c_0,c_1,0,c_0$. Solo queda añadir el peso completo de la posición central omitida. La extensión a $J>y$ conserva su penalización por el recuento de las dos paridades por separado.
