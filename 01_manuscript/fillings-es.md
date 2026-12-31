# Relleno de superficies trianguladas con carga acotada por vértice y el coste de los cortes

Juan Pablo Traverso Gianini · Preprint 1.0 · 31 de diciembre de 2026

[DOI 10.5281/zenodo.25820185](https://doi.org/10.5281/zenodo.25820185) · [GitHub](https://github.com/jtraverso/surface-fillings)

Investigador independiente, Santiago, Chile · [jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

[PDF](https://github.com/jtraverso/surface-fillings/blob/main/01_manuscript/fillings-es.pdf) · [LaTeX](https://github.com/jtraverso/surface-fillings/blob/main/01_manuscript/fillings-es.tex) · El PDF conserva la composición de las fórmulas y la numeración original.

## Resumen
El cono sobre una superficie triangulada usa un tetraedro por triángulo, pero todos los tetraedros inciden en su vértice. Demostramos que una superficie cerrada y conexa con $m$ triángulos y primer número de Betti $b$ sobre $\mathbb F_2$ bordea una cadena simplicial binaria de volumen $O(m+b\log(2+b))$ con la frontera prescrita. En cada vértice original de grado $d$ inciden a lo sumo $21d$ tetraedros y una constante absoluta acota la carga de los vértices nuevos. Para las superficies orientables de género $g$, una construcción directa da un cuerpo de asas triangulado con la triangulación original en la frontera y $O(m+g\log(2+g))$ tetraedros. En un 2-ciclo binario arbitrario, cargamos el término logarítmico a la suma de los excesos positivos de grado sobre seis. Construimos los rellenos mediante cortes a lo largo de ciclos cortos, cambios de triangulación y redistribución de la carga en celdas duales. También construimos una familia de superficies orientables de género $g$ y grado máximo nueve. Salvo una fracción de a lo sumo $2^{-g}$ de los tipos de isomorfismo, tanto la longitud total mínima de corte como el volumen registrado mínimo entre las historias con rutas crecen como $\Theta(g\log g)$ cuando $g$ tiende a infinito. Las mismas fronteras fuerzan un ancho de árbol de incidencias $\Omega(g)$ en todo relleno binario. Sigue abierta la cuestión del volumen lineal con carga uniformemente acotada.

**2020 MSC.** 57Q15, 05C10, 57K20.
**Palabras clave.** superficies trianguladas, rellenos simpliciales, carga por vértice, grafos de corte, codificación.

## 1 Dos costes de rellenar una superficie
Subdividamos cada cara de una esfera tetraédrica en $k^2$ triángulos pequeños trazando paralelas a sus lados. En ningún vértice inciden más de seis triángulos. Sin embargo, al tomar el cono sobre esta esfera, los $4k^2$ tetraedros comparten un único vértice nuevo. Queremos mantener, cuando sea posible, el volumen lineal de este ejemplo y repartir las incidencias sin mover ningún triángulo de la frontera.

Sea $Y$ una superficie simplicial finita, cerrada y conexa. Denotemos por $V$ la unión de sus triángulos. El enlace de cada vértice es un polígono. Al contar caras o tomar cadenas identificamos $Y$ con su conjunto de triángulos. Escribimos
$$
 m=|Y|,\qquad b=\dim_{\mathbb{F}_2}H_1(Y;\mathbb{F}_2),\qquad \varepsilon=b\bmod 2 .
$$
Un relleno es un conjunto $Q$ de subconjuntos de cuatro elementos de un conjunto finito $W$ que contiene una copia de $V$. Las ternas contenidas en un número impar de miembros de $Q$ deben ser exactamente los triángulos de dicha copia de $Y$. Escribimos $d_Y(x)$ para el número de triángulos que inciden en $x$ y $d_Q(x)$ para el de tetraedros que inciden allí. Llamamos a $d_Q(x)$ la *carga* en $x$.

**Teorema 1.1 · Frontera prescrita**

Toda superficie $Y$ de este tipo bordea una cadena binaria de volumen $O(m+b\log(2+b))$ con carga acotada por un múltiplo constante del grado en cada vértice original y por una constante absoluta en los nuevos. En concreto, existen una inyección $\iota:V\to W$ y un relleno $Q\subseteq\binom W4$ tales que
$$
\begin{aligned}
 \partial Q&=\iota_\#Y \quad\text{sobre }\mathbb{F}_2,& |Q|&\le U(m,b),\\
 d_Q(\iota x)&\le21d_Y(x),&
 d_Q(w)&\le\max\{182,1944\varepsilon\}\quad(w\notin\iota V).
\end{aligned}
$$
Podemos tomar $W=\bigcup Q$, de modo que $|W|\le4|Q|$.

La cota de volumen del Teorema 1.1 usa las siguientes sumas de cotas de longitud.
$$
\begin{aligned}
 \lambda(a)&=\min\{53a+2,108\lceil \log_2(3a)\rceil \}\quad(a\ge1),\\
 \mathcal{B}(b)&=\sum_{i=1}^b\lambda(i),\qquad
 \mathcal D(g)=\sum_{i=1}^g\lambda(2i),\\
 U(m,b)&=164\,794m+326\,400\mathcal{B}(b)+1\,958\,400b+9396\varepsilon.
\end{aligned}\tag{1.1}
$$
En particular, el volumen es lineal en $m$ siempre que $b\log(2+b)=O(m)$. Para $Y$ orientable tenemos $b=2g$, donde $g$ es el género. El término en $g$ importa cuando hay muchas asas en relativamente pocos triángulos.

Kowalick, Lafont y Minemyer [1, Teoremas 1 y 2] construyen rellenos de superficies orientables por 3-variedades trianguladas, con volumen lineal a género fijo y una cota uniforme de orden $m\log^2 m$. Atribuyen a Gromov el método de cortar y tomar conos. Seguimos su estrategia de cortar por un ciclo corto que no separa la superficie y tapar con conos las circunferencias resultantes. La dificultad es que después de un corte puede aumentar el número de triángulos por asa restante. Cuando el área actual $M$ supera 108 veces el rango actual $a>0$, insertamos una capa producto que reduce $M$ a menos de la mitad. Así mantenemos uniforme la estimación del corte corto. Si solo nos interesa el volumen, podemos detenernos al recuperar la triangulación original.

Para $g>0$ ponemos $h=\lfloor \log_2 g\rfloor $, $H=gh$ y $J(g)=g(h+4)+1-2^{h+1}$. Para $g=0$ las tres cantidades valen cero. El término $J(g)$ recoge los costes sucesivos de los cortes. Usamos $t_i=2+\lceil \log_2\max\{1,i\}\rceil $ como cota auxiliar, pues $\lambda(i)\le108t_i$ para $i\ge1$.

**Teorema 1.2 · Relleno directo por un cuerpo de asas**

Si $Y$ es orientable de género $g$, bordea un cuerpo de asas triangulado con la triangulación prescrita en la frontera y $O(m+g\log(2+g))$ tetraedros. Una cota superior explícita es
$$
3312m+6400\mathcal D(g)\le3312m+691\,200J(g),
$$
donde el segundo término vale cero para $g=0$.

Conviene conservar ambos parámetros en la comparación. El cuadrado final de la prueba de [1, Teorema 2] tiene orden a lo sumo
$$
 (\sqrt m+1+\sqrt g\log(2+g))^2=O(m+g\log^2(2+g)).
$$
El Teorema 1.2 ahorra un logaritmo en el término del género. Como $2g=2+m/2-|V|$, la cota uniforme pasa a ser $O(m\log(2+m))$. A género fijo ambas cotas son lineales. La construcción directa admite cargas grandes en los vértices.

Usamos celdas duales para distribuir la carga y una tapa separada para los cortes unilaterales. Cuando $b$ es impar, la construcción lineal a trozos (PL) conserva como componente de frontera un plano proyectivo. El cálculo de cadenas lo elimina. El teorema principal de Manin y Weinberger [2] proporciona rellenos PL de geometría acotada con $O(V^{1+\delta})$ símplices para cada $\delta>0$ fijo, bajo sus hipótesis de bordismo. Aquí $V$ denota el volumen de entrada. La Proposición 5.1 da una construcción para superficies con cotas explícitas de incidencia y una triangulación prescrita. Su Corolario 2.4 trata ciclos homológicamente triviales en un complejo de destino finito.

Para un 2-ciclo binario arbitrario $Z$ en el símplice completo tomamos $E=\sum_x(d_Z(x)-6)_+$, donde $d_Z(x)$ cuenta los triángulos incidentes en $x$. El Corolario 5.3 da un relleno de volumen $O(m+E\log(2+E))$ que permite vértices nuevos. En particular, el volumen es lineal cuando todos los grados son a lo sumo seis, incluso si alguna arista pertenece a más de dos triángulos. Nuestra cota trata cadenas módulo dos en un símplice completo con vértices adicionales. No estudia un espacio de destino prescrito ni una teoría de bordismo general.

La medida de complejidad importa incluso dentro de la teoría de bordismo. Manin, Tshishiku y Weinberger [3] cuentan asas en descomposiciones de Morse. Aquí contamos tetraedros y sus incidencias. Los problemas de bordismo de Cha y Lim [4] y de Lim [5] permiten otro extremo con aplicación constante tras cambiar el grupo de destino. Una aplicación constante en un extremo no elimina sus triángulos. Aquí debe cancelarse cada triángulo de frontera no deseado.

La segunda pregunta concierne a la construcción misma. Cortemos la superficie a lo largo de un ciclo de aristas que no la separe y tapemos la frontera resultante. Un corte posterior puede pasar por cualquiera de las tapas. Mantener una lista cronológica de todas las instrucciones de pegado puede ser costoso. Mostraremos cómo recuperar la superficie inicial a partir de una permutación y una palabra binaria. Contar estos registros da una cota inferior incluso si elegimos la secuencia permitida más económica con pleno conocimiento de la superficie.

Guth, Parlier y Young [6] cuentan superficies con descomposiciones en pantalones cortas. Colin de Verdière, Hubard y de Mesmay [7] estudian desigualdades sistólicas y descomposiciones de superficies trianguladas. Nuestro espacio muestral consta de los tipos sin marcas de una familia explícita de grado acotado. Los cortes de una historia tienen lugar sobre triangulaciones cambiantes. El registro debe permitir recuperar la superficie incluso cuando un nuevo corte atraviesa una tapa anterior.

Llamamos a tal secuencia una *historia con rutas*. La Sección 2 especifica sus cuatro movimientos, incluida la regla de que cada franja de una nueva triangulación debe seguir su recorrido prescrito por la superficie anterior. Sea $L$ la suma de las longitudes de los cortes. El *volumen registrado* $p$ cuenta los tetraedros de las capas producto y del cono final antes de subdividir. Invertir un corte empareja caras ya presentes.

Sea $G_Y$ el grafo de vértices y aristas de $Y$. Para cualquier relleno $Q$ escribimos $I(Q)$ para su grafo bipartito de incidencias entre vértices y tetraedros. El ancho de árbol es el mínimo, entre todas las descomposiciones en árbol, del tamaño de la mayor bolsa menos uno.

**Teorema 1.3 · Costes de las historias y ancho de la frontera**

Para todo entero $g\ge0$ existe una familia no vacía $\mathcal{X}_g$ de tipos de isomorfismo sin marcas de superficies orientables trianguladas de género $g$, grado máximo nueve y $m=72g+30$ triángulos. Una presentación es cualquier tabla de entrada obtenida de un par generador de la Sección 6. Cada capa producto puede usar su propio atlas admisible según la Definición 2.2.

Fuera de una fracción de a lo sumo $2^{-g}$ de los tipos para $g>0$, la longitud total mínima de corte y el volumen registrado mínimo entre las historias con rutas son ambos $\Theta(g\log g)$ cuando $g\to\infty$, uniformemente sobre las presentaciones. En estos mismos tipos el grafo de la frontera tiene ancho de árbol $\Theta(g)$ y todo relleno binario tiene ancho de árbol de incidencias $\Omega(g)$.

**Cotas explícitas.**
Toda presentación admite una misma historia con rutas que satisface
$$
 L\le\mathcal D(g),\quad p=30\ (g=0),\quad 9p+3692\le100\mathcal D(g)+3600g\ (g\ge1).
$$
Para $g\ge1$, toda historia con rutas de toda presentación satisface
$$
 36g\le167(L-3g)+7,\qquad 5L\ge16g,\qquad p\ge78g+30+2\lceil g/3\rceil .
$$
En particular, $L\ge3g+1$ y $p\ge78g+32$, sin excepciones.

Escribimos $X=m+2L$ y $V=p-X$. Así, $V\ge0$ mide el volumen adicional de las capas producto. Definimos
$$
 B(X,V)=\begin{cases}
 3737X/5 & V=0,\\
 \min\{775X+1032V,751X+2305V,1947X\}&V>0.
 \end{cases}
$$
$$
D=\lfloor (B(X,V)+514L)/256\rfloor .
$$
Cuando $V=0$, toda la historia consta de un solo bloque. Para $V>0$, las tres cotas cuentan el mismo registro. Cada fila tiene un conjunto excepcional propio de a lo sumo la fracción indicada de tipos. Fuera de ese conjunto la cota vale para toda historia con rutas de toda presentación.
$$
\begin{array}{lll}

\text{Rango}&\text{Fracción}&\text{Cota inferior}\\

g\ge0&2^{-\lfloor H/2\rfloor }&H<2D+39g+6h+77\\
g>0&2^{-g}&H<D+20g+\lceil g/2\rceil +3h+38\\

\end{array}
$$
Sobre los mismos tipos de la segunda fila, toda presentación y todo relleno binario $Q$ satisfacen
$$
 g<1700(\operatorname{tw} G_Y+1),\quad
 g<3400(k+1),\quad g\le6799k,\qquad k=\operatorname{tw} I(Q).
$$
Las cotas de la Sección 8 combinan geometría y conteo desde el género uno. Los umbrales suficientes para que el conteo por sí solo mejore las cotas geométricas son mucho mayores. Por ejemplo, en la fila conjunta basta $h\ge257$ para el volumen y $h\ge624$ para la longitud. Para $g\ge8$ la primera fila admite menos excepciones. La segunda da mejores cotas de coste junto con una propiedad de la frontera que se conserva al elegir cualquier relleno. Un grafo con un número lineal de vértices puede tener ancho de árbol lineal. La cota de ancho deja abierta la posibilidad de volumen lineal y la cota inferior de volumen solo se aplica a las historias de la Sección 2.

| Objeto | Qué contamos | Datos de frontera |
| --- | --- | --- |
| Historia | $p$ tetraedros antes de subdividir | Caras con sus aplicaciones de pegado |
| Construcción PL relativa | A lo sumo $U(m,b)+84m$ tetraedros | Superficie original y $\varepsilon$ extremos proyectivos |
| Cadena sobre $\mathbb{F}_2$ | A lo sumo $U(m,b)$ tetraedros distintos | Exactamente los triángulos originales |

**Tabla 1.** Tres etapas de la construcción. El Teorema 1.3 acota inferiormente el coste de la primera. Las otras dos recuperan la frontera de maneras distintas.

Las Secciones 2–5 demuestran los Teoremas 1.1 y 1.2. Las Secciones 6–8 construyen la familia y dan la primera fila del Teorema 1.3. La Sección 9 demuestra la afirmación conjunta. La guía de formalización relaciona los argumentos con Lean y precisa el alcance de las comparaciones PL.

## 2 Cortes y cambios de triangulación
En una etapa intermedia, $M$ denota el número de triángulos y $a$ el rango actual. Conservamos las tres esquinas de cada cara en orden cíclico y emparejamos las apariciones de los lados. Un bit de dirección fija la correspondencia de los extremos. Los enlaces de los vértices son conexos, hay comunicación entre caras por aristas y las dos apariciones de una arista pertenecen a caras distintas. Conservamos los índices de las caras. Dos caras distintas pueden tener los mismos tres vértices, como en la esfera de dos triángulos.

Exigimos que el grafo de cada estado sea simple. Cada arista tiene extremos distintos y cada par ordenado de extremos determina a lo sumo una arista dirigida. Así, cada cara triangular tiene tres vértices distintos y todo ciclo simple de aristas tiene longitud al menos tres. Estas condiciones se refieren a la propia superficie. El grafo auxiliar que obtendremos al suprimir vértices puede tener lazos o aristas paralelas.

El espacio de 2-ciclos tiene dimensión uno. Los coeficientes a ambos lados de cualquier arista coinciden y podemos pasar de cualquier cara a cualquier otra. Por conexión, la aplicación frontera de las aristas tiene rango $v-1$, donde $v$ cuenta los vértices. Con $3M/2$ aristas obtenemos
$$
 a=3M/2-(v-1)-(M-1)=2+M/2-v.\tag{2.1}
$$
Este cálculo explica por qué el mismo rango sirve para superficies orientables y no orientables.

### 2.1 Un grafo cuyo complemento es un disco
Elegimos un árbol generador del grafo dual. Pegamos los triángulos a lo largo de sus aristas y dejamos libres los demás lados. A partir de un triángulo, cada arista del árbol añade otro por un lado. El resultado es un disco. En la superficie original las aristas sin pegar forman un grafo conexo $G$. El recorrido de su frontera visita cada arista y cada vértice. En efecto, omitir todas las aristas de un vértice situaría el ciclo entero de su enlace en el árbol dual. Por tanto $G$ tiene
$$
 3M/2-(M-1)=M/2+1
$$
aristas y rango cíclico $a$. Llamamos dardos a las dos direcciones de una arista. Antes de reducir hay exactamente $M+2$ dardos.

Para $a>0$, eliminamos hojas y suprimimos vértices de grado dos hasta que solo quede un vértice o el grado mínimo sea al menos tres. Una supresión une las dos aristas en una. Permitimos lazos y aristas paralelas. En cada dardo nuevo guardamos el camino dirigido de aristas antiguas, llamado *fila*. Invertir un dardo invierte su fila. Ambas operaciones quitan un vértice y una arista y conservan el rango. Cada supresión concatena solo los dos caminos del vértice eliminado. Así, filas distintas sin orientación tienen interiores disjuntos y expandir un circuito simple da un circuito simple del grafo original.

Sean $d$ el número de dardos reducidos, $v_0$ el de vértices restantes y $w$ la suma de las longitudes dirigidas de las filas. Entonces
$$
 d+2=2(v_0+a),\qquad 2a\le d\le6a,\qquad w\le M+2 .\tag{2.2}
$$
La última desigualdad usa cada dardo original a lo sumo una vez. Para $a=1$ solo queda un lazo. Para $a\ge2$, la desigualdad $3v_0\le d$ da $v_0\le2a-2$, incluido el caso de un vértice. Llamamos atlas al árbol dual, la reducción y las filas.

**Lema 2.1 · Un corte corto**

Si $0<a$ y $M\le108a$, existe un ciclo simple de aristas de longitud a lo sumo $\lambda(a)$ cuyo corte deja conexa la superficie.

**Demostración**

Todo circuito del grafo reducido se expande a un ciclo que evita los cruces del árbol dual elegido. El árbol sigue comunicando los triángulos tras el corte. Si $v_0=1$, cada dardo es un lazo. El más ligero pesa a lo sumo $w/d\le (108a+2)/(2a)\le55$. Cada ciclo simple expandido recorre vértices distintos. Por (2.1), su longitud es a lo sumo $M/2+2-a\le53a+2$. Falta acotar la longitud de uno de esos ciclos por el término logarítmico.

Supongamos que $2\le v_0\le2a-2$. Ordenamos cíclicamente los dardos salientes de cada vértice. Al llegar tomamos el primer o el segundo dardo tras el inverso del entrante. Ninguna regla retrocede y ambas permutan los dardos. Sean $t=\lceil \log_2(3a)\rceil $ y $N=2^t\ge3a$. Para cada una de las $N$ palabras binarias salimos una vez de cada dardo y seguimos sus instrucciones. El paseo empieza en el extremo final del dardo inicial. Solo se cuentan los pesos de los dardos siguientes. Cada paso visita todos los dardos una vez por palabra. El peso total de los $Nd$ paseos es $Ntw$.

Bastan más de $v_0d$ paseos de peso a lo sumo $54t$, pues solo hay ese número de pares de dardo inicial y vértice final. Si $a=2$, tenemos $v_0=2$, $d=6$, $N=8$. Para $a\ge3$,
$$
 3a(v_0-1)-v_0(v_0+a-1)
 =(v_0-2)(2a-2-v_0)+v_0+a-4\ge a/3 .
$$
En ambos casos $d-v_0d/N\ge 2a+2/9$ por (2.2). Como $w\le108a+2$, resulta $Ntw<54t(Nd-v_0d)$. Menos de $Nd-v_0d$ paseos pueden superar el umbral. Dos paseos ligeros coinciden entonces en el dardo inicial y el vértice final. La primera elección distinta los distingue. Si un paseo repite un vértice, ya contiene un circuito. En caso contrario seguimos los dos caminos desde la primera divergencia hasta que vuelvan a encontrarse. En ambos casos el circuito pesa a lo sumo $108t$. Al expandirlo ese peso es su longitud.

□

### 2.2 Los cuatro movimientos
Explicitamos las elecciones porque la cota inferior depende de las historias que contamos. Un corte usa un ciclo simple de aristas de longitud $\ell\ge3$ que deja conexo el dual al prohibir los cruces de esas aristas. Dividir un vértice del ciclo separa su enlace en las dos aristas incidentes del ciclo. Al transportar los dos lados locales una vuelta, estos se conservan o se intercambian.

1. *Parada.* A rango cero tomamos el cono sobre la superficie. Cargamos $M$ tetraedros.
1. *Corte bilateral.* La superficie abierta tiene dos circunferencias de frontera de longitud $\ell$. Tomamos un cono sobre cada una con vértices distintos. Se añaden $2\ell$ caras y $\ell+2$ vértices, incluidos los que se dividieron. Por la ecuación (2.1) el rango baja dos unidades.
1. *Corte unilateral.* La única frontera tiene longitud $2\ell$. Dividimos su primera mitad en tres arcos consecutivos de longitudes $1,1,\ell-2$ y repetimos la división en la mitad opuesta. Ponemos un vértice interior para cada arco y formamos un abanico desde él. En cada transición añadimos el triángulo que une el extremo común con los dos vértices interiores consecutivos. Tomamos el cono sobre el hexágono resultante. La tapa añade $2\ell+12$ caras y la operación añade $\ell+7$ vértices. El rango baja una unidad.
1. *Capa producto.* Cuando $0<a$ y $M>108a$, sustituimos la triangulación por la descrita a continuación. Conservamos el rango y cargamos el volumen de (2.3).

Las tapas recuperan una tabla de superficie. Cada vértice dividido tiene un camino de triángulos incidentes en cada orilla. La tapa completa ese camino hasta formar una circunferencia. Cada arista antigua fuera del corte conserva sus dos caras. Cada arista de orilla gana una y cada arista interior aparece dos veces. Dividir vértices no identifica aristas antiguas distintas. Las dos copias de una arista cortada usan vértices de orilla distintos. Las nuevas aristas radiales llegan a centros nuevos, cada vértice de orilla aparece una vez en su circunferencia y los seis vértices interiores de una tapa unilateral son distintos. El grafo sigue siendo simple. Los cortes siguientes pueden atravesar cualquier parte de la superficie nueva.

### 2.3 El orden físico de las filas
Importa el orden de los lados del disco. Recorremos su frontera, borramos las excursiones de ida y vuelta en hojas eliminadas y concatenamos los lados sucesivos de cada vértice suprimido. El circuito resultante enumera las $d$ apariciones de filas. Las dos apariciones de una arista pueden recorrerla en la misma dirección física. Guardamos la dirección de cada aparición relativa a la fila almacenada.

Precisemos la compatibilidad del contorno permitido. Debe dar el orden de primer retorno a las filas reducidas en un recorrido de la frontera del atlas con las direcciones correspondientes. Abrimos también la superficie original por las filas, conservando las demás identificaciones de lados. En la superficie cortada la esquina de salida de cada segmento debe coincidir con la de entrada del siguiente segmento de la fila. En cada giro la última esquina debe coincidir con la primera de la fila siguiente. La igualdad de esquinas se comprueba tras las identificaciones conservadas, incluso si varias esquinas se proyectan sobre el mismo vértice original.

Para ver la existencia, orientamos coherentemente los triángulos a través del árbol dual desde su raíz. Cada hoja eliminada cierra una ranura del disco. Sus lados son consecutivos, por lo que identificarlos une las dos esquinas del giro siguiente. En una supresión, los lados de un vértice de grado dos dan las dos formas de atravesar su enlace. En cada lado unimos el segmento entrante con el saliente en el mismo sector. Invertir la elección del primer lado intercambia ambos pasos. Por inducción se obtienen simultáneamente las igualdades de filas y giros. Equivalentemente, un entorno regular pequeño del grafo reducido se obtiene del de $G$ retirando franjas terminales y suprimiendo subdivisiones. Su complemento es un disco. Cada aparición de fila figura exactamente una vez en la frontera del disco inferior abierto.

Subdividimos cada arista reducida en tres segmentos con dos vértices nuevos exclusivos de esa arista. Esto separa también los segmentos de un lazo. Escribimos $x_i$ para los vértices consecutivos del disco resultante, con índices módulo $3d$. Introducimos un vértice propio $y_i$ por cada segmento de la frontera $[x_i,x_{i+1}]$ y un centro $z$. Los triángulos del disco superior son
$$
 [x_i,x_{i+1},y_i],\quad [x_{i+1},y_{i+1},y_i],\quad [y_i,y_{i+1},z].
$$
Emparejamos los lados superiores según el grafo reducido y las direcciones registradas. Los dos vértices interiores de cada arista reducida son exclusivos de ella. Incluso un lazo se convierte en un ciclo de tres aristas. Cada $y_i$ se une a dos vértices consecutivos distintos de la frontera, a sus dos vecinos en un ciclo de longitud $3d\ge6$ y a $z$. Este movimiento también conserva la simplicidad. Hay $9d$ triángulos y $v_0+4d+1$ vértices. Al sustituir en (2.1) obtenemos rango $a$.

![Pared](wall-es.png)

**Figura 1.** Una pared de la capa producto. Unir su centro a cada arista de la frontera da diez triángulos. Al tomar el cono de cada uno hacia el punto interior del bloque obtenemos diez tetraedros. La aparición opuesta usa la misma subdivisión de la pared.

Identificamos los dos discos cortados con los extremos de un cilindro. Una fila de longitud $w_i$ limita una pared con $w_i$ aristas inferiores, tres superiores y dos verticales. Triangulamos el polígono en abanico desde su centro. Tomamos el cono sobre la frontera del cilindro hacia un punto interior nuevo. Las paredes emparejadas usan parametrizaciones compatibles e invierten el orden de los segmentos cuando el pegado invierte la arista. El cociente da el producto de la superficie original por un intervalo. En efecto, elegimos en cada par de filas un parámetro común, lineal en un refinamiento común. Extendemos por conos la parametrización de la frontera a cada pared. Hacemos lo mismo en ambos discos y en el bloque. En el cilindro de referencia las identificaciones son entonces las de las aristas originales a cada altura. Esto también prueba la compatibilidad en los vértices comunes a varias paredes. El área resultante y el volumen cargado son
$$
 M'=9d<M/2,\qquad P=M+9d+\sum_i(w_i+5)=M+14d+w .\tag{2.3}
$$
**Definición 2.2**

Una historia con rutas es una secuencia finita de estos movimientos que termina a rango cero con la parada. Usamos las reglas de lados y esquinas anteriores y permitimos en cada capa cualquier atlas que cumpla esas reglas. Contamos $L=\sum\ell$, $p=M_{\mathrm{stop}}+\sum P$ y $j$, el número de cortes unilaterales. Las sumas recorren los cortes y las capas producto, respectivamente.

**Proposición 2.3 · Coste de una historia**

Toda historia con rutas satisface
$$
 m+2L+12j\le p,\qquad 9p\le50(m+2L+12j).
$$
Toda entrada admite una con $L\le\mathcal{B}(b)$.

**Demostración**

Para una capa producto $18d+1\le M$, y (2.2) da
$$
 50(M-9d)-9P=41M-576d-9w
 \ge32(M-18d)-18\ge14.
$$
Cada capa cuesta además al menos $M-M'$. La suma de las disminuciones de área más el área terminal es $m+2L+12j$, pues solo los cortes aumentan el área. Esto prueba ambas desigualdades.

Si el rango es positivo y $M\le108a$, aplicamos el Lema 2.1. En otro caso tomamos una capa. Cada paso disminuye el par $(a,M)$ en orden lexicográfico. Las capas conservan el rango. Cada corte de rango $a$ cuesta a lo sumo $\lambda(a)$ y reduce el rango en una o dos unidades. Pagamos a lo sumo una vez por cada rango positivo, lo que da $L\le\mathcal{B}(b)$. Si hay $i$ cortes bilaterales, entonces $2i+j=b$.

□

## 3 Inversión de una historia
Primero permitimos tetraedros con emparejamientos afines prescritos de sus caras triangulares. Las caras y vértices de tetraedros diferentes tienen inicialmente nombres distintos. Cada emparejamiento identifica las esquinas según su permutación. Convertimos esta descripción en un complejo simplicial antes de estimar las cargas.

**Lema 3.1 · El complejo intermedio**

Para la historia de la Proposición 2.3 existe una 3-variedad PL triangulada con $576p$ tetraedros. Su frontera consta de $\operatorname{sd}^2Y$ y, si $\varepsilon=1$, de una triangulación del plano proyectivo real con 216 triángulos. Aquí $\operatorname{sd}$ denota la subdivisión baricéntrica. La frontera tiene $f=36m+216\varepsilon$ triángulos.

**Demostración**

En rango cero, (2.1) da característica de Euler dos. Por la clasificación de superficies cerradas conexas, la superficie terminal es una esfera y su cono es una bola. La guía describe el argumento con discos de la prueba formal.

Invertir una capa producto añade el cilindro de la Sección 2.3. Para un corte bilateral identificamos los dos discos de las tapas punto a punto en las coordenadas correspondientes de los abanicos. Sus clausuras son disjuntas en la superficie cortada. Sobre los interiores de los discos el modelo local son dos semibolas unidas por un disco. En el borde el pegado une dos sectores de semidisco a lo largo de un radio y da otro semidisco transversal al borde. Los triángulos expuestos llevan ahora las identificaciones antiguas. En un collar de los discos esta operación adjunta un asa tridimensional de índice uno. Para una entrada orientable las orientaciones de la frontera inducen orientaciones opuestas en los discos. En ese caso todos los cortes son bilaterales y la construcción previa a la subdivisión parte de una bola y añade $b/2$ asas. Los collares se toman en la frontera actual. Sus proyecciones a una superficie anterior pueden solaparse.

Para un corte unilateral identificamos mitades opuestas de la franja anular alrededor del hexágono. El emparejamiento lleva una posición de orilla a la situada $\ell$ pasos más allá, cada vértice interior a su opuesto y cada punto de un triángulo al correspondiente del otro. Actúa libremente en la franja. Los puntos emparejados tienen entornos pequeños disjuntos, por lo que valen los mismos cálculos de semibola y de borde. En el borde exterior se recupera la superficie original. En el interior se identifican puntos antipodales de la frontera del disco hexagonal restante. El disco aporta así un plano proyectivo con seis apariciones de caras. En particular, los tres radios de una media vuelta llevan sucesivamente al segundo radio, al tercero y al opuesto del primero. Conservar solo los colores de los tres radios perdería la última identificación.

Las identificaciones anteriores conservan estas interfaces. En una tapa las dos apariciones de un radio ya coinciden a lo largo de esa arista. La secuencia de identificaciones entre caras incidentes que atestigua esa coincidencia persiste en los pegados posteriores. Solo las caras libres reciben parejas nuevas. A la inversa, el enlace de cada arista expuesta es un intervalo y las dos apariciones de frontera determinan sus extremos. El retorno tiene por tanto las identificaciones prescritas incluso cuando un corte ha atravesado una tapa anterior.

Si hubo $i$ cortes bilaterales y $j$ unilaterales, entonces $2i+j=b$. Emparejamos los planos proyectivos por sus modelos idénticos de seis caras. Estos pegados se hacen sobre componentes enteras de frontera alejadas de $Y$. Cada punto emparejado adquiere un entorno de bola. Quedan exactamente $\varepsilon$ componentes proyectivas. Ningún emparejamiento añade tetraedros.

Para precisar la subdivisión usamos banderas de apariciones de caras. Los emparejamientos hacen corresponder los órdenes completos de vértices de cada par de caras y nunca invierten una arista sobre sí misma. En la primera subdivisión los cuatro vértices de cada tetraedro tienen colores diferentes, las dimensiones $0,1,2,3$. Cada aparición de cara se encaja, aunque caras diferentes aún pueden tener los mismos vértices. En la segunda subdivisión nombramos un vértice por un conjunto no vacío de colores y la clase de banderas accesibles moviéndose solo en colores ajenos a ese conjunto. Los cuatro conjuntos anidados de colores de una cámara recuperan el orden de los colores. El conjunto completo recupera su primera bandera. Así, dos cámaras distintas tienen vértices distintos y la misma descripción para subcadenas identifica exactamente las subcaras comunes. En las caras expuestas esto da la doble subdivisión con las identificaciones de esquinas indicadas. Obtenemos $(4!)^2p$ tetraedros y $(3!)^2(m+6\varepsilon)$ triángulos de frontera.

□

## 4 Relleno de esferas de grado pequeño
Doyle, Ellison y Wang [8] estudian, para las esferas trianguladas con un número dado de vértices, el máximo del número mínimo de tetraedros de un relleno. Aquí también necesitamos acotar la carga en cada vértice. Podemos permitirnos una constante de volumen mayor. Su trabajo sobre rellenos tensos [10] trata la masa entera mínima y las bolas descomponibles por descascarillado.

La carga del vértice del cono de la bola terminal puede ser arbitrariamente grande. Para eliminar esa dependencia rellenaremos una celda por vértice de otra descomposición, la dual. Sus esferas de frontera tienen grado a lo sumo nueve. En el lema siguiente permitimos diez para cerrar la inducción.

**Lema 4.1 · Relleno de una esfera**

Una esfera simplicial de $s$ triángulos y grado máximo a lo sumo diez bordea una bola con la triangulación dada, carga a lo sumo 155 y $N$ tetraedros tales que
$$
 182N+2238\le605s.
$$
**Demostración**

*Elección de una contracción.*
Nos detenemos en la esfera tetraédrica. En otro caso, entre los discos a cualquier lado de un 3-ciclo que contienen más de un triángulo elegimos uno de área mínima. Existe uno tomando el complemento de una cara. Los extremos de cualquier arista que toque el interior tienen exactamente dos vecinos comunes. Uno adicional daría un 3-ciclo no facial por un vértice interior. Ese ciclo está en el disco, pues toda arista entre dos vértices del borde ya está en el borde. El lado alejado del exterior sería un disco no trivial menor, contradicción.

Supongamos que el disco tiene $n$ vértices interiores. La fórmula de Euler da $2n+1$ triángulos. Cada vértice del borde incide en al menos dos. La suma de grados interiores es a lo sumo $6n-3$. Si un vértice interior tiene grado tres, lo contraemos a un vecino. Si no, sean $A$ los vértices interiores de grado a lo sumo siete. Si $A$ fuese independiente, entonces
$$
 4|A|\le \sum_{x\in A}d(x)\le2n+1,\qquad
 8n-4|A|\le6n-3 .
$$
La primera desigualdad cuenta a lo sumo un vértice de $A$ por triángulo. La segunda cuenta los demás vértices con grado al menos ocho. Ambas exigen $2n+3\le4|A|\le2n+1$. Podemos, pues, contraer una arista cuyos dos grados son a lo sumo siete.

Sean $u$ el extremo eliminado y $v$ el otro. Los ciclos de los enlaces se encuentran en los dos vértices opuestos. Una arista común a ambos enlaces completaría las cuatro caras de un tetraedro. La conexión por aristas forzaría entonces a que toda la esfera fuese ese tetraedro. Quitar los dos triángulos de $uv$ y unir los caminos complementarios de los enlaces da otra esfera. El nuevo grado en $v$ es $d(u)+d(v)-4$, a lo sumo diez en ambos casos. Cada paso quita dos caras.

*Coste del uso repetido de un vértice.*
En orden inverso, el enlace de $u$ da un disco en abanico con centro $v$ sobre las aristas del enlace que evitan $v$. Al tomar el cono de ese disco hacia $u$ recuperamos su estrella. El abanico tiene $d(u)-2\le5$ triángulos. Si una misma etiqueta sobrevive a muchas contracciones podría incidir en muchos de estos conos. La cambiamos antes de que eso ocurra.

Mantenemos contadores sobre la superficie activa en sentido directo. Comienzan en cero. Cargamos a cada vértice superviviente los tetraedros del abanico recién reservado y descartamos el contador del vértice eliminado. Cuando un contador supera 120 ponemos su vértice al final de una cola por orden de llegada si aún no está en ella. Vaciamos la cola antes de la siguiente contracción. Para atender a $x$ lo sustituimos por una copia nueva con el mismo enlace. Reservamos
$$
 [x,x',y,z]\qquad (yz\text{ arista del enlace de }x).
$$
El contador nuevo vale $d(x)$ y cada vecino gana dos. En la reconstrucción esta operación toma el cono de toda la estrella de $x'$ hacia el antiguo $x$. Cada cono se adjunta por el disco de los triángulos de su base. Su ápice es nuevo en la construcción inversa. Podemos tomar consecutivamente los triángulos del abanico de un camino y el último triángulo de un abanico circular cierra el ciclo. En ambos casos todos los contactos con la bola anterior se sitúan en el disco de base o en caras compartidas con tetraedros precedentes de este cono.

Un vértice entra en la cola con contador a lo sumo 125. Solo los a lo sumo diez vecinos que lo preceden pueden incrementar su contador mientras espera. Una segunda visita de cualquiera de ellos queda detrás. Así la carga final de la antigua etiqueta es a lo sumo
$$
 125+2\cdot10+10=155 .
$$
Un vértice eliminado directamente por contracción tiene a lo sumo $120+5$ incidencias y el tetraedro terminal añade una a cada vértice restante.

Sea $\Phi$ la suma de los contadores activos. Una renovación elimina un contador de al menos 121 y añade a lo sumo $10+20$. La disminución neta de al menos 91 prueba la terminación. Una contracción que reserva $q$ tetraedros aumenta $\Phi$ a lo sumo en $3q$, pues cada tetraedro contiene el vértice eliminado. Sean $W$ el número de tetraedros reservados por contracciones y $R$ el de renovaciones. Entonces
$$
 91R\le3W,\qquad W\le5(s-4)/2,\qquad
 N\le1+W+10R\le1+\frac{605}{182}(s-4).
$$
Esto da la desigualdad anunciada.

□

## 5 Distribución de la carga y recuperación de la frontera
Partimos del complejo $A$ del Lema 3.1. Denotemos por ahora por $n$ el número de tetraedros y por $B$ su frontera, de $f$ triángulos. Añadimos el cono $a*B$ con un único vértice nuevo $a$. En el complejo resultante $\widehat A$ cada triángulo tiene dos cocaras. Todos los enlaces de vértices salvo quizá el de $a$ son esferas. En un vértice de frontera el cono añade un disco al disco de enlace previo. Omitiremos la celda dual de $a$. Esto permite que $B$ tenga varias componentes.

### 5.1 Un polígono por arista
Usamos los tetraedros de $\widehat A$ como nuevos vértices, que llamamos esquinas. Alrededor de una arista $e$ los tetraedros incidentes forman un ciclo, pues el enlace de un extremo distinto de $a$ es una esfera. Triangulamos el polígono correspondiente $D_e$ retirando orejas alternativamente en los extremos de una arista distinguida de la frontera. Más precisamente, quitamos el primer extremo y usamos el segundo y su nuevo vecino como siguiente par, intercambiando sus papeles. Cada esquina incide en a lo sumo tres triángulos. Elegimos una vez por arista, de modo que las dos celdas que usan el polígono coincidan en sus diagonales.

Para $x\ne a$ sea $Z_x$ la unión de los polígonos $D_{xy}$ sobre sus vecinos $y$. Este es el dual triangulado de la esfera $\operatorname{lk}(x)$. En el dual sin triangular cada esquina pertenece a tres polígonos. Al sustituir el interior de cada polígono por su triangulación por orejas obtenemos de nuevo una esfera de grado a lo sumo nueve. No hay diagonales compartidas por accidente. Dos tetraedros distintos incidentes en dos aristas diferentes de $x$ comparten el triángulo generado por ellas y son consecutivos alrededor de cada arista. El mismo argumento muestra que las subcaras comunes de $Z_x,Z_y$ son precisamente las de $D_{xy}$ si existe $xy$, y ninguna en otro caso. En efecto, para un par de esquinas que solo comparten $xy$, el único polígono que puede contener el par en cualquiera de las dos esferas es $D_{xy}$. Para un triángulo común a las dos celdas, sus tres etiquetas de esquina tendrían que contener una cara triangular común si los polígonos de soporte fuesen distintos. Solo dos tetraedros pueden contener esa cara.

Si $s_x$ cuenta los triángulos de $Z_x$, las esquinas corresponden a los triángulos de $\operatorname{lk}(x)$. Contando esquinas o incidencias obtenemos
$$
 s_x=2|\operatorname{lk}(x)_2|-4,\qquad
 \sum_{x\ne a}s_x\le 8n+6f.
$$
En efecto, un tetraedro del sólido original aporta cuatro incidencias fuera del ápice. Cada uno de los $f$ tetraedros del cono añadido aporta solo tres. Duplicamos $4n+3f$ y omitimos los términos negativos para obtener la desigualdad.

### 5.2 Separación de los interiores
Rellenamos una copia privada de cada $Z_x$ por el Lema 4.1. Insertamos un collar entre esa copia y la superficie compartida. Un orden global de las esquinas permite triangular coherentemente cada prisma triangular con tres tetraedros. Por ejemplo, sobre $i<j<k$ usamos
$$
 [i,j,k,k'],\quad[i,j,j',k'],\quad[i,i',j',k'].
$$
La restricción a cada arista solo usa el orden en esa arista. Un tetraedro con etiquetas privadas solo puede tocar otra celda sobre la triangulación exterior común. El total es a lo sumo
$$
 \left(\frac{605}{182}+3\right)\sum_{x\ne a}s_x\le\frac{1151}{182}(8n+6f)\le51n+38f.\tag{5.1}
$$
Una etiqueta privada recibe a lo sumo $155+3\cdot9=182$ incidencias. Una esquina compartida pertenece a lo sumo a cuatro celdas y recibe a lo sumo $4\cdot27=108$.

Sobre $\mathbb{F}_2$ los polígonos $D_{xy}$ con $x,y\ne a$ se cancelan por pares. Solo queda $D_x=D_{ax}$ por cada vértice $x$ de $B$. Para $s\in B$ denotamos por $t_s$ la esquina etiquetada por $a*s$ y para una arista $e$ de $B$ denotamos por $e^*$ el par de esquinas asociado a sus dos triángulos incidentes. Usamos etiquetas disjuntas para los vértices primales y las esquinas. Las tres familias siguientes completan el paso de la superficie dual a la primal. El símbolo $*$ denota la unión simplicial.

| Tetraedros | Cantidad | Frontera sobre $\mathbb{F}_2$ |
| --- | --- | --- |
| $x*\tau,\ \tau\in D_x$ | $3f-2\vert V(B)\vert $ | $D+J$ |
| $e*e^*,\ e\in B_1$ | $3f/2$ | $J+K$ |
| $s*t_s,\ s\in B$ | $f$ | $K+B$ |

**Tabla 2.** Retorno a la frontera primal. Aquí $D=\sum_xD_x$, $J=\sum_{x\in e}x*e^*$ y $K=\sum_{e\subset s}e*t_s$, sumando sobre las incidencias.

En efecto, las aristas de la frontera de $D_x$ son precisamente las $e^*$ para $e$ incidente en $x$. Esto da la primera fila. Eliminar una esquina o un vértice primal da los dos términos de cada fila siguiente. La suma con el núcleo deja $B$. El recuento de la primera fila usa $d_B(x)-2$ triángulos por polígono. Por tanto el volumen conjunto es a lo sumo $51n+87f/2$. En cada vértice original inciden a lo sumo
$$
 (d_B(x)-2)+d_B(x)+d_B(x)\le3d_B(x)
$$
tetraedros de retorno. Una esquina compartida gana a lo sumo $9+3+1=13$ incidencias adicionales y su carga queda por debajo de 182.

### 5.3 La cadena con los triángulos prescritos

**Demostración del Teorema 1.1**

Tomamos $n=576p$ y $f=36m+216\varepsilon$ en la última cota. Si queda una componente proyectiva enviamos todos sus vértices a una única etiqueta nueva y fijamos las demás. Enviamos a cero un símplice con una imagen repetida. Esta aplicación conmuta con la frontera. En el único caso en que un tetraedro degenerado tiene caras no degeneradas, esas dos caras tienen imágenes idénticas y se cancelan. La etiqueta nueva recibe a lo sumo $3\cdot3\cdot216\varepsilon$ incidencias por la cota de la antigua frontera. La cadena resultante $Q_0$ tiene frontera $\operatorname{sd}^2Y$.

Falta restaurar cada triángulo original. Para $s=[u,v,w]$ usamos su centro $z_s$ y un punto medio $m_e$ compartido en cada arista $e$. Ponemos
$$
 T(s)=[z_s,u,v,w]+\sum_{e=xy\subset s}[z_s,x,y,m_e].
$$
Las caras $[z_s,x,y]$ se cancelan en esta fórmula. Las tres caras restantes $[x,y,m_e]$ se cancelan con las correspondientes de los triángulos vecinos. Los seis triángulos pequeños en $z_s$ forman $\operatorname{sd} s$. Sumando sobre cualquier superficie triangular cerrada $S$ obtenemos
$$
 \partial T(S)=S+\operatorname{sd} S,\qquad |T(S)|\le4|S|.
$$
Por tanto $Q=Q_0+T(\operatorname{sd} Y)+T(Y)$ tiene frontera $Y$. Mantenemos las mismas etiquetas para los vértices que persisten durante la subdivisión. Un vértice incidente en $d$ triángulos iniciales tiene grados sucesivos $d,2d,4d$. Sus tres contribuciones son
$$
 d_Q(x)\le 3d+3(2d)+3(4d)=21d .
$$
Un vértice introducido en la primera subdivisión tiene grado $a'\le6$ allí y carga a lo sumo $a'+3a'+6a'\le60$. Al nacer, un punto medio tiene grado cuatro y un centro de cara tiene grado seis. Solo un centro de la primera subdivisión puede alcanzar grado doce en la segunda. Un vértice que aparece por primera vez en la segunda subdivisión tiene grado $c\le6$ y carga a lo sumo $c+3c\le24$. Las etiquetas privadas del núcleo permanecen intactas.

Las dos correcciones usan a lo sumo $28m$ tetraedros. Por la Proposición 2.3 y $j\le b$,
$$
\begin{aligned}
 |Q|&\le 51\cdot576p+\tfrac{87}{2}(36m+216\varepsilon)+28m\\
    &=29\,376p+1594m+9396\varepsilon\\
    &\le163\,200(m+2\mathcal{B}(b)+12b)+1594m+9396\varepsilon=U(m,b).
\end{aligned}
$$
Eliminamos las etiquetas sin uso. Cada etiqueta original aparece en un triángulo de la frontera y por ello sobrevive.

□

### 5.4 Una versión PL relativa

**Proposición 5.1 · Capas separadas de frontera**

Existe también una construcción PL relativa con a lo sumo $U(m,b)+84m$ tetraedros. Expone los triángulos dados y conserva los $216\varepsilon$ triángulos adicionales de la componente proyectiva. Si $K_B$ es el mayor de los grados triangulares máximos en $Y$ y en esa componente, con valor cero cuando no existe la componente, la carga es a lo sumo $\max\{182,20K_B\}$. La copia exterior de $x\in V$ tiene carga a lo sumo $5d_Y(x)$.

**Demostración**

Explicamos las comparaciones PL porque la sola identidad de fronteras sobre $\mathbb{F}_2$ no las proporciona. Un polígono triangulado por orejas se identifica con el cono sobre su frontera fijando esta. Asimismo, una bola formada mediante las adjunciones de discos del Lema 4.1 se identifica con el cono sobre su frontera mediante una aplicación PL que fija la frontera. Podemos partir de cualquier identificación PL de las bolas y extender radialmente la aplicación correctora en su frontera. Elegimos primero las aplicaciones en los polígonos comunes y las extendemos a las bolas. Cada collar privado aporta la mitad exterior del cono correspondiente. Así se identifica el núcleo con la unión de las banderas máximas
$$
 \{x\}\subset e\subset s\subset t,\qquad x\ne a,
$$
de $\widehat A$. En concreto dividimos el segmento entre etiquetas de esquinas sucesivas $t,t'$ en su triángulo común $s$. Estas subdivisiones coinciden en las intersecciones porque $s$ determina el par. Cada $D_x$ se aplica sobre el panel de banderas que empiezan por la arista $ax$ en la interfaz.

En coordenadas baricéntricas sobre $B$ un panel para $x$ es el lugar donde la coordenada de $x$ es máxima. En un triángulo ordenamos las coordenadas $v_1\ge v_2\ge v_3$. Los coeficientes de la bandera de sus caras iniciales sucesivas son $v_1-v_2,2(v_2-v_3),3v_3$. La descripción incluye empates. Las uniones de la Tabla 2 parametrizan por tanto un producto. A altura $t$ enviamos una combinación convexa del punto inferior $l$ y el punto superior de coordenadas $v$ a
$$
 ((1-t)l+tv,t),\qquad \operatorname{supp}(l)\subseteq\arg\max_i v_i .
$$
Para invertir en $(w,t)$, $0<t<1$, elegimos $c$ con $\sum_i\min(w_i,c)=t$ y ponemos
$$
 tv_i=\min(w_i,c),\qquad (1-t)l_i=w_i-tv_i .
$$
La suma es continua y estrictamente creciente hasta su máximo uno. La condición de soporte obliga a este truncamiento, pues el exceso solo puede ocupar las mayores coordenadas superiores. En las alturas cero y uno contribuye un solo factor. Las fórmulas son afines en un refinamiento finito común obtenido al ordenar las coordenadas y fijar el conjunto activo. La interfaz con el núcleo es exactamente el extremo superior. Obtenemos así el modelo marcado de banderas con su collar de retorno.

Conservamos el extremo proyectivo. En la componente original adjuntamos dos capas de prismas triangulares para pasar de $\operatorname{sd}^2Y$ a $\operatorname{sd} Y$ y luego a $Y$. Cada prisma tiene un triángulo inferior, seis superiores y tres en cada una de sus tres paredes. En cada pared usamos el triángulo que une la arista inferior al punto medio superior y los dos triángulos de las aristas verticales. La regla coincide desde ambos lados. Unimos los 16 triángulos a un centro privado. Las capas son productos y se absorben en el collar existente reescalando linealmente a trozos. La comparación lleva la frontera marcada como conjunto.

Los prismas cuestan $16(6m+m)=112m$ en lugar de los $28m$ del cálculo de cadenas. Cada esquina antigua recibe cinco incidencias en la superficie inferior de un prisma y cuatro en la superior. Así las tres copias de un vértice de grado inicial $d$ reciben a lo sumo $5d,\ 10d+4d,\ 12d+8d$, respectivamente. Cada nuevo punto medio superior pertenece a dos triángulos pequeños y tres de pared por prisma incidente. Un centro de cara nuevo pertenece a seis triángulos pequeños en su único prisma. Basta, pues, la cota de seis por prisma incidente. Un vértice nacido en $\operatorname{sd} Y$ tiene allí grado a lo sumo seis y su copia en $\operatorname{sd}^2Y$ grado a lo sumo doce. Incide en a lo sumo seis prismas por capa. Su copia intermedia recibe entonces a lo sumo $6(6+5)$ incidencias y la del núcleo a lo sumo $3\cdot12+4\cdot6$. Un vértice nacido en $\operatorname{sd}^2Y$ recibe a lo sumo $3\cdot6+6\cdot2$. Con las cotas de carga anteriores y 16 en cada centro de prisma obtenemos el resultado.

□

### 5.5 Dos consecuencias de la construcción

**Demostración del Teorema 1.2**

Toda curva cerrada simple de la superficie orientable tiene dos lados. La orientación se extiende a los dos discos de tapa y a través de cada capa producto. Así $j=0$. Por el Lema 3.1, invertir los cortes añade $g$ asas a una bola y la triangulación resultante tiene frontera $\operatorname{sd}^2Y$. La frontera orientable fija orientaciones compatibles en la esfera perforada y en el anillo de cada asa. Una adjunción torcida invertiría la orientación a lo largo de una curva que atravesara su anillo una vez. Por tanto, la bola con sus $g$ asas es el cuerpo de asas orientable de género $g$. Adjuntamos directamente a ella las dos capas de prismas descritas. Usamos etiquetas nuevas por nivel y un punto de cono distinto en cada prisma. Prismas adyacentes coinciden en su pared común y por lo demás solo se intersectan en las subcaras sobre la base común. La adjunción es un collar, por lo que conserva el cuerpo de asas y expone exactamente $Y$.

Los cortes se producen en los rangos $2g,2g-2,\ldots,2$. Para $g>0$ contamos los sumandos que superan cada entero desde cero hasta $h$. Así obtenemos
$$
 \sum_{i=1}^g\lceil \log_2 i\rceil
 =\sum_{j=0}^{h}(g-2^j)=g(h+1)+1-2^{h+1}\le gh.
$$
Como $t_{2i}=3+\lceil \log_2 i\rceil $, la longitud de corte es a lo sumo $\mathcal D(g)\le108J(g)$, también para $g=0$. La Proposición 2.3 da entonces
$$
 576p+112m\le3200(m+2L)+112m=3312m+6400L.
$$
Para $g\ge1$ el último corte tiene rango dos. Su precio es $\lambda(2)=108$, mientras que la suma diádica le asigna $108t_2=324$. Basta conservar el menor precio en este corte para obtener $\mathcal D(g)+216\le108J(g)$. Por tanto, si el género es positivo se puede restar $1\,382\,400$ de la última cota del Teorema 1.2.

El control de la carga requiere la redistribución de la Proposición 5.1.

□

**Transporte a través de las caras pegadas.**

La orientación se puede leer directamente en los emparejamientos de caras. Una orientación coherente determina para cada cámara tetraédrica $C$ un signo $w_C$ respecto del orden de sus vértices. Al cruzar una cara emparejada de $C$ a $D$, el signo que hace que las orientaciones inducidas en la cara sean opuestas es $w_Cw_D$. A lo largo de un camino de $C$ a $E$ el producto de estos factores es $w_Cw_E$, pues cada signo intermedio aparece dos veces.

El mismo cálculo describe el cociente en una arista o un vértice donde concurren varias caras. Tomamos dos copias de cada cámara, etiquetadas por $s=\pm1$, y multiplicamos la etiqueta por el signo de cruce en cada pegado. La nueva etiqueta $w_Cs$ coincide a ambos lados de cada cara emparejada. Al repetir el cambio se recupera la etiqueta original. Ambos cambios son continuos en cada copia y pasan a los cocientes. Así, el espacio obtenido al levantar los pegados es el producto del sólido por un espacio de dos puntos, incluso sobre los puntos con varios representantes.

**Observación 5.2 · Elección del volumen**

El Teorema 1.2 emplea $576p+112m$ tetraedros y conserva el tipo de cuerpo de asas. La Proposición 5.1 controla además la carga sustituyendo las estrellas antes de añadir el collar exterior. La cadena binaria del Teorema 1.1 usa un retorno más económico y solo debe tener la frontera correcta sobre $\mathbb{F}_2$.

**Corolario 5.3 · 2-ciclos binarios**

Sea $Z$ un conjunto de $m$ ternas distintas sobre un conjunto finito de vértices, en el que cada par aparezca un número par de veces. Escribimos
$$
 E=\sum_x(d_Z(x)-6)_+,\qquad r=\lfloor m/2\rfloor ,\qquad e=\lfloor E/6\rfloor ,
$$
donde $u_+=\max\{u,0\}$. Permitiendo vértices nuevos, $Z$ bordea una cadena binaria $Q$ de volumen $O(m+E\log(2+E))$. Cada vértice original $x$ tiene carga a lo sumo $45d_Z(x)$ y cada vértice nuevo tiene carga a lo sumo $1944$. Podemos tomar
$$
 |Q|\le988\,768m+
 \min\left\{\begin{aligned}
 &1\,967\,796r+326\,400\mathcal{B}(r),\\
 &30\,192\,000r+326\,400\mathcal{B}(e)
 \end{aligned}\right\}.\tag{5.2}
$$
**Demostración**

La cadena vacía resuelve $m=0$. En los demás casos emparejamos las apariciones de cada lado e identificamos los lados emparejados respetando las etiquetas de los vértices. En cada vértice los pequeños arcos de las esquinas se unen en circunferencias, pues cada extremo tiene una pareja única. Damos a cada circunferencia su propio vértice. Las componentes resultantes son superficies cerradas, posiblemente con aristas paralelas. Las tres etiquetas originales de cada cara son distintas.

Subdividimos una vez y damos nombres distintos a los vértices resueltos, las aristas emparejadas y los triángulos. Los triángulos pequeños son banderas de un vértice, una arista incidente y un triángulo incidente que contiene esa arista. Sus tres tipos de enlaces son circunferencias de esquinas subdivididas, 4-ciclos y 6-ciclos. Cada bandera aparece una vez, de modo que las componentes son simpliciales.

*Dos cotas para los rangos.*
Supongamos que la componente $i$ contiene $m_i$ triángulos originales. Un triángulo y su pareja a través de un lado están en la misma componente. Son ternas distintas que comparten ese lado, por lo que usan cuatro etiquetas diferentes. La separación de vértices nunca identifica etiquetas distintas. Con al menos cuatro vértices antes de subdividir, la fórmula de Euler da $b_i\le m_i/2-2$ y por tanto $\sum_i(b_i+2)\le r$.

Para la segunda cota tomamos $f_i=6m_i$ y denotamos por $v_i$ el número de vértices tras subdividir. Damos a las tres esquinas de cada bandera pesos $1,2,3$ en el vértice original, centro de cara y punto medio, respectivamente. En un centro inciden seis banderas y en un punto medio cuatro. Cada uno recibe por tanto peso doce. Sea $a_i(x)$ el número de banderas en todas las copias de la etiqueta antigua $x$ en esta componente y pongamos $D_i=\sum_x(a_i(x)-12)_+$. Dar a cada copia resuelta un presupuesto de doce solo puede reducir el exceso cargado a su etiqueta. Por tanto
$$
 6f_i\le12v_i+D_i,\qquad f_i+4=2v_i+2b_i .
$$
Eliminando $v_i$ obtenemos $12(b_i-2)_+\le D_i$. Cada incidencia original aporta dos banderas. Como $\sum_i(u_i-12)_+\le(\sum_i u_i-12)_+$ para $u_i$ no negativos, obtenemos
$$
 12\sum_i(b_i-2)_+\le \sum_i D_i
 \le\sum_x(2d_Z(x)-12)_+=2E .
$$
Así $\sum_i(b_i-2)_+\le e$. Restar dos es esencial cuando muchas componentes tienen rango positivo pequeño.

*Suma de los costes de las componentes.*
Como $\lambda(i)$ es no decreciente, la suma parcial $\mathcal{B}$ es superaditiva. Sea $A(b)=326\,400\mathcal{B}(b)+1\,958\,400b+9396(b\bmod 2)$. Se cumple
$$
 A(b)-326\,400\mathcal{B}((b-2)_+)\le30\,192\,000(b+2).
$$
Para $0\le b\le19$, dividimos el lado izquierdo por $b+2$ y sustituimos los dos términos restantes $\lambda(b),\lambda(b-1)$, omitiendo los índices no positivos. El máximo ocurre en $b=12$, donde $638+585=1223$ da la igualdad. Para $b\ge20$ sea $v=\lfloor b/4\rfloor \ge5$. Por inducción $2v+2\le2^v$, luego $2b\le8v+6\le2^{v+2}$. Ambos sumandos son a lo sumo $108t_b\le108(v+3)$. Por tanto, el lado izquierdo es a lo sumo
$$
 326\,400(54b+648)+1\,958\,400b+9396\le30\,192\,000(b+2).
$$
*Recuperación de los triángulos originales.*
Aplicamos el Teorema 1.1 a cada componente con vértices auxiliares privados. Enviamos cada copia resuelta a su etiqueta original y mantenemos distintos los nombres de centros y puntos medios. En la imagen simplicial descartamos los tetraedros degenerados y cancelamos las repeticiones. Por cada triángulo original añadimos los cuatro tetraedros $T(s)$ de la Sección 5, usando en cada lado el punto medio de su par. Las dos apariciones de un par cancelan la cara de corrección correspondiente. Así recuperamos exactamente $Z$.

El volumen total es a lo sumo $988\,768m+\sum_i A(b_i)$, incluidos los $4m$ tetraedros de corrección. Para la primera cota usamos $b_i\bmod 2\le b_i$ y $\sum_i b_i\le r$. Para la segunda, sumamos la desigualdad anterior usando $\sum_i(b_i+2)\le r$ y $\sum_i(b_i-2)_+\le e$.
Sustituyendo obtenemos (5.2). En $x$ las copias resueltas cuestan a lo sumo $42d_Z(x)$ (dos banderas por incidencia, cada una de carga a lo sumo $21$ por el Teorema 1.1) y las correcciones a lo sumo $3d_Z(x)$. Un punto medio cuesta a lo sumo $21\cdot4+2$, un centro a lo sumo $21\cdot6+4$ y los vértices privados conservan sus cotas individuales.

□

Si $Et_E\le Cm$ para un entero no negativo $C$, entonces $\mathcal{B}(e)\le18Et_E$ y (5.2) da
$$
 |Q|\le(16\,084\,768+5\,875\,200C)m .
$$
Para grado máximo seis podemos tomar $C=0$. Con grado máximo acotado también basta que solo $O(m/\log(2+m))$ vértices tengan grado mayor que seis, pues $E\le3m$ implica $t_E=O(\log(2+m))$.

## 6 Una familia que recuerda un grafo cúbico
Para contar superficies sin nombres de vértices necesitamos reconocer los datos que las distinguen. Usamos el grado nueve para localizar determinados vértices y los vecinos comunes para leer un grafo. En toda esta sección $g\ge0$ y $n=2g+1$.

**Lema 6.1**

Existe una familia $\mathcal{X}_g$ como en el Teorema 1.3 tal que
$$
g^{2g}\le|\mathcal{X}_g|(4g+2)^3\,2^{5g+1}\qquad(g>0).\tag{6.1}
$$
**Demostración**

Usamos el alfabeto $\{\ast\}\cup(\{0,1\}\times[g])$. Fijamos un ciclo de longitud $n$, denotado por $v$, y partimos de la permutación identidad $p_0$. Dadas dos permutaciones $\sigma,\tau$ de $[g]$, en el paso $j$ ponemos $x=(0,\sigma(j))$ y $y=(1,\tau(j))$. Multiplicamos $p_{j-1}$ por la derecha por un 3-ciclo sobre $\ast,x,y$, eligiendo el sentido que mantenga cíclica $vp_j$. En efecto, intercambiar $\ast,x$ divide el ciclo de $vp_{j-1}$ en dos. Intercambiamos $y$ con el miembro de $\ast,x$ que esté en el otro ciclo. El producto de las dos transposiciones es un 3-ciclo. En $p_{j-1}$ los dos símbolos nuevos están fijos, por lo que esta operación inserta ambos en el ciclo de $\ast$. Fijamos una regla para la elección.

Los dos primeros símbolos después de $\ast$ en la permutación final dan el último par insertado en uno de los dos órdenes posibles. Sus primeras coordenadas identifican las entradas de $\sigma$ y $\tau$. El orden tras $\ast$ indica qué 3-ciclo invertir. Recuperamos $p_{g-1}$ y repetimos hasta conocer las dos listas. Las $(g!)^2$ entradas producen así distintas $p_g$, y $v,u=vp_g,v^{-1}u$ son ciclos.

Usamos dos copias del alfabeto y los tres emparejamientos $s_0=1,s_1=v,s_2=u$ entre ellas. Subdividimos cada arista una vez, con un punto medio propio. Llamamos nodos a los $2n$ vértices originales. Tras subdividir hay $5n$ vértices y $12n$ apariciones dirigidas de aristas. Atravesamos cada punto medio en línea recta. En los nodos rotamos los colores en órdenes cíclicos opuestos en las dos partes. Elegimos los órdenes de manera que una salida de color $c$ de la primera parte vuelva tras cuatro pasos a una salida de ese color mediante
$$
 s_{c+2}^{-1}s_c\in\{u^{-1},v,v^{-1}u\},
$$
con índices módulo tres. Cada permutación es cíclica, por lo que el sucesor $\pi$ en las aristas dirigidas tiene tres órbitas de longitud $4n$ cada una.

Para cada arista dirigida $i$ de origen $o_i$ introducimos un vértice privado $t_i$. Usamos los dos triángulos
$$
 [o_i,o_{\pi i},t_i],\qquad [t_i,o_{\pi i},t_{\pi i}].
$$
Tapamos cada ciclo de vértices privados por la triangulación de orejas alternadas de la Sección 5. Las aristas antiguas se emparejan por inversión y el lado de cada transición se une al siguiente par de triángulos. El enlace en un vértice antiguo sigue su orden cíclico. En $t_i$ el camino de la banda une a los dos vecinos en el ciclo privado y el disco lo cierra. El grafo antiguo es conexo porque $v$ es cíclica. Estas comprobaciones dan una superficie cerrada y conexa. Los órdenes indicados cancelan las aristas antiguas orientadas y todas las aristas interiores de las bandas. Orientamos los discos para cancelar los ciclos privados y obtenemos una orientación de toda la superficie.

Hay $17n$ vértices y
$$
 24n+3(4n-2)=36n-6=72g+30
$$
triángulos. La ecuación (2.1) da $b=2g$. Cada vértice antiguo de grado $k$ en el grafo pertenece a $3k$ triángulos. Cada vértice privado pertenece a tres triángulos de banda y a lo sumo tres de disco. Por tanto los nodos son exactamente los vértices de grado nueve. Dos nodos distintos estaban unidos por una arista en el grafo cúbico si y solo si tienen un vecino común en la superficie. Un vértice privado toca a lo sumo un nodo y un punto medio registra los dos extremos de su arista de emparejamiento.

Sea $\mathcal{X}_g$ el conjunto de los tipos de isomorfismo simplicial obtenidos. Para $g=0$ la construcción da un tipo. Supongamos $g>0$. Los tres vecinos de cada nodo en el grafo cúbico son distintos porque $v,u,v^{-1}u$ son ciclos de longitud $n>1$. Para contar las presentaciones de un tipo fijamos una presentación de referencia y transportamos a ella el grafo cúbico de cualquier otra presentación mediante un isomorfismo. Debemos recuperar los colores aunque el isomorfismo pueda olvidarlos.

En el grafo de referencia los colores cero y uno forman un ciclo hamiltoniano $C$, pues recorrer un emparejamiento y volver por el otro aplica el ciclo $v$ o $v^{-1}$. Llamamos cuerdas a las aristas restantes. Sea $M$ la imagen del emparejamiento de color dos de la otra presentación. Guardamos los datos siguientes.

1. Las imágenes ordenadas de los dos nodos de etiqueta $\ast$, comenzando por la primera parte.
1. La pareja en $M$ de un nodo de referencia fijo (a lo sumo $4g+2$ opciones).
1. Un bit por cada una de las $n$ cuerdas de referencia, que indica pertenencia a $M$.

Para recuperar $M$ partimos del nodo de referencia del segundo dato y recorremos $C$. En cada nodo siguiente sabemos si la arista entrante pertenece a $M$. También conocemos el bit de su cuerda. De estas dos aristas y la saliente exactamente una pertenece a $M$, de modo que el recorrido determina todas las aristas de $M$.

El complemento de $M$ es a su vez un ciclo hamiltoniano. El par ordenado del primer dato especifica su primera arista y su dirección. Alternar los colores cero y uno en el ciclo recupera las dos partes y las etiquetas de los nodos, pues la permutación $v$ está fija. Leer $M$ da ahora $u$, luego $p_g=v^{-1}u$ y ambas permutaciones iniciales. Cada tipo tiene por tanto a lo sumo $(4g+2)^3 2^{2g+1}$ presentaciones procedentes de pares generadores. Por último,
$$
\frac{g^g}{g!}\le\exp(g),\qquad
 \frac{g^{2g}}{(g!)^2}\le\exp(2g)\le 2^{3g}.
$$
La primera desigualdad retiene un solo término de la serie exponencial. El recuento de los $(g!)^2$ pares da (6.1).

□

Tomemos cualquier par generador del tipo y su tabla ordenada de entrada. Toda historia con rutas desde esta entrada es bilateral. Una orientación de la superficie da una elección continua de lado a lo largo de un ciclo orientado. Se extiende a las dos tapas y un cambio de triangulación la transporta a través del producto. Así $j=0$ y hay exactamente $g$ cortes. En particular el número de cortes no revela qué entrada elegimos.

## 7 Lectura inversa de una historia
Guardamos el giro orientado $\rho$ y la involución de parejas $\alpha$ sobre las apariciones numeradas de los lados. Los ciclos de $\rho$ dan las caras. Para recuperar los vértices tomamos una esquina al inicio de cada lado orientado $i$ y la identificamos con la esquina inicial de $\rho\alpha i$. Son exactamente las identificaciones a través de las aristas. Generan todas las identificaciones en un vértice porque su enlace es conexo. El registro determina así el tipo de entrada. Fijamos enumeraciones de los conjuntos finitos. Solo necesitamos una respuesta única en registros que proceden de una historia.

En esta sección seguimos las historias orientables del Teorema 1.3. Podemos orientar el estado inicial, extender su orientación por las tapas de cada corte bilateral y transportarla al otro extremo de cada capa producto. Sea $s(i)$ el bit que indica si invertimos el giro de la cara de $i$, y sea $a(i)$ la dirección local de la tabla original. Los recorridos orientados inducen sentidos opuestos sobre el lado común, de modo que
$$
 a(i)\oplus a(\alpha i)=s(i)\oplus s(\alpha i).\tag{7.1}
$$
Por (7.1), dos elecciones de los signos de las caras difieren en una constante sobre el grafo dual conexo. Los signos comparan dos convenciones de giro. Podemos omitirlos si trabajamos directamente con $\rho$. Solo necesitaremos el giro original a la salida de una capa producto, donde se recupera con un bit.

### 7.1 Un registro terminal

**Lema 7.1**

Una tabla terminal de rango cero con $M$ triángulos admite un registro de $E_0(M)=\lceil 29M/10\rceil +1$ bits dado $M$.

**Demostración**

El grafo superviviente de la Sección 2 es un árbol. Orientamos las caras coherentemente a través del árbol dual. Escribimos $\rho$ para el giro resultante, $f$ o $f^{-1}$ en cada cara. Conservamos en el recorrido del disco las posiciones de ambos lados de cada arista de árbol. La posición siguiente a $i$ es
$$
 \pi i=\begin{cases}
 \rho i & \text{en el grafo superviviente},\\
 \rho\alpha i & \text{en el árbol dual}.
 \end{cases}
$$
Si partimos de los ciclos de caras individuales, cada arista del árbol dual empalma dos ciclos distintos. Por ello $\pi$ es un único ciclo de $3M$ posiciones.

Dentro de cada árbol los pares de posiciones no se cruzan. Para una arista del árbol primal coloreamos con bits distintos los vértices de sus dos lados. Leemos el bit del vértice inicial de cada lado. Solo cambia al recorrer la arista elegida. Un cruce orientado del árbol dual seguido del giro deja fijo ese vértice. Las dos apariciones de cualquier otra arista primal tienen el mismo bit. No pueden intercalarse con las de la arista elegida. Para una arista dual usamos los dos colores de caras obtenidos al quitar esa arista del árbol dual. Vale el mismo argumento.

*Cómo reconocer un cierre sin leer otro bit.*
Numeremos las posiciones desde cero en el orden de $\pi$. Sea $\sigma$ la involución que intercambia las parejas duales y fija las posiciones primales. Por construcción, $\rho=\pi\sigma$, y cada órbita de $\rho$ tiene tres elementos. En una pareja dual llamamos apertura a la primera aparición y cierre a la segunda.

Supongamos que $i$ cierra la apertura $a<i$. Entonces $b=\rho i=a+1$ es menor que $i$, pues $\rho$ no tiene puntos fijos. Por la ausencia de cruces, $a<\sigma b<i$. Así $c=\rho b=\sigma b+1\le i$. La igualdad daría una órbita de longitud dos, de modo que $c<i$. Además, $\rho c=i$ implica $\sigma c=i-1$. Por tanto, los pasos $b\mapsto c\mapsto i$ se leen enteramente a partir de posiciones ya resueltas.

Recíprocamente, al llegar a $i$ buscamos dos pasos ya determinados que terminen en $i$. Solo usamos parejas con ambos extremos anteriores a $i$ y posiciones fijas ya leídas. Si encontramos $b\mapsto c\mapsto i$, la identidad $\rho^3=1$ fuerza $\rho i=b$, luego $\sigma i=\pi^{-1}b$. Para detectar un cierre exigimos $\pi^{-1}b<i$. El párrafo anterior demuestra que esta prueba detecta todos los cierres. La inyectividad de $\rho$ excluye respuestas contradictorias.

Hay $M-1$ cierres duales. En cada una de las $2M+1$ posiciones restantes leemos un bit que distingue una apertura dual de una posición primal. En cada una de las $M+2$ posiciones primales leemos además un bit de apertura o cierre. El emparejamiento primal se recupera cerrando la última apertura libre. La permutación del recorrido y las parejas duales ya dan $\rho$. Esta codificación por separado cuesta
$$
 (2M+1)+(M+2)=3M+3 .
$$
*Recuento conjunto de los registros.*
Podemos ahorrar bits aprovechando el orden de las aperturas primales. Iniciamos el recorrido en cualquier posición primal. Existe una porque hay $M+2$. Escribimos $D,X$ para una apertura y un cierre duales, y $O,C$ para una apertura y un cierre primales. La primera letra es $O$. Como los emparejamientos no se cruzan en cada árbol, la palabra determina ambos y con ello la tabla salvo reetiquetado. Contamos las palabras posibles y usamos su índice como registro.

Intervienen tres restricciones locales. Las letras $OC$ no pueden ser consecutivas. Formarían una pareja, pero el giro desde una posición primal permanece en el mismo triángulo. Dos lados de ese triángulo no pueden estar emparejados porque sus tres vértices son distintos. Tampoco puede aparecer $DX$. Para un cierre en $i$, la posición anterior $i-1=\sigma c$ tiene pareja $c<i$, así que no puede ser una apertura dual. Por último, en $DOX$ la posición central queda fija por $\sigma$. Esto da $c=i-1$ y $\sigma b=i-2$. Como $b<i$ y $b\ne c$, se tiene $b\le i-2$. Esto impide una apertura dual en $i-2$.

Asignamos a cada prefijo el estado $B$ si termina en $D$, el estado $F$ si termina en $DO$ y el estado $A$ en los demás casos. Los potenciales son
$$
 u_A=780,\quad u_B=724,\quad u_F=571.
$$
Damos a $X,D,O,C$ los pesos $780,390,209,209$, respectivamente. Si alguna continuación empieza por $X$, la prueba de cierre obliga a todas a empezar por $X$. Esta transición va de $A$ a $A$. En caso contrario, la suma de los pesos de las letras multiplicados por los nuevos potenciales es a lo sumo 780 veces el potencial actual, como muestran las tres filas siguientes.
$$
\begin{array}{ll}
 A &390u_B+418u_A=780u_A,\\
 B &390u_B+209u_F+209u_A=780u_B-1,\\
 F &390u_B+209u_A=780u_F.
\end{array}
$$
Toda palabra completa termina en el estado $A$, pues la apertura de un sufijo $D$ o $DO$ quedaría sin cierre dual. Para cada longitud sumamos, sobre los prefijos distintos, el producto de los pesos de sus letras por el potencial actual. Tras la primera letra la suma es $209u_A$. Cada paso posterior la multiplica a lo sumo por 780. A longitud $3M$, cada palabra tiene $M-1$ letras de cada tipo dual y $M+2$ letras primales. Al cancelar $u_A$ obtenemos la siguiente cota para el número $N_M$ de palabras.
$$
 N_M(780\cdot390)^{M-1}209^{M+2}\le209\cdot780^{3M-1},
 \qquad N_M\le\frac{390}{209}\left(\frac{1560}{209}\right)^M.
$$
Como $1560^{10}<2^{29}\cdot209^{10}$ y $390<2\cdot209$, basta el número de bits anunciado. Para todo $M\ge20$ es estrictamente menor que $3M$.

□

### 7.2 Tapas solapadas
Consideremos $k$ cortes bilaterales sucesivos que terminan en un registro de $M$ triángulos. Sea $r$ el número de triángulos añadidos durante esta secuencia. Cada corte aporta al menos seis, así que $6k\le r\le M$. Las caras antiguas sobreviven aunque puedan dividirse sus esquinas y cambiar sus parejas. En un triángulo nuevo de abanico llamamos borde al lado exterior $x$. Sus lados radiales son $\rho x,\rho^2x$.

**Lema 7.2**

Dados el registro final y $k,r$, podemos especificar el registro inicial mediante una permutación de $k$ posiciones y
$$
 B_* = \lfloor 9M/512\rfloor +1+15k+r
$$
bits.

**Demostración**

Supongamos primero que conocemos el conjunto de posiciones de borde. Para cada corte elegimos como semilla un par de bordes correspondientes. Guardamos el par no ordenado de posiciones de lado, con el índice menor primero. Los cortes posteriores conservan las posiciones de los triángulos anteriores. Los dos abanicos de cada corte usan triángulos distintos, de modo que las semillas identifican $2k$ bordes diferentes.

Sea $P(x)$ la consulta del borde correspondiente en el abanico emparejado y $E(x)$ la de la salida que resulta al seguir la pareja actual a través de los bordes intermedios. Las reglas siguientes definen derivaciones finitas. En la última línea las variables intermedias $i,j$ recorren posiciones.
$$
\begin{aligned}
 \alpha x\text{ fuera de los bordes}&\ \Longrightarrow\ E(x)=\alpha x,\\
 \alpha x\text{ en un borde},\ P(\alpha x)=y,\ E(y)=z
   &\ \Longrightarrow\ E(x)=z,\\
 x\text{ en una sola semilla con }y &\ \Longrightarrow\ P(x)=y,\\
 x\text{ sin semilla},\ E(\rho^2x)=\rho i,\ P(i)=j,\ E(\rho^2j)=\rho y
   &\ \Longrightarrow\ P(x)=y .
\end{aligned}
$$
Dos derivaciones finitas de la misma consulta dan la misma respuesta. Inducimos sobre la primera derivación. Su prueba inicial fuerza la regla de la segunda. Para la última regla la primera salida fija $i$ por inyectividad de $\rho$, luego la consulta de pareja fija $j$ y la última salida fija $y$.

¿Por qué la última regla sigue correctamente ambos bancos? En la numeración original $f$, sea $i$ el predecesor de $x$ en el primer abanico y sean $j,y$ sus respectivas parejas. Al insertar las tapas, las parejas radiales satisfacen $\alpha(f^2x)=fi$ y $\alpha(fj)=f^2y$. El signo es constante en cada abanico porque los sectores vecinos recorren el radio común en sentidos opuestos. Los dos abanicos tienen signos opuestos porque los bordes correspondientes tienen la misma numeración local y los bancos orientados del corte se recorren en sentidos opuestos. Si $\rho=f$ en el primer abanico, entonces $\rho=f^{-1}$ en el segundo y obtenemos la regla indicada. Si se intercambian los signos, intercambiamos $x,i$ e $y,j$ y usamos la involución $\alpha$. La misma regla recorre ahora el ciclo al revés. Desde la semilla ambos recorridos alcanzan todos los bordes. Recuperamos cada pareja antigua desplazada entrando por un borde, cruzando a su pareja y saliendo por el lado emparejado allí.

Para varias inserciones, en esta prueba de existencia restauramos primero el par más reciente. Sustituimos cada cruce anterior por el camino correspondiente y paramos en la posición deseada incluso si es un borde anterior. Concatenamos los caminos cuando la derivación anterior continúa por ese borde. Por inducción en el número de inserciones se recuperan las mismas salidas antiguas y luego el registro antiguo restringiendo a las posiciones antiguas. La cronología prueba la existencia de estos caminos. Las cuatro reglas solo usan el registro final y los datos guardados.

En efecto, la orientación anterior a los cortes se extiende a cada par de abanicos. La extensión coincide con la orientación recibida salvo una inversión global. Restringir $\rho$ a las caras antiguas da por tanto un giro coherente para las parejas restauradas, incluso si las caras dejaron de ser vecinas en la tabla recibida.

*Una decisión binaria por borde adicional.* Fijemos las semillas y consideremos la familia de posibles conjuntos de $r$ bordes. Una posición es común si es un borde en todos los miembros. Consideremos una posición $z$ para la que cada miembro satisface una de las dos alternativas
$$
 z\text{ es un borde},\qquad z=\rho i\text{ para un borde }i.
$$
Son excluyentes, pues un borde y su lado radial no pueden ser ambos bordes. Si en la familia ocurren ambas alternativas, la dividimos según la respuesta. Cada rama gana un borde común, bien $z$ o bien $\rho^{-1}z$. Ninguno era común antes de la división.

Afirmamos que si no es posible dividir así la familia, esta contiene a lo sumo un conjunto. Debemos comprobarlo incluso si los caminos de distintos miembros pudieran atravesar costuras diferentes. Comparemos una consulta con derivación finita en cada miembro. Para una consulta de pareja exigimos que la entrada sea común. Para una consulta de salida exigimos que en cada miembro la respuesta sea $\rho i$ para algún borde $i$ de ese miembro. Por inducción sobre una derivación probamos que la pareja es un borde común y la salida es el giro de un borde común, respectivamente.

Para una salida desde $x$, tomemos $z=\alpha x$. Cada miembro salta en un borde o se detiene en una respuesta del tipo prescrito. Como no hay división posible, todos toman la misma decisión. Una parada prueba la afirmación de inmediato. En un salto, la consulta de pareja comienza en un borde común y tiene respuesta común por inducción. La salida restante comienza entonces en la misma posición en todos los miembros y conserva la condición de destino. Para una consulta de pareja el caso de la semilla está fijado. En otro caso, la salida desde $\rho^2 x$ alcanza el giro del borde siguiente en cada miembro, por el recorrido del abanico ya demostrado. La inducción identifica el siguiente borde común $i$, después su pareja común $j$ y finalmente el borde común $y$ a partir de la salida desde $\rho^2j$. Todas las comparaciones usan subderivaciones más cortas.

Por tanto, los bordes comunes contienen las semillas y son cerrados bajo el sucesor de abanico de cada miembro. Alcanzan todos los abanicos y los miembros coinciden. Al comenzar con $2k$ bordes comunes quedan a lo sumo $r-2k$ decisiones binarias por rama. Hay así a lo sumo $2^{r-2k}$ registros iniciales por conjunto de semillas. Este conteo finito no exige una búsqueda eficiente de la posición que divide la familia.

Hay $N=\binom{3M}2$ pares candidatos a semilla. Usamos $\binom Nk\le (3M)^{2k}/(2^k k!)$ y elevamos al cuadrado $(3M/512)^k\le k!\exp(3M/512)$. Como $512^2/2=2^{17}$, resulta
$$
 \binom Nk 2^{r-2k}\le 2^{17k}\exp(6M/512)\, k!\,2^{r-2k}
 \le k!\,2^{B_*}.
$$
Aquí $\exp(2)<8$. La permutación y los bits indexan las posibilidades en un orden fijo.

□

### 7.3 Lectura de una capa producto

**Lema 7.3**

Dados el registro de salida, el área de entrada $M$ y la longitud dirigida de las filas $w$ de una capa producto de rango par al menos dos, el lector puede recuperar el registro de entrada con
$$
\begin{aligned}
 E_1(M,w)&=29+\lfloor M/256\rfloor +\min\{r_0,r_1,r_2\},\\
 r_0&=\lfloor 744M/256\rfloor +9w,\qquad r_1=3M+4w,\\
 r_2&=\lfloor 923M/256\rfloor +3\lfloor (M-109)/18\rfloor
\end{aligned}
$$
bits. La misma regla sirve para todo atlas admisible.

**Demostración**

Usamos el recorrido del Lema 7.1 sobre las $N=3M$ posiciones de entrada. Hay tres clases de pares. Un par pertenece al árbol dual, a una rama podada del grafo superviviente o a una fila. La pertenencia coincide en sus dos extremos. Explicamos primero qué pares siguen admitiendo la descripción por paréntesis.

*Pares fuera de las filas.*
Para el árbol dual se conserva la prueba por colores de caras. Para una arista de rama necesitamos una coloración de vértices que cambie al cruzar esa arista y ninguna otra superviviente. Para ello le damos peso uno en $\mathbb{F}_2$ y a las demás peso cero. Cada fila final tiene suma de pesos cero. Ponemos potencial constante cero en los vértices reducidos y deshacemos la reducción. Al reinsertar una hoja damos a su potencial el valor del vecino más el peso de la arista. Al deshacer una supresión los valores de los extremos difieren en la suma de pesos del camino subdividido. Ambos extremos dan el mismo potencial en el vértice restaurado. Esto también vale si coinciden. El potencial separa el par elegido en el recorrido y es constante a través de los demás pares de rama. Por ello los pares de rama no se cruzan entre sí.

Primero leemos las posiciones de filas y sus parejas. Para reconocer los cierres duales mantenemos la numeración completa del recorrido y tratamos las posiciones de filas como puntos fijos de $\sigma$. La prueba del Lema 7.1 usa únicamente las caras triangulares y la ausencia de cruces entre parejas duales. Una vez recuperadas estas, los paréntesis de ramas se leen en su propio orden.

*Orden y parejas de las filas.*
La tabla de salida de la capa ya tiene una orientación coherente en su numeración original. En efecto, los triángulos de las tiras se orientan coherentemente y la identificación de bancos opuestos invierte el sentido inducido en sus segmentos. Por (7.1), un bit basta para elegir entre el giro recibido y su inverso en todas las caras a la vez. En la tabla de salida escribimos $f'$ y $\alpha'$ para el giro y la pareja. Desde el lado de frontera del primer triángulo pequeño de una aparición, la operación
$$
 S=f'\alpha'f'\alpha'f'
$$
avanza un segmento del contorno superior. Se comprueba pasando por los dos triángulos entre segmentos exteriores consecutivos de la Sección 2.3. Así $S^3$ avanza una fila. El segmento central es el segundo en ambos sentidos. Para dos inicios $i,j$ podemos detectar si las filas son opuestas comprobando
$$
 \alpha'S(i)=S(j).
$$
Una posición inicial de la salida determina así el patrón cíclico de filas opuestas. La prueba usa solo giros y parejas. Nunca consultamos en qué sentido apunta la arista inicial.

En la entrada borramos del recorrido los cruces del árbol dual y las excursiones podadas. Las posiciones restantes aparecen en el orden físico de la frontera salvo la elección de inicio y sentido. Aquí intervienen las pruebas de esquinas. Un cruce del árbol dual conserva el extremo levantado. Cada excursión por una rama borrada vuelve a su esquina de unión en el disco abierto. Para probar esto sobre las clases de esquinas, tomamos cualquier coloración binaria que respete las identificaciones fuera de las filas. En cada arista superviviente fuera de las filas usamos como peso la diferencia de colores de sus extremos y damos peso cero a las aristas de fila. Los pesos coinciden en apariciones opuestas. Se aplica la construcción de potencial anterior. Su potencial es constante en la unión conexa de las filas. Lo trasladamos por esa constante y lo sumamos a la coloración en los vértices proyectados. La coloración queda constante a través de cada intervalo y los colores de los extremos de cada segmento de fila permanecen intactos. Como las coloraciones binarias separan clases distintas de esquinas, el final de un segmento retenido y el inicio del siguiente coinciden en el disco abierto. Las pruebas de filas y giros dan la misma incidencia para el orden prescrito. En un ciclo simple de frontera, una primera arista orientada determina todos los sucesores, como queríamos probar.

Marcamos las $w$ posiciones retenidas, elegimos la posición inicial y el sentido del recorrido y marcamos el último segmento de cada fila. Contar los finales da los índices de las filas, de modo que el patrón de salida identifica la fila emparejada. Los dos bancos recorren la banda en sentidos opuestos. En efecto, los recorridos de las caras orientadas se oponen en cada arista de la banda y borrar una excursión podada conserva su orden. Al invertir todo el recorrido se invierten ambos bancos. Así, el segmento $i$ de una fila de longitud $q$, numerada desde cero, siempre se empareja con el segmento $q-1-i$ del otro banco. Bastan las marcas de final de fila.

*Una sola palabra para el recorrido y las marcas de fila.*
La salida tiene $9d$ triángulos, así que al reconstruir la entrada el lector conocerá el número $d$ de filas dirigidas. Usamos seis letras. Como antes, $D,X$ abren y cierran parejas duales. Ahora $O,C$ se refieren solo a parejas de ramas. Escribimos $R$ para un segmento ordinario de fila y $E$ para el último segmento de una fila dirigida. La palabra localiza así las filas y sus finales. Dados los dos inicios, el sentido y el bit de salida, conocemos las parejas de las filas por el argumento anterior. Los otros dos emparejamientos se recuperan cerrando la apertura libre más reciente del tipo correspondiente.

La distinción entre ramas y filas es importante. Para las ramas podemos excluir $OC$ consecutivas por el mismo argumento del Lema 7.1. No imponemos esa restricción al atravesar una marca de fila. Como las dos letras de fila son posiciones fijas de $\sigma$, la prueba para detectar los cierres duales sigue siendo válida. En particular, $DX$ y $DOX$ siguen siendo imposibles.

Usamos los mismos estados $A,B,F$ del recuento terminal. El prefijo vacío empieza en $A$. Damos a $X,D,O,C,R,E$ los pesos $z,a,b,b,r,e$, respectivamente. Aquí $b$ denota un peso, no el rango homológico. Los potenciales son $z,u_B,u_F$. Cuando el cierre $X$ es forzado, la única transición va de $A$ a $A$. En otro caso, las sumas ponderadas en los estados $A,B,F$ satisfacen
$$
\begin{aligned}
 au_B+(2b+r+e)z&\le z^2,\\
 au_B+bu_F+(b+r+e)z&\le zu_B,\\
 au_B+(b+r+e)z&\le zu_F.
\end{aligned}
$$
Las dos letras de fila vuelven a $A$. Cada fila de la tabla siguiente satisface estas desigualdades con $2^qr=2^{q+k}e=b$.
$$
\begin{array}{rrrrrrr|rrr}
 z&a&b&r&e&u_B&u_F&q&k&j\\\hline
 1916&958&512&1&1&1780&1404&9&0&744\\
 64&32&16&1&1&60&48&4&0&768\\
 1704&852&280&280&35&1658&1424&0&3&923
\end{array}
$$
Toda palabra completa termina en $A$. Entre las $M+2$ posiciones fuera de las parejas duales, $w-d$ llevan $R$ y $d$ llevan $E$. Al aplicar el argumento de suma sobre prefijos desde el prefijo vacío a las $W$ palabras distintas obtenemos
$$
 W(za)^{M-1} b^{M+2}2^{-qw-kd}\le z^{3M},
 \qquad W\le\frac{za}{b^2}\left(\frac{z^2}{ab}\right)^M2^{qw+kd}.
$$
Por multiplicación entera se comprueba que $za\le32b^2$ y $(z^2)^{256}\le 2^j(ab)^{256}$ en las tres filas. Bastan así $\lfloor jM/256\rfloor +qw+kd+6$ bits. Para leer el registro antes de reconstruir la salida, reemplazamos $d$ por $\lfloor (M-109)/18\rfloor $ usando la desigualdad de área demostrada en la Sección 8. Las tres estimaciones se aplican al mismo conjunto de palabras, por lo que tomar el mínimo no requiere otro bit de elección.

Los dos inicios y el sentido dan a lo sumo $18M^2$ opciones. Para $i=\lfloor M/256\rfloor $, la cota $18(256i+255)^2\le2^{i+22}$ se verifica para $i=0,1,2$ y luego se acota el factor de crecimiento por dos. Al añadir un bit para la orientación de la salida se obtiene $E_1(M,w)$.

□

## 8 Una palabra controla dos costes
Dividimos la historia en secuencias de cortes consecutivos. Cerramos cada secuencia con la capa producto siguiente o con el cono terminal. Permitimos secuencias de longitud cero. En cada bloque $M$ denota ahora el área *después* de sus $k$ cortes. Un bloque terminal usa $w=0$ para el recuento.

**Lema 8.1 · Registro conjunto**

Con $D$ como en el Teorema 1.3, una palabra de a lo sumo $D+16g+26$ bits y una permutación de $g$ posiciones determinan el tipo de entrada.

**Demostración**

Sea $u(q)$ una cadena de $q$ unos seguida de un cero. Sea $v(q)$ la concatenación de $u(\lfloor q/256\rfloor )$ y los ocho bits del residuo. La cabecera terminal es $u(0)v(M/2)u(k)$, pues $M$ es par. Una capa lleva $u(1)v(w)v(M)u(k)$, de longitud $c+k$ con $c=21+\lfloor M/256\rfloor +\lfloor w/256\rfloor $.

Tras la cabecera escribimos $v(r)$ y los bits del Lema 7.2. El campo de tapas tiene longitud
$$
 b_*=9+\lfloor r/256\rfloor +B_* .
$$
Cerramos el bloque con el registro terminal o de capa. Podemos leer los campos en orden directo aunque reconstruimos las superficies en orden inverso.

| Bloque | Cabecera | Tapas | Última operación |
| --- | --- | --- | --- |
| Terminal | $\lfloor M/512\rfloor +k+11$ | $b_*$ | $E_0(M)$ |
| Capa | $c+k$ | $b_*$ | $E_1(M,w)$ |

**Tabla 3.** Bits de cada bloque. Los bloques comparten una sola permutación.

Las cabeceras dan las cantidades sucesivas $k$ de cortes. Suman $g$ porque el rango baja de $2g$ a cero de dos en dos. Asignamos a cada bloque las $k$ posiciones siguientes de $\{1,\ldots,g\}$. Trasladamos su permutación a este intervalo. Su unión es una sola permutación. La palabra permite recuperar los intervalos y por tanto cada permutación local por restricción y traslación inversa. Tampoco hay ambigüedad si un bloque tiene cero cortes.

Leemos primero la tabla terminal y deshacemos sus cortes. Luego deshacemos la capa anterior y sus cortes, y así hasta la entrada. Cada paso restaura un registro con posiciones nombradas. Las enumeraciones fijas sirven para cualquier numeración de la tabla dada. Por tanto, cada palabra y permutación determinan a lo sumo un tipo, aunque varias descripciones puedan dar ese tipo.

Sea $x=M-9d$ el área perdida en una capa y $P=M+14d+w$ su volumen en (2.3). Para el bloque terminal usamos $x=P=M$.

*Restricciones de la superficie.* Cada corte reduce el rango en dos, así que una capa tiene rango par $a\ge2$. Si la espina reducida tiene $u$ vértices, entonces $d+2=2(u+a)$ y $3u\le d$. En particular $2a\le d\le6a-6$. La regla $M>108a$ da
$$
 d\ge4,\qquad M\ge18d+109 .
$$
Así, $d=12$ exige al menos 325 caras, lo que excluye tanto $(M,d,w)=(218,12,12)$ como $(218,12,174)$. Tampoco cabe un área terminal de 16. Empezamos con al menos 30 caras, los cortes aumentan el área y las capas dejan $9d\ge36$ caras. Estos ejemplos pequeños ilustran cuánta información pierde la prueba aislada $18d<M$.

*Coste de los bloques.* Separamos $16k+257r/256$ bits en cada bloque. El número de cortes en unario aporta $k$, el índice aporta $15k+r$ aparte del término de área y la constante, y el campo de longitud cuesta a lo sumo $9+r/256$. En el bloque terminal queda a lo sumo
$$
 11+\lfloor M/512\rfloor +10+\lfloor 9M/512\rfloor +E_0(M)\le26+3737M/1280 .
$$
Para una capa el coste restante $C$ es a lo sumo $E_1(M,w)+c+10+\lfloor 9M/512\rfloor $. El Lema 7.3 da
$$
\begin{aligned}
 512C&\le1501M+4610w+30720,\\
 512C&\le1549M+2050w+30720,\\
 1536C&\le5833M+6w+64256.
\end{aligned}
$$
La última línea usa $3\lfloor (M-109)/18\rfloor \le(M-109)/6$. Como $w\le M+2$, da $1536C\le5839M+64268\le6\cdot1947x$, donde $2x\ge M+109$. Las dos primeras líneas dan $256C\le751x+2305(P-x)$ y $256C\le775x+1032(P-x)$, respectivamente. En efecto, $P-x=23d+w$ y para ambos pares de coeficientes $(a,s)$ se cumple $(23s-9a)d\ge15360$ porque $d\ge4$.

Cada capa aporta $P-x=23d+w>0$. Por tanto, cuando $V=0$ la cota terminal se aplica a todo $X$. Para $V>0$, el coeficiente terminal $3737/5$ es menor que los tres coeficientes de área. Sumamos con un mismo par por todos los bloques antes de tomar mínimos. Las pérdidas más el área terminal suman $X$, y los volúmenes suman $p$. Cada cara nueva se cuenta en su bloque de nacimiento, por lo que $\sum r=2L$, aun si otras tapas la atraviesan. Como $\sum k=g$, la longitud de la palabra es a lo sumo
$$
 26+16g+(B(X,V)+514L)/256 .
$$
Redondeamos hacia abajo una sola vez para obtener $D+16g+26$.

□

**Proposición 8.2 · Fracción excepcional**

Escribimos $h=\lfloor \log_2 g\rfloor $ para $g>0$, ponemos $h=0$ en $g=0$ y definimos
$A(g)=18g+\lceil 3g/2\rceil +3h+37$.
Para cada entero $t\ge0$ existe un conjunto excepcional propio de fracción a lo sumo $2^{-t}$ en $\mathcal{X}_g$. Toda historia con rutas de cada presentación de cada tipo restante satisface
$$
H<D+A(g)+\max\{1,t\}.\tag{8.1}
$$
**Demostración**

Para $g>0$ llamamos barato de nivel $k$ a un tipo si alguna presentación admite una historia con $D\le k$. Hay menos de $2^{k+16g+27}$ palabras disponibles y a lo sumo $g!$ permutaciones. Conservamos los dos factoriales del recuento de pares generadores en la prueba del Lema 6.1. Uno cancela el coste de la permutación. La fracción barata es a lo sumo
$$
 \frac{g!\,2^{k+16g+27}(4g+2)^3 2^{2g+1}}{(g!)^2}
 \le 2^{k+A(g)-H},
$$
pues $4g+2\le2^{h+3}$ y $2^H\le g^g\le\exp(g)g!\le2^{\lceil 3g/2\rceil }g!$.
Tomamos $s=\max\{1,t\}$. Cuando $H\ge A(g)+s$ tomamos los tipos baratos en el nivel $k=H-A(g)-s$. Su fracción es a lo sumo $2^{-s}\le1/2$. Fuera de este conjunto $D>k$, como se pedía. En los demás casos, incluido $g=0$, usamos el conjunto vacío.

□

**Cotas superiores y primera fila del Teorema 1.3**

Los cortes de rango $2i$ usados para el Teorema 1.2 dan $L\le\mathcal D(g)$. En género cero el cono terminal cuesta 30. Supongamos $g\ge1$. Sin capas, $p=X$, y $\mathcal D(g)\ge108g$ da la cota anunciada. En otro caso comparamos cada volumen con el área que elimina. Como $w\le M+2$, cada capa ahorra
$$
 50x-9P=41M-576d-9w\ge32(M-18d)-18\ge3470.
$$
La última capa deja al menos 36 caras y rango positivo. Al menos un corte posterior añade seis o más caras. Por tanto, el cono terminal aporta al menos $41\cdot42$ a la misma diferencia. Sumando obtenemos
$$
 9p+5192\le50X\le100\mathcal D(g)+3600g+1500.
$$
Restamos 1500 de ambos lados. Para la cota inferior usamos $t=\lfloor H/2\rfloor $ en la Proposición 8.2. Como $\max\{1,t\}\le H/2+1$ y $2\lceil 3g/2\rceil \le3g+1$, restar $H/2$ y duplicar da $H<2D+39g+6h+77$, incluso si $g=0$.

□

**Corolario 8.3**

Para cada $g$, al menos la mitad de los tipos tienen la siguiente propiedad. Toda historia con rutas de cualquier presentación satisface
$$
256H<1032p,\qquad 256H<1947m+4408L+4992g+768h+9856 .
$$
Si $C$ es un entero positivo y $g\ge2^{\lceil (9(1947+4408C)+640)/32\rceil }$, entonces, para al menos la mitad de los tipos, toda historia con rutas de cualquier presentación cumple $L>Cm$ y $p>Cm$. Para $C=0$ basta $g\ge1$.

**Demostración**

Tomamos $t=1$ en (8.1). Queda al menos la mitad de los tipos y $H<D+39g/2+3h+77/2$. De la definición de $D$ se obtiene
$$
 256D\le1947m+4408L,\qquad 256D+257m\le\min\{1032p,1008p+1297V\}.\tag{8.2}
$$
En efecto, $514L=257(X-m)$ y $775+257=1032$. La primera estimación da la desigualdad de longitud. Si $g=0$, la desigualdad de volumen se sigue de $H=0$ y $p\ge30$. Para $g\ge1$, el ahorro $257m$ supera $256(39g/2+3h+77/2)$, pues $h\le g$ y $m=72g+30$.

Para $C>0$, el umbral indicado da $3100(C+1)+6h+77\le10h\le2^h\le g$. Si $L\le Cm$, la segunda desigualdad del enunciado daría
$$
 H<\frac{9}{32}(1947+4408C)g+\frac{39}{2}g+\frac{g}{2}\le H .
$$
Por tanto $L>Cm$ y $p\ge m+2L>Cm$.

□

**Los primeros cortes.**

Una historia con entrada orientable hace exactamente $g$ cortes. Contar tres aristas por corte da $L\ge3g$. ¿Qué obliga a gastar más incluso en el primer género positivo? Antes de la primera capa producto, los cortes dejan clases de homología independientes en la superficie original. Acotaremos cuántas de esas clases pueden sostener los vértices que alcanzan los cortes largos.

**Lema 8.4 · Soporte antes de la primera capa producto**

Partamos de una presentación de $\mathcal{X}_g$. Para cualquier tramo inicial de $t$ cortes de longitud total $\ell$, sea $a=\ell-3t$. Hay $t$ clases independientes de $H_1(Y;\mathbb{F}_2)$ con representantes soportados en un conjunto común de a lo sumo $4a$ vértices. En particular, $t\le3a$.

**Demostración**

*Levantamiento simultáneo de las clases.* Demos un bit a cada esquina de cada triángulo. Llamemos pendiente de un lado a la suma de los bits de sus dos extremos. Exijamos que las dos pendientes de cada arista coincidan. Entonces la suma de los bits a través de la arista en un extremo coincide con la suma en el otro. Tomemos este salto común como coeficiente de la arista. Los saltos suman cero alrededor de cada vértice, así que forman un ciclo. Recíprocamente, integramos un ciclo alrededor de cada enlace de vértice empezando con cualquier bit. La paridad da consistencia y la igualdad de saltos da la de pendientes.

El ciclo es frontera exactamente cuando las pendientes son diferencias de un potencial en los vértices. En efecto, sumar ese potencial a todas las esquinas conserva los saltos y deja cada cara constante. Los saltos dan entonces la frontera de las caras marcadas con uno. Recíprocamente, restamos un etiquetado de caras con la frontera especificada. Los saltos nulos dejan constantes los bits alrededor de cada vértice.

Retrocedamos a través de un corte. En cada una de sus dos tapas sumemos a todas las esquinas de cada vértice del borde la pendiente del radio que lo une al centro. Esta operación lineal conserva los saltos. Ahora cada radio tiene pendiente cero y, por la ecuación del triángulo, también cada arista del borde. Retiramos las tapas e identificamos los dos lados. Las pendientes coinciden en la costura. Si las pendientes restringidas admiten un potencial en la superficie abierta por el corte, este es constante en cada borde por separado. Dar a cada centro el valor de su borde extiende el potencial a las dos tapas. Al deshacer el ajuste obtenemos un potencial para las pendientes originales.

Añadamos el propio ciclo de corte. No puede ser frontera, pues un etiquetado de caras sería constante a través de las aristas sin cortar y por tanto constante por conexión dual. Sus pendientes sí admiten un potencial después de abrir el corte, pues sus saltos se anulan en el interior de cada enlace dividido. Así, en cualquier relación módulo fronteras, abrir el corte elimina su término y la extensión anterior da una relación entre las clases posteriores. Por inducción sus coeficientes se anulan y luego se anula también el del corte.

*Dónde pueden aparecer los saltos.* Al inicio todo ciclo de tres aristas delimita una cara. En efecto, el grafo antiguo es bipartito. Un vértice privado tiene solo dos vecinos antiguos y forma una cara con ellos. Cada uno de los tres paseos de la Sección 6 visita cada nodo una vez y cada punto medio a lo sumo una vez, por la permutación cíclica de salidas y los dos colores distintos de los emparejamientos. Por ello dos privados adyacentes con un vecino antiguo común flanquean la misma visita y forman con él una cara de la banda. Un triángulo de privados está en un polígono triangulado sin vértices interiores y es una cara.

Esta propiedad en un vértice original persiste hasta que lo visita un corte. Ningún centro nuevo es adyacente a un vértice intacto. Todo triángulo allí se proyecta a un triángulo anterior (la escisión nunca une copias de un mismo vértice ni de vértices anteriores no adyacentes) y la cara en ese vértice conserva precisamente las copias incidentes de los otros dos vértices. Por ello la primera visita no puede ser un corte de tres aristas, que aislaría una cara en el dual. Un vértice intacto tiene saltos nulos en todas las clases levantadas, por inducción hacia atrás. Un corte de longitud $k\ge4$ alcanza a lo sumo $k\le4(k-3)$ vértices originales nuevos. Su unión $U$ tiene por tanto tamaño a lo sumo $4a$.

*Dimensión en el soporte.* Si $U$ contiene todos los vértices, entonces $4a\ge17(2g+1)$ y basta usar $t\le g$. En otro caso consideremos una componente del grafo inducido en $U$, con conjunto de vértices $B$, $z$ vértices, $e$ aristas y $f$ caras internas. Su imagen en homología tiene dimensión a lo sumo
$$
 e-z+1-f .
$$
En efecto, el espacio de ciclos tiene dimensión $e-z+1$. Las fronteras de las caras internas son independientes porque una colección no vacía de caras con frontera nula contendría todas las caras por conexión dual.

Escribamos $z=u+v$, con $u$ nodos y $v$ vértices de otro tipo. Sea $o$ el número de triángulos que tienen uno o tres vértices en la componente. Contando cada triángulo según el número de esquinas seleccionadas se obtiene
$$
 4(e-f)+o=\sum_{x\in B}d_Y(x)\le9u+6v.
$$
En el enlace de cada nodo seleccionado marcamos a los vecinos seleccionados. Si hay $s_x$ marcas, al menos $9-2s_x$ pares consecutivos tienen el mismo estado y siempre hay uno por paridad impar. Cada par así contribuye a $o$ y ninguna cara contiene dos nodos. Así, $o\ge u$ y $o\ge9u-2s$, donde $s=\sum_x s_x$. Si $b'$ de los demás vértices son puntos medios, hay a lo sumo $\min(3u,2b')$ incidencias con ellos. Cada vértice privado toca a lo sumo un nodo. Por tanto
$$
 2s\le 3u+2b'+2(v-b')=3u+2v,\qquad
 4(e-f)\le\min\{8u+6v,3u+8v\}.
$$
Ponderamos las dos cotas por $5/7$ y $2/7$ para obtener $14(e-f)\le23z$. Se sigue que $e-z+1-f\le 9z/14+1$, que es a lo sumo $3z/4$ para $z\ge10$. Para $z=6,7,8,9$ las cotas enteras son $4,5,6,6$. Para $z\le4$ usamos $e\le\binom z2$.

Para $z=5$ necesitamos $e-f\le7$. Si todos los grados en la componente son a lo sumo tres, entonces $2e\le15$. En otro caso un vértice es vecino de los otros cuatro. Cada arista entre esos cuatro completa con él un triángulo facial distinto, así que $f\ge e-4$. Sumando las cotas de dimensión resulta $t\le3|U|/4\le3a$.

□

**La cota sin excepciones del Teorema 1.3**

Detengámonos justo antes de la primera capa producto, o en rango cero si no hay ninguna. Con la notación del Lema 8.4, el rango es $2(g-t)$ y el área es $72g+30+6t+2a$. Por la regla de las capas, o trivialmente en rango cero,
$$
 216(g-t)<72g+30+6t+2a,\qquad
 144g<222t+2a+30\le668a+30.
$$
Cada corte restante cuesta al menos tres, de modo que $a\le L-3g$. Dividimos por cuatro y redondeamos hacia abajo para obtener $36g\le167(L-3g)+7$. Para $g\ge1$ el exceso es al menos uno. Es al menos $g/5$ para $g\ge3$ por la misma desigualdad, y para los dos géneros menores por integridad.
El primer cambio de malla también tiene un coste en volumen. Sea $A=L-3g$. En rango $b$ la espina reducida tiene al menos un vértice, por lo que hay $d\ge2b$ dardos. Cada peso es positivo. Una capa suma $P$ tetraedros al registro pero resta solo $M-9d$ triángulos. Su contribución a $p-X$ es entonces
$$
 P-(M-9d)=23d+w\ge24d\ge48b.
$$
Todos los aportes posteriores son no negativos. En la primera capa $b=2(g-t)$, y si no hay ninguna capa, $t=g$. En ambos casos $t\le3a\le3A$ da
$$
 p\ge78g+30+2A+96\max\{0,g-3A\}.
$$
En particular $p+286L\ge1032g+30$. Si $A\ge\lceil g/3\rceil $ bastan los tres primeros términos. En otro caso $g-3A\ge1$, y el aporte de la capa cubre las $2\lceil (g-3A)/3\rceil $ unidades que faltan.

□

**Un género inicial explícito.**

Escribamos $u(n)=\lfloor \log_2(n+1)\rfloor $, $T=g\log_2(g+1)$ y $S=H+g$. Entonces $gu(g)\le T\le S$. Afirmamos que
$$
 \mathcal{B}(n)\le140nu(n),\qquad \mathcal D(n)\le187nu(n).
$$
Ambas sumas tienen incrementos no decrecientes, por lo que sus promedios alcanzan el máximo en el extremo derecho $n=2^{u+1}-2$ de cada intervalo con $u(n)=u$. Para $u=1,\ldots,6$, los valores de $\mathcal{B}$ en esos extremos son $163,1125,5454,16794,43146,102870$. Para $u=1,\ldots,4$, los de $\mathcal D$ son $322,2238,7854,20922$. Para valores mayores de $u$, la suma de techos de la prueba del Teorema 1.2 acota los promedios por $108(u+2)\le140u$ y $108(u+3)\le187u$, respectivamente. Las sumas vacías valen cero.

Para $g\ge1$ una misma historia satisface entonces
$$
 L\le187gu(g)\le187T,\qquad p\le2238gu(g)\le2238T .
$$
Para $g\ge7$ sustituimos $u(g)\ge3$ en $9p\le18\,700gu(g)+3600g-3692$. Para $1\le g\le6$ sustituimos los seis valores de $\mathcal D(g)$ directamente en el Teorema 1.3. En $g=6$ resulta $p\le26\,856$ por integridad.

Fuera de los respectivos conjuntos excepcionales del Teorema 1.3, todas las historias satisfacen
$$
 \begin{array}{lll}
 \text{primera fila} & T\le S<388L, & 32(S+104g)<258p,\\
 \text{fila conjunta} & T\le S<195L, & 32(S+50g)<129p.
 \end{array}
$$
Si $h<17$, bastan $S\le17g$, $L\ge3g$ y $p\ge78g$. Si $h\ge17$, tomamos $(t,b)=(2,39)$ para la primera fila y $(1,41/2)$ para la conjunta. En ambas se cumple $H<tD+bg+6h+77$. Por (8.2), $256S<1032tp-257tm+256((b+1)g+6h+77)$. Al usar $6h+2144\le g/40$ queda un descuento de al menos $256\cdot104g$ en la primera fila y $256\cdot50g$ en la segunda.

Para la longitud usamos la última recta de $B$. De $256D\le1947m+4408L$ y $6h+2144\le g/40$ se deduce
$$
 h<t(1947\cdot72+4408L/g)/256+b+1/40.
$$
Sea $j=1245$ en la primera fila y $j=624$ en la conjunta. Si $h<j$, la cota incondicional $36g\le167(L-3g)+7$ implica $S/L\le167j/(537-7/2^{17})$. Para $h\ge j$ despejamos $L/g$ y obtenemos
$$
 \frac SL<\frac{4408t(h+1)}{256(h-b-1/40)-1947\cdot72t}.
$$
El denominador es positivo desde $j$ y el cociente decrece. Al sustituir $h=j$, ambas cotas quedan por debajo de 388 y 195, respectivamente.

Las cotas combinadas valen desde género uno. El conteo por sí solo tarda mucho más en mejorar las cotas geométricas. La tabla da exponentes suficientes $h_0$ para que se cumpla cada desigualdad estricta desde $g=2^{h_0}$. Escribimos
$$
 p_0=78g+30+2\lceil g/3\rceil ,\qquad L_0=3g+\lceil (36g-7)/167\rceil .
$$
$$
\begin{array}{l|rrrr}
 &p>78g+30&L>3g&p>p_0&L>L_0\\\hline
 \text{Primera fila}&507&1238&512&1245\\
 \text{Fila conjunta}&255&620&257&624
\end{array}
$$
Para la longitud sustituimos $L\le3g$ o $L\le537g/167+1$ en $256D\le1947m+4408L$. Para el volumen podemos usar la cota más precisa en $V=0$. En efecto, $p\le78g+30$ y $L\ge3g$ fuerzan $V=0$. Además, si $p\le p_0$, la desigualdad de compensación $1032g+30\le p+286L$ implica
$$
 286(L-3g)\ge96g-2\lceil g/3\rceil >286(\lceil g/3\rceil -1).
$$
Así, $L\ge3g+\lceil g/3\rceil $. Como $p\ge m+2L$, hay igualdad en toda la cota de volumen y $V=0$. Sustituimos las cotas superiores respectivas de $p$ en $1280D\le5022p-1285m$, usando $p_0\le236g/3+32$. Los términos adicionales, incluido el redondeo, aportan a lo sumo $6h+2144\le g/40$ en cada comparación. Estos exponentes son suficientes y no tienen por qué ser mínimos.

## 9 Una obstrucción de ancho en la frontera
Una historia larga puede dar una cadena final pequeña. Aun así podemos preguntar si un relleno admite un patrón sencillo de incidencias. Para una cadena tetraédrica $Q$ sea $I(Q)$ el grafo bipartito sobre sus vértices y tetraedros con una arista por incidencia. En esta sección son arbitrarios el número de tetraedros y las cargas de los vértices.

En su trabajo sobre representaciones dispersas de 3-variedades, Huszár y Maria [9] estudian el grafo dual de una triangulación. Nuestro grafo $G_Y$ está íntegramente en la superficie prescrita. Para pasar de $G_Y$ a $I(Q)$ solo usamos la incidencia de cada triángulo de la frontera con algún tetraedro. Por eso la transferencia vale para una cadena binaria incluso si su soporte tiene singularidades. Los expansores de grado acotado ya ilustran cómo los separadores equilibrados fuerzan ancho lineal en el número de vértices. Baste, Noy y Sau [11] cuentan grafos etiquetados de ancho de árbol acotado. Aquí necesitamos una fracción entre tipos de superficies sin marcas y una transferencia a todo relleno de la frontera prescrita.

**Lema 9.1 · Conteo de registros**

Supongamos que un diccionario de a lo sumo $2^s$ registros asigna a cada registro a lo sumo un miembro de $\mathcal{X}_g$. Si
$$
 s+t+30g+12\le 2H ,
$$
la fracción de tipos que tienen registro es a lo sumo $2^{-t}$.

**Demostración**

Hay a lo sumo $2^s$ tipos con registro. La hipótesis excluye $g=0$. Para $g>0$, $4g+2\le 2^{h+4}$ y $h\le g$, luego $(4g+2)^3 2^{5g+1}\le 2^{30g+12}$. El Lema 6.1 da $2^{2H}\le g^{2g}\le|\mathcal{X}_g|\,2^{30g+12}$.

□

Por ejemplo, el tipo de isomorfismo sin etiquetas de un relleno determina el de su frontera por paridad. Si una clase tiene a lo sumo $2^{cN}$ tipos de relleno de volumen a lo sumo $N$, aplicamos el lema con $s=\lceil cN\rceil $. Usaremos registros del propio grafo de frontera, por lo que no necesitaremos estimar el número de rellenos. En la demostración siguiente volvemos directamente a (6.1). Así podemos cancelar el factor $g^{2g}$ frente al coste de las posiciones antes de redondear la longitud del registro.

**Proposición 9.2 · Ancho de la frontera y transferencia**

Para $g\ge0$, salvo una fracción de a lo sumo $2^{-(g+1)}$ de $\mathcal{X}_g$, toda presentación y todo relleno binario $Q$ satisfacen
$$
 g<1700(\operatorname{tw} G_Y+1),\qquad
 g<3400(k+1),\quad g\le6799k,\qquad k=\operatorname{tw} I(Q).
$$
**Demostración**

Un isomorfismo simplicial conserva el grafo de la frontera. Renombrar una cadena conserva también su grafo de incidencias. Podemos contar con cualquier presentación y aplicar la transferencia tras cualquier inyección de las etiquetas de frontera.
*Qué requiere el recuento.*
Asignamos a cada vértice de $G_Y$ un nodo de origen en un árbol binario con raíz. En cada nodo $a$ guardamos una lista de a lo sumo $K$ vértices que incluye los de origen $a$. Si el subárbol de $a$ contiene el origen de un solo extremo de una arista, la lista de $a$ debe incluir al menos un extremo. Llamamos a esto una disposición de capacidad $K$. Excluiremos las disposiciones con $1700K\le g$ salvo en la fracción indicada de tipos.

Enraizamos una descomposición en árbol y reemplazamos cada nodo con muchos hijos por una cadena de copias de su bolsa, adjuntando un hijo cada vez. Elegimos como origen de cada vértice una bolsa que lo contenga. Para una descomposición de $G_Y$ de ancho mínimo las propias bolsas dan listas de capacidad $\operatorname{tw} G_Y+1$, pues los subárboles de vértices adyacentes se intersectan.

*Dos vértices por tetraedro.*
Partimos ahora de una descomposición de $I(Q)$ de ancho $k$. En $a$ conservamos cada vértice de la bolsa que pertenece a la frontera. De cada tetraedro de la bolsa tomamos solo los vértices de la frontera y los separamos según si sus orígenes están en el subárbol de $a$. Añadimos la parte menor y resolvemos los empates arbitrariamente. Cada tetraedro aporta a lo sumo dos vértices, así que la lista tiene tamaño a lo sumo $2(k+1)$.

Consideremos una arista de frontera cuyos extremos tienen orígenes separados. Pertenece a un triángulo de frontera y por tanto a un tetraedro. Si este aparece en $a$, la parte menor contiene un extremo. En otro caso los subárboles de ambos extremos se intersectan con el del tetraedro. Su unión con él conecta los dos orígenes pasando por $a$, de modo que la bolsa de $a$ contiene un extremo. Esto prueba la propiedad de la disposición. No exigimos conexidad a las nuevas listas. Las desigualdades resultan de $g<1700K$, pues $k\ge1$ da $g\le3400(k+1)-1\le6799k$.

*Recuento de fronteras.*
Supongamos que una disposición satisface $1700K\le g$. Como algún vértice tiene origen, $K\ge1$ y $g\ge1700$. Para cada una de las $2g+1$ etiquetas de $X$ tomamos sus dos nodos y los tres puntos medios de las aristas que salen del primer nodo. Estos conjuntos son disjuntos dos a dos y conexos, pues el emparejamiento cero une los dos nodos por un punto medio. Damos a la etiqueta el origen del primer nodo. Sea $C_a$ el conjunto de etiquetas representadas en la lista de $a$. Así $|C_a|\le K$ y $C_a$ contiene todas las etiquetas de origen $a$.

Si $y=v(x)$ o $y=u(x)$, una arista de frontera une los dos conjuntos. Si el corte separa los orígenes de las etiquetas, un camino entre los primeros nodos dentro de la unión contiene una arista cuyos extremos tienen orígenes separados. Así $x$ o $y$ pertenece a $C_a$.

*Elección de las clases.*
Tomamos
$$
B=136,\quad t=\lfloor g/68\rfloor +1,\quad q=\lfloor g/32\rfloor ,\quad d=\lfloor 272g/1700\rfloor .
$$
Necesitamos tres desigualdades,
$$
 2g+1\le Bt,\qquad 2t+K\le q,\qquad 2BK\le d .
$$
Para la primera, $Bt>2g$. Para la segunda, $2t+K\le g/34+2+g/1700\le g/32$ para $g\ge1700$, y el lado izquierdo es entero. La tercera se sigue de $2B=272$.

Mientras queden al menos $t$ etiquetas, elegimos un subárbol de profundidad máxima con al menos $t$ etiquetas restantes cuyo origen esté en él. Cada subárbol hijo tiene menos de $t$ y hay a lo sumo $K$ orígenes en la raíz. Retiramos estas etiquetas como una clase y marcamos las etiquetas de $C_a$ en su raíz $a$. Una clase final menor no requiere corte. Si no es vacía, los cortes retiran menos de $2g+1\le Bt$ etiquetas, así que hay a lo sumo $B-1$ cortes. Obtenemos a lo sumo $B$ clases, cada una de tamaño a lo sumo $q$, con a lo sumo $BK$ etiquetas marcadas en total. Denotemos por $S$ la unión de sus marcas. En el primer corte que separa $x$ de $v(x)$ o de $u(x)$, queda marcada al menos una de las dos etiquetas.

*Codificación de las permutaciones.*
Damos a las clases colores distintos en $[B]$. Para cada $r\in\{v,u\}$ registramos la máscara de $S\cup r^{-1}S$ en $X$ y los colores de $r(x)$ en las posiciones elegidas, completando hasta $d$ entradas en un orden fijo. Es posible porque $2|S|\le d$. En cualquier otra posición el color se mantiene. Registramos el color de $\ast$ y para cada $x$ la posición de $u(x)$ en su clase de destino, según un orden fijo del alfabeto.

Partiendo de $\ast$ y siguiendo el ciclo conocido $v$ recuperamos todos los colores de la primera máscara y sus destinos. La segunda máscara da entonces el color de cada $u(x)$. Su posición determina la etiqueta. Por el Lema 6.1 esto recupera el par generador y por tanto el tipo sin marcas. El lector no necesita elegir un árbol ni una presentación.

*Conteo de los registros.*
Las máscaras tienen pocas posiciones marcadas. Sean $N=2g+1$ y $z=\lceil N/11\rceil $. Dar peso 16 a cada posición sin marcar da
$$
 16^{N-d}\sum_{i=0}^d\binom Ni\le17^N\le16^N2^z,
$$
pues $17^{11}\le2\cdot16^{11}$. Cada máscara cuesta así a lo sumo $4d+z$ bits. Como $B\le2^8$, $B^8\le2^{57}$ y $B^{2d}\le2^{\lceil 57d/4\rceil }$, el color inicial, las máscaras, los destinos y las posiciones dan a lo sumo
$$
 B\,2^{8d+2z} B^{2d}q^{2g+1}
 \le2^{8+8d+\lceil 57d/4\rceil +2z}q^{2g+1}
$$
registros. Multiplicamos por $2^{g+1}(4g+2)^3 2^{5g+1}$ y aplicamos (6.1). Como $2^{10g}q^{2g}\le g^{2g}$ y $q\le g$, basta comprobar
$$
 (4g+2)^3g\,2^{10+8d+\lceil 57d/4\rceil +2z}\le2^{4g}.
$$
Con $4g+2\le2^{h+4}$ y $g<2^{h+1}$, el exponente de la izquierda es a lo sumo
$$
 4h+26+\left(\frac{89\cdot272}{4\cdot1700}+\frac4{11}\right)g\le4g.
$$
En efecto, $4h+24\le g/18$ se sigue para $h=10$ de $g\ge1700$ y para $h\ge11$ por inducción usando $g\ge2^h$. Las dos unidades restantes caben porque $1/18+89/25+4/11+2/1700<4$. Esto prueba la cota excepcional indicada.

□

**Segunda fila y afirmación sobre la frontera del Teorema 1.3**

Usamos $t=g+1$ en la Proposición 8.2. Junto con las excepciones de la Proposición 9.2 descartamos a lo sumo una fracción $2\cdot2^{-(g+1)}=2^{-g}$. En los tipos restantes la cota de ancho vale para todo relleno y toda historia con rutas satisface
$$
H<D+20g+\lceil g/2\rceil +3h+38 .
$$
□

## 10 Qué deja abierto la cota inferior
Un corte puede tener una descripción local breve y una frontera larga. La obstrucción procede de la información que deben preservar en conjunto los cortes y las capas producto. Recuperar los pares de tapas sin una lista cronológica deja solo $g$ direcciones de parejas. Recuperar una capa por sus giros físicos evita una permutación independiente de sus filas. Ambos ahorros intervienen en la comparación con las dos permutaciones del Lema 6.1.

**Constantes uniformes de las cotas superiores.**

Usamos $\mathcal{B}(b)\le140bu(b)$ y $b\bmod2\le b$. Para $e\ge1$, la estimación $\mathcal{B}(e)\le108e(\log_2 e+2)$ y $6e\le E$ (por tanto, $4e<E+1$) dan $\mathcal{B}(e)\le18E\log_2(E+1)$. Así,
$$
 \begin{aligned}
 U(m,b)&\le164\,794m+47\,663\,796b\log_2(b+1),\\
 |Q|&\le16\,084\,768m+5\,875\,200E\log_2(E+1).
 \end{aligned}
$$
La segunda línea usa (5.2). Para el cuerpo de asas directo, $\mathcal D(g)\le187gu(g)$ da la cota $3312m+1\,196\,800g\log_2(g+1)$. Las tres estimaciones valen desde el primer tamaño admisible, pues $\mathcal{B}(0)=J(0)=0$.

**Problema 10.1**

Para cada $K$, ¿existen constantes $C_K,D_K$ tales que toda superficie simplicial cerrada y conexa de $m$ triángulos y grado máximo a lo sumo $K$ bordee una cadena sobre $\mathbb{F}_2$ con a lo sumo $C_Km$ tetraedros y carga a lo sumo $D_K$?

El Teorema 1.1 da esta conclusión cuando $b\log(2+b)\le c m$, con una constante de volumen que también depende de $c$. El Teorema 1.3 excluye una cota lineal uniforme de volumen registrado para las historias especificadas. Otra construcción, o una forma de cancelar tetraedros después de registrar muchos, aún podría dar una cadena lineal. La pregunta de [1] sobre una cota lineal independiente del género para rellenos por variedades exige otro tipo de objeto. El Teorema 1.2 da volumen lineal de cuerpo de asas siempre que $g\log(2+g)\le cm$, con constante dependiente de $c$.

**¿Qué ocurre con pesos reales?**

Para un 2-ciclo real orientado $Z$ de masa $m>0$, tomamos $N=\lceil m\rceil$ vértices nuevos. Promediamos los $N$ conos sobre $Z$, uno desde cada vértice. Como $\partial(a*Z)=Z-a*\partial Z$, esta cadena tiene frontera $Z$ y masa $m$. Al medir la carga por la suma de valores absolutos de los coeficientes, cada vértice antiguo conserva su carga original y cada nuevo tiene carga $m/N\le1$. El soporte puede contener $N$ veces tantos tetraedros como un solo cono. Además un ciclo binario puede carecer de orientación coherente en su soporte. El cálculo del promedio se refiere solo a cadenas reales ponderadas. No establece una brecha de relajación para el problema binario.

## Verificación formal
La formalización en Lean da el relleno binario, el relleno directo por una bola con $g$ asas y los dos mínimos del Teorema 1.3 sobre el mismo conjunto de tipos. Para el relleno directo, el certificado incluye la frontera marcada y el producto de dos hojas descrito antes. La guía detalla el modelo geométrico y el paso de las estimaciones enteras a los logaritmos reales. Compilamos 1.145 módulos de base y nueve módulos adicionales con Lean 4.35.0-rc3. El censo de 18.077 nombres locales distintos solo encontró `propext`, `Classical.choice` y `Quot.sound`.

## Agradecimientos
El autor agradece profundamente a su esposa María Paz y a sus hijos Lucas, Juan Cristóbal, Francisca, Raimundo y Benjamín su amor, paciencia y apoyo.

## Uso de inteligencia artificial y herramientas computacionales
Se utilizó ChatGPT/Codex, de OpenAI, para explorar los argumentos, desarrollar y verificar las pruebas de Lean y preparar y revisar el manuscrito. Certo Math 0.40.0, una herramienta de verificación de argumentos matemáticos asistidos por computadora, comprobó certificados racionales exactos de los registros terminales y de producto, las cotas diádicas y el exceso de grado. Los certificados se refieren a las relajaciones especificadas. Lean comprueba independientemente las desigualdades enteras. Se utilizó Python para auditar los registros de verificación. El autor asume la responsabilidad de los argumentos, citas, código y presentación. Ningún sistema de IA figura como autor.

## Referencias
**[1]** R. Kowalick, J.-F. Lafont, y B. Minemyer.
*Filling triangulated surfaces*.
Geometriae Dedicata **202** (2019), 373–386.
[doi:10.1007/s10711-018-00419-9](https://doi.org/10.1007/s10711-018-00419-9).
[Manuscrito de los autores](https://par.nsf.gov/servlets/purl/10121108).

**[2]** F. Manin y S. Weinberger.
*Quantitative PL bordism*.
Duke Math. J., en prensa. [arXiv:2311.16389v3](https://arxiv.org/abs/2311.16389v3).

**[3]** F. Manin, B. Tshishiku, y S. Weinberger.
*Morse complexity of homology classes*.
[arXiv:2607.20259](https://arxiv.org/abs/2607.20259) (2026).

**[4]** J. C. Cha y G. Lim.
*Quantitative bordism over acyclic groups and Cheeger–Gromov $\rho$-invariants*.
[Geom. Topol. **30** (2026)](https://doi.org/10.2140/gt.2026.30.1899).
[arXiv:2404.11885v3](https://arxiv.org/abs/2404.11885v3).

**[5]** G. Lim.
*Quantitative asphericalization and Gromov's linear bordism problem*.
[arXiv:2609.25116](https://arxiv.org/abs/2609.25116) (2026).

**[6]** L. Guth, H. Parlier, y R. Young.
*Pants decompositions of random surfaces*.
Geom. Funct. Anal. **21** (2011), 1069–1090. [arXiv:1011.0612](https://arxiv.org/abs/1011.0612).

**[7]** É. Colin de Verdière, A. Hubard, y A. de Mesmay.
*Discrete systolic inequalities and decompositions of triangulated surfaces*.
Discrete Comput. Geom. **53** (2015), 587–620.
[doi:10.1007/s00454-015-9679-9](https://doi.org/10.1007/s00454-015-9679-9).

**[8]** P. Doyle, M. Ellison, y Z. Wang.
*Filling a triangulation of the 2-sphere*.
[arXiv:2303.10773v3](https://arxiv.org/abs/2303.10773v3) (2025).

**[9]** K. Huszár y C. Maria.
*On sparse representations of 3-manifolds*.
42nd International Symposium on Computational Geometry (SoCG 2026), LIPIcs.
[doi:10.4230/LIPIcs.SoCG.2026.58](https://doi.org/10.4230/LIPIcs.SoCG.2026.58).
[arXiv:2512.05779v2](https://arxiv.org/abs/2512.05779v2).

**[10]** P. Doyle, M. Ellison, and Z. Wang.
*Taut fillings of the 2-sphere*.
[arXiv:2505.09736](https://arxiv.org/abs/2505.09736) (2025).

**[11]** J. Baste, M. Noy, and I. Sau.
*On the number of labeled graphs of bounded treewidth*.
European J. Combin. **71** (2018), 12–21.
[doi:10.1016/j.ejc.2018.02.030](https://doi.org/10.1016/j.ejc.2018.02.030).
[arXiv:1604.07273](https://arxiv.org/abs/1604.07273) (2016).
