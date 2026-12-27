# B-225 · Opciones para toda la banda

Se acepta la [nota de Codex](../lectura_global/nota.md) sobre las consultas de [B-221](../lectura_global/alcance.md), con las precisiones que siguen. La salida conservada del [primer dictamen de Opus](dictamen.md) comienza en §3.2 y cubre los §§4–7. Se realizó una [segunda revisión](inicial.md) de los §§1–3.2 sobre las mismas fuentes. Las [huellas del primer examen](dictamen.sha256) y las del [segundo](inicial.sha256) se comprobaron en la rama integrada. En ambos [registros](registro.json) de [Claude Code](inicial.json) constan Opus 5.6, 5.5 y 5. En la tabla uso los intervalos racionales reproducidos por el orquestador. Las aproximaciones impresas por el revisor son orientativas.

## Alcance para las clases de los enteros

Tomemos los primos $\mathcal R$ con exponente en $(0{,}368,0{,}499]$ y una clase fija por primo. Se supone que su pérdida normalizada $W$ tiende a cero. Sea $\epsilon=W+n^{-0{,}002}$. En el orden de los primos que quedan tras retirar $h$, admitimos todos los pares $I,J$ de intervalos disjuntos de masa recíproca al menos $\mu$, con $\mu\le s_{\mathcal R}/4$ y $\sqrt\epsilon\log(2/\epsilon)=o(\mu)$. El precio de una clase $z$ de $h$ es el de §2.1, obtenido del promedio del grado de $I$ dividido por $1+D_J$, con la normalización indicada allí.

Para cada $h$ se toma la unión de las listas de clases con precio $\le\tau$ al variar las consultas. Para las medias se agrega la clase propia si faltase. Para las garantías se pide a la vez que la clase propia sirva **para todas** las consultas y que la unión contenga a lo sumo $k$ opciones.

| Banda de exponentes | $k$ | Cota estricta de la media límite superior si $\tau\to0$ | Si $\tau=1/100$ | Límite inferior de la proporción a $1/100$, mayor que |
|---|---:|---:|---:|---:|
| $(0{,}490,0{,}499]$ | 39 | 39,2115338891 | 39,5988882016 | 0,0102849179 |
| $(0{,}390,0{,}499]$ | 3 | 3,8218723442 | 3,8504779590 | 0,0498406803 |
| $(0{,}368,0{,}499]$ | 3 | 3,2838225111 | 3,3069738586 | 0,2310087138 |

Cada promedio o proporción usa pesos $1/h$. **La última fila garantiza más del 23,10 % de la masa, sin asegurar esa fracción del número de primos.** Las cotas del límite inferior de $\log |E_G|/\log n$ son mayores que $0{,}4900917330$ en la primera fila y $0{,}3948201880$ en las otras dos. El presupuesto de adicionales es común y no se suma sobre bandas que se solapan.

## Qué se corrige y qué se comprobó

* En §1 de la nota el perfil de $Q$ se fija **antes** de hacer el recuento y es común a todas las clases. El testigo $J$ sí puede variar con $(h,z)$. Rechazo la frase de la segunda revisión que permite variar también el perfil. La prueba necesita el mismo vector en la gran criba.
* En (2), para acotar $|D_J-r_J|/(s_J(1+D_J))$ en $d\ge2$ basta separar $1/\mu$ y $|r_J|/\mu$. El primer sumando tiene norma dos a lo sumo $\sqrt W/\mu$ tras restringir y el segundo se controla por el máximo de los contrastes. Incluir los cortes originales de B-221 exige que los dos intervalos elegidos satisfagan las cotas de masa, en particular que $\mu\le s_P$ para usar $P$ completo.
* Se conserva el sentido de las fórmulas de §2.3. Las aproximaciones de la nota para las medias están truncadas hacia abajo. En esta tabla se ha elevado cada una en $10^{-10}$ para que sea un mayorante estricto. Para las garantías se conserva el truncado original. El [control de Codex](../lectura_global/control.py) se repitió en ambos modos de Python. El [contraste adicional](contraste.py) calcula directamente el signo de la cuadrática en los extremos y usa logaritmos para los exponentes. Rebajar la primera cota una unidad en la última cifra da código 10.
* Las garantías sobre las clases propias usan tolerancia positiva fija, o condiciones que controlen la relación entre el error y la tolerancia. La columna de media para $\tau\to0$ no garantiza la presencia de la propia en la intersección.

En los modelos de §§3–7 se acepta que las constantes límite se alcanzan por separado, con las marginales especificadas. En el modelo de $n$ sitios las cuotas de parejas exigidas tienen **al menos una etiqueta activa**. No se prescribe toda la distribución de parejas de dos inactivas. Ni este modelo ni el ponderado proporcionan progresiones en el intervalo. La diferencia en ternas de §7.2 distingue ambas situaciones. Sigue pendiente impedir que exista una primera clase común en el régimen $W\to0$.
