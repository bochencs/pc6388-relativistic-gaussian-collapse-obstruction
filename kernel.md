# What a quantum bath can match

Companion to [the finite-time obstruction](PROOF.md), PC-006388.

A bath spectrum argument restricted to the Poincaré vacuum does not settle the question about controlled limits of general initial states. In fact a sequence of ordinary free quantum fields gives the required covariance on all compact spacetime tests. The mean commutator tends to zero. We construct this sequence explicitly to distinguish the covariance problem from convergence of reduced density matrices.

## 1. Approximate a positive even spectrum

Use units with a fixed momentum scale. Truncate the positive even measure
\(d\mu(k)=(2\pi)^{-4}\exp[-(k^2)^2/\beta^4]\,d^4k\)
to the Euclidean coordinate box \([-n,n]^4\). Partition into cells of diameter at most \(n^{-6}\), grouping antipodal pairs. Put the combined mass \(a_j^2\) of each pair at a representative momentum \(k_j\) and its opposite in equal shares. Choose representatives with \(k_j^0\ge0\) away from the null cone. Thus
\[
 G_n(z)=\sum_j a_j^2\cos(k_j\cdot z)\ \longrightarrow\ G(z)
\]
in tempered distributions. Indeed the total truncated mass is \(O(n^4)\), so the quadrature error against a Schwartz function is \(O(n^{-2})\) times a derivative bound. Its tail integral tends to zero.

Each \(k_j=p_j+\sigma_j q_j\) with \(p_j,q_j\) future null and \(\sigma_j\in\{1,-1\}\). For \(k=(k^0,r e)\), \(r=|\mathbf k|\), use
\[
 p=\tfrac12(k^0+r)(1,e),\qquad
 q=\tfrac12|k^0-r|(1,-e),\qquad \sigma=\operatorname{sgn}(k^0-r).
\]
Take any unit \(e\) at \(r=0\). All component momenta are \(O(n)\).

## 2. Local quantum fields and Fock states

For each \(j\) use four independent free massless real scalars \(X_{1j},Y_{1j},X_{2j},Y_{2j}\). Define a local scalar bath operator and an interaction density by
\[
 B_n(x)=R_n^{-2}\sum_j a_j\big[X_{1j}(x)Y_{1j}(x)-\sigma_j X_{2j}(x)Y_{2j}(x)\big],
 \qquad \mathcal H_{\rm int}(x)=\lambda Q(x)B_n(x)
\]
with \(R_n=n^8\). The products between independent fields are their local Wick products. The interaction is used only for its second-order coefficients on smooth tests.

Start the bath independently of the system. For each \(j\) take two independent standard real Gaussians \(U,V\), independent between \(j\)'s. Use the Gaussian mixture of product coherent states with the following classical means, each multiplied by \(R_n\). Write \(P=p_j\cdot x\) and \(D=q_j\cdot x\).
\[
 X_1:\ U\cos P+V\sin P,\quad X_2:\ U\sin P-V\cos P,\quad
 Y_1:\ \cos D,\quad Y_2:\ \sin D.
\]
These are prescribed inside \(|t|+|\mathbf x|<n\). To obtain actual Fock states multiply both Cauchy data at \(t=0\) by a real smooth cutoff equal to one for \(|\mathbf x|\le n\) and zero for \(|\mathbf x|\ge2n\). The wave equation gives the specified solutions throughout the diamond by finite propagation speed. Smooth compact data have finite energy and finite one-particle norm, since the \(1/|\mathbf p|\) weight on the momentum datum is locally integrable in three spatial dimensions. Each \(n\) thus uses a normalized positive mixture with finite mean energy. No uniform energy bound or invariant initial state is claimed.

The conditional mean of the \(j\)-th term in the diamond is
\(a_j[U\cos(k_j\cdot x)+V\sin(k_j\cdot x)]\).
The bath mean vanishes after averaging. With \(W(z)\) the vacuum massless two-point function and \(z=x-y\), independence and the coherent shifts give exactly
\[
 \langle B_n(x)B_n(y)\rangle=G_n(z)
   +R_n^{-2}W(z)\sum_j a_j^2[2\cos(p_j\cdot z)+\cos(q_j\cdot z)]
   +2R_n^{-4}W(z)^2\sum_j a_j^2 .                                  \tag{K}
\]
Here \(W^2\) is the two-point distribution of a product of independent scalars. Its spectral measure is the convolution of two forward null measures. The measure of a radius-\(r\) ball is \(O(r^4)\), since both forward energies there are at most \(r\). Each translated single null measure in (K) pairs with a fixed Schwartz test with bound \(O((1+n)^2)\), by its ball growth and rapid test decay. Hence the corrections are \(O(n^6/R_n^2+n^4/R_n^4)\) on compact spacetime tests, which eventually lie inside the diamond. For tests in \(x,y\) one first integrates over the common translate at fixed \(z\).

The Wightman two-point function tends to \(G\). Its symmetric part has this limit and its antisymmetric part tends to zero. At finite \(n\) the fields retain their quantum fluctuations. The limit has an invariant two-point function although the engineered finite-energy states break the invariance. The state preparation explicitly supplies the mode weights.

## 3. Precisely which second-order statement follows

The symmetric part converges on smooth compactly supported test pairs. For the time-ordered cross term assume the entire system matrix element, including the switches at both vertices, is a smooth compactly supported test function in the open region \(x^0>y^0\). Under this hypothesis the corresponding second-order coefficient converges to that of (1). To see this, write the bath trace under the ordered Dyson integral for \(x^0>y^0\) as
\[
 -W_n(x,y)[Q(x),Q(y)\rho]-W_n(y,x)[\rho Q(y),Q(x)],
 \qquad W_n(x,y)=\langle B_n(x)B_n(y)\rangle .
\]
On such tests the two coefficients converge to the same \(G(x-y)\), giving the double commutator. For transition squares as in (2), the two time orderings together remove the time restriction. This gives convergence for each fixed smooth compactly supported projected amplitude.

Convergence in distributions alone does not allow multiplication by arbitrary singular time-ordered field products or passage to the sum of all output transitions. Time separation alone does not ensure smoothness, since the vertices may be null separated. See [the local observable test](local_observable.md). If the full limiting density equation is demanded, its individual transitions already give the contradiction (5). The construction establishes the covariance limit. It does not define a continuum interacting dynamics or claim convergence of such a dynamics. It prevents mistaking an obstruction for a Lorentz-invariant vacuum bath for a general spectral prohibition on matching the noise kernel.
