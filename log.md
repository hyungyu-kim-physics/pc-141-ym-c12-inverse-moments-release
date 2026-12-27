# Discovery record and its gaps

**Status.** This is a retrospective index updated for this release, not an original session export. The linked event excerpts retain the recorded timestamps. All dated rows below refer to 26 December 2026 in UTC. An entry records when a statement was logged. It does not establish the precise instant of discovery or priority.

## Surviving contemporaneous material

| Recorded time | Evidence | Reading guide |
|---|---|---|
| Before R15, exact origin unavailable | [R12 face estimate](trace/YM-C12-R12-Verification/YM-C12-R12-Technical-Note.tex), [R14 split calculation](trace/YMC12-R14/identities.md) | A face estimate and width-one work were already inputs. The original decision to study split scores is not documented in full. |
| 12:24:02–12:24:27 | [R15 main](trace/R15-main.events), [time role](trace/R15-time.events) | Input review, a bridge example and the 2k grid. No missing description has been filled in. |
| 12:26:00–12:28:26 | [time role](trace/R15-time.events) | Triangular null modification, finite-support Laplacian approximation, packet calculation and finite covariance controls. The entry marked completed predates a correction. |
| 12:29:17–12:29:51 | [initial line](trace/R15-initial.log), [final output](trace/R15-final.log), [time role](trace/R15-time.events) | The proposed sharp 2k constant for the **one-sided** sum failed. The record introduces the scalar maximum and the additional soft coordinate. |
| 12:44:06–12:46:20 | [R16 main](trace/R16-main.events), [endpoint role](trace/R16-canon.events) | Recheck of previous inputs, regression with two marginals, eigenfunction square and explicit rank-two lift. The early “tanh lower cost” shorthand is inaccurate. The reciprocal controls the envelope. The relaxed cost multiplier is coth. |
| 12:47:13–12:47:44 | [failed control](trace/R16-initial.log), [final output](trace/R16-final.log) | The bound in the test omitted 1 from the numerator 1+ρ². The formula used in the paper already contained it. A tiny negative two-state numerical difference is roundoff. |
| 12:58:27 | [R16 main](trace/R16-main.events) | Assembly of the earlier integrated research note. |
| RC1, no reliable per-step timestamp in these logs | [failure](trace/RC1-first.log), [output](trace/RC1-final.log) | The two-state control used the eigenfunction itself with an expectation derived for its centered square. The corrected residual is zero in the symmetric two-state chain. |
| RC2 | [Selected execution notes](trace/RC2-events.tsv), [exact output](check_output.txt) | Further reviews and direct corollaries. Recorded times are note-writing times. This file was frozen before final archive verification. |

The main event files are selected complete time/description pairs from the two original logs. The two specialist event files retain their original sequence, including two bare timestamps in R15. Traceback paths were shortened to basenames. Internal materials, incidental work on separate results, private identifiers and machine details were omitted.

## Retrospective interpretation

The historical failure concerns the one-sided sum only. Its optimal constant is Cₖ. The bilateral time susceptibility in RC2 has a different multiplier and sharp constant 2k. The low-energy band formula uses a continuous lower test at a strictly interior atom. The open dense strictness statement follows from the bounded correction map on each cylinder. These three deductions were articulated in RC2. None has been inserted into older records.

The discovery trail does not contain a complete set of prompts, searches, initial experiments, tool calls or outputs. It does not establish a complete grade A trajectory. Reproduction and source hashes cannot replace those records. No personal mathematical contribution is inferred from the request to verify. See [the contribution statement](CONTRIBUTIONS.md).

## File identity

The following hashes identify the actual research TeX versions and original RC1 package used for this comparison. They do not make the earlier private files part of this release. SHA256SUMS covers the current source, PDF and controls.

~~~
b7bbeb1c2cb47337df45e59227a72accbf2721db53cf0689e00efeafc4900e8c  YMC12-R15.tex
31168132e7d5d538a0d83ad7a5b1e0ab96046489de5b4809621277169d222892  YMC12-R16.tex
5488e19385c68588aacccb14619f19ea1b5dc6e8651c3d4ce296b08e7a92e9b3  YMC12-RC1.tex
8bac8f417da9d35bb72c85a6700b3a45c209ea45a212a096171f20ae4a013837  YMC12-RC1-Public.zip
c0ba180ced1ab1ba0dc150570b3bd3580da7a68915a6ca4cfb43b4d0af886705  YMC12-RC2.tex
~~~

## Editorial review, 27 December 2026

The manuscript was edited for scope, attribution and notation. The finite Python checks were replayed. Earlier filenames and run logs describe historical versions. This entry summarizes a later review and supplies no missing discovery events.
