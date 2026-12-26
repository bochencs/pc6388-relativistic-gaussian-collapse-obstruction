# Unregulated Finite-Time Obstructions and Companion Controlled-Limit Tests for the Relativistic Gaussian Collapse Equation (PC-6388)

This repository provides a **partial result** for **PC-6388** (*Quantum-field environment and renormalization for the relativistic Gaussian collapse equation*, posed from Gundhi, Diósi, and Carlesso, `arXiv:2507.06954`).

## Scope and Main Results

For the free real massive scalar field $\phi$ in $(3+1)$-dimensional Minkowski spacetime with local collapse operator $Q(x) = \alpha \phi(x)^2 / 2$ ($\alpha \neq 0$) and Lorentz-invariant Gaussian noise covariance $G(z) = \int \frac{d^4 k}{(2\pi)^4} e^{-i k \cdot z} \exp(-(k^2)^2 / \beta^4)$, consider the unregulated finite-time second-order interaction-picture density-matrix equation
$$D_s(\rho) = -\int_{x^0 > y^0} d^4 x\, d^4 y\, s(x^0) s(y^0) G(x-y)\,[Q(x), [Q(y), \rho]].$$

1. **Obstruction to exact second-order matching of the unregulated equation (`PROOF.md` Sections 1 & 4):** No family of positive normalized reduced states $\rho_\lambda$ having a finite second-order vacuum-exit probability $\operatorname{Tr}((I-\Omega)\rho_\lambda) = \lambda^2 d_{\mathrm{exit}} + o(\lambda^2)$ can match the bounded two-particle transition probabilities of the unregulated equation $D_s(\rho)$ at fixed $T > 0$ (consistent with the divergent vacuum particle production before normal ordering noted in `arXiv:2507.06954`, Sec. VI below Eq. (27)). Section 1 establishes the linear UV divergence $d_L = A_f L + o(L)$ ($A_f > 0$), which persists under smooth compact spacetime switching inside a bounded spacetime region. Section 4 gives an independent fixed-momentum-band spatial-translation bound $N d_\Psi \le 2 d_{\mathrm{exit}}$; **infinite-volume caveat:** Section 4 relies on infinite spatial volume, where an ordinary homogeneous pair-producing coupling to a field bath would likewise have no finite vacuum-exit probability, so Section 4 alone does not separate the collapse equation from ordinary homogeneous field-environment dynamics.
2. **Positivity violation under output normal ordering & single-particle energy scaling (`PROOF.md` Sections 2–3):** Incorporating the output normal-ordering subtraction rule of `arXiv:2507.06954` on evolved quadratic observables makes the initially empty positive mode number $N_f = a^\dagger(f) a(f)$ attain a strictly negative leading expectation ($-0.430218146999\, K_0 T^2 + o(T^2)$) on an explicit finite-bandwidth pure state $(|0\rangle - \frac{1}{4}|2_h\rangle)/\sqrt{17/16}$ (requiring neither a UV limit nor infinite spatial volume), and leaves the fixed-$T$ single-particle energy increment diverging as $\Delta_L = A_f L^2 + o(L^2)$.
3. **Controlled-limit scope & companion calculations (`kernel.md`, `local_observable.md`):** Because the vacuum-exit obstructions assume finite $d_{\mathrm{exit}}$, they do **not** rule out quantum-field environments reproducing a regulated, renormalized, or restricted local-observable version of the equation in a controlled limit. Two companion calculations clarify this boundary:
   - **`kernel.md`** constructs a sequence of local free massless scalar-field baths in finite-energy coherent-state mixtures whose Wightman two-point function converges to $G$ in tempered distributions with vanishing mean commutator. *What it shows:* ordinary local quantum fields in non-vacuum finite-energy states can match the noise covariance $G$ and smooth separated time-ordered matrix elements. *What it does not show:* distributional convergence does not define a continuum interacting dynamics or produce convergence of reduced density matrices.
   - **`local_observable.md`** evaluates the bounded localized observable $C = \cos\phi(\tau, f)$ under the momentum-cutoff scheme ($|q|\le\Lambda$, $|\mathbf{k}|\le 2\Lambda$, $|k^0|\le 3\Lambda$) for the raw equation (1), proving $\lim_{\Lambda\to\infty} d_\Lambda(g)/\Lambda < 0$ whenever $g d_f \neq 0$ and showing that strictly time-separated (null-separated) switches $g_1, g_2$ produce a linearly divergent cross term untouched by coincident ($x=y$) contact counterterms. *What it shows:* linear divergence appears already in a bounded local observable for this cutoff scheme and cannot be cancelled by purely coincident contact counterterms. *What it does not show:* it concerns this specific regulator of the raw equation and does not alone exclude arbitrary alternative controlled limits or non-contact renormalization prescriptions.

## Quick Reproduction

Requires Python 3.9+ (pure standard library):

```bash
python3 -I -B check.py
shasum -a 256 -c SHA256SUMS
```

Expected output matches [`check_output.txt`](check_output.txt).

## Repository Contents

- [`PROOF.md`](PROOF.md) — Main proof (Sections 1–4) and summary of companion calculations (Section 5).
- [`kernel.md`](kernel.md) — Companion local free-field bath realization of the Gaussian noise covariance distribution $G$.
- [`local_observable.md`](local_observable.md) — Companion bounded local-observable cutoff test and null-separated cross-term divergence.
- [`paper.pdf`](paper.pdf) / [`paper/main.pdf`](paper/main.pdf) / [`paper.tex`](paper.tex) — Typeset LaTeX manuscript and source.
- [`check.py`](check.py) & [`check_output.txt`](check_output.txt) — Pure-stdlib numerical verification of the short-time mode-number negativity (`-0.430218146999`) and asymptotic radial integrands (`0.207998492089`).
- [`AI_TRAJECTORY.md`](AI_TRAJECTORY.md) & [`trace/session_trace.jsonl`](trace/session_trace.jsonl) — Sanitized chronological AI trajectory (`46` events across `2` sessions).
- [`CITATION.cff`](CITATION.cff) & [`SHA256SUMS`](SHA256SUMS) — Citation metadata and SHA-256 manifest.
