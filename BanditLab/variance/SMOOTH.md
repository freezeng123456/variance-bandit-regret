# Caching the early levels when smoothness exceeds dimension

This note sharpens [the low-proxy cloud procedure](CLOUD.md) when \(p=m/\nu<1\). Here \(N<T\), \(u=\sqrt{V/N}>0\), \(R=T/N\), \(b=B N^{-1/p}\le a_J<2^\nu b\) and \(u/R<b\). Use the [iterated logarithm](ARMS.md) L. The target cost on this part of the search is
\[
 C_p\left\{ Nu+B(1+[L(T)-L(B/\sqrt V)]_+)\right\}.                       \tag{1}
\]
The issue is the first pull at each coarse pivot, which can cost order B if repeated in every band. Cache those fits across an initial range of bands. The other components can be left alone.

Write \(\theta=b/u\). Index the increasing tower boundaries by \(z_0=1\), \(z_1=\exp(C\sqrt{\max(1,\theta)})\) with sufficiently large fixed C, and \(z_{r+1}=\exp(\sqrt{z_r})\) thereafter. Only bands starting at \(z_r\le R\theta\) can be used. All calls in a band have \(v_t^2\le u b/z_r\). In two steps from any sufficiently large z the tower reaches at least \(\exp(z)\). Also \(L(z_1)\ge L(\theta)-C'\). Put
\[
        M=1+[L(T)-L(B/\sqrt V)]_+ .
\]
There are at most \(C_p(M+1+L(N))\) bands in total. Indeed \(L(R\theta)\le C+\max\{L(T),L(\theta)\}\) and
\[
               B/\sqrt V\asymp\theta N^{1/p-1/2}.
\]
In particular \(L(B/\sqrt V)\le C_p+\max\{L(\theta),L(N)\}\). After the initial band, the number of bands starting at \(z_r\ge N^{1/4}\) is at most \(C_p M\), since then both \(L(\theta)\) and \(L(N)\) are bounded by \(L(z_r)+C_p\). These bounds use \(L(x^c)=L(x)+O_c(1)\) on \(x\ge1\), immediate by comparison with an exponential.

If \(z_1\ge N^{1/4}\), apply the original algorithm, since there are only \(O_p(M)\) bands. Otherwise share the spatial fits with \(0\le j<j_0=\lfloor J/2\rfloor\) across all bands starting at \(z_r<N^{1/4}\). These bands include the initial one, and their largest upper tower boundary is at most \(\exp(N^{1/8})\) for sufficiently large N. Bounded exceptional N are covered by the band count without caching. The number of rounds in the whole shared portion is at most
\[
                           (2Nu/b)\exp(N^{1/8}),
\]
since their \(\delta_t=\max(u/R,v_t^2/u)\) exceeds or equals \(b\exp(-N^{1/8})\) and \(\sum_t\delta_t\le 2 Nu\).

## Implementation and precision

For these early spatial levels use a single tree, built lazily. It starts from the full list. A queue requesting a shared node uses its stored children and scores if available. If the fit is unfinished, use the request to take its next physical observation. The calls to each such node from different bands all encounter identical input lists, geometry, margin, and pivot order by induction from the root. Its children are constructed only once. After each pivot has received
\[
        1+\left\lfloor C_0 u b\, a_j^{-2}
             (N^{1/4}+1+\log(B/b))\right\rfloor
\]
shared observations, fit their averages by the usual polynomial rule. At deeper levels each band has its own queue and fresh fits, with the same shared per-arm precision state for the final index as before. Reading cached data is free of observation cost. In one round, process any necessary cached entries before choosing a physical query. A cached entry can be advanced only through finitely many spatial levels and occupied cells.

With probability at least \(1-C_p e^{-2 N^{1/4}}\), **all** the completed shared fits have errors within half the local margin. The samples used for each are predictable, their proxies are bounded by \(\sqrt{ub}\), and the fixed-count stopped exponential inequality applies on completion. Union bound over at most \(C_p\sqrt N\) such cells and a fixed number of pivots. Increase \(C_0\) and the margin if necessary. The total expected loss on shared-band rounds where this condition fails is \(O_p(Nu)\), using the preceding deterministic length bound, \(B/b=O_p(N^{1/p})\), and oscillation. No conditioning of the later martingale inequalities on this event is needed. On the good event the cached nodes preserve each near-optimal path used in the suppression argument and contribute zero excess on the marked path. All other bad events for the shared-band rounds can be bounded by the unconditional estimates for newly collected data in [the low-proxy procedure](CLOUD.md). In particular any path reaching the first uncached level has a predictable start, even if a different band built the cached ancestors. Other bands never consult these cached scores. Their common per-arm precision process still uses actual predictable pulls, so its unconditional bounds are unaffected.

## Cost

For high-index actions with gaps at the current scale, the shared first visits cost \(O_p(B)\) in total, by the geometric sum of \(B^p a_j^{1-p}\). The shared extra observations cost at most
\[
 C_p u\sum_{j<j_0}(B/a_j)^p(b/a_j)
              (N^{1/4}+1+\log(B/b))=O_p(Nu),
\]
using \(\sum_{j<j_0}(B/a_j)^p=O_p(\sqrt N)\). On the good shared event a shared node cannot overspend at a larger gap while having a high parent priority. Low-index decisions are charged by the original suppression argument, which depends only on the band of the consuming call. At the first uncached level the same argument applies to a high parent priority. Subsequent immediate-parent errors use the regular per-band estimates.

The remaining first-visit geometric sum per initial band from \(j_0\) onward is at most \(C_p B N^{-(1-p)/(2p)}\). After multiplication by the band count it is \(O_p(BM)\). The terminal charge \(Nb\) per band, even with a factor \(1+[L(R)-L(\theta)]_+\) in place of a band count, obeys the same bound since \(Nb\le C_p B N^{-(1-p)/p}\). A term \(N\Delta[1+[L(R)-L(\Delta/u)]_+]\) for \(\Delta\le b\) is at most a constant times the corresponding expression at b by the last comparison in [the finite-arm proof](ARMS.md). The \(O_p(M)\) later bands pay \(O_p(BM)\) for first visits directly. All proxy-dependent costs already sum to \(O_p(Nu+Nb)\) across the complete, unchanged tower. Together these bounds give (1).

