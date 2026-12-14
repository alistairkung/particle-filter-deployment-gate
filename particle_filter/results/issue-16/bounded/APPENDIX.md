# Appendix · Corrected observation likelihood

Each condition contributes 12 histories with four filter seeds each. Pooling weights all 36 histories equally. The paired test requires every probability RMS ≤ 0.030 and work RMS ≤ 10 ms in each condition. Decisions use unrounded values. The seed table gives the square root of the mean within-history sample variance.

[Findings and decisions](README.md) · [Unrounded results](summary.json)

## RMS change between paired populations

| Particles | Condition | P(A) | P(B) | P(C) | Mean work (ms) |
|---:|---|---:|---:|---:|---:|
| 128 → 256 | A | 0.0086 | 0.0086 | 0 | 3.36 |
| 128 → 256 | B | 0.0735 | 0.0735 | 0 | 9.04 |
| 128 → 256 | C | <0.0001 | 0.4330 | 0.4330 | 15.73 |
| 128 → 256 | pooled | 0.0427 | 0.2536 | 0.2500 | 10.65 |
| 256 → 512 | A | 0.0049 | 0.0049 | 0 | 2.33 |
| 256 → 512 | B | 0.0507 | 0.0507 | 0 | 8.86 |
| 256 → 512 | C | <0.0001 | 0.2041 | 0.2041 | 6.69 |
| 256 → 512 | pooled | 0.0294 | 0.1215 | 0.1179 | 6.55 |
| 512 → 1,024 | A | 0.0023 | 0.0023 | 0 | 1.55 |
| 512 → 1,024 | B | 0.0416 | 0.0416 | 0 | 8.83 |
| 512 → 1,024 | C | <0.0001 | <0.0001 | <0.0001 | 1.91 |
| 512 → 1,024 | pooled | 0.0240 | 0.0240 | <0.0001 | 5.29 |
| 1,024 → 2,048 | A | 0.0026 | 0.0026 | 0 | 1.28 |
| 1,024 → 2,048 | B | 0.0276 | 0.0276 | 0 | 5.33 |
| 1,024 → 2,048 | C | <0.0001 | <0.0001 | <0.0001 | 1.65 |
| 1,024 → 2,048 | pooled | 0.0160 | 0.0160 | <0.0001 | 3.31 |

## RMS seed standard deviation at fixed population

| Particles | Condition | P(A) | P(B) | P(C) | Mean work (ms) |
|---:|---|---:|---:|---:|---:|
| 128 | A | 0.0109 | 0.0109 | 0 | 4.08 |
| 128 | B | 0.0837 | 0.0837 | 0 | 9.93 |
| 128 | C | <0.0001 | 0.3994 | 0.3994 | 15.05 |
| 128 | pooled | 0.0488 | 0.2357 | 0.2306 | 10.67 |
| 256 | A | 0.0055 | 0.0055 | 0 | 3.32 |
| 256 | B | 0.0520 | 0.0520 | 0 | 7.83 |
| 256 | C | <0.0001 | 0.2041 | 0.2041 | 7.22 |
| 256 | pooled | 0.0302 | 0.1217 | 0.1179 | 6.44 |
| 512 | A | 0.0038 | 0.0038 | 0 | 2.21 |
| 512 | B | 0.0476 | 0.0476 | 0 | 5.92 |
| 512 | C | <0.0001 | <0.0001 | <0.0001 | 2.66 |
| 512 | pooled | 0.0276 | 0.0276 | <0.0001 | 3.96 |
| 1,024 | A | 0.0027 | 0.0027 | 0 | 1.63 |
| 1,024 | B | 0.0358 | 0.0358 | 0 | 6.25 |
| 1,024 | C | <0.0001 | <0.0001 | <0.0001 | 2.27 |
| 1,024 | pooled | 0.0207 | 0.0207 | <0.0001 | 3.95 |
| 2,048 | A | 0.0013 | 0.0013 | 0 | 1.03 |
| 2,048 | B | 0.0226 | 0.0226 | 0 | 2.55 |
| 2,048 | C | <0.0001 | <0.0001 | <0.0001 | 1.75 |
| 2,048 | pooled | 0.0130 | 0.0130 | <0.0001 | 1.88 |

## Filter cost

Each stage covers 144 runs on six workers. The 128–512 stages come from the verification replay. Worker RSS is the largest individual process high-water mark recorded during the stage. Processes can persist across stages.

| Particles | Wall time (s) | Peak worker RSS (MiB) |
|---:|---:|---:|
| 128 | 66.7 | 172.1 |
| 256 | 120.9 | 175.4 |
| 512 | 292.5 | 176.2 |
| 1,024 | 455.2 | 214.3 |
| 2,048 | 986.0 | 305.0 |
