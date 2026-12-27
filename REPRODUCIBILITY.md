# Reproduction from the repository root

The release contains the complete TeX file, with no external figures, bibliography file or local macros. Use pdfLaTeX with Latin Modern, AMS, microtype, booktabs, fancyhdr, xcolor and hyperref, plus Poppler and Bash. The archive ships no executable binaries.

~~~sh
sha256sum -c SHA256SUMS
work=$(mktemp -d)
sh checks/run.sh > "$work/results.txt"
diff -u check_output.txt "$work/results.txt"
bash build.sh
~~~

On macOS use shasum -a 256 -c SHA256SUMS for the first line. PDF timestamps, font bundles and line breaks can vary. Compare the extracted text with matching tool versions. The output of the exact checks should agree without a tolerance. Environment used for the release is in [environment.txt](environment.txt).

| Script | Coverage |
|---|---|
| sharp-exact.py | 100 rational covariance/lag cases, including repeated contact choices. Tests outward pairing, unit cross term and both time profiles. |
| bridge-exact.py | Nine weighted chains. Direct constrained minimization is compared with the marginal optimum and its correction. Includes two-state saturation. |
| distinct.py | Reuses the exact solver and tests six outputs/strides with two distinct nonconstant eigenvalues. A constant-square eigenfunction can still be a costly output. |
| window.py | 80 rational pairs strictly inside the test bands plus bilateral susceptibility controls. Checks representative limiting formulas. |

Only the four scripts in checks/ are current controls. The initial and final historical logs in trace/ are evidence, including failed assertions. Their original numerical programs are archived separately. No Wilson Monte Carlo, computer certification of limits or claim of formal verification is made.
