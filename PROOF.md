# A finite-time obstruction for the relativistic Gaussian collapse equation

## Result and scope

Consider the free real scalar in \(3+1\) dimensions, \(m>0\), with
\(Q(x)=\alpha\phi(x)^2/2\), \(\alpha\ne0\). Write \(\lambda=\sqrt\gamma\).
The target is the finite-time interaction-picture density equation of Gundhi, Diósi and Carlesso [1]. Its second-order term is
\[
 D_s(\rho)=-\int_{x^0>y^0} d^4x\,d^4y\ s(x^0)s(y^0)G(x-y)
                 [Q(x),[Q(y),\rho]] .                                      \tag{1}
\]
The original switch is \(s=1_{[0,T]}\). With signature \(+---\), their explicit proposal is
\[
 G(z)=\int e^{-ik\cdot z}d\mu(k),\qquad
 d\mu(k)=\frac{d^4k}{(2\pi)^4}F(k^2),\qquad
 F(v)=\exp(-v^2/\beta^4),\quad \beta>0 .
\]
Vacuum Wick ordering of \(Q\) at one vertex leaves (1) unchanged.

**Theorem (Partial Result — Unregulated Second-Order Obstruction).** Consider positive normalized reduced density matrices $\rho_\lambda$ (arising from a quantum environment or general positive evolution) whose vacuum-exit probability has a finite second-order coefficient $\operatorname{Tr}((I-\Omega)\rho_\lambda)=\lambda^2 d_{\rm exit}+o(\lambda^2)$ at fixed $T>0$. No such family can reproduce the unregulated finite-time density equation (1) through order \(\lambda^2\), and the output normal-ordering prescription of [1] violates positivity on a finite-bandwidth state. Specifically, the following three tests separate possible readings of the problem.

1. For the unregulated equation (1), there is no finite second-order vacuum-exit coefficient $d_{\rm exit}$ consistent with its bounded two-particle projections (as already reflected in the divergent vacuum particle production noted before normal ordering in [1], Sec. VI below Eq. (27)). This holds for every \(T>0\), and persists with smooth compact spacetime switching inside a bounded spacetime region.
2. If the additional normal-ordering prescription of [1] for quadratic observables is incorporated as an output rule, a positive, initially empty mode number has a strictly negative leading expectation in an explicit family of pure states. This test uses two finite momentum bands; no ultraviolet divergence or infinite spatial volume enters its coefficient.
3. Even if one applies the additional prescription only to total free energy, at fixed \(T>0\) its order-\(\lambda^2\) increment on a single-particle packet grows quadratically with the momentum cutoff.

**Scope and limitations.** The vacuum-exit arguments in Sections 1 and 4 exclude exact second-order matching of the unregulated equation (1) under the assumption that the second-order vacuum-exit coefficient $d_{\rm exit}$ remains finite (including in the joint-limit remark of Section 4). They do **not** rule out a quantum-field environment that reproduces a regulated, renormalized, or restricted local-observable version of the equation in a controlled limit where the unregulated vacuum-exit coefficient diverges or is discarded. Moreover, as noted in Section 4, the spatial-translation argument there relies on infinite spatial volume, where an ordinary homogeneous pair-producing bath coupling would likewise fail to have a finite vacuum-exit probability. Companion files `kernel.md` and `local_observable.md` (summarized in Section 5) document respectively what a local free-field bath *can* reproduce at the level of the noise covariance distribution and how a bounded local observable diverges under a specific cutoff scheme.

## 1. A bounded probability obstruction

Use \([a_p,a_q^\dagger]=\delta^3(p-q)\), \(E_p=(m^2+|p|^2)^{1/2}\) and
\(w_p=[(2\pi)^3\,2E_p]^{-1/2}\). Thus
\[
 \phi(x)=\int d^3p\, w_p (a_p e^{-ip\cdot x}+a_p^\dagger e^{ip\cdot x}),
 \qquad p^0=E_p .
\]
Let \(f\) be a unit smooth wave packet of compact momentum support. Choose \(R\) larger than its support radius. For \(L>R\), let \(P_L\) project onto the closed subspace of states
\(a^\dagger(f)a^\dagger(h)|0\rangle\) with \(h\) supported in \(R<|q|<L\).
The map from \(h\) to these states is an isometry since the supports are disjoint.
Write \(\Omega=|0\rangle\langle0|\).

