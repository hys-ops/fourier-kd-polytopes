# KD3 Branch 4: corrected Lean verification

This release replaces the earlier **conditional** December 4 bundle. Its earlier compact-open-normal step assumed that every nonabelian discrete quotient supplied an infinite-rank extreme. That premise is false for the relevant ICC quotients. The corrected assembly imports the existing compact and discrete FC results and separately constructs the ambient infinite-rank extreme when the quotient is ICC.

## Exact theorem and scope

Entry point: `src/KD4_Main_WithVerifiedJordan.lean`.

Declaration: `KD3.paper_original_TDLC_central_KD_main_with_verified_Jordan`.

The conclusion retains both assertions of the original manuscript: for a noncompact, nondiscrete, second-countable totally disconnected locally compact nonabelian group and the original position and central Fourier projection tests, an ambient infinite-rank extreme exists exactly when the regular centre is nonscalar; in the scalar case the ambient extremes are precisely the rank-one states.

The compact-open-normal part is checked without a blanket discrete nonabelian premise or a separate ICC judgment as a hypothesis. Finite type-kernel orbits descend to a genuine open normal core and a non-ICC quotient; infinite orbits use literal Haar waves, block separation for actual Fourier projections, and a scheduled Gram with exact measurable probes.

The final theorem retains the exact named outside interfaces: Reid, Khukhro, Sah–Schreier, the exact Fourier-algebra realization and Takesaki–Tatsuuma support implication, and Ušakov. These are explicit parameters, not formalized external proofs and not hidden axioms. `#print axioms` in each new module reports the kernel-level axioms.

## Source replay

The project build used Lean 4.33.1 and Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. `src/` contains the selected project sources (including reused published source and two targeted compatibility changes). `source-order.txt` gives a dependency-first project order. The original compact and discrete source releases are linked at [their immutable GitHub snapshot](https://github.com/hys-ops/fourier-kd-polytopes/tree/fda415ef6aa04b6bc21b48c752e6ba4ef98be411/paper-3). The combined replay already contains its required source dependencies under `src/`; the old archives are not needed.

The `mathlib-compat/` folder contains the Mathlib source compatibility files used with the proof. Compile matching versions before project modules, or use a compatible compiled Mathlib object tree. Only source and the final axiom report are included; this is not a Lean or Mathlib binary distribution. With the compiled compatible dependencies exposed in `LEAN_PATH`, use `replay-project.sh`. Check `SHA256SUMS` first. The final verification log names the actual entry-point declarations that were checked.

## Verified reuse of Jordan's theorem

The published proof of Jordan's theorem for finite complex linear groups is imported from [ATLAS, exact source](https://github.com/facebookresearch/atlas-lean/blob/d49953f5578fb96f12295f07465d3fdaeeb88514/MathlibExt/GroupTheory/JordanLinearGroups.lean), commit d49953f5578fb96f12295f07465d3fdaeeb88514. The replay source only adjusts Mathlib API names and type signatures for the pinned Lean version; the original source and license are supplied in third-party/atlas-jordan. The KD adapter applies Jordan to the image (including nonfaithful representations) and pulls back the bounded-index abelian subgroup. A single bound over dimensions up to b is obtained by summing the individual bounds. The new entry point has no independent Jordan premise.


## The five explicit literature inputs

| Lean parameter | What is assumed here | Source |
| --- | --- | --- |
| `hReid` | The just-infinite profinite obliquity input | [Reid, Theorem A](https://doi.org/10.1016/j.jalgebra.2010.07.034) |
| `hKhukhro` | The finite automorphism small-centralizer bound in its required index and Fitting-height form | [Khukhro, Theorem 1.1](https://doi.org/10.1112/blms.70206) |
| `hSah` | Solvability of the class-preserving outer automorphism group for finite groups, using Sah and the Schreier theorem | [Sah](https://doi.org/10.1016/0021-8693(68)90104-X); [Yadav, Corollary 4.5](https://arxiv.org/abs/1002.1359) |
| `hTT` | The coefficient realization of the Fourier algebra and the forward closed-subgroup support implication | [Takesaki–Tatsuuma](https://doi.org/10.1016/0022-1236(72)90087-0) |
| `hUshakov` | The compact-open periodic radical input for the compactly generated bounded-conjugacy case | [Ušakov–Möller, Theorems 3.2–3.3](https://adrienleboudec.perso.math.cnrs.fr/micro-comm.pdf); see companion C2 in the [published manuscript source](../files/Central_KD_TDLC_Source.zip) |

These are hypotheses to the top-level Lean declaration. The axiom report does not say that their proofs or the translation of the literature statements were checked by Lean. No independent human review of the whole research proof is recorded.

[Download the replay ZIP](../files/KD3_Branch4_Lean_Replay.zip) · [Read the exact top-level Lean statement](KD4_Main_WithVerifiedJordan.lean) · [SHA-256 for the replay ZIP](../files/KD3_Branch4_Lean_Replay.sha256)
