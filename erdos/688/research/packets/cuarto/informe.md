# C-12 · Control constructivo de δ = 1/4

Codex, familia OpenAI, 26 de diciembre de 2026. Control técnico escrito de las tres notas de ronda 8. Sin red, sin Lean y sin revisión ciega entre familias.

**Dictamen.** No encontré contraejemplo a la extensión. Bajo los resultados clásicos precisados abajo, la distribución agrupada y la criba inicial alcanzan la igualdad. La condición es conservar el centro entero \(0\le b\le n\) para \(n^{1/4}<p\le n/J\), con \(1\le J\le L^A\), \(A\ge0\) y \(\kappa>0\) fijos. En la notación de dos_extremos, el control da \(T=O_{\kappa,A}(1)\) y \(\kappa e^T\le C+AT+o(1)\). Quedan abiertas ambas preguntas de #688.

La precisión más importante al reutilizar cuarto_extremos (3) es **sustituir su hipótesis de distribución completa**. Para \(X=n/3\), cualquier \(\epsilon>0\) fijo acaba dando \(X^{1/2-\epsilon}<n^{1/2-3/(4u)}\). Por eso no se puede invocar literalmente (3) con ese nivel. Su prueba solo necesita la suma de discrepancias para los módulos que genera. Extremo_cuarto sí propone esta sustitución. Explicito por qué funciona y cómo cerrar sin reiterar la criba de Bonferroni.

## Distribución y soporte

Escribo \(r=1/u,\ y=n^r,\ L=\log n,\ t=\log L,\ H=1/2-\lambda r\). Para cada subconjunto de primos \(\mathcal P\subset(y,n^{1/4}]\), el indicador de \(pm\) es 0 o 1, pues \(m\) es \(y\)-liso. La diferencia de principales se acota por
\[
 X\sum_{p\in\mathcal P}p^{-1}\sum_{p\mid d,\ d\le n^H}^{\rm sf}1/\varphi(d)
 \ll XL\sum_{p>y}1/(p(p-1))\ll XL/y.
\]
En la parte no principal, para \(d=ce\) libre de cuadrados, \(c>y\) conductor, la suma inducida es exactamente
\[
 \sum_{pm\le X,\ p\in\mathcal P,\ (p,e)=1,\ P^+(m)\le y}\chi_c(pm).
\]
Aquí \(P^+(1)=1\). Quitar \((p,e)=1\) sería incorrecto. Se fija \(e\) antes de Cauchy. Como \(\omega(c)\le u\), \(\varphi(c)/c\ge1-u/y\), de modo que para \(Q<c\le2Q\) el peso es \(O(1/(Q\varphi(e)))\). Se amplía la familia de caracteres después de tomar módulos. La suma sobre \(e\) cuesta \(O(L)\).

Hasta \(X^{9/10}\) la criba grande de cuarto_extremos (2) y Cauchy cuestan \(O(X^{9/10}+QX^{9/20})\) por franja sin el factor \(1/\varphi(e)\), con exponente máximo \(19/20\) en \(n\). Para el resto el cruce existe porque \(p<\sqrt X<X^{9/10}\). El prefijo \(h\) contiene exactamente un \(p\) admisible y \(h/p\) es \(j\)-liso. La condición \(\sqrt X/j\le h<\sqrt X\) hace que \(j\) sea el primer cruce incluso con repeticiones. El sufijo \(k\) tiene factores en \([j,y]\). En particular \(h\ge\sqrt X/y\) y \(k>X^{2/5}/y\). La fase \(\chi_c(j)\) se acota por uno. Se usan cajas diádicas completas de lados \(R,S\) y se imponen los bordes por indicadores, sin encoger los lados de la estimación al último fragmento.

Para cada uno de los dos cortes \(hk\le U\), al bisecar columnas y extraer en cada nodo la altura común que excede la ya extraída, las proyecciones de los rectángulos del mismo nivel son disjuntas en ambos ejes por monotonía. Así \(\sum_i\sqrt{R_iS_i}\le\sqrt{RS}\). Los dos cortes se restan, aplicando el argumento por separado en las cajas que pueden contribuir al intervalo. Por Cauchy y (2) resulta por nivel
\[
 Q^{-1}\sqrt{(R+Q^2)(S+Q^2)RS}
 \le RS/Q+R\sqrt S+S\sqrt R+Q\sqrt{RS}.
\]
Como \(RS\ll X/j\), los tres primeros términos suman, salvo potencias de \(L\), \(O(X/y+X^{4/5}\sqrt y)\) por \(Q>y/2\). El último suma \(O(Q\sqrt{Xy})\) por \(\sum_{j\le y}j^{-1/2}\le2\sqrt y\). Por tanto el ahorro crítico es \(y^{\lambda-1/2}\) como divisor de \(n\). Con \(\lambda=3/4\) supera toda potencia fija de \(L\), también después de sumar franjas, niveles y \(e\). Esto da extremo_cuarto (1) uniformemente, sin un coste por cada \(p\).

