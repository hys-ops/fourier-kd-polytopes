# Finite resolution for the eight-position product test

Let \(\Gamma\) be any countable discrete group. Consider the eight-position probe on \(S_3\times\Gamma\) from *Finite subgroups and the recovery of multiplication from orbit uncertainty*, §6, with the \(S_3\) coordinate available. Write group elements for their left regular unitaries. Put \(a=(123)\), \(s=(12)\), \(\omega=\exp(2\pi i/3)\), \(t=1/4\), and
\[
 U=(1-\omega a)/(1-\omega^2),\qquad V=(1-\omega^2 a)/(1-\omega),\qquad
 L=U+tUsx+tVsy+t^2Vw .
\]
The candidate equality is \(w=yx\). For the normalized canonical trace \(\tau\), write \(p_b(T)=\tau(1_{(b,\infty)}(|T|))\). This is a finite-resolution spectral reading. The previous exact normalized uncertainty reading is \(p_0(L)\).

**Proposition.** If the prepared convolution operator \(\widetilde L\) satisfies \(\|\widetilde L-L\|<1/50\) in operator norm, then
\[
 p_{1/50}(\widetilde L)\le 2/3\quad(w=yx),\qquad
 p_{1/50}(\widetilde L)\ge 7/9\quad(w\ne yx).
\]
An absolute sum of coefficient errors less than \(1/50\) suffices, including extra coefficients at other positions.

**Proof.** Both scalar representation blocks of \(L\) are bounded below by \(1-2t-t^2=7/16\). The standard block factors as
\[
 \begin{pmatrix}1&0\\t y&1\end{pmatrix}
 \begin{pmatrix}1&0\\0&t^2(w-yx)\end{pmatrix}
 \begin{pmatrix}1&t x\\0&1\end{pmatrix}.
\]
The inverse norms of the triangular factors are at most \(1+t\). If the proposed product is true, \(L\) has rank density exactly \(2/3\). On its kernel, \(\widetilde L\) has norm less than \(1/50\), giving the first inequality.

If the product is false, \(D=w-yx\) has norm at most two and \(\tau_\Gamma(D^*D)=2\), since the nonidentity group element \((yx)^{-1}w\) has zero regular trace. Consequently the trace fraction \(\alpha\) on which \(|D|\ge1\) is at least \(1/3\), by \(2\le 1(1-\alpha)+4\alpha\). On the entire first coordinate and that part of the second coordinate, the diagonal factor is bounded below by \(t^2\). Pull that subspace back by the invertible right triangular factor. Its trace dimension is unchanged by polar decomposition, and the full standard block there is bounded below by \(t^2/(1+t)^2=1/25\). Each scalar representation has weight \(1/6\) and each standard coordinate has weight \(1/3\). Thus a subspace of trace dimension at least \(1/3+(1/3)(1+1/3)=7/9\) has lower bound \(1/25\). The perturbed operator is still bounded below there by \(1/25-\|\widetilde L-L\|>1/50\). The spectral subspace for \(|\widetilde L|\le1/50\) intersects this subspace trivially. The trace dimensions of two such subspaces sum to at most one, which gives the second inequality. The coefficient error statement follows from the triangle inequality for a sum of scalar multiples of unitaries.

**Conditional sampling bound.** Suppose an instrument returns independent threshold bits with success probability \(p_{1/50}(\widetilde L)\) in the normalized regular trace. Decide “false” when their average exceeds \(13/18\). Under either hypothesis the mean is at least \(1/18\) from the decision boundary. The one-sided Hoeffding inequality bounds the probability of a wrong decision by \(\exp(-N/162)\). In particular \(747\) bits suffice for a single specified candidate at error probability below \(1\%\). This bound assumes access to those bits and does not price their generation. [Hoeffding's inequality, Duke lecture notes, §6.9](https://www2.stat.duke.edu/courses/Fall17/sta711/lec/wk-06.pdf)

**Observation model still needed.** The next problem is to realize or estimate this threshold statistic from aggregate observations when trajectories and the multiplication table are hidden. Any claim of practical value must specify the accessible operations, account for generating a sample and compare to a direct composition test under the same access model. The proposition concerns one candidate in calibrated coordinates. Absolute recovery with unknown coordinates and preparation error is a separate problem.