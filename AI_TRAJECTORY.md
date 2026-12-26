# AI Derivation Trajectory Summary (PC-6388)

The full sanitized chronological trajectory is recorded in [`trace/session_trace.jsonl`](trace/session_trace.jsonl) (`46` events across `2` sessions spanning `2026-12-26T02:15:59.018Z` to `2026-12-26T02:46:11.227Z`).

## High-Level Summary

1. **Obstruction proofs and numerical checks (`session-1`):** Verified the finite-time interaction-picture density equation and output normal-ordering prescription of Gundhi, Diósi, and Carlesso (`arXiv:2507.06954`) and contrasted it with Piccione (`arXiv:2610.10980`), derived the linear UV probability obstruction $d_L = A_f L + o(L)$ (for both homogeneous and compact spacetime switching and general Lorentz-invariant spectra), the negative leading expectation of an empty mode number under output normal ordering, and the quadratic single-particle energy divergence $\Delta_L = A_f L^2 + o(L^2)$, verified numerically by `check.py`.
2. **Independent review and fixed-band translation obstruction (`session-2`):** Independently checked all transition formulas, normal-ordering/counterterm stability, and joint-limit hypotheses, and derived the fixed-momentum-band spatial-translation proof showing $N d_\Psi \le 2 d_{\mathrm{exit}}$ for all $N$ without taking any ultraviolet limit.