## Criba en el borde

Para un prefijo con límite \(v\) y nivel restante \(h\ge0\), los pesos superior e inferior de cuarto_extremos §2 satisfacen la identidad de primer acierto con las siguientes precauciones.

* En la rama superior se suprimen términos de primer acierto con exponente \(a>h\). Son no negativos antes de restarlos. Para los demás se resta la cota inferior del prefijo abierto en \(a\).
* En la inferior se devuelve cero si \(h+r\le2v\), salvo que el prefijo vacío puede evaluarse exactamente. Si \(h+r>2v\), entonces \(h>v\) y se pueden restar todas las cotas superiores con nivel \(h-a\).
* Cada monomio usa una lista estrictamente decreciente, con suma de exponentes a lo sumo \(H\), y aparece a lo sumo una vez con signo unitario. Su clase es reducida por CRT, incluso cuando se agregan clases ficticias no nulas. No se presupone que todo elemento de la familia sea unidad para todo módulo.

Para comprobar la media, sea \(\ell=\lim F_0=\lim f_0\) de la nota. La identidad \(s(F_0-f_0)=\rho(s-1)\) para \(s\ge1\) se obtiene derivando por tramos. La positividad de la diferencia y las ecuaciones prolongan la monotonía de ambas funciones, de modo que \(0<f_0(3)\le\ell\le F_0(3)=1/3\). En \(U_h,D_h\) el argumento es \((h+r)/v\). Al derivar \(v^{-1}F((h+r)/v)\) o su análogo inferior aparece el argumento desplazado \((h+r)/v-1\). Para la rama superior la derivada se anula si \(v>h\), pues \(v\ge r\) implica \(h+r<2v\). En la rama inferior activa el argumento desplazado supera uno. Los valores iniciales en \(r\) acotan a 1 en la dirección correcta.

La medida discreta con masas \(1/(p-1)\) tiene discrepancia acumulada \(O(1/(rL))\) frente a \(dv/v\), también en prefijos abiertos. Los integrandos \(D_{h-a}(a)\) y \(U_{h-a}(a)\) en sus rangos respectivos tienen variación acotada uniformemente. El primero es decreciente y el segundo producto de dos funciones monótonas acotadas, pues su argumento supera uno. Por sumación parcial cada nodo pierde \(O(1/(rL))\). La suma de los pesos de todos los nodos es a lo sumo \(\prod(1+1/(p-1))\ll z/r\) por unicidad de la lista. La desviación aritmética se paga una sola vez sobre el polinomio final. Para \(z=1/4\) se obtiene
\[
 s=(H+r)/z=2+4(1-\lambda)r,\qquad
 \#\mathrm{supervivientes}\ge|\mathcal B|\{4r f(s)-O(u^2/L)\}-O_B(nL^{-B}).
\]
El intervalo útil es \(1/2<\lambda<1\). En \(\lambda=1\) se pierde la positividad y en \(1/2\) se pierde el ahorro del último término bilineal. Para \(3/4\), \(s=2+r\) y
\[
 4r f(s)=4r\log(1+r)/(\ell(2+r))\ge 4r^2/((1+r)(2+r))\ge r^2
\]
para \(u\ge 8\). El error relativo al último mínimo es \(O(u^4/L)=o(1)\). El error aditivo no se divide por una masa posiblemente nula.

## Cierre y transición de escalas

En un sentido con al menos \(n/3\) posiciones, tomar \(\mathcal P=S\cap(n^a,n^{1/4}]\) con \(a>0\) fijo menor que \(1/4\) garantiza que el único factor mayor que \(y\) es desplazado. Los primos centrados no cubren la distancia y las prohibiciones desplazadas son reducidas. Los finales \(q>n/J\) no dividen esas distancias. Para \(p\in\mathcal P\), eventualmente \(p>y^6\) y \(X/p\ge n^{3/4}/3\). Hildebrand y la monotonía de \(\rho\) dan \(\Psi(X/p,y)\gg_\kappa(n/p)t^6/L\), usando seis veces \(\rho(v-1)/\rho(v)\ge v\log v\) y \(u\log u\sim t\). La desigualdad diferencial de dos_extremos §4 se entiende por la derecha en 1, o casi por doquier al integrar.

