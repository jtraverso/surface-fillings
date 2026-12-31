# Internal review · Surface fillings · Preprint 1.0

The [integrated edition check](RELEASE_CHECK.md) supersedes the candidate report below. It records the PL extension, the combined axiom census, the six revised documents and the subsequent source checks. The measurements below refer to the earlier R326 candidate. The linked inventories, indexes and layout reports now describe the integrated edition.

## Historical review of the R326 candidate

**December 30, 2026 · R326 · RELEASE_CANDIDATE**
**Internal checks PASS · EDITORIAL_DRAFT_WITH_OPEN_GATES**

The English article is the reference text. The Spanish article, formalization companions and proof ledgers belong to the same edition. The [publication index](../../PUBLICATION_INDEX.json) lists the files. The [reproduction instructions](../../03_reproducibility/README.md) distinguish checks on the delivered files from a new compilation.

## Mathematical scope and editorial changes

The R326 source baseline is commit 04d1491b501745a5bc7b3e8004a627807225d4fd. The [reference hashes](../../05_formalization/R326/manuscripts.tsv) identify the research manuscripts. The [edition hashes](../../04_integrity/SHA256SUMS) identify the files in this review.

The editorial revision of a3e874d puts asymptotic claims before the explicit estimates. It distinguishes the minimum over histories from the bound on every filling, and gives sufficient thresholds for the two counting estimates. In the joint row the sufficient exponents are 257 for recorded volume and 624 for length. Neither is a claim of minimality. The estimates from genus one also use geometry.

Both languages now specify the starting dart convention, the orientability argument for the handlebody, the factorial estimate, the projected triangles before the first product layer and the restriction to boundary vertices before splitting a bag. The layer price is denoted by $E_1$ and its contour operator by $S$. The uniform estimate uses both $6e\le E$ and $4e<E+1$. The article distinguishes the two results of Manin and Weinberger and updates reference 11. The companion records the role of the geometric argument outside Lean.

The [source comparison](../../03_reproducibility/sync.py) reverses [the editorial changes](RESEARCH_LINES.json) and verifies both reconstructed manuscripts against their full research hashes. It checks labels, displayed mathematics after the recorded notation changes, selected printed Lean constants and the ledger entries. The [block inventory](protected.tsv) describes the original research sources. See the [comparison log](sync.log). This check does not certify the mathematical meaning of revised prose.

The formalization companion now treats the whole development in one document. Both ledgers follow the [same 99 entries](../../05_formalization/R326/endpoints.tsv) across 29 groups and 82 distinct Lean names. The full index in the embedded freeze retains its original research links and README. It predates this PDF edition.

| Check | Result and evidence |
|---|---|
| Mathematical statements | PASS. The [exact checks](exact.log) cover the cut prices, integer envelopes, record costs, thresholds, degree excess and width constants. The 62 names in that log are the last extension only. |
| History estimates | PASS. The two exceptional fractions have separate conclusions. For the joint row the width transfer gives $g<3400(k+1)$ and $g\le6799k$. Linear width does not exclude linear volume. |
| Geometric interpretation | Theorem 1.1 concerns a binary chain. Theorem 1.2 uses the A7 certificate and the geometric argument in the article. The real-log estimates follow from the integer bounds. The [companion](../../05_formalization/companion-en.md) records these distinctions. Problem 10.1 stays open. |
| Finite examples | PASS. [15,018 ordered pairs](pairs.log), [200 binary cycles](resolution.log) and [eight trace examples](check_traces.log) including 26 visits to the immediately preceding cap center. These exercise the constructions. |
| Exact rational certificates | PASS. [Six Certo Math 0.40.0 certificates](certo.log) with self-check and tamper tests. Their scope is the finite optimization inputs. |
| Local Lean compilation | PASS in the frozen record. [R326 cold build](../../05_formalization/R326/cold.log) of 1,145 modules with warnings as errors. The compiler and external libraries were prebuilt. The [dependency check](../../05_formalization/R326/upstream.log) compared 9,837 Lean sources across nine packages. |
| Axiom dependencies | PASS. The [census](../../05_formalization/R326/audit/audit.json) covers 18,013 entries and 18,003 distinct names, including 12,120 theorem names and generated declarations. The only axioms were propext, Classical.choice and Quot.sound. There are 1,946 names with no axiom dependencies. |
| Integration replay | PASS. The [archived integration replay](lean-replay.log) reused the cold build objects. The module census, 6,210 distinct named queries and [82 printed statements](../../05_formalization/R326/raw/statements.txt) matched the freeze. Its ZIP and inventories remain byte-identical. |
| Bilingual alignment | PASS. The [mechanical comparison](BILINGUAL_QA.json) covers inline math, displays with translated text normalized, labels, references and citations. It checks 1,099 inline expressions and 101 displays per article. It does not certify the translation of prose. |
| Layout and navigation | PASS. [Six PDF reports](PDF_QA.json), [page fingerprints](RENDER.json) and [links](LINKS.json). All 90 pages were rendered. Contact sheets were reviewed for flow, figure and table placement, margins and blank pages. The build rejects overfull boxes, missing glyphs and unresolved references. Local Markdown paths resolve. External URL targets agree with the TeX sources. |
| Metadata | PASS. CFF 1.2.0 schema validation, matching titles and versions, unpublished citation and closed deposit metadata. The [license note](../../COPYRIGHT.md) preserves the attribution of adapted sources. |

## Final alignment with R326

The new [lookup table](companion_map.log) resolves all 62 distinct declaration references in each companion. The text now cites Filling.Queue.Shell.cut288 at line 41 of Filling/CornerLoop.lean. It disambiguates full, linear53, six53 and trace_map. Both language editions use the same identifiers in TeX and Markdown. The [verification script](../../03_reproducibility/companion_map.py) also checks the 99 index entries against the archive and tests reachability of their modules from Final326.

For the [second integration check](root-replay.log), we compared the extracted sources with the sources of the archived cold build, reused that build’s objects and reran the census and named queries. The resulting audit directory matched the frozen one byte for byte. In a disposable copy we changed the import in Endpoints.lean from Audit326 to Final326, then checked the file with warnings as errors. All 82 printed statements matched the archived output byte for byte. This tests the theorem import separately from the audit commands. It leaves the archive unchanged.

## Review before circulation

1. **P3 · Final source inspection.** The supplied review of a3e874d reports reading KLM and MW by text extraction. It confirms that the logarithm is outside the square root in KLM and that MW 2.4 does not specify binary coefficients. See the [literature register](PRIORITY.md). The two PDF pages and the journal metadata for reference 11 still need direct visual confirmation. No priority claim relies on this review.
2. **P4 · Independent geometric review.** The supplied report rates the preceding version VERIFIED_WITH_RESIDUAL_RISK. An independent PL specialist should still check Lemma 3.1, Proposition 5.1 and the interpretation of A7 in Theorem 1.2. That report did not recompile Lean. The editorial pass rechecked the archived audit and source inventories without repeating the R326 cold build.
3. **P5 · Packaging.** The unnumbered candidate is sealed for review. The [preparation command](../../03_reproducibility/prepare_release.py) creates a separate copy for a reserved version DOI and reruns the edition checks. Registration, public release and registry submission remain separate author actions.

## DOI preparation

The review above describes the unnumbered edition. The reserved identifier is 10.5281/zenodo.25820185. The current build, layout and page counts are recorded in [PDF QA](PDF_QA.json). The preparation script checks consistency, not DOI registration or public availability.

## Subsequent edition check

The [release check](RELEASE_CHECK.md) updates the three source checks and distinguishes the PL argument from the formal certificates. The earlier review above is preserved as a historical record.
