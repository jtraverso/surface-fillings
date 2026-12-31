# R326 · Formalización integral de rellenos de superficies

**Edición privada de revisión.** El [índice definitivo](FORMALIZATION_INDEX.md) enlaza cada resultado con la línea de Lean de la revisión matemática [04d1491b5017](https://github.com/jtraverso/combinatorics-graph-theory-papers/tree/04d1491b501745a5bc7b3e8004a627807225d4fd/private-papers/surface-fillings-research/R326). Esta edición sustituye el control incremental de 62 nombres como referencia para la auditoría integral. Los manuscritos y sus constantes permanecen intactos. No se generaron PDF ni se hizo un depósito público.

## Revisión sin instalar Lean

- [Paquete autónomo de fuentes locales, auditoría y reproducción](surface-fillings-lean-R326.zip) y [sumas SHA-256](SHA256SUMS).
- [Índice de resultados](endpoints.tsv) y [enunciados impresos por Lean](raw/statements.txt). Los 82 nombres seleccionados incluyen definiciones, estructuras y teoremas.
- [Inventario de módulos](ORIGINS.tsv) y [manuscritos identificados por hash](manuscripts.tsv).
- [Registro de compilación](cold.log), [resumen de la auditoría](audit/audit.json), [censo íntegro](audit/declarations.tsv), [consultas históricas](audit/audit-named.tsv), [23 registros de origen](history.tsv) y [nombres repetidos](audit/shared.tsv).
- [Revisiones de dependencias](upstream.log) y [metadatos](FREEZE.json).

## Qué se reconstruyó

La recompilación partió de un directorio vacío de objetos locales. Incluyó los 1.145 módulos alcanzables desde `Audit326`, también las adaptaciones de Palomar. Se usó Lean 4.35.0-rc3 con las advertencias tratadas como errores. Se reutilizaron el compilador y las bibliotecas externas compiladas. El control de fuentes externas contrastó 9.837 archivos Lean de nueve paquetes con las revisiones Git fijadas. Este control no autentica sus objetos compilados.

La auditoría revisó las 18.013 entradas de los módulos, correspondientes a 18.003 nombres distintos. Incluye nombres privados y auxiliares generados. Los diez nombres repetidos se comprobaron en ambas apariciones. Las 6.220 consultas históricas corresponden a 6.210 nombres distintos. Las dependencias axiomáticas de esas consultas coinciden con el censo. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`.

## Reproducción

Desde la carpeta completa de esta edición se puede verificar y repetir la auditoría con estos comandos.

```bash
sha256sum --quiet -c SHA256SUMS
unzip -q surface-fillings-lean-R326.zip
cd surface-fillings-lean-R326
python3 verify_freeze.py
bash replay.sh
```

Si solo se descarga el ZIP, contrastar antes su SHA-256 con la fila correspondiente de `SHA256SUMS`. El verificador interno reconstruye los informes desde las transcripciones sin ejecutar Lean. El último comando recompila y vuelve a ejecutar los controles en un directorio temporal. El README del ZIP describe también la opción sin red con dependencias instaladas. El archivo `FILES.sha256` enumera el contenido interno del ZIP y se comprueba desde su raíz.

## Alcance

La auditoría corresponde a los enunciados codificados. El índice distingue la interpretación geométrica del certificado A7 y las estimaciones con logaritmos reales del texto. Las cotas inferiores de volumen se restringen a historias con rutas. La transferencia de ancho se aplica a cualquier relleno binario de las fronteras indicadas. El Problema 10.1 permanece abierto.