For any such projection, the two terms of the double commutator with \(\Omega\) at an end vanish under the trace. The two middle terms fill the entire square in time by the symmetry of \(G\). Thus the coefficient for \(P_L\) is a positive sum of transition squares,
\[
 d_L=\int d\mu(k)\left\|P_L \int d^4x\, s(x^0)e^{-ik\cdot x} Q(x)|0\rangle\right\|^2.
                                                                    \tag{2}
\]
Only the projected amplitude is needed. One can first use finitely many smooth orthonormal \(h\)'s and then Parseval and monotone convergence. In particular the argument can use only finite-rank subprojections of \(P_L\).

Put \(\widehat s(a)=\int s(t)e^{iat}\,dt\). The creation part of \(\phi^2/2\) has two identical contractions against \(f,h\), cancelling the \(1/2\). Spatial integration evaluates \(p=\mathbf k-q\). The amplitude at \(q\) is
\[
 \alpha(2\pi)^3 w_p w_q\,\overline{f(p)}\,\widehat s(E_p+E_q-k^0).
\]
Consequently, writing \(c=\alpha^2/[4(2\pi)^3]\),
\[
 \begin{split}
 d_L &= c\int \frac{d^3p\,|f(p)|^2}{E_p}
               \int_{R<|q|<L}\frac{d^3q}{E_q}\,J_+(p,q),\\
 J_\pm(p,q)&=\int_{\mathbb R}\frac{d\omega}{2\pi}
   F(\omega^2-|q\pm p|^2)\,|\widehat s(E_q\pm E_p-\omega)|^2 .
 \end{split}                                                        \tag{3}
\]
The variables \(p,q\) inside spatial norms denote three-vectors. Every finite-band integral here is finite. For nonzero real compactly supported \(s\in L^1\) and the proposed Gaussian it is strictly positive. Already a single nonzero transition contradicts a requirement that the actual vacuum be preserved to this order. For instance \(H_0=d\Gamma(E)\ge 2mP_L\).

Here is the ultraviolet asymptotic. For \(q=rn\), \(|n|=1\), uniformly on compact \(p\) sets,
\[
 r J_\pm(p,rn)\ \longrightarrow\
 b|\widehat s(E_p-n\cdot p)|^2,\qquad
 b=\frac1{4\pi}\int_{\mathbb R}F(v)\,dv=\frac{\beta^2}{4\sqrt\pi}.
                                                                    \tag{4}
\]
Indeed set \(K=|rn\pm p|\) and \(v=\omega^2-K^2\) on each half-axis. The factor \(r\,d\omega\) gives \(r\,dv/(2\sqrt{K^2+v})\) in absolute value. For \(-K^2<v<-K^2/2\) the integrated bound is \(O(rK e^{-K^4/(4\beta^4)})\). On the rest the Jacobian is uniformly bounded and \(F\) is integrable. On compact \(v\) sets the positive root leaves argument \(\pm(E_p-n\cdot p)+o(1)\), and the negative root leaves argument tending to \(+\infty\). The Fourier transform is continuous, decays at infinity and has even modulus. This proves (4) by a uniform tail bound.

Define
\[
 A_f=c b\int \frac{d^3p\,|f(p)|^2}{E_p}
              \int_{S^2}d\Omega_n\,|\widehat s(E_p-n\cdot p)|^2 .
\]
This number is positive. For \(p\ne0\) the angular argument covers an interval, and the entire nonzero \(\widehat s\) cannot vanish on an interval. Equation (4) gives
\[
                       d_L=A_f L+o(L).                              \tag{5}
\]
If a positive output density existed with finite coefficient \(d\) for \(I-\Omega\), then
\(p_\lambda(I-\Omega)\ge p_\lambda(P_L)\) and both probabilities vanish initially. Divide by \(\lambda^2\) and first let \(\lambda\to0\) at each fixed \(L\). This implies \(d\ge d_L\) for every \(L\), a contradiction. The same conclusion holds if (1) is tested only on \(\Omega\) and finite-rank wave packet projections, by trace preservation and the finite-rank argument after (2).

