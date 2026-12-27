# B-309 · Decidir 599 y prolongar la tabla a 630

Orquestador de Codex, 27 de diciembre de 2026 UTC. Prueba de autor con verificación entera reproducible. Sigue la petición de explorar las [soluciones parciales de cobertura](../../prior_work/parciales-27.md).

## 1. Resultado

En cada tamaño $599\le n\le630$, las clases de los primos en $[7,n]$ no pueden cubrir $[1,n]$ eligiendo una por primo. Con las [coberturas de B-307](../tabla_fija/coberturas.json) para primos desde 5 resulta

$$
L(n)=5,\qquad \varepsilon_n=\frac{\log 5}{\log n}
                 \qquad(599\le n\le630).                          \tag{1}
$$

El exponente es el supremo, pues al alcanzarlo el extremo inferior estricto ya excluye el 5. Junto con B-307 se obtienen valores exactos para **todos** los enteros desde 239 a 630, y la imposibilidad del 7 para todos los tamaños hasta 630. Cada bloque se prueba entero aunque se incorpore algún primo al avanzar. No se presupone que los tamaños admisibles sean monótonos al cambiar el conjunto de primos.

En **599** ya se sabe algo más. Incluso cuando el 7, el 11 y el 13 aciertan todos en 300 hay cobertura fraccionaria por [B-307, §5](../tabla_fija/informe.md), pero no puede ser entera. La primera pregunta del encargo era si el 17 bastaba para eliminar los prefijos supervivientes en 599. Se comprueba que sí, sin dar por supuesta la optimalidad de ningún problema lineal.

## 2. Cómo excluir lo que sobrevive a los precios

Fijamos $[b,r]$ de tamaños y una sucesión de primos consecutivos que comienza en 7 y termina a lo sumo en $b$. Llamamos **fase** del prefijo de primos $P$ a un entero $u$ módulo $S=\prod_{f\in P}f$. Representa las clases $u\bmod f$ para todos los $f\in P$. Por el teorema chino se representan todas las elecciones posibles. A cada nivel, $A$ contiene todas las fases de ese prefijo que aún podrían aparecer en una cobertura de algún tamaño del bloque. Inicialmente $P=\{7,11\}$ y $A$ son todos los residuos módulo 77.

Al incorporar el primo siguiente $p$, primero se forma

$$
       A'=\{u+jS:0\le u<S,\ u\in A,\ 0\le j<p\}.                   \tag{2}
$$

En efecto, cada extensión está representada una vez en esa lista, pues su representante en $[0,pS)$ tiene cociente y resto únicos al dividir por $S$. A partir de aquí se usa $P'=P\cup\{p\}$ y $S'=pS$. Ninguna fase descartada antes puede corresponder a una extensión admisible.

Una hoja es un par $(a,w)$ con $0\le a<S'$ y $w$ un vector de $m$ enteros no negativos, $p\le m\le b$. Las longitudes pueden cambiar incluso dentro del mismo nivel. Se comprueba

$$
\begin{gathered}
 w_x=0\quad\text{si } f\mid (x-a)\text{ para algún }f\in P',
       \qquad 1\le x\le m,\\
 \Delta(w)=\sum_{x=1}^{m}w_x-
 \sum_{\substack{p<t\le r\\t\ {\rm primo}}}
       \max_{c\bmod t}\sum_{\substack{1\le x\le m\\x\equiv c\bmod t}}w_x>0.
                                                                    \tag{3}
\end{gathered}
$$

Se borran entonces de $A'$ todas las fases

