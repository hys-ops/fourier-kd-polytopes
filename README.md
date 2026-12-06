# Polytopes and mixed extreme points of finite Fourier Kirkwood–Dirac state spaces

**hys-ops · Paper 1 · Public research manuscript**

[Read the full manuscript (PDF)](files/Fourier_KD_Polytopes.pdf) · [LaTeX and Lean replay (ZIP)](files/Fourier_KD_Paper_1_Manuscript_and_Lean.zip) · [SHA-256 checksums](files/SHA256SUMS)

For a finite abelian group with its position and normalized Fourier bases, the KD-positive state space is a polytope **if and only if** the group is trivial or cyclic of prime-power order. Otherwise its mixed extreme states have the cardinality of the continuum and contain a closed embedded interval. For the two-qubit Fourier pair, the paper constructs an explicit rank-three exposed curve and shows how to transfer it to groups containing the binary plane.

The [Bruneton-led note, 23 November 2026 revision](https://github.com/jpbruneton/open_quantum_problems/blob/main/research/entries/kd-z3x3/manuscript/kd-z3x3.tex) classifies when the pure states suffice. Here the further question is whether finitely many states, **including mixed states**, suffice. The manuscript discusses overlap in the prime-pair and Bell-type construction.

The companion replay uses Lean 4.34.1; see Appendix A for the checked statements and for where the written arguments differ from the formal ones. No independent human review is recorded.

[Research page and proof stages](https://hys-ops.github.io/fourier-kd-polytopes/)

## Research contributions and AI use

hys-ops directed the research into whether reusable tests from earlier work could transfer to a different problem. ChatGPT and Codex contributed to developing the mathematical arguments, drafting the manuscript, and writing the Lean formalization.

## Paper 2: Infinite-rank extreme states

[Read Paper 2 and its six proof pages](https://hys-ops.github.io/fourier-kd-polytopes/paper-2/), including the full manuscript and Lean replay. Paper 2 asks when one extreme state can have infinite rank; it is distinct from the finite-dimensional classification above.

## Paper 3: Central Fourier KD positivity on nonabelian groups

[Compact groups](https://hys-ops.github.io/fourier-kd-polytopes/paper-3/compact/) · [Countable discrete groups](https://hys-ops.github.io/fourier-kd-polytopes/paper-3/discrete/). Separate written classifications for the two stated classes. The [compact Lean replay](https://hys-ops.github.io/fourier-kd-polytopes/paper-3/compact/#lean-verification) verifies existence for all infinite nonabelian second-countable compact Hausdorff groups. The [discrete Lean replay](https://hys-ops.github.io/fourier-kd-polytopes/paper-3/discrete/#lean-verification) verifies the full countable discrete nonabelian classification.

[Totally disconnected, noncompact nondiscrete groups](https://hys-ops.github.io/fourier-kd-polytopes/paper-3/tdlc/). For second-countable nonabelian groups in this class, a normal infinite-rank extreme state exists exactly when the group von Neumann algebra has nonscalar center. Written proof and companion notes. The [Lean replay](paper-3/tdlc/lean/) checks both conclusions with five literature inputs left as explicit hypotheses.

[Connected noncompact groups](https://hys-ops.github.io/fourier-kd-polytopes/paper-3/connected/) · [Mixed noncompact groups](https://hys-ops.github.io/fourier-kd-polytopes/paper-3/mixed/). In each class, an infinite-rank normal extreme exists exactly when an original normal KD-positive state assigns positive mass to both sides of a genuine central projection. The mixed-group result gives automatic existence when the nontrivial identity component is compact. These two notes provide written proofs.

## Orbit uncertainty: companion manuscripts

[Manuscript index and proof dependencies](orbit-uncertainty/README.md) · [Public research page](https://hys-ops.github.io/fourier-kd-polytopes/orbit-uncertainty/)

The full Fourier equality and compact-group inverse theorem below two are separate from Paper 3’s central Fourier classification. The collision, periodic-filter and product tests use their own hypotheses. These companion manuscripts do not change the scope of the central Fourier classification.
