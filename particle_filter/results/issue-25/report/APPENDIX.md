# Publication delay · Known-state appendix

All 14,400 held-out readings enter once. Bands in seconds are 0 = 0, 1 = 0–.025, 2 = .025–.1, 3 = .1–.5, 4 = .5–2, 5 = 2–5, 6 = 5–10, 7 = 10–20, 8 = >20. Band 0 is a singleton. Other finite bands exclude the left edge and include the right.

## Conditional calibration

For each represented age band, compare observed delay-band proportions with the mean predicted vector. Total variation is half the sum of absolute differences, shown in percentage points. These pooled descriptive errors differ from the repeated fold triggers. Small cells are noisy. The JSON contains every signed difference.

| Regime | Age band | Readings | D0 | D1 | D2 |
|---|---:|---:|---:|---:|---:|
| A | 0 | 3289 | 3.65 | 2.85 | 1.39 |
| A | 1 | 1332 | 2.21 | 2.68 | 1.45 |
| A | 2 | 1697 | 3.35 | 3.25 | 0.79 |
| A | 3 | 2418 | 2.58 | 1.76 | 0.78 |
| A | 4 | 845 | 9.63 | 11.14 | 7.44 |
| A | 5 | 19 | 51.93 | 54.59 | 15.46 |
| B | 0 | 533 | 2.06 | 6.67 | 4.52 |
| B | 1 | 236 | 7.90 | 5.59 | 2.77 |
| B | 2 | 294 | 9.16 | 8.58 | 2.53 |
| B | 3 | 648 | 7.08 | 8.45 | 2.01 |
| B | 4 | 589 | 11.82 | 9.33 | 5.14 |
| B | 5 | 97 | 45.64 | 41.79 | 23.13 |
| B | 6 | 3 | 94.99 | 94.33 | 34.00 |
| C | 5 | 395 | 8.67 | 8.64 | 0.22 |
| C | 6 | 460 | 1.99 | 1.99 | 0.79 |
| C | 7 | 1171 | 0.29 | 0.26 | 0.14 |
| C | 8 | 374 | 0.49 | 0.44 | 0.34 |

## Training support per fold

Cells show ranges over five training complements. A history can contribute to multiple bands. Zero means absent, with only feasible uniform smoothing available to an unrepresented band in D2.

| Regime | Delay band | Observations | Histories |
|---|---:|---:|---:|
| A | 0 | 0–0 | 0–0 |
| A | 1 | 631–665 | 465–473 |
| A | 2 | 4650–4671 | 953–957 |
| A | 3 | 2104–2156 | 851–859 |
| A | 4 | 214–244 | 186–202 |
| A | 5 | 2–8 | 2–8 |
| A | 6 | 0–0 | 0–0 |
| A | 7 | 0–0 | 0–0 |
| A | 8 | 0–0 | 0–0 |
| B | 0 | 0–0 | 0–0 |
| B | 1 | 26–36 | 23–33 |
| B | 2 | 590–608 | 275–278 |
| B | 3 | 867–890 | 306–309 |
| B | 4 | 346–371 | 220–229 |
| B | 5 | 50–62 | 37–46 |
| B | 6 | 0–1 | 0–1 |
| B | 7 | 0–0 | 0–0 |
| B | 8 | 0–0 | 0–0 |
| C | 0 | 0–0 | 0–0 |
| C | 1 | 0–0 | 0–0 |
| C | 2 | 0–0 | 0–0 |
| C | 3 | 0–0 | 0–0 |
| C | 4 | 192–198 | 192–198 |
| C | 5 | 192–201 | 186–196 |
| C | 6 | 544–546 | 320–320 |
| C | 7 | 895–904 | 320–320 |
| C | 8 | 81–92 | 81–92 |

## Standardised ordinal parameters

Ranges use training-fold scales. B and C offsets are relative to A in D0 and D1. D2 has no free offsets. Cutpoints are labelled by the represented band below the cut. The number of folds matters for incomplete support.

