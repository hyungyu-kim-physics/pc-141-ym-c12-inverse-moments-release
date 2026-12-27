# Sharp Inverse Spectral Moments and Bridge Constraints for Wilson Transfer Operators

[Paper](submission/YMC12.pdf) · [Self-contained source](submission/YMC12.tex) · [Checks](REPRODUCIBILITY.md) · [Research record](log.md) · [Contributions](CONTRIBUTIONS.md)

Partial result for [Physics Commons PC-141](https://openrsi.foundation/openrsi-physics/commons/p/PC-000141/), [YM-C12](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C12/). Hyungyu Kim · Department of Physics, KAIST.

How much low-energy weight can a reflected strip insertion carry? The cost is the mean square of its reflection average, required to be centered conditional on both closed exteriors jointly. For each of SU(2) and SU(3), a unit-cost insertion of half-width $k$ has at most $\tanh(kd)$ spectral weight in $(a,d]$. For $0\le a<d\le2\operatorname{arsinh}(1)$ this supremum is exact across Wilson systems. It need not be attained in a fixed system.

## Review by claim

| Question | Where to look | What matters |
|---|---|---|
| Why does an ordinary path norm bound an inverse spectral moment? | §§2.1–2.3 | Conditional centering against the joint exterior including both endpoints. Sampling at stride 2k avoids short lags. |
| Is the result sharp for actual Wilson measures? | §§3.1–3.5 | Fixed-window Ward recursion, OS-null modifications, triangular weights and two separated frequencies. |
| Why does every higher inverse power fail uniformly? | §3.4 | Use continuous caps. Support and coupling vary. Divergence at one fixed coupling is not asserted. |
| What is the true minimum for a prescribed vector? | §§4.1–4.2 | The relaxed minimizer fixes both marginals. The bridge enforces the joint condition and gives a positive excess on an open dense subset of centered neutral outputs at fixed finite volume. |
| What follows for a gap strategy? | §§4.4, 5.1–5.2 | At squared weight η below d one needs kM ≥ η/d. Producing one vector cannot give a lower frame bound on a reducing sector. |

## Relation to earlier work

The sampled reversible variance multiplier already occurs in [Łatuszyński–Roberts](https://arxiv.org/abs/1102.2171). We derive the cost bound without geometric ergodicity. [#4594](https://github.com/OpenRSI-Foundation/physics-commons/issues/4594) and [#6489](https://github.com/OpenRSI-Foundation/physics-commons/issues/6489) are precedents for local curvature estimates. The results here concern the simultaneous realization of cost and spectral mass, and the extra constraint on endpoint lifts. The paper does not improve a plaquette exponent, establish vacuum simplicity or prove a physical-scale gap.

## Reproduction

Run the commands in [REPRODUCIBILITY.md](REPRODUCIBILITY.md). Exact arithmetic controls are separate from the analytic proof. The results are [recorded here](check_output.txt). [Discovery evidence](trace/README.md) is partial (complete=false). There is no official checking program for this problem.

A fixed plaquette under additional assumptions can have a finite inverse fourth moment, as in [#10063](https://github.com/OpenRSI-Foundation/physics-commons/issues/10063). Here the obstruction concerns a uniform ratio over the whole class. [#10078](https://github.com/OpenRSI-Foundation/physics-commons/issues/10078) studies spectral support at given momenta.

[References](REFERENCES.md) · [Reuse](REUSE.md)