No cancellation between virtual and real processes is possible in (2). A Hamiltonian counterterm at second order contributes \(-i[C,\Omega]\), with zero compression to \(\Omega^\perp\). Changing the real transition coefficients or keeping a dissipation kernel that changes them would change the target equation.

### Compact spacetime switching

For a nonzero real smooth compactly supported switch \(g(x)\), replace \(s\) by \(g\) at the two vertices. Put \(u_f(x)=\int w_p f(p)e^{-ip\cdot x}d^3p\). The amplitude in (2) is now
\[
  \alpha w_q H(q-k),\qquad H(l)=\int d^4x\,g(x)\overline{u_f(x)}e^{il\cdot x}.
\]
Here \(q\) in \(H\) denotes \((E_q,q)\). The function \(H\) is entire and nonzero because \(u_f\) is analytic and nonzero. Thus it is nonzero somewhere on the open spacelike region. Any spacelike \(l\) has \(l^0=n\cdot\boldsymbol l\) for some unit \(n\). Restrict to \(q=rn\) in a small angular patch, \(\mathbf k=q-\boldsymbol l\) for \(\boldsymbol l\) in a small fixed neighborhood, and \(k^0=(|\mathbf k|^2+v)^{1/2}\) for \(v\) in a fixed bounded interval of positive \(F\) mass. Then
\(E_q-k^0=n\cdot\boldsymbol l+O(1/r)\) uniformly. Hence \(|H|\) is bounded below there. The factors \(w_q^2\) and \(dk^0/dv\) are each of order \(1/r\). The radial measure \(r^2dr\) gives a linear lower bound as before. Neither unbounded spatial volume nor an abrupt switch is essential.

### More general Lorentz-invariant spectra

