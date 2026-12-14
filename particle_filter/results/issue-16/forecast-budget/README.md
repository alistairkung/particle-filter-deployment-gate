# Issue #16 · Forecast-pair numerical budget

**PASS on the development panel.** Use 256 matched pairs per forecast with 1,024 particles for the development comparison. Both variants met the pooled .030 RMS seed-error tolerance for all three outputs at 256 and 512 pairs. We stopped at the first qualifying pair. This gives the smallest passing setting tested under the revised schedule. We did not establish whether 128 could pass.

[Pre-run protocol](PLAN.md) · [Appendix](APPENDIX.md) · [Receipt](panel/convergence.json) · [Reproduce](REPRODUCE.md) · [Section 6](../SECTION_6.md)

## Forecast error at fixed particle populations

For each of the same 36 development histories, we fixed the weighted posterior at filter repeat zero. We used the corrected PR #18 likelihood fitted on the other four folds. For each K, four independent forecast batches resampled posterior draws, reconstructed queues and generated fresh matched futures. Full and ablated forecasts shared seeds. The ablation replaced work with a training draw conditional on the inferred regime. Each future contributes to one of four paired breach counts. We calculated the signed increment within each batch to preserve the covariance between actions.

| Pairs | Work source | Hold | Promote | Signed increment | Added signed MSE |
|---:|---|---:|---:|---:|---:|
| 256 | Full | .02235 | .02838 | .02871 | .0008242 |
| 256 | Regime-conditional | .02271 | .02835 | .02877 | .0008275 |
| 512 | Full | .01751 | .01982 | .01909 | .0003645 |
| 512 | Regime-conditional | .01749 | .02015 | .01945 | .0003783 |

![Pooled forecast seed variation against the .030 limit at 256 and 512 pairs](convergence.png)

Entries are square roots of the mean within-history sample variance across batches. Conditional on the fixed populations, the signed variance estimates the addition from finite K to expected signed squared error. It does not measure uncertainty in a score difference between matched variants. No correction was applied to the scores.

The largest pooled estimate passed by only .00123. At 256 pairs both variants had promote variation above .030 in A and C, and signed variation of .03023 and .03002 in C. All descriptive condition estimates were below .030 at 512. With only four batches and 12 histories per condition the observed threshold crossing is uncertain. The test is pooled by design.

The [earlier K = 64 failure](../README.md#forecast-implications) used 256 particles. It motivated the revised starting point and remains separate. Neither that comparison nor this agreement between seeds resolves residual sequential calibration errors.

## How much did the particle count change the forecasts?

After choosing K, we used the four filter repeats per history at each population size. Two independent batches of 256 full forecast pairs shared draws across particle counts within batch. In each repeat we averaged signed-risk squared loss over the same 36 development outcomes. The table reports the larger population's loss minus the smaller population's loss and the sample SD over four repeat means.

| Estimate | Mean change | Repeat SD |
|---|---:|---:|
| Batch 1 | −.000016 | .001419 |
| Batch 2 | −.000781 | .001278 |
| Estimated change in conditional loss | −.000416 | .000993 |

Both observed loss changes were small beside the repeat dispersion. Individual repeats changed sign. These results give little evidence of a reliable gain from using 2,048 particles on these histories. They cannot establish equivalence.

For the conditional estimate, multiply the two batches' signed prediction errors at each N before taking the difference. Conditional independence removes the forecast noise contribution in expectation. Likewise, the mean product of independent paired forecast changes estimates the squared change of the conditional forecast means. The corresponding pooled RMS estimates were .01399 for hold, .01005 for promote and .00312 for the signed increment. Raw signed changes were .01318 and .01629 RMS. Two batches give limited precision, particularly after taking a square root. The [summary](summary.json) retains signed products and the [appendix](APPENDIX.md) gives repeat and condition estimates.

## Cost and scope

The run took 6,453.5 s (107.6 min), including 85.0 s setup and 433.9 and 911.1 s of filtering. The 368,640 matched forecast pairs took 5,023.1 s (73.4 pairs/s across six workers). Parent peak RSS was 305.8 MiB. The largest individual worker peak was 275.9 MiB. These process peaks cannot be added to infer simultaneous memory. No reconstruction fallbacks were recorded in the forecast counts. The replayed cut states and all 12 updates per run matched PR #19.

No comparative score entered budget selection. The state and forecast checks answer separate numerical questions. **Method lock remains withheld.** The PR #18 validation status is still `investigate`. Issue #17 may use these development budgets. Protected access remains closed.
