# Provenance of dependencies

Inside the [frozen source package](R326/surface-fillings-lean-R326.zip), the toolchain (`src/lean-toolchain`) and manifest (`src/lake-manifest.json`) are the pinned files from the base library. The base Lake target builds only the library. Use the [integrated replay](R327/replay.sh) to build the base and the PL extension. Both use the same pinned packages.

The nine installed dependency packages contributed 9,837 Lean sources. The [source check](R326/upstream.log) compares those files against the Git blob identifiers at the pinned revisions. This does not authenticate the compiled objects of the toolchain or the external packages. The frozen archive includes the adapted Palomar sources in the local rebuild.

The base contains three adapted sources from Juan Pablo Traverso Gianini's earlier work. Their local headers and upstream license (`src/Filling/Palomar/LICENSE`) apply. The identifiers below refer to dependencies only.

- [Kuratowski v1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-15-000018&version=1), [revision 696ec897](https://github.com/jtraverso/kuratowski/tree/696ec897a9b91933037767d897670aa30ba3683a/LeanPool/K5MinorFreeChoosability/Planar). The modules Orbits and Hypermap provide the orbit and equivalence-class arguments.
- [Kotzig v2](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000023&version=2), [revision ccf55b1b](https://github.com/jtraverso/kotzig-light-edges/blob/ccf55b1b968743ee5952ef4c9d78c88520f86bc2/Kotzig/Counting.lean). Counting supplies the period and finite-class tools.