The linear lower bound for a compact spacetime switch needs no spectral density. Let \(\mu\) be an even, Lorentz-invariant positive tempered measure with nonzero mass away from the origin. After a rotation and, if necessary, reflection \(k\mapsto-k\), choose a compact set \(D\) of positive measure on which \(0<a\le k^0+k^3\le b_0\). Such sets cover the nonzero region using a countable set of directions and scales. A boost multiplying \(k^0+k^3\) by \(M\gg1\) and dividing \(k^0-k^3\) by \(M\) sends \(D\) into
\[
 |\mathbf k|\asymp M,\quad k^0-|\mathbf k|=O(M^{-1}),\quad
 \angle(\mathbf k,e_3)=O(M^{-1}).
\]
Rotations fit at least \(c_1 M^2\) disjoint copies inside any fixed open angular patch, by packing spherical caps of radius \(C/M\). Each copy has measure \(\mu(D)\). Use a patch strictly inside the preceding one. For each \(k\) take \(q=\mathbf k+\boldsymbol l\) in the indicated translated neighborhood. Then \(|H|\) is bounded below and \(w_q^2\asymp M^{-1}\), giving \(d_{C' M}\ge c_2 M\). Here \(c_1,c_2,C'\) are fixed positive constants.

For the original spatially homogeneous switch the same packing works directly with the amplitude above (3). Choose \(p\) in a region where \(f(p)\ne0\) and \(\widehat s(E_p-n\cdot p)\ne0\) for an open set of directions \(n\), and set \(q=\mathbf k-p\). A spectral atom at zero alone describes a random constant field and is excluded from this generalization. If a finite-band probability already diverges for a more singular spectrum the obstruction is immediate.

## 2. Incorporating the extra normal ordering violates positivity

For an evolved quadratic expression, the prescription in [1, non-Markovian model and Appendix C] subtracts its free vacuum expectation. Test this on the already normally ordered positive observable \(N_f=a^\dagger(f)a(f)\). Choose \(f,h\) real and even in momentum, smooth unit packets supported in two disjoint bounded radial bands. Write
\[
 |2_h\rangle=2^{-1/2}a^\dagger(h)^2|0\rangle,\qquad
 \mathcal V=\operatorname{span}\{|0\rangle,|2_h\rangle\}.
\]
The free \(N_f\) annihilates all of \(\mathcal V\). This choice removes second-order propagation terms and Hamiltonian counterterms from the test.

For the derivation introduce a cutoff and use the real noise representation of the double commutator. Only two-point expectations will enter. The first-order change in \(a(f)\) is
\[
 L_f=i\int s(t)\xi(x)[Q(x),a(f)]\,d^4x
    =-i\alpha\int s(t)\xi(x)\overline{u_f(x)}\phi(x)\,d^4x.
\]
Write \(L_f=Aa(h)+Ba^\dagger(h)+L_\perp\), where
\[
 A=-i\alpha\int s\xi\,\overline{u_f}u_h,\qquad
 B=-i\alpha\int s\xi\,\overline{u_f}\overline{u_h}
\]
and the omitted modes in \(L_\perp\) are orthogonal to \(h\). The coefficient of the evolved \(N_f\) on \(\mathcal V\) comes solely from \(\mathbb E[L_f^\dagger L_f]\). The other two terms have \(a(f)\) on the right or \(a^\dagger(f)\) on the left. Equivalently expand the nested commutator by the product rule. After subtracting the vacuum constant, every term involving \(L_\perp\) drops out of this compression. The remaining coefficient in the displayed basis is
\[
 M=\begin{pmatrix}
 0&\sqrt2\,\mathbb E(\overline B A)\\
 \sqrt2\,\mathbb E(\overline A B)&2\,\mathbb E(|A|^2+|B|^2)
 \end{pmatrix}.                                                     \tag{6}
\]
All entries have a finite cutoff-free limit. Spatial Fourier supports of the products are compact and the spectral density decays integrably in \(k^0\) uniformly there.

Take \(s=1_{[0,T]}\). As \(T\downarrow0\), \(A/T\) and \(B/T\) both tend in mean square to
\[
 Z=-i\alpha\int d^3x\,\xi(0,x)u_f(0,x)u_h(0,x).
\]
Indeed the zero-time profiles are real, and the spatial Fourier transforms of the time averages with phase \(e^{-ik^0 t}\) converge pointwise with the same compact support and an integrable spectral majorant for their squares. Put \(K_0=\mathbb E|Z|^2>0\). The product of the two analytic nonzero profiles cannot vanish identically and the spectral density is strictly positive. Thus
\[
 \lim_{T\downarrow0}T^{-2}M=K_0
 \begin{pmatrix}0&\sqrt2\\ \sqrt2&4\end{pmatrix}.
\]
For an explicit choice use the normalized state
\[
 |\psi\rangle=\frac{|0\rangle-\tfrac14 |2_h\rangle}{\sqrt{1+1/16}}.
\]
Its limiting coefficient divided by \(K_0 T^2\) is
\((1/4-\sqrt2/2)/(1+1/16)<0\). Fix any sufficiently small positive \(T\), then take \(\lambda\) small. An \(o(\lambda^2)\) term cannot restore positivity. Both components have even particle parity. The input observable is positive with zero vacuum expectation before evolution.

This also excludes any proposed extension of the output rule that agrees on quadratic mode numbers, regardless of how higher observables are defined. If only the density equation is required, Section 1 already uses bounded projections. If absence of particle production is imposed separately, the positive transitions in (2) conflict with it at a fixed finite bandwidth.

## 3. A single particle after vacuum subtraction

Consider the original homogeneous time switch and a single particle with unit packet \(f\) as above. Impose \(|q|\le L\) on the field modes, with the initial support strictly inside this cutoff. The expectation of the free Hamiltonian after normal ordering at the output is the expectation for this packet minus the evolved vacuum expectation. Its change through second order has coefficient
\[
 \Delta_L=c\int \frac{d^3p\,|f(p)|^2}{E_p}
   \int_{|q|\le L}\frac{d^3q}{E_q}
    \left[(E_q-E_p)J_-(p,q)+(E_q+E_p)J_+(p,q)\right].                \tag{7}
\]

Here is a derivation avoiding squares of continuum delta functions. Put the cutoff field first in a periodic box of volume \(V\), with normalized plane waves and covariance \(V^{-1}\sum_k\int d\omega/(2\pi)\,F(\omega^2-|k|^2)e^{-i\omega(t-t')+ik\cdot(x-x')}\). Write the noise-driven linear Heisenberg evolution as \(a'_q=\sum_p(U_{qp}a_p+B_{qp}a_p^\dagger)\). For the number state of one particle in \(p\), subtracting the vacuum leaves \(\sum_q E_q(|U_{qp}|^2+|B_{qp}|^2)\). Preservation of commutators gives \(\sum_q(|U_{qp}|^2-|B_{qp}|^2)=1\) by the inverse canonical transformation. Subtract \(E_p\) times this identity. Since \(U(0)=I\) and the \(q=p\) coefficient multiplying \(|U_{qp}|^2\) is zero, only first-order amplitudes enter. Their mean squares from the commutator used in Section 2 are \(\alpha^2 J_-(p,q)/(4V E_pE_q)\) and \(\alpha^2 J_+(p,q)/(4V E_pE_q)\), respectively. Spatial translation invariance of the average removes all off-diagonal input momenta. Ordinary Riemann sums for a normalized packet at fixed \(L\) give (7).

Equation (4) now yields
\[
                       \Delta_L=A_f L^2+o(L^2).                       \tag{8}
\]
The scattering and stimulated pair terms have the same positive leading coefficient. The possible negative contribution \(E_q<E_p\) is confined to a fixed compact region. Vacuum subtraction has already been made in (7). The corresponding total number change has coefficient \(2A_fL+o(L)\) by the same canonical identity.

Replacing \(|\widehat{1_{[0,T]}}(a)|^2/T\) by \(2\pi\delta(a)\) at fixed cutoff yields the usual long-time spectral samples. The half-line time integral used for the rate in [1] likewise removes the finite window. The positive coefficient (8) at each fixed \(T\) precludes inferring finite-time convergence by that procedure. This observation does not dispute the convergence of the separately defined on-shell rate integral for the Gaussian.

## Relation to the sources

[1] A. Gundhi, L. Diósi and M. Carlesso, *Towards relativistic generalization of collapse models*, arXiv:2507.06954, local source V2. See the integrated interaction-picture equation in “Non-linear unraveling”, the energy-rate and non-Markovian sections, the explicit spectrum in “Outlook”, and Appendix C on normal ordering after evolution.

[2] N. Piccione, *A Flash-Based Relativistic Collapse Model for Quantum Fields*, arXiv:2610.10980. The sections on modified dynamics, restricted positivity and Klein–Gordon rates distinguish dynamical vacuum subtraction from [1]. The paper already gives the Bogoliubov energy identity, studies long-time rates and shows negative leading flash intensities for some coherent superpositions. Here (3)–(5) test bounded probabilities of the original density equation. Equation (6) tests a mode number in [1] itself. Equation (8) keeps the finite time window before cutoff removal.

The tests neither require nor supply an interpretation of definite measurement outcomes.

---

## 4. Fixed-Momentum-Band Spatial-Translation Obstruction

This argument treats the target as a reduced density equation on the free scalar Fock space. It does not assume the bath has an invariant state, a particular spectrum or a perturbative dilation.

Let \(\Omega=|0\rangle\langle0|\). Assume a positive normalized output \(\rho_\lambda\) from the vacuum, where \(\lambda=\sqrt\gamma\). We need just the following consequences of matching the second-order density equation at a fixed \(T>0\).

* The probability of leaving the vacuum satisfies \(\operatorname{Tr}((I-\Omega)\rho_\lambda)=\lambda^2 d_{\rm exit}+o(\lambda^2)\) with finite \(d_{\rm exit}\). This follows already from a finite coefficient of the single matrix element \(\langle0|\rho_\lambda|0\rangle\).
* For every fixed smooth compact-momentum two-particle packet \(\Psi\), the probability of the rank-one projection onto it has the second-order coefficient given by the stated raw double commutator.

These conditions are weaker than trace-norm perturbation theory. Each expansion can have its own remainder. A joint cutoff and small-coupling path is allowed. The same contradiction holds when one first takes coefficients of positive regulated theories with free vacuum output at zero coupling, and then takes limits of the individual coefficients.

## A positive transition

Use the conventions of Section 1, with the homogeneous time window \(s=1_{[0,T]}\) and \(\alpha\ne0\). In fact any nonzero real compactly supported integrable time window works. A stationary real covariance has a positive even spectral measure \(\mu\). Assume it is nonzero, including the possibility of a single atom at zero. For disjointly supported smooth compact-momentum unit packets \(f,h\), take \(\Psi=a^\dagger(f)a^\dagger(h)|0\rangle\). The two end terms of the nested commutator give zero. The cross terms combine by symmetry of the covariance. With \(E_p=\sqrt{|p|^2+m^2}\) and \(w_p=(2E_p(2\pi)^3)^{-1/2}\), the rank-one coefficient is
\[
 d_\Psi=\int |A_\Psi(k)|^2\,d\mu(k),\qquad
 A_\Psi(k)=\alpha(2\pi)^3\int d^3p\,w_pw_{\mathbf k-p}
    \overline{f(p)h(\mathbf k-p)}
    \widehat{s}(E_p+E_{\mathbf k-p}-k^0),
 \qquad \widehat s(b)=\int s(t)e^{ibt}\,dt.
 \tag{1}
\]
This is an ordinary integral for the proposed Gaussian spectrum. For general positive measures, a divergent transition integral already rules out the required coefficient. One can phrase the statement for such measures by defining the transition squares through increasing positive spectral truncations.

Pick \(k_*\in\operatorname{supp}\mu\). Choose distinct nonzero spatial momenta \(p_*,q_*\) with \(p_*+q_*=\mathbf k_*\) and \(\widehat s(E_{p_*}+E_{q_*}-k_*^0)\ne0\). As \(p\) varies at fixed sum, the energy sum sweeps an interval unbounded above. The transform is entire and is not identically zero. Choose real nonnegative smooth bumps \(f,h\) around these momenta with disjoint supports, both positive at their centers. They can be sufficiently narrow that a fixed phase makes the real part of the Fourier factor strictly positive wherever the integrand at \(k_*\) is supported. Thus \(A_\Psi(k_*)\ne0\). Continuity gives \(d_\Psi>0\). In particular for the Gaussian, taking these supports in a bounded momentum band incurs no ultraviolet limit. The construction also works for \(m=0\) away from zero momenta.

## Translates exhaust any finite vacuum-loss coefficient

Let \(\Psi_a\) denote the spatial translate by \(a e_1\). The integrand in (1) acquires just the phase \(e^{ia\mathbf k_1}\), up to the translation convention. Thus \(d_{\Psi_a}=d_\Psi=d>0\). No invariance of the actual approximating states has been used.

The overlap \(c(a)=\langle\Psi,\Psi_a\rangle\) decays faster than any inverse power, since it is the Fourier transform of a smooth compactly supported total-momentum marginal. Equivalently, disjoint momentum supports give a product of the transforms of \(|f|^2\) and \(|h|^2\). Fix \(R>0\) such that \(\sum_{\ell\ne0}|c(\ell R)|\le1\). The Gram matrix of \(\Psi_{jR}\), \(1\le j\le N\), has norm at most 2 by its absolute row and column sums. Its synthesis map has the same squared norm. The range is orthogonal to the vacuum, so
\[
        \sum_{j=1}^N |\Psi_{jR}\rangle\langle\Psi_{jR}|
               \ \le\ 2(I-\Omega)                         \tag{2}
\]
for every finite \(N\). Apply \(\rho_\lambda\), divide by \(\lambda^2\) and take the limit at fixed \(N\). Then \(Nd\le 2d_{\rm exit}\) for every \(N\), a contradiction.

Thus even a weak second-order density expansion on the tabulated rank-one tests is impossible. Any Hamiltonian correction \(-i[C,\Omega]\) has zero compression to the two-particle subspace. Any dissipative change that removes the positive transitions changes the specified equation. If actual vacuum preservation is required, already one strictly positive transition contradicts it.

The argument also applies to coefficients interpreted as distributions in \(T>0\). For the Gaussian spectrum, integrate the positive states and inequality (2) against a nonnegative smooth compactly supported weight in time that is positive near a chosen \(T_0\). Take the packet above for \(T_0\). Its transition coefficient is continuous in \(T\) by domination on bounded time ranges and is strictly positive near \(T_0\). Hence the same proof applies if the vacuum-loss coefficient is only a distribution with finite pairing against this test. This variant does not require pointwise convergence in time.

If exact finite-coupling outputs from the vacuum are translation invariant, applying (2) directly to each output forces every such packet probability to be zero. This stronger symmetry assumption is dispensable in the second-order argument.

## Boundary of the claim

The homogeneous translation proof of Section 4 relies on infinite spatial volume. In infinite spatial volume, an ordinary homogeneous pair-producing coupling to a quantum field bath would likewise fail to have a finite vacuum-exit probability $d_{\rm exit}$, so Section 4 does not by itself separate the collapse equation (1) from ordinary homogeneous field-environment dynamics. The compact spacetime switching calculation of Section 1 supplies a separate ultraviolet obstruction in a bounded spacetime region (still assuming finite $d_{\rm exit}$ for the unregulated equation (1)), and Section 2 supplies a finite-bandwidth, finite-volume positivity violation for the output normal-ordering rule. A controlled limit in which $d_{\rm exit}$ is not kept finite—such as a regulated or renormalized scheme, or a limit matching only the noise covariance or selected local observables—is not ruled out by the vacuum-exit argument alone.

---

## 5. Companion Calculations: Noise-Kernel Realization and Local-Observable Cutoff Test

Two companion notes are included directly in this repository because both bear on the controlled-limit question:

1. **Local free-field realization of the Gaussian noise kernel (`kernel.md`).**
   - *What it constructs and shows:* Using four independent free massless real scalar fields $X_{1j}, Y_{1j}, X_{2j}, Y_{2j}$ per momentum cell and local Wick-product couplings $B_n(x) = R_n^{-2}\sum_j a_j [X_{1j}(x)Y_{1j}(x) - \sigma_j X_{2j}(x)Y_{2j}(x)]$ prepared in finite-energy Gaussian mixtures of product coherent states on growing causal diamonds, the bath Wightman two-point distribution $\langle B_n(x) B_n(y) \rangle$ converges to $G(x-y)$ in tempered distributions while its antisymmetric mean commutator tends to zero. Consequently, every second-order matrix element whose system kernel (including switching functions) is a smooth compactly supported test function in the strictly time-ordered region $x^0 > y^0$ converges to the corresponding coefficient of (1). This shows there is no spectral prohibition on reproducing the noise covariance $G$ from ordinary local quantum fields in non-vacuum finite-energy states.
   - *What it does not show:* Distributional convergence of $\langle B_n(x) B_n(y) \rangle$ does not define a continuum interacting dynamics, does not justify products with singular system operators at coincident or null-separated vertices, and does not yield convergence of reduced density matrices.

2. **Bounded local measurement and null-separated divergence (`local_observable.md`).**
   - *What it constructs and shows:* For the bounded localized observable $C = \cos\phi(\tau, f)$ ($\tau > \sup \operatorname{supp}_t g$, $f \in C_c^\infty(\mathbb{R}^3, \mathbb{R})$) evaluated on the vacuum under the regulated raw equation (1) with system cutoff $|q| \le \Lambda$ and noise cutoffs $|\mathbf{k}| \le 2\Lambda, |k^0| \le 3\Lambda$, the second-order coefficient $d_\Lambda(g)$ satisfies $\lim_{\Lambda\to\infty} d_\Lambda(g)/\Lambda = -\frac{e^{-V/2}}{2}\frac{\alpha^2 \int F(v)\,dv}{4(2\pi)^4} \int_{S^2} d\Omega_n \int_{\mathbb{R}^3} d^3u\, |X_{g d_f}(n,u)|^2 < 0$ whenever $g d_f \neq 0$. Moreover, choosing strictly time-separated smooth switches $g_1, g_2$ supported around null-separated points gives a linearly divergent cross term $d_\Lambda(g_1+g_2) - d_\Lambda(g_1) - d_\Lambda(g_2)$, on which any quadratic contact counterterm supported at $x = y$ (including derivatives of delta functions) vanishes identically.
   - *What it does not show:* This calculation characterizes the raw regulated equation (1) under the specified momentum-cutoff scheme and rules out purely coincident contact counterterms for that regulator; it does not by itself exclude arbitrary alternative controlled limits or non-contact renormalization prescriptions.


