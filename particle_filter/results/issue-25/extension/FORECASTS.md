# Forecast stability and downstream performance

[Counts at fixed K](budget/) · [Budget audit](budget-audit.json) · [Paired counts and draws](forecast/) · [Joined evidence](analysis/joined.json) · [Scores, calibration and uncertainty](analysis/summary.json)

## Fixed posterior check

For each slot, use the same weighted D2 posterior at 2,048 particles (numerical repeat zero). Four independent batches per K share the future draws between the two variants. Take the sample variance across four risk estimates within a history, then the square root of mean variance across histories. The pooled limit is .030 for each of the three outputs, for both variants at both K. The final column estimates the additive finite-K contribution to signed MSE. No correction was applied to the reported scores.

| Variant | K | Hold RMS | Promote RMS | Increment RMS | Increment variance |
|---|---:|---:|---:|---:|---:|
| Full | 256 | .024006 | **.029987** | .028766 | .00082747 |
| Work ablation | 256 | .024354 | .029515 | .028556 | .00081543 |
| Full | 512 | .017196 | .020462 | .019831 | .00039327 |
| Work ablation | 512 | .017136 | .020581 | .019891 | .00039564 |

The largest unrounded estimate was .0299868124, just .00001319 below the threshold. **The rule selects K = 256.** Four batches give limited precision near the boundary. Individual conditions are descriptive under the original forecast rule. For example, at K = 256, full Promote reached .03057 in A and .03199 in C, full Hold reached .03050 in B and the full signed increment reached .03119 in C. The ablation also had individual exceedances. All condition-specific estimates are in the audit. The particle-count rule separately required every condition to pass.

![Pooled numerical variation and paired forecast contrasts](figures/forecasts.png)

## Main comparison

All methods use the same 36 #17 histories and original matched outcomes. Each action score compares the predicted probability with its observed binary breach. The signed error compares predicted Promote minus Hold risk with observed Promote minus Hold breach. Lower scores are better. The workload ablation replaces the sampled history-specific work with a fold-training draw given the sampled regime. The matched future law, observation contract, reconstruction, 25% Hold, 60% Promote, 120 s horizon and deadline-based endpoint remain unchanged.

| Predictor | Hold Brier | Promote Brier | Signed increment MSE |
|---|---:|---:|---:|
| Prior | .24324 | .20060 | .21145 |
| Oldest pending age | .19236 | .19197 | .19956 |
| Snapshot | .18130 | .19274 | .19571 |
| Temporal | **.14272** | **.17788** | .19106 |
| D0 work ablation | .15871 | .18583 | .19492 |
| D0 full | .15856 | .18518 | .19396 |
| D2 work ablation | .15128 | .18402 | .19156 |
| D2 full | .15076 | .18315 | **.19024** |

D2 had the smallest point estimate for incremental risk. Temporal regression retained the lowest action-specific scores. D2 changed the delay law, scaling and particle budget together. The comparison estimates the effect of the resulting pipeline.

| Increment MSE difference | Estimate | Paired 95% interval |
|---|---:|---:|
| Temporal − D2 full, primary | +.000814 | [−.011899, +.014393] |
| D2 ablated − D2 full | +.001313 | [+.000519, +.002093] |
| D0 full − D2 full | +.003715 | [−.002349, +.009602] |
| Temporal − D0 full | −.002901 | [−.017495, +.011815] |
| D0 ablated − D0 full | +.000962 | [+.000197, +.001755] |

Positive values favour the second method. Each interval uses the same 10,000 whole-history resamples stratified within A/B/C with the independent analysis seed 57012504. The original #17 D0 estimates are unchanged. Its [original intervals and separate stream audit](../../issue-17/README.md) remain historical evidence. Each stratum has 12 histories and the paired gains have positive estimated sampling variance. No runs were excluded. No reconstruction fell back. The primary half-width of .013146 exceeds the observed improvement by a factor of about 16. Neither superiority nor equivalence follows from that interval. The sample was used throughout development, so the intervals describe variation conditional on fixed fits, predictions and this design. They omit model selection and simulation noise.

