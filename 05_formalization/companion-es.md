# Guía de formalización del relleno de superficies trianguladas

Juan Pablo Traverso Gianini · Preprint 1.0 · 31 de diciembre de 2026

[DOI 10.5281/zenodo.25820185](https://doi.org/10.5281/zenodo.25820185) · [GitHub](https://github.com/jtraverso/surface-fillings)

Investigador independiente, Santiago, Chile · [jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

[PDF](https://github.com/jtraverso/surface-fillings/blob/main/05_formalization/companion-es.pdf) · [LaTeX](https://github.com/jtraverso/surface-fillings/blob/main/05_formalization/companion-es.tex) · El PDF conserva la composición de las fórmulas y la numeración original.

## 1 Cómo leer un certificado
Para comprobar el Teorema 1.1, comience por `Queue.Shell.surface326`. Su conclusión remite a dos definiciones. Abra `ChainResult290` para ver qué se exige al relleno en cada terna y en cada vértice. Abra `budget326` para ver el coste exacto. El testigo de este teorema es una cadena finita. El del Teorema 1.2 registra cómo adjuntar las asas. Los dos usos del mismo argumento de corte dan garantías distintas.

Omitimos el prefijo `Filling.` y abreviamos los nombres cuando el sufijo identifica una única declaración. El registro de demostraciones indica el módulo y el número de línea de cada entrada. En el archivo congelado, `Final326` importa los resultados matemáticos y `Audit326` importa ese módulo y ejecuta la última serie de consultas de axiomas. El objetivo predeterminado de Lake, `Filling`, solo cubre la biblioteca base.

## 2 Convenciones de entrada y salida
`PLInput.Triangulation` recibe facetas no vacías, un soporte baricéntrico preconexo y una enumeración cíclica del enlace en cada vértice. La condición poligonal identifica todas las facetas incidentes e implica que su cardinalidad es tres. El complejo de cadenas de `SurfaceRank` usa funcionales sobre cocadenas de aristas. Evaluar en una arista da su coeficiente. La dimensión del cociente se calcula sobre $\mathbb F_2$ incluso para superficies no orientables.

`Boundary288` comprueba cada subconjunto de tres elementos del tipo de vértices de destino. La paridad impar del número de cocaras equivale a pertenecer a la copia de la frontera. Restringir el destino a su soporte da un tipo finito de tamaño a lo sumo cuatro veces el número de tetraedros. El teorema permite así vértices nuevos y conserva las identidades de los vértices iniciales. No exige que la cadena resultante sea una variedad.

### 2.1 Por qué los resultados se aplican a las mismas superficies
La familia de la Sección 6 proporciona inicialmente una `PLInput.Surface`. Su hipótesis de enlace es la preconexión del soporte del enlace. La entrada del Teorema 1.1 exige una enumeración cíclica concreta. La conversión funciona en toda superficie de ese tipo.

Para un vértice $x$, `Links.nearLoop` usa los dos triángulos en cada arista para dar grado dos en el enlace a cada vecino. Por `PLInput.propagate`, un subconjunto constante a través de las aristas del enlace es constante en el enlace. Para orientar ese ciclo, `Links.turn` prescribe un paso $a\to b$. Si $c$ es el otro vecino de $a$, el caso triangular es inmediato. En otro caso se elimina $a$, se sustituyen las dos aristas por $cb$, se orienta el ciclo más corto con $c\to b$ y se inserta $a$ entre ellos. Se reutiliza `Queue.Shell.cut288`.

La permutación resultante tiene una órbita porque las dos direcciones agotan los vecinos en cada vértice. Las funciones `Links.linkOrder` y `Links.polygonal` recuperan todos los triángulos incidentes. La igualdad de `Links.realize` vale por reflexividad. La aplicación anterior en `Links.family_fill` conserva el área $72g+30$ y el rango $2g$.

## 3 Cómo depende el coste del rango
En el rango $a>0$, un mismo corte satisface dos cotas de longitud. La primera cuenta los vértices disponibles. La segunda se obtiene de dos paseos con el mismo dardo inicial y el mismo destino. Por tanto, pagamos el menor coste. Una capa producto conserva el rango y un corte lo reduce. La suma puede cobrar cada rango positivo a lo sumo una vez.
$$
 \lambda(a)=\min\{53a+2,108\lceil\log_2(3a)\rceil\},\quad
 \mathcal B(b)=\sum_{i=1}^b\lambda(i),\quad
 \mathcal D(g)=\sum_{i=1}^g\lambda(2i).
$$
Las definiciones correspondientes son `Final.toll`, `Final.full` y `Final.evenCost`. La última suma basta para una superficie orientable porque cada corte elimina dos unidades de rango. Con $u(n)=\lfloor\log_2(n+1)\rfloor$, las declaraciones `scale_full` y `scale_even` dan
$$
 \mathcal B(b)\le140b u(b),\qquad \mathcal D(g)\le187g u(g).
$$
### 3.1 Cadena binaria y construcción PL relativa
Sea $\varepsilon=b\bmod 2$. La frontera prescrita en `surface326` cuesta a lo sumo
$$
\begin{aligned}
 U(m,b)&=164794m+326400\mathcal B(b)+1958400b+9396\varepsilon\\
       &\le164794m+47663796b u(b).
\end{aligned}
$$
La segunda línea se deduce de `Final.envelope`. Las cotas puntuales son $21d_Y(x)$ y $\max\{182,1944\varepsilon\}$ para vértices originales y nuevos, respectivamente. Cuando $b$ es impar, el cierre de un extremo proyectivo da la frontera binaria exacta. En la Proposición 5.1 la construcción relativa conserva ese extremo. Su certificado `Queue.Shell.a9_full326` incluye la comparación de la frontera marcada y la cota $U(m,b)+84m$ para el número final de índices.

### 3.2 Cuerpo de asas directo
En `Final.direct` las hipótesis dan una orientación integral coherente de las caras y rango $2g$. La conclusión aporta un certificado geométrico `Triples.A7` sin extremos residuales y las desigualdades
$$
 L\le \mathcal D(g),\qquad 576p+112m\le3312m+6400\mathcal D(g).
$$
El collar exterior cuesta $112m$. Para $g\ge1$, `Final.oriented_savings` conserva la diferencia $324-108=216$ en el rango dos. Al multiplicar por $6400$, la cota $691200J(g)$ se reduce en $1382400$. La estimación alternativa de `Final.envelope` es $1196800g u(g)$. Ninguna de estas estimaciones impone una cota de carga.

### 3.3 Geometría y marcas
El modelo intermedio registra cámaras, permutaciones de pegado, enlaces de vértices, cartas locales y componentes expuestas. Para historias bilaterales la descripción por asas se aplica a ese modelo. La comparación de la construcción relativa final llega al modelo de banderas con collar de retorno. Incluye una identificación PL del retorno con un producto y la absorción de dos capas adicionales sobre la componente original. La absorción transporta la superficie exterior marcada como conjunto. La otra componente se sigue mediante caras expuestas e igualdades de nombres. No se afirma que una sola comparación fije ambas componentes punto a punto en todas las etapas. El proyecto expresa la linealidad a trozos mediante cubrimientos finitos de gráficas de aplicaciones por piezas convexas compactas.

### 3.4 Comprobación de los enlaces en el doble
Para la esfera terminal la prueba formal retira una cara y divide el disco por lados libres. Cada arco de $k=1,2$ aristas tiene al menos $k+1$ vértices porque las esquinas del triángulo son distintas. La característica de Euler uno obliga a que ambas partes sean discos con intersección igual al arco. La comprobación siguiente sigue los enlaces al restituir las identificaciones.

Podemos verificar la condición local de variedad durante el pegado. En el doble por las caras libres, sean $C$ las banderas de la primera subdivisión. Para un conjunto no vacío de colores $A$, escribimos $n_A$ para el número de clases con esos colores protegidos. Ponemos $r=\sum_i n_{\{i\}}$ y $v=\sum_{|A|\ge2}|A|n_A$. Cada cámara de la segunda subdivisión se indexa por una cadena de cuatro conjuntos de colores no vacíos. Su único conjunto unitario especifica su raíz. Así $r$ cuenta raíces y $v$ cuenta pares formados por una raíz y un vecino de ella. Sea $b_x$ el primer número de Betti módulo dos del enlace de la raíz $x$. Al sumar (2.1) sobre los enlaces de las raíces obtenemos
$$
 24|C|+4r=2v+2\sum_x b_x .
$$
El factor 24 cuenta las nuevas cámaras por cada primera bandera. Cada una aporta un triángulo al enlace de una raíz. Los demás enlaces subdividen esferas alrededor de caras de dimensión positiva. Al coser dos parches, las clases protegidas afectadas encuentran a sus parejas en pares distintos. En el doble una clase tiene dos levantamientos salvo que alcance una cara libre. Solo las clases emparejadas que aún llegan a la frontera libre contribuyen a la disminución. Si $r$ baja en $j_0$, entonces $v$ baja a lo sumo en $2j_0$. Cada incidencia perdida se proyecta en una raíz perdida y queda especificada por una de las dos direcciones del borde en ella. Para el punto medio de una arista estas opciones son sus extremos. En una componente cerrada no hay borde. Esto conserva $24|C|+4r\le2v$, de modo que todos los $b_x$ no negativos se anulan. Los enlaces de las raíces son superficies cerradas y conexas. A rango cero cada una es una esfera.

### 3.5 ¿Qué sólido da la construcción?
Aquí importa distinguir entre el registro de los cortes y el relleno. En `Final.direct327` los datos de entrada son la triangulación, una orientación coherente y la igualdad $b=2g$. La conclusión `Triples.DirectFilling327` da los tetraedros finales junto con una inyección de los vértices originales. La imagen de cada triángulo inicial es un triángulo expuesto. El mapa de `Triples.boundaryCopy327` extiende por cero las coordenadas baricéntricas y las recupera por restricción.

La bola inicial es el cono sobre la esfera formada por dos discos. El mapa de `Handle.terminal_marked327` lleva la superficie terminal sobre la base del cono. El transporte de cada adjunción de un asa por este mapa da `Handle.from_fixed_ball327`. Tras absorber las dos capas de prismas, `fullSkin327` identifica toda la frontera del atlas con la superficie marcada. La igualdad $b=2g$ excluye por paridad un extremo proyectivo adicional.

Para ver por qué la elección del recorrido entre cámaras es irrelevante, consideremos un camino de $C$ a $D$. El factor de cruce se calcula a partir de los dos índices de las caras omitidas y de la permutación de pegado. Según `Seams327.transport`, el producto de los factores es $w_Cw_D$. En particular, ningún camino cerrado intercambia las hojas. El cambio puntual de etiquetas de `Seams327.productChart` pasa al cociente en ambos sentidos. Su especialización `sheetChart327` se proyecta sobre el mismo sólido que lleva la frontera. La prueba de `Triples.physical327` reúne estos datos. Se obtiene una presentación mediante una bola con asas. Aquí no hace falta clasificar todas las presentaciones PL de un género dado.

Para la construcción relativa, `Queue.Shell.history327` conserva la historia con rutas y su coste efectivo. En `Queue.Shell.layers327` la misma historia da el atlas de frontera del Lema 3.1, la tabla inyectiva de caras y las capas de la Proposición 5.1. La superficie marcada se sigue como conjunto. El extremo adicional, cuando existe, conserva las etiquetas de sus caras.

## 4 Ciclos binarios de dimensión dos
La entrada `Pairs.Cycle` exige ternas distintas e incidencia par en cada par. La construcción de `Pair300` asigna una clave distinta a cada pareja de lados. La demostración formal primero forma las banderas y luego separa los enlaces de vértices en las partes cerradas. El artículo separa primero las esquinas. En ambas descripciones los nombres originales, los lados emparejados y los triángulos especifican las banderas. En `Rank312`, `Pairs.Pairing.four` encuentra cuatro nombres antiguos distintos en cada componente. Con $f_i=6m_i$ banderas, `paid_rank` da $12(b_i+2)\le f_i$. La otra estimación usa peso uno en los vértices antiguos en `Excess301`.

Sean $E=\sum_x(d_Z(x)-6)_+$, $r=\lfloor m/2\rfloor$ y $e=\lfloor E/6\rfloor$. El teorema `Pairs.Closing.adaptive53` da un único testigo para el menor de dos presupuestos. El término común paga la subdivisión y el retorno a los nombres originales.
$$
 |Q|\le988768m+\min\left\{
 \begin{aligned}
 &1967796r+326400\mathcal B(r),\\
 &30192000r+326400\mathcal B(e)
 \end{aligned}\right\}.
$$
Las cargas son a lo sumo $45d_Z(x)$ y $1944$. Para un entero $C\ge0$ con $Et_E\le Cm$, donde $t_E=2+\lceil\log_2\max\{1,E\}\rceil$, el teorema `Closing.linear53` da $(16084768+5875200C)m$. Si todos los grados son a lo sumo seis, `Closing.six53` da $16084768m$. La Sección 10 deduce en el texto la estimación con $E\log_2(E+1)$ a partir de la segunda rama. El cálculo ponderado sobre los reales también es independiente.

## 5 ¿Qué historias abarca el recuento?
El tipo `Quotient F.shape` cuenta una vez cada tipo sin marcas. Una historia de `Flexible.Path` puede elegir un atlas admisible en cada capa. Las filas siguen obligadas a respetar el corte físico. Basta un registro corto de una presentación para incluir su tipo en el conjunto excepcional. Fuera de ese conjunto, las cotas inferiores se aplican por tanto a toda historia permitida de toda presentación.

La cota superior simultánea lleva el cuantificador opuesto. Para cada presentación de una superficie con $m=72g+30$ caras, `Final.upper_all` construye una historia con $L\le\mathcal D(g)$. En género cero tiene $p=30$. Para $g>0$, satisface
$$
 9p+3692\le100\mathcal D(g)+3600g,\qquad L\le187g u(g),\quad p\le2238g u(g).
$$
### 5.1 Una cota sin tipos excepcionales
El espacio de nombres `FirstMesh` usa los dos lados del corte real. En `Class313` un ciclo tiene coeficientes iguales en los dos dardos de cada arista e incidencia par en cada vértice. El cociente se toma por los saltos de los etiquetados de caras. En `Fan313` las posiciones numeradas de cada lado identifican el radio cuya pendiente se suma en un vértice del borde. La inducción de `Lift313` sirve así incluso cuando cortes posteriores atraviesan tapas anteriores. Demuestra la independencia lineal en este grupo de homología concreto.

La aplicación de `FirstMesh.trace_map` toma valores en la imagen del espacio de ciclos sobre los vértices afectados. En `Split313` el lema `compSetoid_le` importado de Palomar propaga una etiqueta de cara por el dual conexo. Esto demuestra la independencia de las fronteras de las caras internas. Luego `Count.dim` acota la dimensión de la imagen por $3|U|/4$. Para cinco vértices, Lean acota el grado de cada vecino de un vértice universal por $f+1$, de modo que $2e\le8+4f$. Para $f\le2$ se obtiene $e-f\le6$, y para $f\ge3$ usamos $e\le10$.

La condición numérica `TraceHyp` de la nota anterior es ahora un teorema para toda presentación. `Block313` proporciona tres coordenadas por unidad de exceso mediante la forma reducida de incidencia de un grafo tetraédrico. Son coordenadas abstractas. No se exige que la superficie contenga una copia de ese grafo. La incrustación se aplica a toda la imagen soportada una vez acotada su dimensión. La prueba de `FirstMesh.compensation` en `Charge314` usa `traceHyp` y la cota previa `Spine.enough`. Una capa de rango $b$ aporta al menos $48b$ por encima de su pérdida de área. El primer aporte basta para obtener $p+286L\ge1032g+30$.

La traza y la primera capa producto dan conjuntamente, para $g\ge1$,
$$
 36g\le167(L-3g)+7,\qquad 5L\ge16g,\qquad
 p\ge78g+30+2\lceil g/3\rceil.
$$
### 5.2 Lectura de las dos filas del Teorema 1.3
Sean $X=m+2L$, $V=p-X$. La función `Compact.Joint.rate` codifica el entero $D$ del artículo. El lector terminal usa la primera rama solo cuando las capas producto no aportan volumen adicional. Las dos fórmulas expresan la parte entera mediante división entera.
$$
\begin{aligned}
 B_+&=\min\{775X+1032V,751X+2305V,1947X\},\\
 D&=\begin{cases}
 \lfloor(3737X+2570L)/1280\rfloor & V=0,\\
 \lfloor(B_++514L)/256\rfloor & V>0.
 \end{cases}
\end{aligned}
$$
La prueba comparte la permutación entre todos los bloques. Intervienen `Compact.Terminal.endReader` para la superficie terminal, `Compact.BinaryRim.terse` para las tapas solapadas y `Compact.Joint.universal` para la capa producto. El recuento `Compact.Joint.pack` acota el número de tipos de coste a lo sumo $k$ por $g!\,2^{k+16g+27}$.

Para género positivo sean $h=\lfloor\log_2g\rfloor$, $H=gh$, $S=H+g$. En género cero las tres cantidades valen cero. Cada fila tiene su propio conjunto excepcional.

| Fracción máxima | Cota del registro | Consecuencias para $g>0$ |
| --- | --- | --- |
| $2^{-\lfloor H/2\rfloor}$ | $H<2D+39g+6h+77$ | $S<388L$, $32(S+104g)<258p$ |
| $2^{-g}$ | $H<D+20g+\lceil g/2\rceil+3h+38$ | $S<195L$, $32(S+50g)<129p$ |

**Tabla 1.** Cotas fuera de los conjuntos excepcionales. La segunda fila supone género positivo y da también ambas cotas de ancho.

Para la primera fila combine `Compact.Joint.first_row`, `Compact.Joint.genus_one` y `Final.gains`. Para la segunda use `Final.joint_all`. Las estimaciones anteriores para género positivo empiezan en género uno. Una cuestión distinta es cuándo el recuento por sí solo mejora las cotas de la traza. Los umbrales suficientes son mucho mayores. Para volumen y longitud, respectivamente, `Compact.Joint.above_trace` da $h\ge512,\ h\ge1245$ en la primera fila y $h\ge257,\ h\ge624$ en la segunda.

## 6 De la frontera a un relleno arbitrario
En `Boundary310`, `Border.GraphTree` es una descomposición en árbol de un grafo ordinario. Una raíz y los índices de los hijos especifican cada dirección. Podemos completar el soporte finito a un árbol finito tomando todos los prefijos y permitiendo bolsas vacías. Los nombres sin uso pueden ponerse en bolsas unitarias aisladas que se adjuntan como hojas. La condición de camino obliga a que las apariciones estén conectadas a través de cada arista separadora. La declaración `GraphTree.toLayout` usa la codificación unaria de `Tree300` y elige un origen para cada vértice. En un corte binario una arista que une lados opuestos debe tocar la bolsa de corte.

El predicado `FinalWidth.Hard` exige $g<1700K$ para toda disposición de capacidad $K$. La declaración `FinalWidth.shadow` da por tanto $g<1700(\operatorname{tw}G_Y+1)$. Para pasar a cualquier relleno binario hace falta otro argumento.

**Ancho de incidencias.**

En `Projection300`, `Width.Inc` es la suma disjunta del tipo de vértices del ambiente y el subtipo de tetraedros. Los vértices sin uso quedan aislados. El ancho de una descomposición es el tamaño máximo de bolsa menos uno. El campo de camino impone conexión a través de cada arista del árbol. En `Tree300`, `Width.Tree.binary` sustituye las ramificaciones finitas arbitrarias por cadenas de bolsas duplicadas. El mínimo `Width.incidenceWidth` se toma sobre los árboles originales con raíz. Las declaraciones `Width.available` y `Width.optimal` demuestran que existe una descomposición que lo alcanza. Todo tetraedro aparece porque tiene cuatro vértices y todas las incidencias están cubiertas.

En `Side312`, `Width.Bags.narrow` conserva la parte menor de cada tetraedro en cada corte binario. Así forma listas de capacidad $2(k+1)$ que interceptan las aristas requeridas. La conclusión es una disposición. Las listas no tienen por qué formar una descomposición en árbol.

Aplique la cota con $K=2(k+1)$ y $k=\operatorname{tw}I(Q)\ge1$. Por integridad se obtiene $g\le3400k+3399\le6799k$, como en `FinalWidth.filling`. Para el ancho por separado, `FinalWidth.typical` admite una fracción excepcional a lo sumo $2^{-(g+1)}$. La unión con las excepciones de historia de igual cota da la segunda fila. El argumento no da una cota inferior superlineal del volumen de cadenas arbitrarias.

Los dos mínimos de `Final.minima_and_width` pueden alcanzarse en historias distintas. Lo importante es que ambas cotas y las dos estimaciones de ancho valen fuera de un único conjunto excepcional. La definición `RouteMin.Minima` cuantifica por separado las historias que realizan los dos costes.

## 7 Registro de verificación
La versión congelada R326 usa Lean 4.35.0-rc3 y Mathlib en la revisión `c55e6e786f49`. La recompilación incluye las adaptaciones de los proyectos del autor sobre Kuratowski y Kotzig en Palomar. Los 1.145 módulos locales se compilaron desde las fuentes, tratando los avisos como errores. Lean y nueve paquetes externos ya estaban compilados. Se contrastaron por separado 9.837 fuentes de las dependencias con los árboles Git fijados.

El censo cubre 18.013 entradas y 18.003 nombres distintos, incluidas declaraciones privadas y generadas. Diez nombres aparecen dos veces. Comprobamos cada aparición a través de sus propias dependencias. Las 6.220 consultas anteriores abarcan 6.210 nombres distintos dentro del censo. Ambos controles solo encontraron `propext`, `Classical.choice` y `Quot.sound`. De los nombres distintos, 1.946 no usan axiomas.

La primera parte del registro de demostraciones selecciona 82 nombres de R326. Los tipos exactos figuran en `raw/statements.txt` de la versión congelada. Tras extraer el archivo, ejecute `python3 verify_freeze.py` para verificar la integridad o `bash replay.sh` para recompilar y auditar. Certo Math 0.40.0 comprueba por separado los seis certificados racionales incluidos. Las pruebas finitas y las comparaciones con logaritmos reales no intervienen en la auditoría de axiomas de Lean. El Problema 10.1 sigue abierto en este trabajo.

La extensión R327 contiene nueve módulos. Su módulo de auditoría `AuditPL` importa `Direct327`, `Relative327` y `JointCosts`. Las 34 consultas en ese entorno incluyen cinco resultados de la base. Un censo separado comprueba con el mismo criterio las 74 declaraciones adicionales, incluidas las generadas. Las dos listas disjuntas suman 18.077 nombres. En el archivo conjunto el guion de reproducción de R327 compila la base antes de la extensión. El archivo `check/full.json` recoge las huellas de las fuentes y las salidas, junto con las dependencias axiomáticas de cada nombre consultado.