$$
           a+h,\quad h+m+1-a\pmod{S'}\qquad (0\le h\le b-m).       \tag{4}
$$

La justificación es la de [B-307, §3](../tabla_fija/informe.md). Una hipotética cobertura en una de esas fases induce una en $[1,m]$ mediante $x\mapsto h+x$ o $x\mapsto h+m+1-x$ respectivamente. El prefijo se transforma en las clases de $a$, y cada primo posterior puede contribuir a lo sumo el máximo pagado en (3). Todos los pesos positivos deben estar cubiertos por esos primos posteriores. Esto contradice la desigualdad estricta. Si falta algún primo que sí se pagó hasta $r$, su contribución es cero y la cota sigue valiendo.

Se pasa al nivel siguiente con lo que quede en $A'$. Si termina vacío, la hipótesis inductiva prueba que no hay cobertura en ningún tamaño del bloque. No hace falta que los conjuntos borrados por las hojas sean disjuntos, ni que $a$ estuviese en $A'$. Al aplicar (2) sí se levantan **todos** los elementos restantes. Así se puede usar un prefijo muy largo solo en un número pequeño de casos.

## 3. Lo que certifican los datos

En [datos.json.xz](datos.json.xz) cada bloque tiene la forma $[b,r,13,\text{niveles}]$. Cada nivel consta del nuevo primo $p$ y la lista de hojas. No se suministran ni se aceptan como axiomas las fases que sobreviven. El verificador las reconstruye. El margen mínimo de (3) es 1 en todos los niveles.

| Tamaños | Nuevo primo | Fases tras (2) | Hojas | Fases restantes |
|---|---:|---:|---:|---:|
| 599 a 600 | 13 | 1001 | 116 | 13 |
| 599 a 600 | 17 | 221 | 24 | 0 |
| 601 a 606 | 13 | 1001 | 125 | 125 |
| 601 a 606 | 17 | 2125 | 124 | 0 |
| 607 a 612 | 13 | 1001 | 130 | 173 |
| 607 a 612 | 17 | 2941 | 160 | 0 |
| 613 a 616 | 13 | 1001 | 128 | 237 |
| 613 a 616 | 17 | 4029 | 233 | 15 |
| 613 a 616 | 19 | 285 | 23 | 0 |
| 617 a 618 | 13 | 1001 | 115 | 373 |
| 617 a 618 | 17 | 6341 | 377 | 73 |
| 617 a 618 | 19 | 1387 | 82 | 0 |
| 619 a 630 | 13 | 1001 | 115 | 601 |
| 619 a 630 | 17 | 10217 | 722 | 135 |
| 619 a 630 | 19 | 2565 | 161 | 4 |
| 619 a 630 | 23 | 92 | 25 | 0 |

Por ejemplo, en 619 a 630 quedan cuatro fases de las $323323$ posibles al llegar al 19. Solo hay que levantar esas cuatro con el 23. Las 92 extensiones se descartan con 25 hojas. El número de hojas de esta tabla indica el coste de la prueba guardada. No es una cota inferior sobre el coste de otras pruebas posibles.

### Control de la suma por clases

El [verificador](verificar.py) usa base $B=2^{32}$ y $W=\sum_{i=0}^{m-1}w_{i+1}B^i$. Los pesos son no negativos, con $\sum w_x<B-1$ controlado en cada hoja. Para calcular el máximo de un primo $t$ se repite

$$
             z\longmapsto (z\bmod B^t)+\lfloor z/B^t\rfloor
$$

desde $z=W$ hasta que $z\le B^t-1$. Cada paso desplaza todos los dígitos de índice al menos $t$ exactamente $t$ posiciones hacia abajo y deja en su lugar los inferiores. No hay acarreos porque el total de todos los dígitos es menor que $B-1$, y por tanto ese mismo total se conserva. El índice ocupado más alto disminuye mientras se itera. Al final los dígitos son las sumas por clase del índice $x-1$ en lugar de $x$. Ese cambio permuta las clases y no afecta al máximo. En los datos el mayor total es 20417211. Se comprobó también (3) con una acumulación directa sin empaquetar sobre las 2660 hojas, y se obtuvieron los mismos recuentos por nivel y márgenes mínimos.

### Búsqueda

[tree.py](busqueda/tree.py) pide propuestas de precios a [dual.cpp](../tabla_fija/busqueda/dual.cpp) de B-307, redondea y evalúa de nuevo la desigualdad entera. Se prueba a acortar el extremo de la lista mientras se mantenga la desigualdad, con un tope de doce sitios. Al suprimir $w_m$, se resta de la suma total y también de la clase que lo contenía en cada primo. Si esa clase alcanzaba el máximo hay que calcularlo de nuevo. El programa se detiene en el primer fallo al suprimir. Parar ahí es una heurística, pues cada máximo puede disminuir pero el margen no tiene por qué ser monótono. No se deduce imposibilidad de buscar otra hoja.

El buscador ordena los representantes aprovechando la reflexión $x\mapsto b+1-x$ en la fase de la ventana original. El verificador utiliza (4) con la longitud efectiva de cada hoja. Si se rechaza una propuesta, conservar la fase para un nivel posterior siempre es lícito. Si al final quedaran fases, el certificado se rechazaría.

## 4. Controles y alcance

En esta carpeta se ejecutan sin dependencias externas

~~~sh
python3 verificar.py --detalle
python3 -O verificar.py
python3 verificar.py --self-test
python3 -O verificar.py --self-test
~~~

El resultado positivo es `CONTROL_OK 599 630 6 2660` con código 0. En el control de fallo se salta un primo del prefijo, se anula el precio total, se cobra un sitio ya cubierto y se omite el último nivel del primer bloque. Cada cambio ha de rechazarse por la razón prevista. La salida comienza con `VIOLATION:` y el código es 10. Se vuelve a generar la búsqueda desde el proyecto completo con `bash busqueda/repetir.sh` en una carpeta temporal con GCC y Python. La prueba no depende del método de búsqueda.

Se repitieron el caso 43 y el [control de B-307](../tabla_fija/verificar.py), incluidas las cantidades de su mezcla en 599. La revisión de fuentes no empleadas fue parcial. Los antecedentes de pesos, la distinción de cortes y las atribuciones se recogen en el [informe de B-307](../tabla_fija/informe.md). Lote 186, referencia local 3601cb1fcd542904f432fb1b1a3e3f56826f4b20, copia 206b61b99cf63c5bf8296a4549cd3a10cf72b47d con la reserva, estado 115, prioridad 14 y catálogo 238. Se siguió el procedimiento de la guía de agentes sin un servidor Git asociado al proyecto.

~~~text
1363a41ce3f80752e5b18d6d170658c107a027b8e6280b262ac2d05d4d4df63c  tabla_fija/informe.md
b20d2d57decf70cfdc2515f15876572085f285ba486eea7f2884a6ba1371c88f  tabla_fija/verificar.py
3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66  tabla_fija/exclusiones.json
f00a83f98c716ed3275d6085a73cdddacaf209655d9f150ef0ac703a0445765a  tabla_fija/barrera.json
0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742  tabla_fija/coberturas.json
65486eb00d8efc0898df7d3b408453fafe7e3e7f90df5b7720276e40ade10928  tabla_fija/busqueda/dual.cpp
3398c56cee6165282885a2fd64e2a6c035239d036febfca51e8c1081971816c2  tabla_fija/busqueda/gradiente.py
21396240003973c920442a2b76f1f241fcb71b3bd221b2b58277d8d22a7abe33  datos.json.xz
d285e600af96bfc2d309954b086631362a0dd69d615f9da1fc444c838fd2c45e  verificar.py
~~~

La barrera de tres primos queda superada en 599, incluso comenzando con la fase de 300. La extensión a tamaños mayores requiere controlar el crecimiento de las ramas o aportar exclusiones adicionales. El resultado es finito, sin mejora de la constante $1/e$ y sin prueba Lean en este paquete.