| Model | Term | Folds | Min | Max | SD |
|---|---|---:|---:|---:|---:|
| D0 joint | B offset | 5 | 1.4297 | 1.4717 | 0.0169 |
| D0 joint | C offset | 5 | 8.0995 | 8.3417 | 0.1036 |
| D0 joint | Start work | 5 | 0.3290 | 0.3451 | 0.0062 |
| D0 joint | End work | 5 | -0.0667 | -0.0390 | 0.0105 |
| D0 joint | Prior pending | 5 | 0.3347 | 0.3875 | 0.0224 |
| D0 joint | Staleness | 5 | -0.0000 | 0.0000 | 0.0000 |
| D0 joint | Unavailable | 5 | 0.0296 | 0.0626 | 0.0136 |
| D0 joint | Marks | 5 | 1.1967 | 1.2175 | 0.0093 |
| D0 joint | Pending | 5 | 0.9341 | 0.9866 | 0.0218 |
| D0 joint | Age band | 5 | 0.6655 | 0.6741 | 0.0032 |
| D0 joint | Cut after 1 | 5 | -2.9607 | -2.9079 | 0.0213 |
| D0 joint | Cut after 2 | 5 | 0.5567 | 0.5885 | 0.0129 |
| D0 joint | Cut after 3 | 5 | 3.2345 | 3.3375 | 0.0421 |
| D0 joint | Cut after 4 | 5 | 6.1365 | 6.2843 | 0.0632 |
| D0 joint | Cut after 5 | 5 | 7.3707 | 7.4988 | 0.0510 |
| D0 joint | Cut after 6 | 5 | 10.6973 | 10.8412 | 0.0647 |
| D0 joint | Cut after 7 | 5 | 13.0157 | 13.2258 | 0.0788 |
| D1 joint | B offset | 5 | 1.6226 | 1.6662 | 0.0157 |
| D1 joint | C offset | 5 | 8.1332 | 8.4035 | 0.1055 |
| D1 joint | Start work | 5 | 0.3267 | 0.3434 | 0.0065 |
| D1 joint | End work | 5 | -0.0725 | -0.0456 | 0.0102 |
| D1 joint | Prior pending | 5 | 0.3247 | 0.3769 | 0.0220 |
| D1 joint | Staleness | 5 | 0.0000 | 0.0000 | 0.0000 |
| D1 joint | Unavailable | 5 | 0.0288 | 0.0620 | 0.0137 |
| D1 joint | Marks | 5 | 1.2286 | 1.2534 | 0.0109 |
| D1 joint | Pending | 5 | 0.9066 | 0.9577 | 0.0204 |
| D1 joint | Age band | 5 | 0.6034 | 0.6149 | 0.0045 |
| D1 joint | B × pending | 5 | 0.3179 | 0.3361 | 0.0074 |
| D1 joint | B × age | 5 | 0.2844 | 0.3300 | 0.0192 |
| D1 joint | C × pending | 5 | 0.3763 | 0.4002 | 0.0100 |
| D1 joint | C × age | 5 | 0.0519 | 0.0579 | 0.0023 |
| D1 joint | Cut after 1 | 5 | -2.9026 | -2.8495 | 0.0230 |
| D1 joint | Cut after 2 | 5 | 0.6098 | 0.6458 | 0.0133 |
| D1 joint | Cut after 3 | 5 | 3.3070 | 3.4055 | 0.0419 |
| D1 joint | Cut after 4 | 5 | 6.2959 | 6.4296 | 0.0592 |
| D1 joint | Cut after 5 | 5 | 7.6314 | 7.7441 | 0.0444 |
| D1 joint | Cut after 6 | 5 | 11.2693 | 11.3987 | 0.0553 |
| D1 joint | Cut after 7 | 5 | 14.0881 | 14.2799 | 0.0913 |
| D2 A | Start work | 5 | 0.2899 | 0.3107 | 0.0080 |
| D2 A | End work | 5 | -0.0008 | 0.0173 | 0.0075 |
| D2 A | Prior pending | 5 | -0.1247 | -0.0861 | 0.0147 |
| D2 A | Staleness | 5 | 0.0000 | 0.0000 | 0.0000 |
| D2 A | Unavailable | 5 | 0.0090 | 0.0561 | 0.0199 |
| D2 A | Marks | 5 | 1.1332 | 1.1883 | 0.0201 |
| D2 A | Pending | 5 | 0.7722 | 0.8143 | 0.0172 |
| D2 A | Age band | 5 | 0.1048 | 0.1182 | 0.0065 |
| D2 A | Cut after 1 | 5 | -2.8153 | -2.7739 | 0.0187 |
| D2 A | Cut after 2 | 5 | 0.9506 | 0.9759 | 0.0103 |
| D2 A | Cut after 3 | 5 | 4.1361 | 4.2086 | 0.0342 |
| D2 A | Cut after 4 | 5 | 7.9336 | 9.5111 | 0.6280 |
| D2 B | Start work | 5 | 0.3774 | 0.4367 | 0.0216 |
| D2 B | End work | 5 | -0.1493 | -0.1008 | 0.0199 |
| D2 B | Prior pending | 5 | -0.0613 | -0.0222 | 0.0166 |
| D2 B | Staleness | 5 | -0.0000 | 0.0000 | 0.0000 |
| D2 B | Unavailable | 5 | -0.0000 | 0.0000 | 0.0000 |
| D2 B | Marks | 5 | 1.3216 | 1.3568 | 0.0132 |
| D2 B | Pending | 5 | 1.5220 | 1.6380 | 0.0483 |
| D2 B | Age band | 5 | 0.0904 | 0.1410 | 0.0197 |
| D2 B | Cut after 1 | 5 | -4.9935 | -4.6366 | 0.1330 |
| D2 B | Cut after 2 | 5 | -1.1342 | -1.0597 | 0.0294 |
| D2 B | Cut after 3 | 5 | 1.5324 | 1.6689 | 0.0527 |
| D2 B | Cut after 4 | 5 | 4.8832 | 5.2430 | 0.1550 |
| D2 B | Cut after 5 | 4 | 10.4728 | 12.1667 | 0.7963 |
| D2 C | Start work | 5 | 0.1439 | 0.1911 | 0.0214 |
| D2 C | End work | 5 | -0.1736 | -0.0754 | 0.0384 |
| D2 C | Prior pending | 5 | 1.3665 | 1.4517 | 0.0328 |
| D2 C | Staleness | 5 | 0.0000 | 0.0000 | 0.0000 |
| D2 C | Unavailable | 5 | 0.0000 | 0.0000 | 0.0000 |
| D2 C | Marks | 5 | -0.2388 | -0.1850 | 0.0204 |
| D2 C | Pending | 5 | 1.5665 | 1.7011 | 0.0531 |
| D2 C | Age band | 5 | 0.3950 | 0.4380 | 0.0174 |
| D2 C | Cut after 4 | 5 | -5.7701 | -5.5366 | 0.1015 |
| D2 C | Cut after 5 | 5 | -3.0742 | -2.9853 | 0.0364 |
| D2 C | Cut after 6 | 5 | 1.5991 | 1.6868 | 0.0325 |
| D2 C | Cut after 7 | 5 | 5.0354 | 5.3660 | 0.1377 |
