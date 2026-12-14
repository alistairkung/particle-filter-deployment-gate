# Issue #16 · Authorised final state check

Recorded on 14 December 2026 before further filtering. The owner extended the [methods plan](../../../METHODS_PLAN.md#numerical-budget-and-reproducibility) beyond its previous 1,024 ceiling. The [original failed study](../README.md) and [failed first extension](../extension/README.md) at PR #19 revision 871dda58bbe244782a6eed99dbdd32407a9803f8 are historical evidence. The motivating B probability changes were .0735, .0507 and .0416.

## Fixed design and decision

1. Verify the retained 1,024 receipt and its link to the original [panel](../panel/convergence.json). Reuse those 1,024 cut states. Require identical study, model, physical and PR #18 validation hashes, refitted likelihood coefficients, public histories, five training inventories, root slots and numerical environment.
2. Use the same 36 held-out development histories (indices 0–11 in A, B and C), four repeats per history, master 5701012 and [saved filter seeds](../panel/seeds.json). Couple by slot and repeat through the original named streams. Keep the uniform cold start, 120 s half-life, twelve immediate readings, corrected PR #18 likelihood, original transition, systematic resampling below N/2 before the cut and weighted cut summaries.
3. Run 2,048 particles. For every probability component and mean unfinished DB work, take RMS over the 48 paired changes within each condition. Require all probabilities ≤ .030 and work ≤ .010 s in every condition. Report pooled component RMS over all 144 pairs separately. If this passes, stop and nominate 1,024 as the particle-state candidate.
4. Only if that check fails and time permits, run 4,096 and repeat against 2,048. If it passes nominate 2,048. Otherwise report failure within the tested budget. Retain incomplete stages as such. Stop at 4,096 in all cases. No forecasts, score-based selection, new seeds, model changes or protected access. No method lock.
5. Report RMS within-history sample SD over the four seeds per history at each count. Diagnose B with squared contributions by history, interval trajectories and support, resampling and ancestry checks. These descriptive checks do not replace the paired rule.

## Cost and cap

Use six workers with one numerical library thread each. The prior 1,024 filter stage took 455.2 s. Linear estimates are 910 and 1,821 s for the two possible stages, about 45.5 minutes combined. Exclude development setup from the owner's additional one-hour filtering allowance. Start the clock before worker startup, re-estimate the next stage at twice the preceding measured wall time and skip it if it cannot fit. Interrupt filtering before one hour with a shutdown margin. Keep completed evidence. Persist wall times, worker and parent peak RSS, and the reason for stopping.
