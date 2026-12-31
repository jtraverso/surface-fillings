# Registro de demostraciones

Juan Pablo Traverso Gianini · Preprint 1.0 · 31 de diciembre de 2026

[DOI 10.5281/zenodo.25820185](https://doi.org/10.5281/zenodo.25820185) · [GitHub](https://github.com/jtraverso/surface-fillings)

Investigador independiente, Santiago, Chile · [jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

[PDF](https://github.com/jtraverso/surface-fillings/blob/main/06_proof_ledger/ledger-es.pdf) · [LaTeX](https://github.com/jtraverso/surface-fillings/blob/main/06_proof_ledger/ledger-es.tex) · El PDF conserva la composición de las fórmulas y la numeración original.

Busque el número del resultado en el artículo. Cada entrada da un nombre de Lean seguido por el módulo y la línea de la fuente congelada. Omitimos el prefijo común `Filling.` de las declaraciones. Los módulos corresponden a rutas dentro de `src/`. Sustituya cada punto por una barra y añada `.lean`.

Los primeros 29 grupos utilizan 82 nombres distintos de R326. La última página añade diez nombres de la extensión. Una línea puede ser una definición o un paso intermedio. Lea juntas las líneas de cada resultado. La guía explica dónde intervienen la interpretación geométrica y las estimaciones con logaritmos reales.

### Teorema 1.1 · Entrada y frontera prescrita
`PLInput.Triangulation` · `Filling.PolygonInput 127`

`Queue.Shell.ChainResult290` · `Filling.StellarResult 54`

`Queue.Shell.budget326` · `Volume326 10`

`Queue.Shell.realized326` · `Volume326 37`

`Queue.Shell.surface326` · `Volume326 51`

### Teorema 1.1 · Coste acumulado y cota uniforme
`Final.full` · `Schedule326 9`

`Final.scale_full` · `Log326 38`

`Queue.Shell.strict_gain` · `Volume326 12`

`Final.envelope` · `Log326 64`

### Teorema 1.2 · Historia orientable, certificado A7 y volumen directo
`Final.orientable` · `Schedule326 92`

`Triples.A7` · `Filling.AllAssemblies 14`

`Final.direct` · `Schedule326 99`

### Teorema 1.2 · Rangos pares, estimación diádica y cota uniforme
`Final.evenCost` · `Schedule326 12`

`Final.oriented_savings` · `Schedule326 35`

`Dyadic.price` · `Dyadic312 11`

`Dyadic.bound` · `Dyadic312 12`

`Final.scale_even` · `Log326 51`

`Final.envelope` · `Log326 64`

### Teorema 1.3 · Familia, historias y cotas superiores simultáneas
`Contrast.Family.sites294` · `Filling.SiteCertificate 39`

`Flexible.Path` · `Flexible311 13`

`Final.feasible` · `Schedule326 119`

`Final.history_scale` · `Final326 14`

`Final.upper_all` · `Final326 41`

### Teorema 1.3 · Cotas inferiores para toda historia
`FirstMesh.universal` · `Trace313 63`

`FirstMesh.compensation` · `Charge314 39`

`Compact.Joint.baselines` · `Threshold325 15`

`Compact.Joint.genus_one` · `Tails325 77`

### Teorema 1.3 · Primer conjunto excepcional y ganancia de volumen
`Compact.Joint.rate` · `Record325 17`

`Compact.Joint.first` · `Tails325 16`

`Compact.Joint.first_row` · `Tails325 21`

`Flexible.bounds` · `Tails311 23`

`Final.gains` · `Final326 26`

### Teorema 1.3 · Excepciones simultáneas y transferencia al relleno
`Compact.Joint.joint` · `Tails325 18`

`Final.joint_all` · `Final326 50`

`FinalWidth.Hard` · `Width326 108`

`FinalWidth.shadow` · `Width326 112`

`FinalWidth.filling` · `Width326 147`

### Lema 2.1 · Estimación del peso, corte corto y coste
`Final.room3` · `Cut326 27`

`Final.search` · `Cut326 42`

`Final.limit` · `Cut326 80`

`Final.toll` · `Cut326 12`

`Final.toll_mono` · `Cut326 14`

### Definición 2.2 · Historias con rutas y orden físico
`Flexible.Path` · `Flexible311 13`

`Flexible.embed` · `Flexible311 28`

`Product.physical_turns` · `Filling.PhysicalTurns 10`

### Proposición 2.3 · Coste de las capas producto y de los cortes
`Flexible.account` · `Flexible311 52`

`Final.schedule` · `Schedule326 47`

`Final.orientable` · `Schedule326 92`

### Lema 3.1 · Complejo intermedio, marcas y topología
`Paper.intermediate` · `MainResults 96`

`Queue.Shell.input326` · `Volume326 18`

`Triples.finish283` · `Filling.SubdivisionGlobal 27`

`Triples.close286` · `Filling.AllAssemblies 35`

### Lema 4.1 · Relleno esférico y certificado PL
`Queue.Shell.ball` · `Filling.PaidBall 45`

`Queue.Shell.ball_PL291` · `Filling.SwitchPL 68`

### Proposición 5.1 · Capas marcadas, cartas de frontera y volumen relativo
`Queue.Shell.surface_marked326` · `Volume326 76`

`Queue.Shell.A9Result326` · `Volume326 109`

`Queue.Shell.a9_full326` · `Volume326 127`

### Observación 5.2 · Comparación de las construcciones
`Final.direct` · `Schedule326 99`

`Queue.Shell.surface326` · `Volume326 51`

`Queue.Shell.a9_full326` · `Volume326 127`

### Corolario 5.3 · Ciclo binario, coste por componente y dos presupuestos
`Pairs.Cycle` · `Pair300 11`

`Pairs.Fills` · `Adaptive301 53`

`Pairs.Closing.installments` · `Cycles326 39`

`Pairs.Closing.improved` · `Cycles326 36`

`Pairs.Closing.adaptive` · `Cycles326 104`

`Pairs.Closing.adaptive53` · `Cycles326 149`

### Corolario 5.3 · Exceso disperso y grado a lo sumo seis
`Pairs.Closing.linear_estimate` · `Cycles326 107`

`Pairs.Closing.linear53` · `Cycles326 155`

`Pairs.Closing.six53` · `Cycles326 162`

### Lema 6.1 · Recuperación del par generador y conteo de tipos
`Contrast.Family.sites294` · `Filling.SiteCertificate 39`

`Mark.faithful` · `Supply301 63`

`Sparse.supply` · `Supply312 31`

### Lema 7.1 · Lectura del registro terminal
`Compact.Terminal.endReader` · `End324 26`

### Lema 7.2 · Lectura de tapas solapadas
`Compact.BinaryRim.terse` · `Load323 94`

### Lema 7.3 · Lectura de una capa producto
`Compact.Joint.universal` · `Read325 42`

### Lema 8.1 · Registro conjunto y coste
`Compact.Joint.encode` · `Encode325 17`

`Compact.Joint.layer` · `Price325 22`

`Compact.Joint.pack` · `Record325 25`

`Compact.Joint.rate` · `Record325 17`

### Proposición 8.2 · Conjuntos excepcionales de tipos sin marcas
`Compact.Joint.frontierAll` · `Record325 105`

`Compact.Joint.fractionAll` · `Record325 76`

### Corolario 8.3 · Mitad de los tipos y un testigo
`Compact.Joint.half_types` · `Threshold325 40`

`Compact.Joint.witness` · `Tails325 113`

### Lema 8.4 · Restricciones sobre la traza y el soporte
`FirstMesh.trace_map` · `Trace313 15`

`FirstMesh.traceHyp` · `Trace313 40`

`FirstMesh.universal` · `Trace313 63`

`FirstMesh.compensation` · `Charge314 39`

### Sección 8 · Comparación con las cotas elementales
`Compact.Joint.baselines` · `Threshold325 15`

`Compact.Joint.above_trace` · `Threshold325 26`

`Compact.Joint.crossover` · `Tails325 103`

### Lema 9.1 · Conteo de registros
`Paper.dictionary` · `MainResults 330`

### Proposición 9.2 · Ancho típico de la frontera y transferencia a las incidencias
`FinalWidth.typical` · `Width326 115`

`FinalWidth.shadow` · `Width326 112`

`Width.Bags.narrow` · `Side312 68`

`FinalWidth.filling` · `Width326 147`

### Sección 10 · Estimaciones enteras uniformes
`Final.scale_full` · `Log326 38`

`Final.scale_even` · `Log326 51`

`Final.envelope` · `Log326 64`

`Pairs.Closing.linear53` · `Cycles326 155`

### Conclusiones geométricas y conjuntas
Las ubicaciones siguientes son relativas a R327. En el Lema 3.1 y la Proposición 5.1 una misma historia da el atlas y la cota de volumen.

`Queue.Shell.history327` · `Relative327 15`

`Queue.Shell.layers327` · `Relative327 61`

Teorema 1.2. La bola fija, el transporte de signos, la frontera marcada y el recuento final de tetraedros se refieren al mismo sólido.

`Handle.from_fixed_ball327` · `MarkedBall 40`

`Seams327.productChart` · `SeamOrientation 14`

`sheetChart327` · `Direct327 76`

`fullSkin327` · `Direct327 106`

`Triples.boundaryCopy327` · `Direct327 161`

`Triples.physical327` · `Direct327 235`

`Final.direct327` · `Direct327 275`

Teorema 1.3. Ambos mínimos y las dos estimaciones de ancho valen fuera de un único conjunto excepcional.

`Final.minima_and_width` · `JointCosts 13`

### Alcance del registro
La Observación 5.2 compara las tres construcciones anteriores. El Problema 10.1 sigue abierto en este trabajo. Los tipos exactos y las dependencias axiomáticas figuran en `raw/statements.txt` y `endpoints.tsv` dentro de `05_formalization/R326`.
Para la extensión, véanse `R327/check/AuditPL.log` y `R327/check/census.tsv`.