En unidades de \(n/L\), el presupuesto de los finales es \(O_A(1+tM)\). En efecto, cada clase final gana a lo sumo dos puntos respecto de sus múltiplos centrados no nulos, y para \(k\le J<y<p\) la condición sobre \(q\) que corresponde a un desplazamiento es una clase reducida. Bombieri–Vinogradov con máximo en prefijos cubre todos los \(p\le n^{1/4}\) y permite sumar sobre \(k\le L^A\) con \(B>A+3\). Los múltiplos de dos finales distintos no se solapan a distancia no nula pues \((n/J)^2>n\). Por tanto, con \(M_{>}=\sum_{p\in\mathcal P}1/p\),
\[
 t^6 M_{>}/u^2\ll_{\kappa,A}1+t\log u+O_B(L^{1-B}),
 \qquad M_{>}=O_{\kappa,A}(1/(t^3\log t))=o(t^{-2}).
\]
Esto usa \(u\sim t/\log t\). Se elige ahora \(a=1/1000\) y \(M_0=M-M_{>}\).

Para cada producto \(d\) de hasta tres desplazados distintos \(\le n^a\), \(X'=n/(3d)\ge n^{0.997}/3>n^{0.99}\) eventualmente. La criba por franjas de dos_extremos §3 cabe en nivel \(0.018<0.02\), ya que \(\sum_{j\ge0}(7+2j)2^{-j}=18\). El único orden impar excepcional identifica la franja, y la pérdida relativa queda debajo de \(e^2\sum_{j\ge0}1/(7+2j)!<1/2\). Alternativamente, basta cuarto_extremos (3) con \(z=a,\ H'=3a,\ \epsilon=1/10\), pues \((H'+r)/a\ge3\), lo que da directamente \(\gg\Psi(X',y)/u-O_B(X'L^{-B})\). Los primos que dividen \(d\) no requieren exclusión porque su clase se ha movido.

El paso crucial hasta \(n^{1/4}\) es una unión solo para los grandes, con \(n^{1/4}\le (X')^{2/5}\) por \(0.997\cdot 2/5>1/4\). Cuarto_extremos (1) resta a lo sumo
\[
 (1+O(1/y))M_{>}\Psi(X',y)+O_B(X'L^{-B})=o(\Psi(X',y)/u)
\]
para \(B\) suficientemente grande, pues \(\Psi(X',y)\gg_\kappa X'/L\). El error aditivo normalizado sumado es \(O_B(L^{1-B}(1+M)^3)\). Con triples, aun usando solo \(1/u\), resulta
\[
 (t^3/u)M_0^3\ll_{\kappa,A}1+t\log u+o(1),
\]
pues las repeticiones cuestan \(O((1+M)^3/y)\) antes del factor \(t^3/u\). Así \(M_0=o(1)\). Ya se puede aplicar la unión a todo \(S\) y conservar \(1-o(1)\) de los lisos. Los pares dan \(t^2M_0^2\ll 1+tM\), luego \(T=O(1)\). Los individuales \(y^2<p\le n^a\) dan \(t^2\sum1/p=O(1)\), y la cola superior ya cumple una cota más fuerte.

Para cada orden fijo \(j\), los productos finales de factores en \((y,y^2]\) satisfacen \(d\le y^{2j}=n^{o(1)}\). Para excluir aciertos basta contar hasta \(n/d\) con los pesos acotados, sin aplicar la distribución a intervalos arbitrariamente cortos. La pérdida es \(O(M)L\theta_d/d+O_B(L^{1-B}/d)\) por cada \(d\). Se absorbe el primer error en el coeficiente de \(\mu\) antes de minorar \(\theta_d\). La paridad se obtiene dividiendo por dos los lisos pares y los dos sentidos cubren el intervalo salvo bordes despreciables. La masa de orden \(j\) es al menos \(\mu\kappa T^j/j!-o(1)\), y la suma se pasa al límite por \(T\) acotado. Para los finales, la variación de los pesos permite la misma sumación parcial que con pesos uno. Por paridad de \(k\) el coste recuperable es \((1+o(1))(M+O(M/y))(\mu\log J+O_w(1))+o(1)\le\mu AT+o(1)\). La diferencia de capacidad de doble §§1–3 aporta \(\mu C+o(1)\). Al dividir por \(\mu>0\) resulta el límite anunciado. Si \(J\) es acotado, el coste recuperable es \(o(1)\), igual que la pérdida de lisos originales, suficiente para transferir los pesos acotados de coste. Dejar \(o(n/L)\) puntos sin cubrir añade solo \(o(1)\) normalizado.

## Dependencias y alcance

Cotejé las deducciones de las tres notas, la referencia local doble.md y la aplicabilidad de coste.md. Ejecuté sin optimización doble.py, que reprodujo en 6787 tramos \(C=4499094293730186489/3630000037812500000<1.23942\). No rehice de manera independiente su certificado ni ejecuté el de coste. La criba grande usada se deduce localmente por transformada de Gauss para conductores libres de cuadrados, separación de fracciones y Parseval como en cuarto_extremos §1.

No localicé los originales externos en el proyecto. Las siguientes son las versiones suficientes asumidas, con rangos cotejados en la aplicación, pendientes de cotejo bibliográfico directo.

* Hildebrand, citado vía Harper §2.1, para \(x\to\infty\), \(\exp((\log\log x)^{5/3+\eta})\le y\le x\), \(\eta>0\) fijo, \(v=\log x/\log y\), da \(\Psi(x,y)=x\rho(v)(1+O_\eta(\log(v+1)/\log y))\) uniformemente. Aquí \(x\) está entre \(n^{0.7}\) y \(n\) para las aplicaciones asintóticas, incluso para cada punto positivo fijo de la malla, y \(\log y=L^{1-o(1)}\).
* De Bruijn para la solución de Dickman igual a uno en \([0,1]\) y \(v\rho'(v)=-\rho(v-1)\) en \(v>1\), con \(-\log\rho(v)\sim v\log v\) cuando \(v\to\infty\).
* Mertens para \(x\ge3\), \(\sum_{p\le x}1/p=\log\log x+c+O(1/\log x)\), y teorema de los números primos \(\pi(x)\sim x/\log x\) al infinito para la capacidad.
* Bombieri–Vinogradov en la versión de dos_extremos §5 para cada \(B>0\), con algún \(C_B\), suma sobre primos \(p\le n^{1/2}/L^{C_B}\) del máximo sobre unidades y \(2\le Z\le n\) de \(|\pi(Z;p,a)-\operatorname{Li}(Z)/(p-1)|\) acotada por \(O_B(nL^{-B})\). Ninguna uniformidad en \(B\) variable.

## Ensayo reproducible

Desde este directorio, ejecutar primero **python3 verificar.py --self-test**. Se cambia \(\lambda\) a 1 y se obtuvo «VIOLATION: umbral u=8 perdida=1 s=2», código 10. Con **python3 verificar.py** se obtuvo CONTROL_OK y código 0. Se comprueban ocho valores de \(u\) entre 8 y un millón, el cruce con multiplicidades para \(X=10^4,y=5,\mathcal P=\{7,11,13\}\) y cuatro restricciones de coprimalidad, y los 256 patrones de acierto para tres elecciones de \(r\), seis niveles y ambas direcciones. Las etiquetas de la criba son exponentes sintéticos. El ensayo de cruce aísla la factorización sin imponer la relación asintótica de Dickman. Estos controles finitos no validan por sí mismos las estimaciones uniformes ni las fuentes externas.

Recibo de la ejecución limitada de packet_gate run, incorporado aquí para conservar solo los dos archivos solicitados.

```json
{
  "exit_code": 0,
  "mem_limit": "2G",
  "script": "verificar.py",
  "script_sha256": "f79578908d1f945d2cfe04411a9105f9377057784143891c37570e17b75d3b24",
  "status": "pass",
  "stdout_bytes": 505,
  "stdout_sha256": "769008733b1da1034b50c5968fd8a6a034f10dbf92db27e90be80f05e0f00227",
  "stdout_tail": "u=8 ahorro=1/32 (0.03125) cota*u\u00b2=256/153\nu=10 ahorro=1/40 (0.025) cota*u\u00b2=400/231\nu=20 ahorro=1/80 (0.0125) cota*u\u00b2=1600/861\nu=40 ahorro=1/160 (0.00625) cota*u\u00b2=6400/3321\nu=100 ahorro=1/400 (0.0025) cota*u\u00b2=40000/20301\nu=1000 ahorro=1/4000 (0.00025) cota*u\u00b2=4000000/2003001\nu=10000 ahorro=1/40000 (2.5e-05) cota*u\u00b2=400000000/200030001\nu=1000000 ahorro=1/4000000 (2.5e-07) cota*u\u00b2=4000000000000/2000003000001\ne=1 cruces=76\ne=7 cruces=49\ne=11 cruces=51\ne=77 cruces=24\ntruncamientos=9216\nCONTROL_OK\n",
  "stdout_truncated": false,
  "timeout_seconds": 10.0,
  "wall_seconds": 0.07
}
```
