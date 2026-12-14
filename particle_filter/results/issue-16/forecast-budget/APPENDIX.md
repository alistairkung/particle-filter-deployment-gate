# Appendix · Forecast-pair stability

[Particle-state tables](../bounded/APPENDIX.md) · [Forecast findings](README.md) · [Unrounded estimates](summary.json)

## Fixed 1,024-particle posteriors

Entries give RMS within-history seed SD for hold / promote / signed increment. Each condition has 12 histories. Pooled estimates average the 36 sample variances before taking square roots. The .030 test applies to each pooled component. The last numerical column estimates the finite-K addition to signed MSE.

| K | Variant | A | B | C | Pooled | Added MSE | Test |
|---:|---|---:|---:|---:|---:|---:|---|
| 256 | Full | 0.02089 / 0.03291 / 0.02875 | 0.02703 / 0.01873 / 0.02705 | 0.01822 / 0.03134 / 0.03023 | 0.02235 / 0.02838 / 0.02871 | 0.0008242 | Pass |
| 256 | Regime-conditional work | 0.02115 / 0.03265 / 0.02906 | 0.02761 / 0.01960 / 0.02714 | 0.01837 / 0.03099 / 0.03002 | 0.02271 / 0.02835 / 0.02877 | 0.0008275 | Pass |
| 512 | Full | 0.01728 / 0.02231 / 0.02101 | 0.01955 / 0.01490 / 0.01740 | 0.01546 / 0.02143 / 0.01869 | 0.01751 / 0.01982 / 0.01909 | 0.0003645 | Pass |
| 512 | Regime-conditional work | 0.01714 / 0.02234 / 0.02109 | 0.01939 / 0.01496 / 0.01752 | 0.01576 / 0.02226 / 0.01957 | 0.01749 / 0.02015 / 0.01945 | 0.0003783 | Pass |

## Signed loss sensitivity to doubling N

Full forecast, 2,048 minus 1,024. Each repeat uses one filter seed per history, held fixed across two independent forecast batches. SD is the sample standard deviation of the four repeat means. The conditional estimate multiplies errors from the two batches at each N.

| Estimate | A | B | C | Pooled | SD | Repeat 0 | Repeat 1 | Repeat 2 | Repeat 3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Batch 1 | -0.000504 | -0.000182 | +0.000637 | -0.000016 | +0.001419 | +0.001815 | +0.000385 | -0.001267 | -0.000997 |
| Batch 2 | -0.001210 | -0.000020 | -0.001113 | -0.000781 | +0.001278 | +0.000058 | -0.000473 | -0.000043 | -0.002667 |
| Conditional | -0.000922 | -0.000029 | -0.000296 | -0.000416 | +0.000993 | +0.000679 | -0.000042 | -0.000629 | -0.001671 |

## Computational cost

All stages use six workers with 144 jobs each. Worker RSS is the maximum individual process high-water mark recorded in the stage. Workers persist across stages.

| Stage | Pairs | Wall (s) | Pairs/s | Peak worker RSS (MiB) |
|---|---:|---:|---:|---:|
| coupled-loss-1024 | 36,864 | 527.4 | 69.9 | 275.9 |
| coupled-loss-2048 | 36,864 | 485.1 | 76.0 | 275.9 |
| coupled-repeat-1024 | 36,864 | 461.0 | 80.0 | 275.9 |
| coupled-repeat-2048 | 36,864 | 472.5 | 78.0 | 275.9 |
| fixed-ablated-256 | 36,864 | 504.0 | 73.1 | 216.0 |
| fixed-ablated-512 | 73,728 | 1014.2 | 72.7 | 216.0 |
| fixed-full-256 | 36,864 | 560.5 | 65.8 | 216.0 |
| fixed-full-512 | 73,728 | 998.5 | 73.8 | 216.0 |
| particles-1024 | — | 433.9 | — | 216.0 |
| particles-2048 | — | 911.1 | — | 275.9 |
