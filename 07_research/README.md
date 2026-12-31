# Exact arithmetic behind the estimates

The six Certo Math inputs isolate finite optimization problems. R324 checks the terminal record, R325 separates three densities in the product record, and R326 checks the excess-degree and dyadic estimates. Each directory contains the input scripts, supplied primal points, certificates and a replay script. Run [certificates.sh](../03_reproducibility/certificates.sh) from a shell with Certo Math 0.40.0 on the path.

[Recorded answers](../02_validation/v1.0/certo.log) identify the optima. The integer proofs in Lean are independent of these rational certificates. The [numerical checks](../03_reproducibility/exact.py) include earlier inequalities used in the derivation. For the final theorem statements use the [R326 index](../05_formalization/R326/FORMALIZATION_INDEX.md).