## By assigned condition

Each cell lists Hold Brier / Promote Brier / signed increment MSE.

| Predictor | A · Reference | B · Elevated demand | C · Slow publishing |
|---|---:|---:|---:|
| Prior | .20937 / .25458 / .22284 | .36503 / .09207 / .09050 | .15533 / .25516 / .32102 |
| Oldest pending age | .24774 / .27304 / .22729 | .27980 / .06241 / .07805 | .04953 / .24046 / .29333 |
| Snapshot | .25427 / .27662 / .22909 | .24661 / .05535 / .06857 | .04301 / .24626 / .28946 |
| Temporal | .22268 / .25249 / .23329 | .16703 / .03385 / .05080 | .03844 / .24729 / .28909 |
| D0 work ablation | .20002 / .24260 / .21546 | .25061 / .06316 / .06605 | .02549 / .25174 / .30326 |
| D0 full | .19983 / .24267 / .21454 | .25045 / .06279 / .06641 | .02539 / .25009 / .30093 |
| D2 work ablation | .20207 / .24281 / .21183 | .22626 / .05751 / .05959 | .02549 / .25174 / .30326 |
| D2 full | .20201 / .24311 / .21129 | .22472 / .05726 / .05898 | .02556 / .24907 / .30046 |

Temporal minus D2 signed loss was +.02200 in A, −.00819 in B and −.01137 in C. D0 minus D2 was +.00325, +.00742 and +.00047 respectively. The improvement over D0 in B coexists with materially worse Hold risk prediction than temporal regression.

D2 averaged .301 Hold and .619 Promote against observed frequencies .417 and .722. Temporal averaged .379 and .687. Among 19 histories at or below the training-fold pending median, D2 Hold averaged .340 against .526 observed. Above it, D2 averaged .258 against .294 in 17 histories. All fixed deciles for both actions, methods, assigned conditions and backlog groups are in the score file. Sparse bins limit calibration conclusions.

## Forecast randomness and particle sensitivity

The four additional batches use a separate fixed numerical posterior per history at the selected count for each model. The 36 independent units are unchanged. Dispersion within a column reflects forecast draws. The comparison with the main run also changes the posterior draw.

| Batch | Temporal − D2 | D2 ablated − full | Temporal − D0 | D0 ablated − full |
|---|---:|---:|---:|---:|
| 0 | +.000156 | +.000657 | −.000825 | −.000064 |
| 1 | −.003935 | +.001133 | −.004282 | −.000203 |
| 2 | +.001506 | −.000075 | +.000719 | +.000199 |
| 3 | −.007712 | +.000110 | −.009209 | −.001230 |
| SD | .004177 | .000548 | .004402 | .000626 |

The temporal contrast changed sign in two batches. The main ablation interval favours history-specific work conditional on the frozen predictions. One of four additional D2 batches had the opposite sign. The small advantage is sensitive to simulation draws.

For each numerical repeat, couple full-filter forecasts across 2,048 and 4,096 particles at K = 256. The table gives larger minus smaller signed MSE. SD is across four repeat means. The final row averages products of the two batches' errors at each N before differencing, removing conditional forecast variance in expectation.

| Calculation | Pooled | SD | A | B | C |
|---|---:|---:|---:|---:|---:|
| First batch | −.000272 | .000575 | −.000555 | +.000029 | −.000289 |
| Second batch | +.000076 | .000632 | +.000034 | +.000365 | −.000172 |
| Cross-product | −.000111 | .000404 | −.000304 | +.000263 | −.000292 |

The pooled cross-product of paired risk changes estimates a mean squared change of .00001865 for the increment. The audit retains negative estimates for some action components. The two ordinary loss changes differed in sign. None of these downstream scores entered model selection.
