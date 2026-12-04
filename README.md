# Counterexamples to the slope-one digraph Laplacian spread conjecture of Barrett, Cameron, Evans, Hall and Kempton

**Authors:** Haobo Ma, Wenlin Zhang

We refute the slope-one upper-bound conjecture for the Laplacian spread of unweighted digraphs posed by Barrett, Cameron, Evans, Hall and Kempton (Conjecture 6.7, p. 16 of arXiv:2206.15410v1). Two rational Rayleigh quotients on their five-vertex example give a spread of at least 5 + 13/679. Equal independent blow-ups multiply the excess over order by the cluster size. Joining a new vertex in both directions to every old vertex shifts both quotients equally, so even strongly connected digraphs exceed every fixed intercept at all sufficiently large orders.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24767645](https://doi.org/10.5281/zenodo.24767645)
- Concept DOI: [https://doi.org/10.5281/zenodo.24767644](https://doi.org/10.5281/zenodo.24767644)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [op-bce20](https://mathesis-omega-research.apps.chrono-ai.fun/papers/op-bce20?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Counterexamples to the slope-one digraph Laplacian spread conjecture of Barrett, Cameron, Evans, Hall and Kempton. Mathesis, version 2. https://doi.org/10.5281/zenodo.24767645

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d2e4fc3127389e556fa518d82d6d849de98d74f5/D5/S3/Combinatorics/SpectralGraph/BarrettLaplacianSpreadSlopeRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d2e4fc3127389e556fa518d82d6d849de98d74f5/D5/S3/Combinatorics/SpectralGraph/BarrettLaplacianSpreadSlopeRefutation.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d2e4fc3127389e556fa518d82d6d849de98d74f5/D5/S3/Combinatorics/SpectralGraph/BarrettLaplacianSpreadSlopeRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
