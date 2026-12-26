# A bounded local measurement and separated interaction regions

Supplement to [the finite-time obstruction](PROOF.md), PC-006388.

The vacuum-projection argument applies to density matrices. The following test addresses an alternative proposal to compute only local observables and remove the cutoff with local counterterms. It concerns the raw equation (1). Normal ordering as an extra output rule is addressed separately in Section 2 of the main proof.

## Statement

Use the Gaussian \(F\) of [1] and a real smooth compactly supported switch \(g\) in spacetime. A real switch \(g(t,x)=1_{[0,T]}(t)\) is also allowed. Test the vacuum input with
\[
 C=\cos A,\qquad A=\phi(\tau,f),\qquad \tau>\sup \operatorname{supp}_t g,
 \qquad f\in C_c^\infty(\mathbb R^3,\mathbb R).
\]
This bounded observable is localized in the support of the Cauchy-surface test \(f\). The same calculation applies to a spacetime test with compact support later than the switch by superposition in \(\tau\).

Regulate the scalar field by \(|q|\le\Lambda\), and the noise spectrum by \(|\mathbf k|\le 2\Lambda,\ |k^0|\le3\Lambda\). Write \(d_\Lambda(g)\) for the coefficient of \(\lambda^2\) in the vacuum expectation of \(C\) from the regulated (1). Write
\[
 d_f(x)=-i[\phi(x),A],\qquad h(x)=g(x)d_f(x),\qquad
 X_h(n,u)=\int_{\mathbb R} h(t,u+tn)\,dt,\quad |n|=1.
\]
Then with \(V=\langle A^2\rangle_0\),
\[
 \lim_{\Lambda\to\infty}\frac{d_\Lambda(g)}{\Lambda}
 =-\frac{e^{-V/2}}{2}\,\frac{\alpha^2\int_{\mathbb R}F(v)\,dv}{4(2\pi)^4}
    \int_{S^2}d\Omega_n\int_{\mathbb R^3}d^3u\,|X_h(n,u)|^2.             \tag{9}
\]
The right hand side is strictly negative whenever \(h\) is nonzero. Indeed \(d_f\) is a smooth free wave with compact spatial support on bounded time intervals. The spatial Fourier transform of \(X_h(n,\cdot)\) is \(\widehat h(n\cdot\ell,\ell)\). If the integral vanishes, continuity forces \(\widehat h\) to vanish on the spacelike region. Compact support of \(h\) then gives \(h=0\).

There exist smooth \(g_1,g_2\) with strictly separated time supports for which the combination
\[
 d_\Lambda(g_1+g_2)-d_\Lambda(g_1)-d_\Lambda(g_2)
\]
diverges linearly. In fact take two nearby points \(x_1,x_2\) in a region where \(d_f\) has fixed nonzero sign, separated along a null line. Such a region exists for any nonzero \(f\), since the time derivative at \(\tau\) is \(\pm f\). Choose nonnegative bumps positive at these points, with supports small enough to preserve sign and time separation. Their ray transforms have product positive on an open set of rays, and nonnegative everywhere. Polarize (9). A quadratic counterterm supported at \(x=y\), including derivatives of contact distributions, contributes exactly zero to this combination for every cutoff. A prescription that removes this divergence must modify the computation beyond such contact terms for this regulator.

## Proof

For the expansion use the real Gaussian noise representation of the double commutator at finite cutoff. Denote the regulated commutator function by \(d(x-y)=-i[\phi(x),\phi(y)]\) and use the corresponding regulated \(d_f,A,h\) temporarily. With the free evolution absorbed into \(A\), the Heisenberg field through the required order is
\[
 A'=A+\lambda L+\lambda^2 R,\qquad
 L=-\alpha\int h(x)\xi(x)\phi(x)\,d^4x,\qquad
 R=\alpha^2\int_{x^0>y^0} h(x)g(y)\xi(x)\xi(y)d(y-x)\phi(y)\,d^4x\,d^4y .
\]
These identities follow by applying \(i[Q(x),\,\cdot\,]\) once and then \(i[Q(y),\,\cdot\,]\) at the earlier time. For each noise realization all three expressions are linear fields. The vacuum characteristic function for a centered linear field \(B\) is \(\exp[-\langle B^2\rangle_0/2]\). Thus
\[
 d_\Lambda(g)=e^{-\langle A^2\rangle_0/2}
 \left[-\tfrac12\mathbb E\langle L^2\rangle_0
       -\tfrac12\mathbb E\langle\{A,R\}\rangle_0
       +\tfrac18\mathbb E\big(\langle\{A,L\}\rangle_0^2\big)\right].       \tag{10}
\]
All identities here are coefficient identities. They can equivalently be obtained by applying the two commutators to the power series for the Weyl observable at finite cutoff. In the homogeneous case the coefficients are interpreted through the spatial Fourier integrals below, or by first taking a periodic box and then its infinite-volume limit at fixed cutoff.

