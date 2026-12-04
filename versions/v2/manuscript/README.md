# Counterexamples to the slope-one digraph Laplacian spread conjecture

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice. The bibliography is included in `note.tex`.

Run `python3 verify.py` for the two exact Figure 3 Rayleigh-quotient certificates and the finite checks of the lift, padding and added-vertex identities for cluster sizes 1 through 8 and 0 through 4 padding vertices. These calculations use only the Python standard library. Corollaries 2 and 3 have written proofs for arbitrary orders in their stated ranges. In the Lean file linked in the note, `blowup_spread` establishes the lower bound for positive cluster sizes and `result` proves the negation of the slope-one upper bound.

The note is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).