Set \(c_f(x)=\langle\{A,\phi(x)\}\rangle_0\). The spatial Fourier transforms of \(d_f,c_f\) on the time interval in question are Schwartz functions times \(1_{|q|\le\Lambda}\), with bounds \(C_N(1+|q|)^{-N}\) uniform in time and cutoff, by the free-field formula and \(m>0\). The transforms for \(g d_f,g c_f\) retain these bounds by convolution or scalar multiplication. All converge pointwise to their cutoff-free versions. The last term in (10) is bounded, since it pairs the noise with the test \(h c_f\) twice and
\[
 \int_{\mathbb R}F(\omega^2-K^2)\,d\omega\le C/(1+K),\qquad K\ge0.        \tag{11}
\]
For large \(K\) this estimate follows by the split in the proof of (4), and for bounded \(K\) it follows from Gaussian decay in \(\omega^2\).

For the first term of (10) we have
\[
 \mathbb E\langle L^2\rangle_0 =
 \alpha^2\int_{|q|\le\Lambda} d^3q\, w_q^2
       \int d\mu_\Lambda(k)\,|\widehat h(E_q-k^0,q-\mathbf k)|^2 .
\]
At \(q=rn\) change variables to \(\ell=q-\mathbf k\) and \(v=(k^0)^2-|rn-\ell|^2\). For fixed \(\ell,n,v\), as \(r\to\infty,\ \Lambda\ge r\), the bath cutoffs include both roots. The positive root leaves \(E_q-k^0\to n\cdot\ell\). The negative root gives zero in the limit by the Riemann–Lebesgue lemma. For this last assertion the spatial Fourier transforms of \(h\) converge in time \(L^1\) for every \(\ell\), by the preceding uniform bounds. The radial factor \(r^2 w_q^2/(2|k^0|)\) tends to \(1/[4(2\pi)^3]\). The split at \(v=-|rn-\ell|^2/2\) used in (4) justifies convergence in \(v\) for each fixed \(\ell,n\). For domination in \(\ell,n\), use (11) and
\(r/(1+|rn-\ell|)\le1+|\ell|\)
against the rapid spatial bounds. Therefore the full radial integrand tends to
\[
 \frac{\alpha^2\int F(v)\,dv}{4(2\pi)^7}
       \int d\Omega_n\,d^3\ell\ |\widehat h(n\cdot\ell,\ell)|^2 .
\]
The limit holds along every sequence \(r\to\infty,\ \Lambda\ge r\), so averaging over \(0<r<\Lambda\) gives the same limit. Spatial Parseval supplies \((2\pi)^3\) and the ray norm in (9).

For the middle term of (10), the commutator \(d(y-x)\) gives a factor \(2\sin(E_q(t-t'))\) with spatial phase \(e^{iq\cdot(\mathbf x-\mathbf y)}\) and measure \(d^3q\,w_q^2\), for \(t=x^0>y^0=t'\). Evenness of the spectral density in each of the temporal and spatial frequencies allows the noise factor to be written with the opposite spatial phase and \(\cos(k^0(t-t'))\). The remaining spatial integrations give
\[
 Z_\Lambda(t,t',\ell)=
  \left(\int h(t,\mathbf x)e^{i\ell\cdot\mathbf x}\,d^3x\right)
  \left(\int g(t',\mathbf y)c_f(t',\mathbf y)e^{-i\ell\cdot\mathbf y}\,d^3y\right).
\]
This factor is independent of \(n\), has rapid bounds in \(\ell\), and converges in \(L^1(t,t')\) on the bounded time triangle for each \(\ell\). With \(a=t-t'\) the two oscillating factors have product
\[
 \tfrac12\left[\sin((E_q+|k^0|)a)+\sin((E_q-|k^0|)a)\right].
\]
For fixed \(\ell,n,v\) the first term integrates to zero in the limit by Riemann–Lebesgue, and the second tends to \(\sin((n\cdot\ell)a)\). This is odd in \(n\) and integrates to zero. The identical bounds from (11) justify the angular integration and the limits. Consequently the middle term is \(o(\Lambda)\). Substitution into (10) proves (9).

This supplement establishes cutoff behavior and the failure of purely contact subtractions for the displayed scheme. The bounded-projection contradiction in Section 1 of the main proof is independent of the cutoff scheme whenever the individual transitions are matched.
