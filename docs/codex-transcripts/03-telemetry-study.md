# Specify outbox telemetry study

> \# AIMS5701 — Outbox Telemetry Sufficiency Study
>
> [$mattpocock-skills:grill-with-docs]([HOME]/.codex/plugins/cache/mattpocock/mattpocock-skills/1.3.2/skills/engineering/grill-with-docs/SKILL.md) \
> \
> \## Mission\
> \
> Prepare the existing particle-filter deployment-gate simulator for controlled experimentation by completing the three outstanding requirements identified in its independent scientific review.\
> \
> Follow our established \*\*Grill → Specification → Implementation\*\* workflow.\
> \
> Do not jump straight into coding.\
> \
> The objective is to determine whether \*\*outbox-only telemetry contains useful information about hidden database contention and the reliability consequences of promoting Java traffic\*\*.\
> \
> This is an experimental-readiness study, not the particle-filter experiment itself.\
> \
> \## Project context\
> \
> Repository:\
> \`[HOME]/projects/particle-filter-deployment-gate\`\
> \
> Feasibility implementation:\
> \`codex/feasibility-pilot\` at \`bb20ebe\`\
> \
> The frozen feasibility pilot demonstrated that promoting Java traffic from 25% to 60% can materially increase write-latency breach risk through shared-database contention.\
> \
> An independent scientific review issued a \*\*CONDITIONAL PASS\*\*.\
> \
> It found the underlying simulation mechanics scientifically defensible but identified three outstanding requirements:\
> \
> 1\. A time-causal observation interface without future-information leakage.\
> 2\. Fair hold/promote counterfactual comparisons from identical pre-decision histories.\
> 3\. Evidence that permitted telemetry contains useful information about hidden contention and prospective promotion risk.\
> \
> We have decided to investigate \*\*outbox-only telemetry\*\* as the primary sensor.\
> \
> The deployment gate and particle filter are our proposed solution. They are not part of the simulator and must not be implemented during this task.\
> \
> \## Research question\
> \
> \*\*Can outbox-derived observations, collected before a deployment decision, provide useful information about hidden database contention and the risk of increasing Java traffic from 25% to 60%?\*\*\
> \
> Distinguish three questions:\
> \
> \- Can outbox observations discriminate hidden operating conditions?\
> \- Can they predict future write-latency harm under promotion?\
> \- Does the temporal history improve prediction beyond simple current-value measurements?\
> \
> These are related but not interchangeable.\
> \
> Do not assume a positive answer.\
> \
> \---\
> \
> \# Phase 1 — GRILL\
> \
> Inspect the existing repository, frozen feasibility protocol, simulator implementation, results, tests and independent scientific review.\
> \
> Reconstruct the current architecture and identify what can be reused.\
> \
> Then conduct a focused technical and scientific grill with me.\
> \
> Challenge assumptions, expose trade-offs and recommend sensible defaults rather than asking open-ended questions.\
> \
> Resolve at least the following design areas.\
> \
> \### A. Sensor boundary\
> \
> Our primary experiment must use only telemetry derived from the outbox.\
> \
> Candidate measurements include:\
> \
> \- Oldest pending event age.\
> \- Pending row count.\
> \- Publication throughput.\
> \- Completed publication delay.\
> \
> Determine which measurements can realistically be collected, at what cadence, and when each becomes available.\
> \
> Distinguish an empty outbox from missing or delayed measurements.\
> \
> Account for dependence between observations rather than treating correlated metrics as independent evidence.\
> \
> No database queue length, true workload intensity, simulator regime labels, application write latency or future outcomes may enter the controller-visible observation history.\
> \
> These quantities may remain available privately to the evaluator.\
> \
> \### B. Hidden state\
> \
> Recommend a precise definition of the hidden physical state we are investigating.\
> \
> Distinguish:\
> \
> \- Background workload intensity.\
> \- Realised background database demand.\
> \- Unfinished database work.\
> \- Publisher condition.\
> \
> Explain which variables are potential inference targets and which are merely causal contributors or evaluation diagnostics.\
> \
> Do not conflate hidden-state estimation with prediction of future promotion harm.\
> \
> \### C. Experimental conditions\
> \
> Using the existing validated physical model, establish comparable operating histories representing:\
> \
> 1\. Healthy operation.\
> 2\. Established database contention.\
> 3\. Publisher-specific slowdown.\
> \
> Conditions must be active early enough to influence observations before the deployment decision.\
> \
> Preserve realistic stochastic variation and overlapping observations.\
> \
> Do not modify the environment simply to make classification easier.\
> \
> Retain unexpected post-decision workload changes as a separate robustness scenario, not as evidence that a controller should have predicted the future.\
> \
> \### D. Counterfactual evaluation\
> \
> At the decision point, fork identical histories into:\
> \
> \- Hold Java traffic at 25%.\
> \- Promote Java traffic to 60%.\
> \
> Both branches must share the same pre-decision physical state and external stochastic inputs.\
> \
> Determine the appropriate evaluation outcomes, including:\
> \
> \- Promotion followed by a breach.\
> \- Avoidable breach: promotion breaches while hold does not.\
> \- Breach under both actions.\
> \- Safe promotion opportunity.\
> \
> Clearly define the unit of statistical independence.\
> \
> \### E. Telemetry sufficiency\
> \
> Recommend minimal diagnostic predictors that can test whether outbox data carries useful information.\
> \
> At minimum, consider:\
> \
> \- A prior-only predictor.\
> \- A current-value outbox threshold or simple score.\
> \- A simple temporal-history predictor.\
> \
> Ensure fair access to information and comparable tuning budgets.\
> \
> Use appropriate held-out evaluation and proper probability scoring.\
> \
> Avoid overcomplicating this into an unrelated machine-learning project.\
> \
> \### F. Scope and stopping criteria\
> \
> Recommend:\
> \
> \- Observation cadence and warm-up duration.\
> \- Number of independent histories.\
> \- Whether multiple futures per prefix are justified.\
> \- Primary and secondary outcomes.\
> \- Uncertainty estimation.\
> \- Conditions for declaring the experimental environment ready.\
> \
> A negative telemetry-sufficiency result is acceptable.\
> \
> Do not introduce arbitrary success thresholds after observing results.\
> \
> \### Grill deliverable\
> \
> Summarise the resolved decisions, remaining uncertainties and recommended experiment design.\
> \
> Proceed to specification only after the consequential decisions have been resolved with me.\
> \
> \---\
> \
> \# Phase 2 — SPECIFICATION\
> \
> Write a complete implementation-ready specification.\
> \
> The specification must cover three workstreams.\
> \
> \## Workstream 1 — Time-causal outbox telemetry\
> \
> Implement an observation interface that exposes only information genuinely available at each observation timestamp.\
> \
> The evaluator must retain separate access to simulator ground truth.\
> \
> Specify:\
> \
> \- Observation schema.\
> \- Sampling cadence.\
> \- Availability timestamps.\
> \- Missing-value semantics.\
> \- Boundary conditions.\
> \- Leakage-prevention tests.\
> \
> A controller must never receive hidden simulation state or information from after its decision.\
> \
> \## Workstream 2 — Matched counterfactuals\
> \
> Specify the reusable experiment harness for generating identical pre-decision histories and paired hold/promote continuations.\
> \
> The same controller-visible history must be produced regardless of which future branch is executed.\
> \
> Include deterministic replay and explicit tests against future-information leakage.\
> \
> \## Workstream 3 — Telemetry sufficiency diagnostics\
> \
> Specify a bounded study assessing whether outbox-only observations discriminate hidden contention and predict promotion-related write-latency harm.\
> \
> The evaluation must distinguish:\
> \
> \- Hidden-state discrimination.\
> \- Prospective breach-risk prediction.\
> \- Incremental value of observation history.\
> \- Whether simpler predictors already capture the useful signal.\
> \
> Use held-out histories, honest uncertainty reporting and appropriate statistical metrics.\
> \
> Keep all branches and repeated futures belonging to one root history in the same data partition.\
> \
> \## Scientific constraints\
> \
> The specification must preserve:\
> \
> \- Existing FIFO database and publisher mechanics.\
> \- Frozen feasibility parameters and scientific results.\
> \- Independence between simulator, estimator and evaluator.\
> \- Identical observation access for future competing deployment gates.\
> \- Protected evaluation histories.\
> \- Negative and inconclusive results.\
> \
> Do not tune the workload to favour particle filtering.\
> \
> \## Specification review\
> \
> Before implementing:\
> \
> 1\. Conduct an independent scientific review using a separate agent.\
> 2\. Conduct an independent implementation and testability review.\
> 3\. Resolve blocking objections and incorporate justified corrections.\
> 4\. Present the final specification and the consequential decisions for my approval.\
> \
> \*\*Do not implement until the specification is approved.\*\*\
> \
> \---\
> \
> \# Phase 3 — IMPLEMENTATION\
> \
> Once approved, implement the specification using our established autonomous development workflow.\
> \
> Use independent implementation and review agents where appropriate.\
> \
> \### Engineering expectations\
> \
> \- Preserve existing frozen feasibility artefacts.\
> \- Keep the physical simulator separate from the observation and evaluation interfaces.\
> \- Write deterministic tests for telemetry causality and counterfactual replay.\
> \- Use reproducible random streams.\
> \- Make experiments executable from documented commands.\
> \- Retain machine-readable results and scientific manifests.\
> \- Produce concise, interpretable tables and plots.\
> \- Keep the implementation proportional to an MSc project.\
> \
> Do not build the particle filter or deployment decision policies.\
> \
> The simple diagnostic predictors belong to the telemetry-sufficiency study, not the eventual solution.\
> \
> \### Independent verification\
> \
> After implementation:\
> \
> \- Run all relevant automated tests.\
> \- Independently review the telemetry-leakage boundary.\
> \- Reconstruct the scientific conclusions from retained outputs.\
> \- Check that all competing predictors use permitted outbox information.\
> \- Confirm that the original feasibility results remain reproducible and unchanged.\
> \
> Preserve failed and inconclusive findings.\
> \
> \## Completion deliverable\
> \
> Produce a consolidated \*\*Experimental Readiness Report\*\* answering:\
> \
> 1\. Can the simulator provide legitimate outbox-only telemetry before a decision?\
> 2\. Can it fairly evaluate hold and promote from identical histories?\
> 3\. Does outbox telemetry contain measurable information about hidden contention and future promotion harm?\
> 4\. Does temporal history add useful information beyond simple measurements?\
> 5\. Is simulator v1 ready to be frozen for the particle-filter experiment?\
> \
> Conclude with one verdict:\
> \
> \- \*\*READY\*\* — The experimental environment is suitable for the planned particle-filter study.\
> \- \*\*READY WITH LIMITATIONS\*\* — The environment is valid, but important telemetry limitations constrain the research hypothesis.\
> \- \*\*NOT READY\*\* — Material experimental-validity problems remain.\
> \
> Explain the verdict without overstating what the results establish.\
> \
> \*\*The goal is an experiment-ready simulator with a validated outbox-only observation boundary—not a prematurely implemented particle filter.\*\*

<details><summary>4 previous messages</summary>

> I’ll use the requested grill-with-docs workflow, starting with the frozen protocol, simulator, tests, and review. I’ll use the grilling and domain-modeling skills to identify which decisions the repository already settles and bring the first consequential choice back to you.
>
> <details><summary>Explored a list, ran 3 commands</summary>
>
> - Ran `cat docs/agents/issue-tracker.md docs/agents/triage-labels.md docs/agents/domain.md`
>
> - Ran `cat [HOME]/.codex/plugins/cache/mattpocock/mattpocock-skills/1.3.2/skills/engineering/grill-with-docs/SKILL.md [HOME]/.codex/plugins/cache/mattpocock/mattpocock-skills/1.3.2/skills/productivity/grilling/SKILL.md [HOME]/.codex/plugins/cache/mattpocock/mattpocock-skills/1.3.2/skills/engineering/domain-modeling/SKILL.md`
>
> <details><summary>Explored a list</summary>
>
> - Listed files
>
> </details>
>
> - Ran `pwd && git status --short --branch && git branch -avv && git log -5 --oneline --decorate`
>
> </details>
>
> <details><summary>Explored 9 files, 6 searches, a list, ran 3 commands</summary>
>
> - Ran `cat feasibility_pilot/simulator/model.py feasibility_pilot/simulator/inputs.py`
>
> - Ran `cat feasibility_pilot/configs/pilot.toml feasibility_pilot/FEASIBILITY_REPORT.md`
>
> <details><summary>Explored 8 files, 4 searches, a list</summary>
>
> - Read `./feasibility_pilot/SPEC.md`
> - Listed files
> - Read `./feasibility_pilot/experiments/observations.py`
> - Read `./feasibility_pilot/experiments/runner.py`
> - Searched for `^def test|^ *def test|^class ` in `tests`
> - Read `./README.md`
> - Searched for `CONDITIONAL PASS|conditional pass|scientific review|independent`
> - Read `./feasibility_pilot/results/frozen/summary/independent-audit.json`
> - Read `./feasibility_pilot/tests/test_physics.py`
> - Read `./feasibility_pilot/experiments/validation.py`
> - Searched for `def |fork|digest`
> - Read `./feasibility_pilot/README.md`
> - Searched for `warm|post|publisher|C5|Background` in `SPEC.md`
>
> </details>
>
> - Ran `git worktree list && rg --files --hidden -g '*.md' -g '!.git' -g '!**/.venv/**' -g '!**/node_modules/**' | rg -i 'review|glossary|adr'`
>
> <details><summary>Explored 2 files, 2 searches</summary>
>
> - Searched for `C2 reference|C3 higher|Background interaction|C5 publisher|C2 ref 25% \| 63|C5 Slow 50 ms \| 0|Oldest pending age` in `FEASIBILITY_REPORT.md`
> - Read `./feasibility_pilot/experiments/validation.py`
> - Read `./feasibility_pilot/results/frozen/summary/clean-reproduction.json`
> - Searched for `fresh|prefix|health|independent` in `SPEC.md`
>
> </details>
>
> </details>
>
> <details><summary>Called 2 tools</summary>
>
> Tool call
>
> Tool: read_thread
> Status: failed
>
> Tool call
>
> Tool: read_thread
> Status: completed
>
> </details>
</details>

**Phase 1 — Grill, round 1**

I inspected `codex/feasibility-pilot` at `bb20ebe`, including the frozen protocol and results, simulator, tests, and original independent scientific review. The FIFO database, publisher lifecycle, deterministic input streams, and write-breach scorer are reusable. The pilot already replays a common prefix and checks its physical state before running each branch. The missing piece is a controller-visible history captured *during* that prefix. The current runner advances through the future before producing window records that combine outbox measurements, database truth, and breach outcomes. The 24 physics and validation tests passed, including the fixture with a queued write and an acknowledgement in flight at the cut. [Runner](./feasibility_pilot/experiments/runner.py:45) · [Window records](./feasibility_pilot/experiments/observations.py:151) · [Replay fixture](./feasibility_pilot/experiments/validation.py:89)

Two findings from the review shape the design. First, **59 of 134** roots with an empty outbox at decision time still had unfinished database work, reaching 179 ms. A fresh zero is a real observation, and it leaves genuine uncertainty. Second, promotion breached in **398 of 400** higher-demand pilot futures, but holding would have avoided the breach in only **69**. A predictor can be good at forecasting a breach and poor at identifying when holding helps. All those higher-demand futures began from the same reference-demand prefixes as their controls. [Independent scientific review, sections C–F]([redacted-thread]) · [Frozen paired results](./feasibility_pilot/FEASIBILITY_REPORT.md:34)

### 1. Should realised background demand be the primary hidden quantity?

**I recommend yes.** Define it as the total service time requested by background queries arriving in the final 30 seconds before the decision, divided by 30 seconds. A query admitted during that interval contributes its full requested service, including work still waiting at the cut. This gives the research plan’s “background work offered per second” a measurable time scale and preserves stochastic variation within each operating condition.

Keep three other quantities distinct. The **background intensity** is the configured query arrival rate that generates those demands. **Unfinished DB work** is the active visit’s residual service plus the service owed to all visits already queued at the cut, across workloads. I recommend it as a secondary physical target because it measures the backlog a new write encounters. **Publisher condition** is the nominal or slow off-DB acknowledgement mechanism. The evaluator should score operating-condition discrimination separately from estimation of the two physical quantities. A predictor that recognises a slow publisher has answered only the first question. [Research plan and review]([redacted-thread]) · [Existing unfinished-work calculation](./feasibility_pilot/experiments/observations.py:108)

### 2. Should the primary sensor assume a passive, timestamped feed of committed outbox inserts and completed publication marks?

**I recommend yes, with an explicit availability assumption.** A pending-row snapshot supplies count and oldest age. Throughput and completed delay additionally require retained mark completions and a way to associate each with its outbox commit time. A poll of currently pending rows alone cannot recover the delay of a row that disappeared between polls. I recommend modelling a passive lifecycle feed, aggregating it every **5 seconds**, and making a completed aggregate available at its interval end in the primary experiment. This is an idealised instrumentation contract. It makes the result interpretable without adding monitoring queries to the validated FIFO workload.

Each record would carry its interval end and availability time. Count and oldest age describe the instant after all events at the interval end. Throughput and median commit-to-mark delay use marks completed in the preceding `(start, end]` interval. A fresh empty outbox gives count and age zero. A fresh interval with no marks gives zero throughput and an undefined delay, even when rows are pending. A missed sample supplies no fresh values. A delayed sample enters history only upon delivery. All predictors get the same records, and the analysis treats these measurements jointly because the same commits and marks generate them. [Outbox lifecycle](./feasibility_pilot/simulator/model.py:81) · [Existing measurement semantics](./feasibility_pilot/experiments/observations.py:68)

### 3. Should the three operating conditions share a reference baseline and a fixed exposure before the decision?

**I recommend yes.** Start every root empty at 25% Java, run 30 seconds at reference conditions, then expose it to one of the following for the final 30 seconds of the 60-second prefix. Continue that condition through both action branches. Keep the foreground law at 40 writes/s throughout.

| Operating condition | Background queries/s | Off-DB acknowledgement |
|---|---:|---:|
| Reference operation | 3.5 | 2 ms |
| Established higher background demand | 5.5 | 2 ms |
| Publisher-specific slowdown | 3.5 | 50 ms |

I would call the first condition **reference**. Even there, 63 of 400 frozen hold histories breached, so “healthy” would promise more than this workload delivers. Keeping 3.5 queries/s in the slow-publisher condition isolates the publisher change. The frozen C5 control used zero background, which would change two causes at once in this comparison. Draw fresh roots without selecting them for backlog, overlap, or breach. Keep the pilot’s increase beginning exactly at the decision as a separate surprise scenario. Its identical prefixes provide a direct leakage test. [Frozen condition definitions](./feasibility_pilot/SPEC.md:45) · [Reference and publisher outcomes](./feasibility_pilot/FEASIBILITY_REPORT.md:49)

### 4. Should promotion-breach probability be the primary forecast, with avoidable breach scored separately?

**I recommend yes.** Retain the frozen 120-second endpoint. For each fresh root, replay its exact prefix into 25% hold and 60% promote with common future arrivals, routing uniforms, and underlying service draws. Start with **one paired future per root**. That supports a held-out population forecast comparison. One realised pair cannot establish an individual prefix’s exact breach probability.

Retain all four paired outcomes. **Promote only** is an avoidable breach under the chosen common-input coupling. **Both** is a promotion breach that holding also experiences. **Neither** is a safe promotion opportunity with healthy writes under either action. **Hold only** is also safe under promotion and deserves its own count, even though the frozen migration pilot observed none. Score promotion breaches and avoidable breaches against all eligible roots. This keeps a high-risk condition where both actions usually breach from looking like a condition where holding is especially valuable. [Paired estimand](./feasibility_pilot/SPEC.md) · [Frozen four-cell table](./feasibility_pilot/FEASIBILITY_REPORT.md:34)

A **yes to all four**, or amendments by number, will settle this round. The next round will use those decisions to set the predictor comparisons, independent-root budget, protected split, uncertainty reporting, and readiness criteria. The requested grilling workflow calls for your decisions before that step. No files were changed.

> Approve decisions **1, 2 and 3** as recommended.
>
>
>
> For **decision 4, approve with one amendment** concerning the forecasting target.
>
> ### 1. Hidden quantity — APPROVED
>
> Use realised background DB work offered during the final 30 seconds before the decision, divided by 30 seconds, as the primary hidden-state estimation target.
>
>
>
> Keep configured background intensity, total unfinished DB work and publisher condition distinct.
>
>
>
> Retain unfinished DB work as a secondary physical target.
>
>
>
> The particle filter must infer hidden conditions from permitted telemetry, not receive evaluator-only state.
>
> ### 2. Observation interface — APPROVED
>
> Use the proposed passive, timestamped outbox lifecycle feed with 5-second aggregates.
>
>
>
> Freeze the definitions of count, oldest age, throughput and completed commit-to-mark delay.
>
>
>
> Record measurement intervals, availability times, missing values and empty-outbox semantics explicitly.
>
>
>
> Treat the four metrics as dependent observations from one source.
>
>
>
> The primary experiment may assume aggregates are available immediately at interval end, provided this idealised instrumentation assumption is documented. Preserve the ability to test delayed or missing observations without introducing them unnecessarily into the initial experiment.
>
> ### 3. Operating conditions — APPROVED
>
> Use the proposed 60-second prefix:
>
> - First 30 seconds at reference conditions.
> - Final 30 seconds under the assigned operating condition.
> - Decision at 60 seconds.
>
> Approve the three proposed regimes:
>
> - Reference: 3.5 queries/s, 2 ms acknowledgement.
> - Established contention: 5.5 queries/s, 2 ms acknowledgement.
> - Publisher slowdown: 3.5 queries/s, 50 ms acknowledgement.
>
> Keep 25% Java and 40 writes/s throughout the prefix.
>
>
>
> Use fresh, unselected root histories. Do not engineer unusually identifiable or favourable examples.
>
>
>
> The surprise background increase beginning at the decision point remains a separate robustness/leakage scenario.
>
> ### 4. Forecasting target — APPROVED WITH AMENDMENT
>
> Retain the frozen 120-second binary write-SLO endpoint and the matched 25% hold versus 60% promote counterfactual continuations.
>
>
>
> Start with one matched future per independent root, recognising that this provides sampled population outcomes rather than an exact conditional breach probability for an individual history.
>
>
>
> Preserve all four paired outcome cells.
>
>
>
> However, the longer-term deployment gate must predict the consequences of **both available actions**, not just the probability that promotion breaches.
>
>
>
> Explicitly define:
>
> - R(promote): probability of breach under 60% Java.
> - R(hold): probability of breach under 25% Java.
> - ΔR = R(promote) − R(hold): incremental promotion risk.
>
> For this preliminary sufficiency study, promotion-breach probability can remain the primary forecast-accuracy target, but the study must also assess whether outbox history contains decision-relevant information about incremental promotion risk.
>
>
>
> Keep promote-only and hold-only outcomes distinct. In particular, the probability of a promote-only breach is not generally equal to the incremental risk difference.

<details><summary>1 previous message</summary>

> I’ll record the agreed terms and the amendment to the forecast target. The next round will use both action risks to define what counts as evidence that outbox history helps distinguish decisions.
</details>

The study will estimate **both action risks from the same available outbox history**. Promotion-breach probability remains the primary forecast-accuracy target. The decision-relevant target is the signed difference, \(\Delta R(H)=R(\mathrm{promote}\mid H)-R(\mathrm{hold}\mid H)\). I recorded the agreed definitions, observation boundary, operating conditions, and paired outcomes in the [project glossary](./GLOSSARY.md), [observation decision](./docs/adr/0001-outbox-observation-boundary.md), and [matched-action decision](./docs/adr/0002-matched-action-risks.md). These are design records. Implementation awaits specification approval.

## Grill, round 2

### 5. Shall we score incremental risk directly against the signed paired outcome?

**I recommend yes.** For each held-out root, let \(D=Y_{\rm promote}-Y_{\rm hold}\). Its value is +1 for promote-only, −1 for hold-only, and 0 for either agreement. Under the agreed pairing, \(E[D\mid H]=\Delta R(H)\). That gives us a way to evaluate incremental-risk forecasts with one matched future per root.

Use **Brier score** for each action’s breach probability. Separately, use **mean squared error against \(D\)** for the forecast \(\widehat{\Delta R}=\widehat R_{\rm promote}-\widehat R_{\rm hold}\). Compare predictors on the same roots. Although any single \(D\) is noisy, the outcome-noise term cancels in the expected difference between their squared errors. Report the four cell counts alongside these scores. This lets the study detect a consequential result: telemetry may improve forecasts of both action risks while adding little information about the difference between them.

### 6. Shall we give temporal history a strong current-value comparator?

**I recommend four prespecified diagnostics.** Each produces a separate probability for each action. The prior uses development-set action frequencies. The others use the same simple penalised logistic model, fixed transformations, and fitting budget.

| Diagnostic | Information available at the decision | Question it answers |
|---|---|---|
| Action prior | Candidate action alone | How well does average action risk predict? |
| Current oldest age | Latest delivered oldest pending age | Does one practical measurement capture useful signal? |
| Current outbox | Latest count, age, throughput, and median completed delay, including whether delay is defined | Do the other measurements add information? |
| Outbox history | Current outbox plus a prespecified trailing 30-second summary for each measurement | Does the sequence add information beyond the latest aggregate? |

For the history summary, I recommend the **mean and linear trend across the final six five-second samples**, with the number of defined delay observations retained. Use defined delays only and represent an undefined trend explicitly. The decisive comparison for temporal value is history versus **current outbox**. Otherwise, history could appear to win simply because it received throughput and delay while its comparator received age alone.

Apply the same information ladder separately to the physical questions. Score estimated **realised background demand** and **unfinished DB work** in their own units, and score three-way operating-condition probabilities separately. Report confusion between established contention and publisher slowdown. A model that identifies the slow publisher but barely distinguishes reference from elevated DB demand should get exactly that interpretation.

### 7. Shall we use a balanced study population and an evaluator-only diagnostic to interpret pooled scores?

**I recommend equal weight for the three operating conditions**, with pooled and per-condition results. Equal weighting defines a reproducible study population. Its pooled breach probabilities apply to that mixture. Per-condition scores show whether an apparent gain comes mostly from recognising the publisher condition or also extends to differences among roots under the same condition.

Fit one additional **evaluator-only** action-risk diagnostic using condition, realised background demand, and unfinished work at the cut. Its purpose is to distinguish two explanations for weak outbox forecasts. The permitted sensor might lose information that the evaluator can recover, or even these physical quantities might provide little predictive discrimination over 120 seconds. This model is a diagnostic reference with its own estimation error. It supplies no features or predictions to the outbox models.

For the surprise scenario, I recommend reusing each protected reference prefix and its existing hold/promote pair, adding a second pair with extra background queries beginning at the cut. The available history and each candidate action’s forecast must be **identical** across the two futures. Report what the surprise changes in realised outcomes and scores as a separate robustness result. These extra branches add no independent roots.

### 8. Shall we fix the budget at 2,400 new independent roots and protect half for evaluation?

**I recommend 800 roots per condition**, split in advance into 400 development and 400 protected evaluation roots per condition. That gives 1,200 roots in each partition and one paired future per root in the primary study. At 400 evaluation roots per condition, a single breach proportion near 50% has an approximate 95% margin of ±5 percentage points. Score differences and rare discordant outcomes can be less precise. I would accept that uncertainty and keep the budget fixed.

Use development roots for fitting, transformations, and any tuning. Lock the predictors before opening protected outcomes. Report **paired 95% intervals for score differences**, resampling whole protected roots within condition and retaining both actions, all predictor scores, and any surprise branches together. These intervals describe evaluation uncertainty for the fitted predictors. Future particle-filter evaluation should use fresh protected roots because this study’s evaluation results will have been inspected.

### 9. Shall readiness depend on experimental validity, with separate evidence statements for each scientific claim?

**I recommend yes.** Predeclare three forecast comparisons: current outbox versus prior for promotion risk, history versus current outbox for promotion risk, and history versus current outbox for incremental risk. Also report history versus prior for incremental risk so we can tell whether *any* outbox information helps when the current snapshot already captures it. Give score differences, intervals, and calibration by action. An interval spanning zero supports an **inconclusive** comparison. A precise, small gain can be reported in score units without claiming operational value. We have no established deployment-cost threshold for this study.

I recommend the following verdict rules:

- **READY** when causality, matched replay, and independent reconstruction pass, and protected results support measurable outbox information about physical contention and incremental action risk. A current-value model capturing all detectable signal is a valid READY result with a clear implication for the later comparison.
- **READY WITH LIMITATIONS** when the environment passes its validity checks but evidence for contention or incremental-risk information is weak, absent, or inconclusive. This includes a sensor that predicts promotion breaches largely by identifying histories where **both** actions breach.
- **NOT READY** when a material validity failure remains, such as future-dependent observations, unmatched inputs, contaminated evaluation roots, or conclusions that cannot be reconstructed from retained outputs.

**Please approve 5–9 or amend them by number.** The most consequential choices are whether the signed paired score answers your incremental-risk question and whether evidence about incremental risk should distinguish **READY** from **READY WITH LIMITATIONS**. Once those decisions are settled, I’ll consolidate the grill and take the specification through the two independent reviews before presenting it for your approval.

> Approve decisions \*\*5, 6, 7 and 8\*\* as recommended.\
> \
> Approve \*\*decision 9 with the following clarification\*\*.\
> \
> \### 5. Signed paired evaluation — APPROVED\
> \
> Use the signed paired outcome D = Y_promote − Y_hold.\
> \
> Evaluate each action's breach probability using Brier score and evaluate predicted incremental risk using mean squared error against D.\
> \
> Preserve the four paired outcome cells and compare predictors on identical held-out roots.\
> \
> Explicitly distinguish the noisy realised D from its conditional expectation, ΔR(H).\
> \
> \### 6. Diagnostic information ladder — APPROVED\
> \
> Use the four prespecified predictors:\
> \
> 1\. Action prior.\
> 2\. Current oldest pending age.\
> 3\. Current complete outbox snapshot.\
> 4\. Current outbox plus 30-second temporal summaries.\
> \
> Use the same fitting framework and budget for the learned diagnostics.\
> \
> The decisive comparison for temporal information is \*\*history versus current outbox\*\*, not history versus oldest age alone.\
> \
> Keep missing-data semantics, defined-value counts and undefined trends explicit.\
> \
> Apply corresponding simple diagnostics to realised background demand, unfinished DB work and operating-condition discrimination.\
> \
> \### 7. Study population and evaluator-only diagnostic — APPROVED\
> \
> Use equal weighting across reference, established contention and publisher-specific slowdown conditions.\
> \
> Report pooled and per-condition results.\
> \
> The evaluator-only diagnostic may use scenario condition, realised background demand and unfinished DB work at the cut.\
> \
> It must be trained and evaluated under the same protected-split discipline as other diagnostic predictors.\
> \
> It must never provide features, labels, fitted parameters or predictions to controller-visible models.\
> \
> For the surprise scenario, retain the same pre-decision observations and predictions across matched futures. Preserve all paired branches under their root IDs.\
> \
> \### 8. Sampling and evaluation — APPROVED\
> \
> Freeze 2,400 independent roots:\
> \
> \- 800 per operating condition.\
> \- 400 development and 400 protected evaluation roots per condition.\
> \- One matched hold/promote future per root for the primary study.\
> \
> Keep all descendants of a root in the same partition.\
> \
> Use development roots for model fitting and decisions about transformations.\
> \
> Lock predictors before evaluating protected outcomes.\
> \
> Report paired 95% uncertainty intervals for differences in scores, resampling whole roots within condition.\
> \
> Treat these intervals as descriptive unless a formal multiple-comparison procedure is explicitly predeclared.\
> \
> The protected evaluation set from this study must not be reused as an untouched final particle-filter test set.\
> \
> \### 9. Readiness — APPROVED WITH AMENDMENT\
> \
> Use the following distinctions.\
> \
> \*\*READY\*\*\
> \
> All validity and reproducibility checks pass, and protected results provide credible evidence that permitted outbox telemetry contains information about:\
> \
> \- Hidden database contention or a related physical state.\
> \- Incremental promotion risk beyond an action-only prior.\
> \
> A current-value outbox model performing as well as the history model is still a valid READY outcome. It would indicate that temporal modelling must justify its additional complexity in the later particle-filter study.\
> \
> Do not require the history model to outperform the current-value model as a prerequisite for READY.\
> \
> \*\*READY WITH LIMITATIONS\*\*\
> \
> The experiment is valid, but outbox information about hidden contention or incremental promotion risk is weak, absent or statistically inconclusive.\
> \
> Explicitly distinguish:\
> \
> \- Predicting absolute promotion risk without predicting incremental risk.\
> \- Distinguishing publisher slowdown without estimating database contention.\
> \- Information available in evaluator-only physical variables but not in permitted telemetry.\
> \- Weak conditional predictability even with evaluator-only variables.\
> \- Insufficient evidence that temporal history adds value.\
> \
> This verdict does not automatically prohibit a particle-filter experiment, but it requires the next research question and expected limitations to be stated honestly.\
> \
> \*\*NOT READY\*\*\
> \
> Material scientific validity failures remain, including information leakage, invalid counterfactual pairing, contaminated splits or unreconstructable results.\
> \
> \### Additional statistical clarification\
> \
> Please predeclare how the READY information claims will be supported.\
> \
> A nominal 95% interval on several comparisons should not be treated as a familywise-confirmed discovery without accounting for multiple comparisons.\
> \
> Prefer a small number of explicitly primary information claims, with remaining comparisons labelled diagnostic or exploratory.\
> \
> Also distinguish statistical evidence of information from operational decision value. We have not established deployment costs or a production gate threshold.\
> \
> \### Next steps\
> \
> Record these decisions in the specification.\
> \
> Conclude the grill unless a genuinely blocking scientific question remains.\
> \
> Complete the scientific and implementation specifications, commission the two independent reviews, resolve material findings, and present the documents for my approval.\
> \
> Do not implement yet.

<details><summary>8 previous messages</summary>

> The grill is complete. I’ll write the scientific protocol and implementation contract, including a multiplicity-controlled rule for the two READY claims. Then I’ll commission separate scientific and testability reviews and resolve their findings before bringing the documents back for approval.
>
> <details><summary>Created a file, ran 4 commands, searched the web</summary>
>
> - Ran `cat CODE_STYLE.md docs/agents/issue-tracker.md docs/agents/domain.md GLOSSARY.md docs/adr/*.md`
>
> - Ran `cat feasibility_pilot/configs/pilot.toml feasibility_pilot/requirements.lock && cat feasibility_pilot/experiments/runner.py && cat feasibility_pilot/simulator/model.py`
>
> - Ran `cat feasibility_pilot/simulator/inputs.py && cat feasibility_pilot/experiments/config.py && rg -n 'signature|digest|git|__file__' feasibility_pilot/experiments/{storage,compare,integrity}.py`
>
> - Ran `pwd && git status --short --branch && rg --files -g '*.md' -g '!feasibility_pilot/results/**' | sort`
>
> Searched the web for `Holm 1979 A simple sequentially rejective multiple test procedure jstor Bonferroni control arbitrary dependence ...`
>
> - Wrote `./telemetry_sufficiency/SCIENTIFIC_SPEC.md` (+91 -0)
>
> </details>
>
> <details><summary>Created a file</summary>
>
> - Wrote `./telemetry_sufficiency/IMPLEMENTATION_SPEC.md` (+87 -0)
>
> </details>
>
> <details><summary>Explored 2 files, ran 3 commands</summary>
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./feasibility_pilot/experiments/compare.py`
> - Read `./feasibility_pilot/README.md`
>
> </details>
>
> - Ran `rg -n 'gains|READY|fit|lock|development|command|forbid' telemetry_sufficiency/*.md | cut -c1-160 | tail -46`
>
> - Ran `git diff --exit-code bb20ebe -- feasibility_pilot && git status --short --untracked-files=normal && date -u`
>
> - Ran ``python3 - <<'PY'
> from pathlib import Path
> p=Path('telemetry_sufficiency/SCIENTIFIC_SPEC.md')
> s=p.read_text()
> s=s.replace('Zero variance or a numerically undefined bound leaves that claim unsupported.', 'A genuine zero SE from complete, finite losses leaves that claim unsupported. A missing prediction, nonfinite loss, failed required fit or arithmetic failure invalidates the affected analysis.')
> s=s.replace('Report scores for every level, target and condition and the evaluator-only action diagnostic.', 'Report scores for every level, target and condition and the evaluator-only action diagnostic. Also give paired history-versus-current score differences for both physical targets and for multiclass discrimination. In each condition give descriptive demand and D gains over that condition’s own protected response mean, recomputing that mean within each bootstrap resample. This measures information beyond knowing the condition and guards against interpreting differences between configured intensities as prediction of within-condition fluctuations.')
> s=s.replace('Explain the strength, direction and precision of the effects.', 'Explain the strength, direction and precision of the effects. State the later research question still justified and the limitations it must address.')
> s=s.replace('incomplete evidence or failure of independent reconstruction.', 'incomplete evidence, unrepaired failure of a required fit or score, or failure of independent reconstruction.')
> s=s.replace('A confidence interval spanning zero cannot establish equivalence.', 'Where uncertainty spans both gains and losses, report that temporal improvement is unestablished. Claiming equivalence would require a prespecified equivalence margin.')
> p.write_text(s)
> p=Path('telemetry_sufficiency/IMPLEMENTATION_SPEC.md')
> s=p.read_text().replace('e.g. `outbox-sufficiency-v1`','`outbox-sufficiency-v1`').replace('Preserve the null-delimited or slash-separated key encoding chosen in the manifest and forbid delimiter collisions.', 'Use UTF-8 slash-separated key components as in the pilot and forbid delimiter collisions.')
> s=s.replace('The outbox fitting path cannot read', 'Persist the per-root target and all out-of-fold predictions with fold and training-inventory hashes so a reviewer can reconstruct both selections. The outbox fitting path cannot read')
> s=s.replace('Run the [pilot\'s original test, clean reproduction and comparison commands](../feasibility_pilot/README.md#reproduce-the-experiment) from its own working directory into a fresh, separate output directory; verify the original config, computational signature, original scientific file digests and GO verdict against `results/frozen`.', 'Run the [pilot tests and clean reproduction](../feasibility_pilot/README.md#reproduce-the-experiment) from its own working directory with a fresh output directory. For the comparison call the existing read-only `experiments.compare.compare(original, reproduced)` function and save its return value under the new study run. The pilot comparator CLI writes a receipt into its first argument, so invoking it on the frozen directory would modify an original artifact. Validate the original config, computational signature, original scientific file digests and GO verdict against `results/frozen`.')
> p.write_text(s)
> PY``
>
> </details>
>
> The scientific review identified a way a positive pooled result could be overstated: recognising the workload condition can improve a demand forecast without revealing fluctuations within that condition. The protocol now requires both comparisons. The engineering review also caught a reproduction command that writes back into the frozen pilot. The contract now uses its read-only comparison function and saves the receipt with the new study.
>
> <details><summary>Explored 3 files, a search, ran 3 commands</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('telemetry_sufficiency/SCIENTIFIC_SPEC.md')
> s=p.read_text().replace('All material validity and reproducibility checks pass and both confirmatory lower bounds exceed zero.', 'All material validity and reproducibility checks pass and both information claims pass the rule above, including positive SEs and strictly positive lower bounds.')
> p.write_text(s)
> PY`
>
> <details><summary>Explored 3 files, a search</summary>
>
> - Read `./telemetry_sufficiency/SCIENTIFIC_SPEC.md`
> - Read `./feasibility_pilot/experiments/__main__.py`
> - Searched for `source|signature|analysis_source|git|glob`
> - Read `./feasibility_pilot/experiments/compare.py`
>
> </details>
>
> - Ran `git ls-files -- feasibility_pilot/results/frozen/manifest.json && rg -n 'Sources|workstream|scope' telemetry_sufficiency/*.md | cut -c 1-140`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('telemetry_sufficiency/IMPLEMENTATION_SPEC.md')
> s=p.read_text().replace('Materialise a common raw future tape, or verify regeneration from named streams before route remapping.', 'The pilot input helper exposes route-adjusted work. Materialise or regenerate the named primitive streams before those draws are transformed. Record canonical application tuples (tick, request ID, uniform U, unit-exponential business draw E), and query tuples (tick, source, query ID, service demand). At each tick use pilot priority for external events and stable application, reference, extra order. Bind the raw tapes to observed admissions by comparing every request and query, including pilot-rounded business work plus atomic insert time. Digesting two planned tapes alone cannot verify the inputs actually applied.')
> s=s.replace('Retain ledger hashes, discrepancies and outcome of the independent review.', '''The audit must replay every protected root and every ordinary or surprise branch from the frozen manifest. Regenerate named draws and verify actual admissions. Using a separate extractor over write timestamps, completed lifecycle events, scheduled deliveries and visit/enqueue times, rederive the complete public history, cut query work in (−30,0], unfinished work, and every window denominator and miss count under the original cutoff. Do this before using saved outcomes and predictions to reconstruct statistics. Reconstruct without calling the production feature/window/truth extraction helpers being checked. Compare independently derived values with retained records and opaque-key mappings. Raw evidence may be streamed during audit; retaining all event traces is optional when reproducible replay covers the entire protected inventory. Mutation tests must fail after swapping two root joins, corrupting a single stored query work sum or window tally, exposing a hidden field, or changing one prediction. Record replay counts, hashes, discrepancies and outcome of the independent review.''')
> p.write_text(s)
> PY`
>
> </details>
>
> <details><summary>Created a file, ran 2 commands</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('telemetry_sufficiency/IMPLEMENTATION_SPEC.md')
> s=p.read_text().replace('Use deterministic double-precision optimisation, zero initial coefficients and analytic gradients, with fixed solver, stopping tolerance, iteration cap and library versions in the development manifest. Ridge linear fits may use a deterministic linear solve.', 'Use float64, fixed feature ordering and deterministic full-batch fits. For logistic models use SciPy L-BFGS-B, zero initial parameters, stable log-sum-exp losses, analytic gradients, ftol 1e−12, gtol 1e−8 and a 2,000-iteration cap. Ridge linear fits use a deterministic linear solve with an unpenalised intercept. Fix and record library versions and solver settings in the development manifest.')
> s=s.replace('Use atomic writes and root-level completion markers.', 'Independent reconstruction compares counts and timestamps exactly. Compare continuous model predictions, scores and bounds with absolute and relative tolerance 1e−10; compare claim decisions and verdicts exactly, even if two numerically close results straddle zero. Public-history equality across forks uses canonical bytes, including timestamp order and nulls. Use atomic writes and root-level completion markers.')
> p.write_text(s)
> PY`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import re
> for p in sorted(Path('telemetry_sufficiency').glob('*.md')):
>     s=p.read_text()
>     for label,target in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',s):
>         if '://' in target: continue
>         path,_,anchor=target.partition('#')
>         linked=p.parent/path if path else p
>         assert linked.is_file(), (p,target)
>         if anchor:
>             headers=re.findall(r'^#{1,6} (.+)$',linked.read_text(),re.M)
>             slugs={re.sub(r'[^\w -]', '',h.lower()).replace(' ','-') for h in headers}
>             assert anchor in slugs, (p,target,slugs)
>     print(p, len(s.split()),'words; local links verified')
> PY`
> - Wrote `./telemetry_sufficiency/SPEC_REVIEW.md` (+14 -0)
>
> </details>
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('telemetry_sufficiency/SCIENTIFIC_SPEC.md')
> s=p.read_text().replace('with the condition encoded categorically, realised demand and unfinished work as inputs. Use their native numerical scales with training-only standardisation.', 'with three one-hot condition columns in table order, realised demand and unfinished work as inputs. Use training-only standardisation of all five columns, including the indicators; use native units for demand and work before standardisation.')
> s=s.replace('Report score gains for current outbox versus prior and history versus current outbox on promotion risk.', 'Report score gains for current outbox versus prior and history versus current outbox on each action’s Brier score.')
> s=s.replace('Give measured overlap of current age and count by condition and actual class confusions.', 'Display empty calibration bins with count zero and undefined means. For each pair of conditions report the histogram overlap of current age and, separately, count: sum the smaller of the two relative frequencies in each bin. For age in seconds use {0}, (0,0.1], (0.1,0.5], (0.5,1], (1,5], (5,15], (15,∞); for row counts use {0}, 1–4, 5–19, 20–99, 100–499, and ≥500. Report class confusions alongside these descriptive, bin-dependent overlap measures.')
> p.write_text(s)
> p=Path('telemetry_sufficiency/IMPLEMENTATION_SPEC.md')
> s=p.read_text().replace('For the slow publisher, finish all events', 'Add a deterministic slowdown fixture that compares its reference-query arrivals and work to a nominal-publisher tape generated from the same primitive draws at 3.5/s, including at least one query in each prefix segment. The legacy C5 generator suppresses reference queries and cannot generate the study’s slowdown condition. For the slow publisher, finish all events')
> p.write_text(s)
> p=Path('telemetry_sufficiency/SPEC_REVIEW.md')
> s=p.read_text().replace('The scientific reviewer accepted', 'The engineering reviewer rechecked the revised contracts and approved them for user review. The final text also pins the overlap statistic, empty calibration bins, evaluator condition encoding and a regression fixture for reference queries during publisher slowdown.\n\nThe scientific reviewer accepted')
> p.write_text(s)
> PY`
> - Ran `git diff --exit-code bb20ebe -- feasibility_pilot && git ls-files --others --exclude-standard -- feasibility_pilot && rg --files telemetry_sufficiency | sort`
> - Ran `python3 - <<'PY'
> import re
> from pathlib import Path
> for doc in sorted(Path('telemetry_sufficiency').glob('*.md')):
>     content=doc.read_text()
>     refs=re.findall(r'\[[^\]]+\]\(([^)]+)\)',content)
>     for ref in refs:
>         if '://' in ref: continue
>         path, _, anchor=ref.partition('#')
>         dest=(doc.parent/path if path else doc)
>         assert dest.is_file(), (doc,ref)
>         if anchor:
>             headings=re.findall('^#{1,6} (.+)$',dest.read_text(),re.M)
>             assert anchor in [re.sub(r'[^\w -]','',h.lower()).replace(' ','-') for h in headings]
>     assert not any(line.rstrip()!=line for line in content.splitlines())
>     print(doc.name,'local links and whitespace OK')
> PY`
>
> </details>
</details>

**The grill is complete. The scientific and implementation specifications are ready for your approval.** Separate scientific and engineering reviewers examined the design, and all blocking findings were resolved.

| Document | What it establishes |
|---|---|
| [Scientific specification](./telemetry_sufficiency/SCIENTIFIC_SPEC.md) | Study population, hidden-state and action-risk targets, predictor comparisons, protected evaluation, uncertainty and verdict rules. |
| [Implementation and verification specification](./telemetry_sufficiency/IMPLEMENTATION_SPEC.md) | Observation schema and availability, matched replay, leakage tests, data custody, reproducible commands and independent reconstruction. |
| [Independent review and resolutions](./telemetry_sufficiency/SPEC_REVIEW.md) | Scientific and engineering findings, corrections and review dispositions. |

**Two information claims govern READY.**

1. **Physical information.** Can permitted outbox telemetry improve prediction of realised background DB demand among reference and established-contention roots? Both conditions use the nominal publisher, so recognising publisher slowdown alone cannot qualify. Separate within-condition results show whether the predictor also tracks variation among roots exposed to the same workload.
2. **Incremental-risk information.** Across the equal-weight three-condition population, can outbox telemetry improve prediction of \(R(\mathrm{promote})-R(\mathrm{hold})\)? Both action probabilities receive Brier scores. Their predicted difference is scored against the signed paired outcome \(D\), preserving hold-only as well as promote-only breaches.

For each claim, development data select and lock one outbox predictor before protected roots are generated. The scorer compares it with the **best constant prediction** for that claim population, a stronger benchmark than the fitted prior alone. Both gains must have positive one-sided Bonferroni-adjusted lower bounds, with positive standard errors. This gives asymptotic 95% familywise coverage conditional on the locked fits. Temporal improvement remains a separate history-versus-current comparison. A current-value predictor can support READY. Positive score gains establish predictive information within the simulator; operational value still depends on deployment costs. [Confirmatory scoring rule](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:64)

The engineering review strengthened the audit in one consequential way. It must independently replay **every protected root and branch** and reconstruct the visible history, physical targets and deadline misses before checking the reported scores. That prevents an erroneous stored tally from validating itself. [Independent acceptance contract](./telemetry_sufficiency/IMPLEMENTATION_SPEC.md:85)

Only specification documents were added this round. I verified that the tracked feasibility pilot matches `bb20ebe`. No study code was implemented, no protected roots were generated, and no readiness verdict has been issued.

**Do you approve these specifications for Phase 3 implementation?**

> yes approved. [$implement-spec]([HOME]/.agents/skills/implement-spec/SKILL.md)

<details><summary>36 previous messages</summary>

> I’ll use implement-spec, TDD, and code review to take the approved study through implementation, protected evaluation, and independent verification. I’ll start by checking the GitHub tickets and the checkout so the integration branch includes the approved documents and preserves the frozen pilot.
>
> <details><summary>Ran 8 commands</summary>
>
> - Ran `cat [HOME]/.agents/skills/implement-spec/SKILL.md [HOME]/.agents/skills/tdd/SKILL.md [HOME]/.agents/skills/code-review/SKILL.md docs/agents/issue-tracker.md`
> - Ran `ls -la feasibility_pilot/.venv/bin/python && git status --short --untracked-files=all | head -60`
> - Ran `git status --short --branch && git worktree list && git remote -v && git log -3 --oneline && ls -la telemetry_sufficiency`
> - Ran `gh repo view --json nameWithOwner && gh issue list --state all --limit 100 --json number,title,state,labels`
> - Ran `git switch -c codex/outbox-telemetry-sufficiency`
> - Ran `gh label list --limit 100 && df -h . && du -sh feasibility_pilot/results/frozen`
> - Ran `git add AGENTS.md CODE_STYLE.md GLOSSARY.md docs/agents docs/adr telemetry_sufficiency/SCIENTIFIC_SPEC.md telemetry_sufficiency/IMPLEMENTATION_SPEC.md telemetry_sufficiency/SPEC_REVIEW.md && git commit -m 'Record approved outbox telemetry study contract and project conventions'`
> - Ran `git worktree add -b codex/outbox-plant [TMP]/aims5701-outbox-plant codex/outbox-telemetry-sufficiency && git worktree add -b codex/outbox-methods [TMP]/aims5701-outbox-methods codex/outbox-telemetry-sufficiency && git worktree add -b codex/outbox-audit [TMP]/aims5701-outbox-audit codex/outbox-telemetry-sufficiency`
>
> </details>
>
> <details><summary>Ran 13 commands</summary>
>
> - Ran `cat feasibility_pilot/README.md | head -25 && cat feasibility_pilot/experiments/__main__.py | tail -95 && ls -la [TMP]/aims5701* | head -12`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import subprocess,json
> base='repos/alistairkung/particle-filter-deployment-gate'
> issues=[
> ('AIMS5701: execute approved outbox telemetry sufficiency study','Deliver the approved telemetry_sufficiency/SCIENTIFIC_SPEC.md and IMPLEMENTATION_SPEC.md on the study integration branch, preserving the frozen pilot. Close after protected evaluation, independent review and the readiness report.'),
> ('Provide time-causal outbox observations and matched replay','Implement workstreams 1 and 2 of telemetry_sufficiency/IMPLEMENTATION_SPEC.md, including causal lifecycle delivery, raw-input pairing and their deterministic acceptance fixtures.'),
> ('Implement locked diagnostic predictors and statistical scoring','Implement the information ladder, joint development selection, two protected information claims, diagnostics and uncertainty in telemetry_sufficiency/SCIENTIFIC_SPEC.md.'),
> ('Independently reconstruct study evidence and verify leakage boundary','Implement the independent replay, feature/score reconstruction and corruption tests in the independent acceptance section of telemetry_sufficiency/IMPLEMENTATION_SPEC.md. Verify the full protected inventory.'),
> ('Run protected protocol and publish experimental readiness evidence','Implement custody, atomic manifests, CLI, documentation, plots and reporting under telemetry_sufficiency/IMPLEMENTATION_SPEC.md. Run the frozen pilot reproduction, independent review, protected study and final audit.')]
> rows=[]
> for title,body in issues:
>     fn=Path('[TMP]/aims5701-issue-body.txt'); fn.write_text(body+'\n')
>     url=subprocess.check_output(['gh','issue','create','--title',title,'--body-file',str(fn),'--label','ready-for-agent'],text=True).strip()
>     row=json.loads(subprocess.check_output(['gh','api',base+'/issues/'+url.split('/')[-1]],text=True))
>     rows.append(row)
>     print(url,flush=True)
> for row in rows[1:]:
>     subprocess.run(['gh','api','--silent','--method','POST',base+'/issues/'+str(rows[0]['number'])+'/sub_issues','-F','sub_issue_id='+str(row['id'])],check=True)
> for row in rows[1:4]:
>     subprocess.run(['gh','api','--silent','--method','POST',base+'/issues/'+str(rows[4]['number'])+'/dependencies/blocked_by','-F','issue_id='+str(row['id'])],check=True)
> PY`
> - Ran `git worktree add -b codex/outbox-custody [TMP]/aims5701-outbox-custody codex/outbox-telemetry-sufficiency`
> - Ran `mkdir -p telemetry_sufficiency/tests
> cat > telemetry_sufficiency/tests/test_custody.py <<'PY'
> import pytest
> from telemetry_sufficiency import custody
>
>
> def test_inventory_groups_all_children_of_an_opaque_root():
>     inventory = custody.inventory()
>     assert len(inventory) == len({row['key'] for row in inventory}) == 2400
>     assert sum(row['partition'] == 'protected' for row in inventory) == 1200
>     for row in inventory:
>         assert row['condition'] not in row['key']
>         expected = 4 if (row['condition'], row['partition']) == ('reference','protected') else 2
>         assert len(custody.branch_names(row)) == expected
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_custody.py`
> - Ran `cat > telemetry_sufficiency/__init__.py <<'PY'
> """Outbox telemetry sufficiency study, using the frozen feasibility plant."""
> import sys
> from pathlib import Path
>
> PILOT = Path(__file__).resolve().parents[1] / "feasibility_pilot"
> # The frozen simulator imports experiments and simulator as top-level packages.
> sys.path.append(str(PILOT))
> PY
> cat > telemetry_sufficiency/custody.py <<'PY'
> """Inventory and evidence custody. Transport keys never enter the predictors."""
> import hashlib
> import json
> from pathlib import Path
>
> CONDITIONS = ("reference", "contention", "publisher")
> PARTITIONS = ("development", "protected")
> FOLD_SEED = "outbox-sufficiency-v1/folds"
> BOOTSTRAP_SEED = 5701202601
>
>
> def canonical(value):
>     return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
>
>
> def digest(data):
>     return hashlib.sha256(data).hexdigest()
>
>
> def file_hash(path):
>     with Path(path).open("rb") as stream:
>         return hashlib.file_digest(stream, "sha256").hexdigest()
>
>
> def inventory():
>     return [
>         dict(condition=c, partition=p, index=i,
>              key=digest(f"envelope-v1/{c}/{p}/{i}".encode())[:32])
>         for p in PARTITIONS for c in CONDITIONS for i in range(400)
>     ]
>
>
> def branch_names(row):
>     if row["condition"] == "reference" and row["partition"] == "protected":
>         return {"hold", "promote", "surprise_hold", "surprise_promote"}
>     return {"hold", "promote"}
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_custody.py`
> - Ran `cat >> telemetry_sufficiency/tests/test_custody.py <<'PY'
>
>
> def test_evidence_inventory_rejects_cross_partition_and_swapped_keys(tmp_path):
>     rows = custody.inventory()[:2]
>     data = [{"key": r["key"], "value": n} for n, r in enumerate(rows)]
>     path = tmp_path / "out.jsonl.gz"
>     custody.write_table(path, data)
>     assert list(custody.read_table(path, rows)) == data
>     with pytest.raises(ValueError):
>         list(custody.read_table(path, rows[::-1]))
>     with pytest.raises(ValueError):
>         list(custody.read_table(path, rows[:1]))
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_custody.py`
> - Ran `cat >> telemetry_sufficiency/custody.py <<'PY'
>
>
> def atomic(path, writer):
>     path = Path(path)
>     path.parent.mkdir(parents=True, exist_ok=True)
>     with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
>         tmp = Path(stream.name)
>         try:
>             writer(stream)
>             stream.flush()
>             os.fsync(stream.fileno())
>         except BaseException:
>             tmp.unlink(missing_ok=True)
>             raise
>     tmp.replace(path)
>
>
> def save(path, data):
>     atomic(path, lambda stream: stream.write(canonical(data) + b"\n"))
>
>
> def read(path):
>     return json.loads(Path(path).read_bytes())
>
>
> def write_table(path, rows):
>     def write(stream):
>         with gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as output:
>             for row in rows:
>                 output.write(canonical(row) + b"\n")
>     atomic(path, write)
>
>
> def read_table(path, expected):
>     with gzip.open(path, "rb") as stream:
>         for line, root in zip(stream, expected, strict=True):
>             record = json.loads(line)
>             if record["key"] != root["key"]:
>                 raise ValueError(f"Wrong root in {path}: expected {root['key']}")
>             yield record
> PY
> sed -i '' '/^import hashlib/i\
> import gzip\
> import os\
> import tempfile
> ' telemetry_sufficiency/custody.py
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_custody.py`
> - Ran `cat >> telemetry_sufficiency/tests/test_custody.py <<'PY'
>
>
> def test_public_envelope_excludes_evaluator_truth(tmp_path):
>     row = custody.inventory()[0]
>     record = dict(condition=row["condition"], partition=row["partition"], index=row["index"],
>                   history=[], truth={"demand":.2}, evidence={"cut": "private"},
>                   branches={name: {"breach":0} for name in custody.branch_names(row)})
>     custody.publish_partition(tmp_path, [row], [record])
>     public = list(custody.read_table(tmp_path/"development"/"observations.jsonl.gz", [row]))
>     assert public == [{"key":row["key"],"history":[]}]
>     assert list(custody.records(tmp_path, [row])) == [record]
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_custody.py`
> - Ran `cat >> telemetry_sufficiency/custody.py <<'PY'
>
>
> def _check_record(row, record):
>     if any(row[name] != record[name] for name in ("condition", "partition", "index")):
>         raise ValueError(f"Root identity mismatch: {row['key']}")
>     if set(record["branches"]) != branch_names(row):
>         raise ValueError(f"Branch inventory mismatch: {row['key']}")
>
>
> def publish_partition(run, rows, raw):
>     part = run / rows[0]["partition"]
>     histories, private = [], []
>     for row, record in zip(rows, raw, strict=True):
>         _check_record(row, record)
>         histories.append(dict(key=row["key"], history=record["history"]))
>         private.append(dict(key=row["key"], **{k:v for k,v in record.items() if k != "history"}))
>     write_table(part / "observations.jsonl.gz", histories)
>     write_table(part / "evaluator.jsonl.gz", private)
>
>
> def records(run, rows):
>     part = run / rows[0]["partition"]
>     public = read_table(part / "observations.jsonl.gz", rows)
>     private = read_table(part / "evaluator.jsonl.gz", rows)
>     for row, observations, truth in zip(rows, public, private, strict=True):
>         if set(observations) != {"key", "history"}:
>             raise ValueError("Unexpected observation transport field")
>         truth.pop("key")
>         record = dict(truth, history=observations["history"])
>         _check_record(row, record)
>         yield record
>
>
> def labelled_rows(run, rows):
>     for row, record in zip(rows, records(run, rows), strict=True):
>         truth = record["truth"]
>         outcomes = {a:b["breach"] for a,b in record["branches"].items()}
>         yield dict(key=row["key"], partition=row["partition"], condition=row["condition"],
>                    history=record["history"], demand=truth["demand"],
>                    unfinished=truth["unfinished"], **outcomes)
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_custody.py
> gh issue list --limit 10 --json number,state,title`
> - Ran `cat >> telemetry_sufficiency/tests/test_custody.py <<'PY'
>
>
> def test_failed_stage_invalidates_downstream_and_preserves_failure(tmp_path):
>     from telemetry_sufficiency.workflow import attempt
>     custody.save(tmp_path/"manifest.json", {"completed":{"validate":{}, "lock":{}, "report":{}}})
>     with pytest.raises(ValueError), attempt(tmp_path, "lock"):
>         raise ValueError("invalid lock")
>     manifest = custody.read(tmp_path/"manifest.json")
>     assert set(manifest["completed"]) == {"validate"}
>     assert manifest["status"] == "lock failed"
>     assert list((tmp_path/"failures").glob("*.json"))
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_custody.py`
> - Ran `cat > telemetry_sufficiency/reproduce.py <<'PY'
> """Independently reproduce the pinned pilot in a new output directory."""
> import json
> import subprocess
> import sys
> import tempfile
> from pathlib import Path
>
> from . import PILOT
> from .custody import file_hash, read, save
>
>
> def reproduce(receipt):
>     from experiments.compare import compare
>
>     frozen = PILOT / "results/frozen"
>     original = read(frozen / "summary/clean-reproduction.json")
>     with tempfile.TemporaryDirectory(prefix="aims5701-pilot-") as temporary:
>         output = Path(temporary)
>         commands = [
>             ["pytest", "-q", "tests"],
>             ["experiments", "validate", "--config", "configs/pilot.toml", "--out", str(output)],
>             ["experiments", "run", "--config", "configs/pilot.toml", "--out", str(output)],
>             ["experiments", "report", "--from", str(output), "--plots", str(output / "plots"),
>              "--output", str(output / "FEASIBILITY_REPORT.md")],
>         ]
>         for command in commands:
>             subprocess.run([sys.executable, "-m", *command], cwd=PILOT, check=True)
>         result = compare(frozen, output)
>         for field in ("inventory_sha256", "files_compared", "signature"):
>             if result[field] != original[field]:
>                 raise ValueError(f"Frozen comparison receipt differs on {field}")
>         verdict = read(output / "summary/verdict.json")["verdict"]
>         if verdict != "GO":
>             raise ValueError("Frozen pilot verdict changed")
>         subprocess.run(["git", "diff", "--exit-code", "bb20ebe", "--", "."], cwd=PILOT, check=True)
>         save(receipt, dict(result, verdict=verdict, pilot_revision="bb20ebe",
>                            frozen_manifest=file_hash(frozen / "manifest.json"),
>                            original_receipt=file_hash(frozen / "summary/clean-reproduction.json"),
>                            commands=commands))
>
>
> if __name__ == "__main__":
>     reproduce(Path(sys.argv[1]))
> PY
> cat telemetry_sufficiency/../feasibility_pilot/results/frozen/summary/verdict.json | head -c 180
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m telemetry_sufficiency.reproduce [TMP]/aims5701-frozen-verification.json`
> - Ran `cat > telemetry_sufficiency/workflow.py <<'PY'
> """Auditable progression from validation to a locked, independently verified report."""
> from concurrent.futures import ProcessPoolExecutor
> from contextlib import contextmanager
> import fcntl
> from importlib import metadata
> import itertools
> import os
> from pathlib import Path
> import platform
> import shutil
> import subprocess
> import sys
> import time
> import uuid
>
> from . import PILOT
> from . import custody as c
>
> HERE = Path(__file__).resolve().parent
> STAGES = ("validate", "develop", "lock", "evaluate", "audit", "report")
>
>
> def study_contract():
>     source = sorted(HERE.glob("*.py")) + sorted(HERE.glob("tests/*.py"))
>     source += [HERE / "SCIENTIFIC_SPEC.md", HERE / "IMPLEMENTATION_SPEC.md",
>                PILOT / "configs/pilot.toml", PILOT / "requirements.lock"]
>     source += sorted((PILOT / "simulator").glob("*.py")) + sorted((PILOT / "experiments").glob("*.py"))
>     return {str(f.relative_to(HERE.parent)): c.file_hash(f) for f in source}
>
>
> def environment():
>     dependencies = [s.split("==")[0] for s in (PILOT/"requirements.lock").read_text().splitlines() if s]
>     return {"python": platform.python_version(), "platform": platform.platform(),
>             "dependencies": {name:metadata.version(name) for name in dependencies}}
>
>
> def relative_files(run, paths):
>     return {str(p.relative_to(run)):c.file_hash(p) for p in paths}
>
>
> def verify_files(run, mapping):
>     for name, expected in mapping.items():
>         if c.file_hash(run / name) != expected:
>             raise ValueError(f"Evidence digest mismatch: {name}")
>
>
> @contextmanager
> def attempt(run, stage):
>     run.mkdir(parents=True, exist_ok=True)
>     with (run / ".active").open("a") as guard:
>         fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
>         path = run / "manifest.json"
>         manifest = c.read(path) if path.exists() else {"completed":{}, "attempts":[]}
>         started = time.time_ns()
>         try:
>             yield manifest
>         except BaseException as exc:
>             manifest["status"] = f"{stage} failed"
>             for invalid in STAGES[STAGES.index(stage):]:
>                 manifest["completed"].pop(invalid, None)
>             failure = dict(stage=stage, error=f"{type(exc).__name__}: {exc}", at_ns=time.time_ns())
>             c.save(run/"failures"/f"{started}.json", failure)
>             # A failed attempt cannot leave a published verdict at the normal entry point.
>             report = run / "Experimental_Readiness_Report.md"
>             if report.exists():
>                 report.rename(run / "failures" / f"{started}-prior-report.md")
>             raise
>         finally:
>             manifest.setdefault("attempts", []).append(dict(stage=stage, started_ns=started,
>                   ended_ns=time.time_ns(), command=sys.argv, status=manifest.get("status")))
>             c.save(path, manifest)
>
>
> def _fixture_validation(run):
>     command = [sys.executable, "-m", "pytest", "-q", str(HERE/"tests")]
>     result = subprocess.run(command, cwd=HERE.parent, text=True, stdout=subprocess.PIPE,
>                             stderr=subprocess.STDOUT)
>     path = run / "validation.json"
>     c.save(path, {"passed":result.returncode == 0,"command":command,"output":result.stdout})
>     if result.returncode:
>         raise ValueError(result.stdout[-4000:])
>     return path
>
>
> def validate(run, manifest, workers):
>     inventory_path = run/"inventory.json"
>     c.save(inventory_path, c.inventory())
>     manifest.update(study="outbox-sufficiency-v1", pilot_revision="bb20ebe",
>         source_revision=subprocess.check_output(["git","rev-parse","HEAD"],cwd=HERE,text=True).strip(),
>         dirty=subprocess.check_output(["git","status","--short"],cwd=HERE,text=True).splitlines(),
>         source_hashes=study_contract(), runtime=environment(),
>         seed_scheme="SHA256 UTF-8 slash-joined 57012026/outbox-sufficiency-v1/condition/partition/index/phase/source, PCG64",
>         fold_seed=c.FOLD_SEED, bootstrap_seed=c.BOOTSTRAP_SEED,
>         clock="signed integer nanoseconds, admissions (application, reference, extra) before completion callbacks; sample after all events through tick",
>         expected={"roots":2400,"development":1200,"protected":1200,"primary_branches":4800,"surprise_branches":800})
>     return [inventory_path, _fixture_validation(run)]
>
>
> def roots(partition):
>     return [row for row in c.inventory() if row["partition"] == partition]
>
>
> def _one_root(task):
>     from .plant import simulate_root
>     run, row, signature = task
>     path = run / "work" / row["partition"] / (row["key"]+".json")
>     if path.exists():
>         wrapper = c.read(path)
>         if wrapper["signature"] != signature or wrapper["digest"] != c.digest(c.canonical(wrapper["data"])):
>             raise ValueError(f"Damaged or incompatible root completion marker: {path}")
>         return wrapper["data"]
>     data = simulate_root(row["condition"], row["partition"], row["index"])
>     c.save(path, dict(signature=signature, digest=c.digest(c.canonical(data)), data=data))
>     return data
>
>
> def _parallel(function, items, workers):
>     if workers == 1:
>         yield from map(function, items)
>     else:
>         with ProcessPoolExecutor(max_workers=workers) as pool:
>             yield from pool.map(function, items, chunksize=4, buffersize=workers*3)
>
>
> def collect(run, rows, signature, workers):
>     part = run / rows[0]["partition"]
>     jobs = ((run,row,signature) for row in rows)
>     c.publish_partition(run, rows, _parallel(_one_root, jobs, workers))
>     paths = [part/"observations.jsonl.gz", part/"evaluator.jsonl.gz"]
>     from .plant import example_trace
>     for row in rows:
>         if row["index"] == 0:
>             path = part/"examples"/(row["key"]+".jsonl.gz")
>             trace = example_trace(row["condition"], row["partition"], 0, "hold")
>             c.write_table(path,[dict(key=row["key"],trace=trace)])
>             paths.append(path)
>     return paths
>
>
> def develop(run, manifest, workers):
>     from .methods import fit_development
>     rows = roots("development")
>     outputs = collect(run, rows, c.digest(c.canonical(manifest["source_hashes"])), workers)
>     fitted = fit_development(list(c.labelled_rows(run, rows)), c.FOLD_SEED)
>     path = run/"development"/"fit.jsonl.gz"
>     c.write_table(path,[dict(key="development-fit",fit=fitted)])
>     return [*outputs, path]
>
>
> def get_fit(run):
>     return next(c.read_table(run/"development"/"fit.jsonl.gz",[{"key":"development-fit"}]))["fit"]
>
>
> def lock(run, manifest, workers):
>     fitted = get_fit(run)
>     path = run/"predictor-lock.json"
>     c.save(path, dict(contracts=manifest["source_hashes"], selected=fitted["selected"],
>          development=manifest["completed"]["develop"], inventory=c.file_hash(run/"inventory.json"),
>          fold_seed=c.FOLD_SEED, bootstrap_seed=c.BOOTSTRAP_SEED))
>     return [path]
>
>
> def write_predictions(run, rows, fitted):
>     from .methods import predict, predict_evaluator
>     # Predictor receives only public measurements. Finish this table before reading the private table.
>     directory = run / "protected"
>     path = directory/"predictions.jsonl.gz"
>     observations = c.read_table(directory/"observations.jsonl.gz", rows)
>     c.write_table(path, (dict(key=v["key"], predictions=predict(fitted["models"],v["history"])) for v in observations))
>     private_path = directory/"evaluator-predictions.jsonl.gz"
>     def evaluator_rows():
>         for record in c.read_table(directory/"evaluator.jsonl.gz",rows):
>             truth = record["truth"]
>             pred = predict_evaluator(fitted["evaluator_models"],record["condition"],truth["demand"],truth["unfinished"])
>             yield dict(key=record["key"], predictions=pred)
>     c.write_table(private_path, evaluator_rows())
>     return [path,private_path]
>
>
> def score_rows(run, rows):
>     public = c.read_table(run/"protected"/"predictions.jsonl.gz",rows)
>     evaluator = c.read_table(run/"protected"/"evaluator-predictions.jsonl.gz",rows)
>     return [dict(row, predictions=dict(pub["predictions"],evaluator=private["predictions"]))
>             for row,pub,private in zip(c.labelled_rows(run,rows),public,evaluator,strict=True)]
>
>
> def evaluate(run, manifest, workers):
>     from .scoring import score
>     frozen_lock = c.file_hash(run/"predictor-lock.json")
>     seal = run/"protected-access.json"
>     if seal.exists() and c.read(seal)["lock"] != frozen_lock:
>         raise ValueError("Protected roots already allocated to another lock")
>     if not seal.exists():
>         c.save(seal,dict(lock=frozen_lock, opened_ns=time.time_ns(),
>                          status="consumed for readiness study; reserve fresh roots for future evaluation"))
>     rows = roots("protected")
>     outputs = collect(run,rows,frozen_lock,workers)
>     fitted = get_fit(run)
>     predictions = write_predictions(run,rows,fitted)
>     scores = score(score_rows(run,rows),fitted["selected"],c.BOOTSTRAP_SEED)
>     path = run/"scores.json"
>     c.save(path,scores)
>     return [seal,*outputs,*predictions,path]
>
>
> def _audit_job(task):
>     from .audit import audit_root
>     row, record = task
>     return dict(key=row["key"], receipt=audit_root(row["condition"],row["partition"],row["index"],record))
>
>
> def audit(run, manifest, workers):
>     from .audit import audit_analysis
>     rows = roots("protected")
>     jobs = zip(rows,c.records(run,rows),strict=True)
>     ledger = run/"protected"/"replay-audit.jsonl.gz"
>     c.write_table(ledger,_parallel(_audit_job,jobs,workers))
>     dev = list(c.labelled_rows(run,roots("development")))
>     result = audit_analysis(dev,score_rows(run,rows),get_fit(run),c.read(run/"scores.json"),
>                             c.FOLD_SEED,c.BOOTSTRAP_SEED)
>     path = run/"independent-audit.json"
>     c.save(path,dict(result,replay_ledger=c.file_hash(ledger),verified=True))
>     return [ledger,path]
>
>
> def execute(stage, run, workers):
>     from .report import report
>     functions = dict(validate=validate,develop=develop,lock=lock,evaluate=evaluate,audit=audit,report=report)
>     run = Path(run).resolve()
>     if run.is_relative_to(PILOT):
>         raise ValueError("Study output path inside frozen pilot")
>     if workers < 1:
>         raise ValueError("Workers must be positive")
>     with attempt(run,stage) as manifest:
>         if manifest.get("source_hashes") and manifest["source_hashes"] != study_contract():
>             raise ValueError("Study inputs changed. Preserve run and use its locked source.")
>         if manifest.get("runtime") and manifest["runtime"] != environment():
>             raise ValueError("Locked study runtime changed")
>         for earlier in STAGES[:STAGES.index(stage)]:
>             verify_files(run,manifest["completed"][earlier])
>         if stage in manifest["completed"]:
>             verify_files(run,manifest["completed"][stage])
>             return
>         outputs = functions[stage](run,manifest,workers)
>         manifest["completed"][stage] = relative_files(run,outputs)
>         manifest["status"] = f"{stage} complete"
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_custody.py`
> - Ran `du -sh [TMP]/aims5701-outbox-* && git branch -vv | head -12`
>
> </details>
>
> The frozen pilot passed all 47 tests, and a clean rerun reproduced its GO verdict across 2,430 compared files. The study implementation is proceeding on separate branches for observation and replay, statistical diagnostics, and independent audit. The protected study roots are still unopened.
>
> <details><summary>Explored 4 files, a search, a list, ran 10 commands</summary>
>
> - Ran `cat > telemetry_sufficiency/tests/test_report_gate.py <<'PY'
> import pytest
> from telemetry_sufficiency import custody
> from telemetry_sufficiency.report import verified_verdict
>
>
> def test_readiness_requires_two_valid_claims_and_external_receipts(tmp_path):
>     scores = {"claims": {"demand": {"passes":True}, "increment":{"passes":False}}}
>     custody.save(tmp_path/"scores.json",scores)
>     custody.save(tmp_path/"independent-audit.json",{"verified":True,"protected_roots":1200,"verdict":"READY WITH LIMITATIONS"})
>     with pytest.raises((ValueError,FileNotFoundError)):
>         verified_verdict(tmp_path)
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_report_gate.py`
>
> - Ran `cat > telemetry_sufficiency/report.py <<'PY'
> """Generate the readiness decision only from reconciled and reviewed evidence."""
> import numpy as np
> from . import PILOT
> from .custody import file_hash, read
>
> LEVELS = ("prior", "age", "current", "history", "evaluator")
>
>
> def verified_verdict(run):
>     scores = read(run/"scores.json")
>     verdict = "READY" if all(scores["claims"][name]["passes"] for name in ("demand","increment")) else "READY WITH LIMITATIONS"
>     audit = read(run/"independent-audit.json")
>     if not audit["verified"] or audit["protected_roots"] != 1200 or audit["verdict"] != verdict:
>         raise ValueError("Independent scientific reconstruction disagrees")
>     pilot = read(run/"pilot-reproduction.json")
>     original = PILOT/"results/frozen/summary/clean-reproduction.json"
>     if not (pilot["passed"] and pilot["verdict"] == "GO" and pilot["original_receipt"] == file_hash(original)
>             and pilot["inventory_sha256"] == read(original)["inventory_sha256"]):
>         raise ValueError("Missing or invalid frozen reproduction")
>     review = read(run/"verification-review.json")
>     if not (review["passed"] and review["audit"] == file_hash(run/"independent-audit.json")
>             and review["lock"] == file_hash(run/"predictor-lock.json") and review["findings"]):
>         raise ValueError("Independent implementation review missing or stale")
>     return verdict
>
>
> def _plots(run, scores):
>     import matplotlib
>     matplotlib.use("Agg")
>     import matplotlib.pyplot as plt
>     from .custody import inventory, labelled_rows
>     directory = run/"plots"
>     directory.mkdir(exist_ok=True)
>     rows = list(labelled_rows(run,[r for r in inventory() if r["partition"]=="protected"]))
>     conditions = ("reference","contention","publisher")
>     fig, axes = plt.subplots(1,2,figsize=(8,3.3),layout="constrained")
>     for ax,field,title in zip(axes,("demand","unfinished"),("Realised query demand (s/s)","Unfinished DB work (s)")):
>         ax.boxplot([[r[field] for r in rows if r["condition"]==cond] for cond in conditions],
>                    tick_labels=conditions,showfliers=False)
>         ax.set_ylabel(title)
>     fig.savefig(directory/"physical-targets.png",dpi=140)
>     plt.close(fig)
>     fig,axes=plt.subplots(1,2,figsize=(8,3.6),layout="constrained")
>     for ax,action in zip(axes,("hold","promote")):
>         ax.plot([0,1],[0,1],color="0.6",linestyle="--")
>         for level in ("age","current","history"):
>             bins=scores["populations"]["all"]["models"][level]["calibration"][action]
>             used=[b for b in bins if b["count"]]
>             ax.plot([b["mean_prediction"] for b in used],[b["event_rate"] for b in used],
>                     marker="o",label=level)
>         ax.set(title=action.capitalize(),xlabel="Mean predicted risk",ylabel="Observed breach rate",
>                xlim=(0,1),ylim=(0,1))
>     axes[-1].legend()
>     fig.savefig(directory/"action-calibration.png",dpi=140)
>     plt.close(fig)
>     fig,axes=plt.subplots(1,2,figsize=(8,2.6),layout="constrained")
>     for ax,claim in zip(axes,("demand","increment")):
>         row=scores["claims"][claim]
>         ax.axvline(0,color="0.6")
>         ax.plot([row["lower"],row["gain"]],[0,0],lw=2)
>         ax.plot(row["gain"],0,"o")
>         ax.set(yticks=[],title=claim.capitalize(),xlabel="Mean squared error reduction")
>         ax.margins(x=.18)
>     fig.suptitle("Score gain and simultaneous one-sided lower bound")
>     fig.savefig(directory/"information-claims.png",dpi=140)
>     plt.close(fig)
>     return sorted(directory.glob("*.png"))
>
>
> def report(run, manifest, workers):
>     verdict = verified_verdict(run)
>     scores = read(run/"scores.json")
>     methods = scores["populations"]["all"]["models"]
>     claims = scores["claims"]
>     comparisons = scores["comparisons"]
>     def comparison(target,baseline,candidate):
>         return next(r for r in comparisons if (r["population"],r["target"],r["baseline"],r["candidate"])
>                     == ("all",target,baseline,candidate))
>     def estimate(r):
>         return f"{r['gain']:+.5f} [{r['lower']:+.5f}, {r['upper']:+.5f}]"
>     figures = _plots(run,scores)
>     text = [
>         "# AIMS5701 · Experimental Readiness Report", "", f"**Verdict — {verdict}.**",
>         "", "## 1. Can the simulator supply legitimate pre-decision telemetry?", "",
>         "Yes, under the passive lifecycle-feed assumption. Each prefix produced twelve five-second aggregates. Rows appeared on commit and remained pending through acknowledgement until their mark completed. Delivery at interval end was idealised for this study. Boundary tests exercised delayed and missing delivery, no completed marks and empty outboxes. The audit independently reconstructed the histories on all 1,200 protected roots.",
>         "", "## 2. Can it compare both actions fairly?", "",
>         "Yes. Hold and promote inherited the same 25% prefix and the same future primitive draws. The independent replay checked applied admissions, cut state, endpoint counts and 800 additional surprise continuations. There was one primary paired future per root. Each pair samples a possible outcome conditional on its prefix.",
>         "", "| Protected population | Neither | Promote only | Hold only | Both | Hold risk | Promote risk | Increment |",
>         "|---|---:|---:|---:|---:|---:|---:|---:|"]
>     for name in ("all","reference","contention","publisher","surprise"):
>         r=scores["populations"][name]
>         cells=r["paired"]
>         rates=r["rates"]
>         text.append(f"| {name} | {cells['neither']} | {cells['promote_only']} | {cells['hold_only']} | {cells['both']} | {rates['hold']:.1%} | {rates['promote']:.1%} | {rates['increment']:+.1%} |")
>     text += ["", "## 3. Do outbox observations predict contention and future promotion harm?", "",
>              "| Confirmatory claim | Development-selected level | Roots | Gain over best constant | Simultaneous lower bound | Supported |",
>              "|---|---|---:|---:|---:|---|"]
>     for name,r in claims.items():
>         text.append(f"| {name} | {r['candidate']} | {r['n']} | {r['gain']:+.6f} | {r['lower']:+.6f} | {'yes' if r['passes'] else 'no'} |")
>     text += ["", "The physical claim compares realised query demand among nominal publishers under reference and elevated query rates. The incremental-risk claim uses all three conditions. Each gain is a reduction in squared error, with one-sided Bonferroni bounds giving approximate 95% familywise coverage conditional on the development lock. The signed outcome includes hold-only breaches with weight −1.",
>              "", "| Diagnostic | Hold Brier | Promote Brier | Increment MSE | Demand RMSE (s/s) | Unfinished work RMSE (s) |", "|---|---:|---:|---:|---:|---:|"]
>     for level in LEVELS:
>         s=methods[level]["scores"]
>         d=f"{s['demand_rmse']:.4f}" if "demand_rmse" in s else "—"
>         u=f"{s['unfinished_rmse']:.4f}" if "unfinished_rmse" in s else "—"
>         text.append(f"| {level} | {s['hold']:.4f} | {s['promote']:.4f} | {s['increment']:.4f} | {d} | {u} |")
>     p=comparison("promote","prior","current")
>     text += ["",f"Current outbox versus the action prior improved promotion Brier score by {estimate(p)} (paired descriptive 95% interval; positive favours current). The evaluator-only model had access to the assigned condition and two physical targets. Its scores quantify the discrimination extracted by that diagnostic and cannot establish an upper bound on predictability.",
>              "", "![Physical targets by condition](plots/physical-targets.png)", "",
>              "![Action risk calibration](plots/action-calibration.png)", "",
>              "## 4. Does observation history improve on the current complete outbox?", "",
>              "| Target | History gain over current [descriptive 95% interval] |", "|---|---:|"]
>     for target in ("hold","promote","increment","demand","unfinished","condition"):
>         text.append(f"| {target} | {estimate(comparison(target,'current','history'))} |")
>     text += ["", "Intervals resample whole roots within condition with fixed fits. An interval crossing zero leaves improvement unresolved. The comparison with a complete current reading controls for the number of available sensor types.",
>              "", "## 5. Is simulator v1 ready to freeze?", ""]
>     if verdict=="READY":
>         text.append("Both protected information claims passed and the validity checks reconciled. The simulator is suitable for a subsequent synthetic forecasting experiment under this workload law. A later particle filter must earn any advantage over the complete current-value and simple temporal baselines on fresh protected histories.")
>     else:
>         unsupported=", ".join(name for name,r in claims.items() if not r["passes"])
>         text.append(f"The validity checks reconciled. The following information claim remains unsupported: {unsupported}. A defensible follow-up asks whether a particle filter improves held-out action-specific and incremental forecasts over these locked baselines under the same bounded sensor law. The present evidence limits the expected gain.")
>     text += ["", "![Score gains and uncertainty](plots/information-claims.png)", "",
>              "The three conditions have equal design weights and fixed 30-second exposures. An unexpected future query increase received identical pre-decision forecasts to its ordinary reference sibling. Its outcomes appear separately above. The scores do not estimate deployment cost, production prevalence or a production gate threshold.",
>              "", "The [machine-readable results](scores.json) contain per-condition comparisons, calibration counts, classifier confusions, overlap and surprise comparisons. The [independent audit](independent-audit.json), [pilot reproduction](pilot-reproduction.json), [predictor lock](predictor-lock.json) and [run manifest](manifest.json) identify the retained evidence."]
>     path = run/"Experimental_Readiness_Report.md"
>     from .custody import atomic
>     atomic(path,lambda stream:stream.write(("\n".join(text)+"\n").encode()))
>     return [path,*figures,run/"verification-review.json",run/"pilot-reproduction.json"]
> PY
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests/test_report_gate.py`
>
> - Ran ````cat > telemetry_sufficiency/__main__.py <<'PY'
> import argparse
> from pathlib import Path
> from .workflow import execute, STAGES
>
>
> def main():
>     parser = argparse.ArgumentParser(description="AIMS5701 telemetry sufficiency study")
>     parser.add_argument("stage", choices=STAGES)
>     parser.add_argument("--run", type=Path, required=True)
>     parser.add_argument("--workers", type=int, default=6)
>     args = parser.parse_args()
>     execute(args.stage, args.run, args.workers)
>
>
> if __name__ == "__main__":
>     main()
> PY
> cat > telemetry_sufficiency/.gitignore <<'EOF'
> __pycache__/
> .pytest_cache/
> results/*/work/
> results/*/.active
> EOF
> cat > telemetry_sufficiency/README.md <<'EOF'
> # Run the outbox telemetry sufficiency study
>
> The [scientific protocol](SCIENTIFIC_SPEC.md) and [engineering contract](IMPLEMENTATION_SPEC.md) define the frozen experiment. Use the pinned CPython 3.14.0 environment in the [pilot reproduction guide](../feasibility_pilot/README.md). Invoke the new study from the repository root.
>
> ```sh
> python=feasibility_pilot/.venv/bin/python
> run=telemetry_sufficiency/results/v1
> "$python" -m pytest -q telemetry_sufficiency/tests
> "$python" -m telemetry_sufficiency validate --run "$run"
> "$python" -m telemetry_sufficiency develop --run "$run"
> "$python" -m telemetry_sufficiency lock --run "$run"
> "$python" -m telemetry_sufficiency evaluate --run "$run"
> "$python" -m telemetry_sufficiency audit --run "$run"
> "$python" -m telemetry_sufficiency.reproduce "$run/pilot-reproduction.json"
> ```
>
> For a clean second evaluation use a fresh run directory and the same source and pinned runtime. Each root uses a private stable seed. Changing worker count preserves the sampling design. The default uses six workers. The protected set is consumed for this study. A rerun is a computational check and contributes no independent evidence.
>
> The audit replays protected roots independently. An independent reviewer also inspects the controller data boundary and records the assessment in `verification-review.json` inside the run directory, with `passed`, review `findings`, and the SHA-256 hashes `audit` and `lock` for `independent-audit.json` and `predictor-lock.json`. A failed review prevents publication. Once the audit and pilot reproduction receipts are present, render the report and its plots.
>
> ```sh
> "$python" -m telemetry_sufficiency report --run "$run"
> ```
>
> The root inventory binds each opaque transport key to its private split and condition. Each split contains compressed newline-delimited JSON observation and evaluator tables. Predictions from permitted histories and evaluator-only models are retained separately. The development fit contains preprocessing values, coefficients, fold predictions and the candidate selection ledger. Stage-level hashes bind every published table. Worker completion markers under `work/` support retries with identical inputs and can be regenerated from the same named streams. Failures and previous publication attempts are preserved under `failures/`.
> EOF
> sed -i '' 's/\*\*Status — awaiting approval\.\*\*/**Status — approved for implementation.**/' telemetry_sufficiency/{SCIENTIFIC_SPEC,IMPLEMENTATION_SPEC}.md
> [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests
> git status --short````
>
> - Ran `which ruff || which black || which uv && git log -1 --oneline codex/outbox-methods && ls [TMP]/aims5701-outbox-methods/telemetry_sufficiency && ls [TMP]/aims5701-outbox-audit/telemetry_sufficiency`
>
> - Ran `cat [TMP]/aims5701-frozen-verification.json | head -c 280 && gh api repos/alistairkung/particle-filter-deployment-gate/issues/6/dependencies/blocked_by --jq '.[].number'`
>
> - Ran `ruff check --select F401 --fix telemetry_sufficiency/*.py telemetry_sufficiency/tests/*.py && ruff format telemetry_sufficiency/*.py telemetry_sufficiency/tests/*.py && [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests && git add telemetry_sufficiency && git commit -m 'Stage protected study custody, verification receipts and reporting for #6'`
>
> - Ran `rg -n 'predict|fold|class|def fit' [TMP]/aims5701-outbox-methods/telemetry_sufficiency/methods.py | tail -25 && rg -n 'within.condition|constant|comparisons' [TMP]/aims5701-outbox-audit/telemetry_sufficiency/audit*.py | tail -12`
>
> - Ran `git show codex/outbox-plant:telemetry_sufficiency/plant.py | tail -135 && git show codex/outbox-plant:telemetry_sufficiency/observation.py | head -100`
>
> <details><summary>Explored 5 files, a search, a list</summary>
>
> - Read `[TMP]/aims5701-outbox-methods/telemetry_sufficiency/methods.py`
> - Searched for `def _key|example_trace|admissions\(` in `plant.py`
> - Read `[TMP]/aims5701-outbox-custody/telemetry_sufficiency/report.py`
> - Read `[TMP]/aims5701-outbox-methods/telemetry_sufficiency/methods.py`
> - Listed files in `scoring.py`
> - Read `[TMP]/aims5701-outbox-plant/telemetry_sufficiency/plant.py`
> - Read `[TMP]/aims5701-outbox-methods/telemetry_sufficiency/scoring.py`
>
> </details>
>
> - Ran `sed -n '1,86p' [TMP]/aims5701-outbox-plant/telemetry_sufficiency/plant.py && env | rg '^(OPENBLAS|OMP|VECLIB)'`
>
> - Ran `rg -n 'protected|development' [TMP]/aims5701-outbox-{plant,audit,methods}/telemetry_sufficiency/tests | head -45`
>
> </details>
>
> <details><summary>Explored a file, a search, ran 3 commands</summary>
>
> <details><summary>Explored a file, a search</summary>
>
> - Searched for `baseline|within|population\]|confusion|return dict\(` in `scoring.py`
> - Read `[TMP]/aims5701-outbox-methods/telemetry_sufficiency/scoring.py`
>
> </details>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('telemetry_sufficiency/report.py')
> s=p.read_text()
> needle='    p = comparison("promote", "prior", "current")'
> s=s.replace(needle,'''    # Pooled gains can arise solely from identifying the assigned condition.
>     text += ["", "| Within-condition gain over its own mean | Demand | Signed increment |",
>              "|---|---:|---:|"]
>     for population in ("reference", "contention", "publisher"):
>         selected_gains = []
>         for target in ("demand", "increment"):
>             entry = next(row for row in comparisons if
>                 (row["population"], row["target"], row["baseline"], row["candidate"]) ==
>                 (population, target, "stratum_mean", claims[target]["candidate"]))
>             selected_gains.append(estimate(entry))
>         text.append(f"| {population} | {selected_gains[0]} | {selected_gains[1]} |")
>     matrix = methods["history"]["confusion"]
>     text += ["", "These descriptive intervals compare each selected forecast to a constant that already knows the condition. Between-condition differences can therefore support a pooled claim even if prediction within each individual condition remains weak.",
>              "", f"The temporal classifier identified {matrix[2][2]}/400 publisher-slowdown roots and {matrix[1][1]}/400 established-contention roots. It labelled {matrix[1][2]} contention roots as publisher slowdown and {matrix[2][1]} publisher roots as contention. Classification answers a separate question from estimating realised query work."]
> '''+needle)
> needle='    if verdict == "READY":'
> s=s.replace(needle,'''    temporal = comparison("increment","current","history")
>     if temporal["lower"] > 0:
>         temporal_interpretation = "The descriptive interval favours history for predicting the signed increment."
>     elif temporal["upper"] < 0:
>         temporal_interpretation = "The descriptive interval favours current measurements for predicting the signed increment."
>     else:
>         temporal_interpretation = "The incremental-risk comparison leaves the added value of history unresolved."
>     text.insert(-2, temporal_interpretation)
> '''+needle)
> p.write_text(s)
> PY
> ruff format telemetry_sufficiency/report.py && [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests
> git add telemetry_sufficiency/report.py && git commit -m 'Report within-condition information and publisher confusions explicitly'`
>
> - Ran `git branch -v | rg 'outbox' && git status --short --branch && cat [TMP]/aims5701-outbox-audit/telemetry_sufficiency/audit.py | tail -15 && ls -la [TMP]/aims5701-outbox-audit/telemetry_sufficiency/tests | tail -10`
>
> - Ran `rg -n 'def execute|source_hashes|def attempt|def audit|outcomes' [TMP]/aims5701-outbox-custody/telemetry_sufficiency/workflow.py && git log -1 --oneline codex/outbox-plant && rg -n 'normal|protected|audit_analysis' [TMP]/aims5701-outbox-audit/telemetry_sufficiency/tests/test_audit.py | tail -12`
>
> </details>
>
> <details><summary>Explored a search, ran 4 commands</summary>
>
> <details><summary>Explored a search</summary>
>
> - Searched for `def _digest|CONFIG|digest|protected` in `audit.py`
>
> </details>
>
> - Ran `git status --short --branch && git log -6 --oneline && git rev-parse bb20ebe && git diff --stat bb20ebe...HEAD | tail -3`
>
> - Ran `feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests`
>
> - Ran `git log --format='%h %s' -6 codex/outbox-methods && git diff --stat bb20ebe...codex/outbox-methods | tail -1 && du -h [TMP]/aims5701-frozen-verification.json`
>
> - Ran `git status --short --branch && rg 'class |def ' [TMP]/aims5701-outbox-audit/telemetry_sufficiency/audit_statistics.py | tail -10 && ls [TMP]/aims5701-outbox-methods/telemetry_sufficiency/tests`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git diff --stat bb20ebe...HEAD | tail -12 && git branch -v | rg 'outbox-audit|outbox-telemetry' && git status --short && gh issue view 2 --json title,url,state`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('telemetry_sufficiency/workflow.py')
> s=p.read_text().replace('fold_seed=c.FOLD_SEED,\n        bootstrap_seed', 'phases=["prefix", "future"],\n        stream_names=["application", "routing", "business", "reference-arrivals", "reference-work", "extra-arrivals", "extra-work"],\n        root_index="decimal, unpadded, 0 through 399",\n        fold_seed=c.FOLD_SEED,\n        bootstrap_seed',1)
> p.write_text(s)
> p=Path('telemetry_sufficiency/report.py')
> s=p.read_text().replace('| Gain over best constant | Simultaneous lower bound | Supported |','| Gain over prior | Gain over best constant | SE | Simultaneous lower bound | Supported |').replace('"|---|---|---:|---:|---:|---|",','"|---|---|---:|---:|---:|---:|---:|---|",').replace("{r['n']} | {r['gain']:+.6f} | {r['lower']:+.6f}","{r['n']} | {r['prior_gain']:+.6f} | {r['gain']:+.6f} | {r['se']:.6f} | {r['lower']:+.6f}")
> p.write_text(s)
> PY
> ruff format telemetry_sufficiency/workflow.py telemetry_sufficiency/report.py
> git add telemetry_sufficiency/workflow.py telemetry_sufficiency/report.py && git commit -m 'Expose seed grammar and claim uncertainty in scientific evidence'`
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `git log -1 --oneline codex/outbox-audit && git log -1 --oneline HEAD && ls [TMP]/aims5701-outbox-audit/telemetry_sufficiency/audit* && sed -n '25,75p' telemetry_sufficiency/workflow.py`
> - Ran `git branch --show-current && git log -1 --oneline codex/outbox-audit && git log -3 --oneline --all | head -3 && rg -n 'validate|F401' CODE_STYLE.md | tail -6`
>
> </details>
>
> <details><summary>Explored a file, a search, ran a command</summary>
>
> <details><summary>Explored a file, a search</summary>
>
> - Searched for `passing|verdict|readonly|protected` in `audit_statistics.py`
> - Read `./telemetry_sufficiency/observation.py`
>
> </details>
>
> - Ran `git log bb20ebe..HEAD --oneline | head -16 && git status --short --branch && git diff --check bb20ebe...HEAD && git diff --exit-code bb20ebe -- feasibility_pilot`
>
> </details>
>
> <details><summary>Explored 2 files, ran 2 commands</summary>
>
> - Ran `cat telemetry_sufficiency/tests/test_audit.py | tail -65 && git diff --numstat bb20ebe...HEAD | tail -8`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json
> r=json.loads(Path('[TMP]/aims5701-frozen-verification.json').read_text())
> print(r['passed'],r['files_compared'],r['verdict'],r['inventory_sha256'])
> PY`
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./telemetry_sufficiency/tests/test_audit.py`
> - Read `./telemetry_sufficiency/__init__.py`
>
> </details>
>
> </details>
>
> All three implementation workstreams are integrated. Fixture tests now detect an altered forecast, a swapped history, a leaked private field, and a one-write error in a breach window. Before opening protected outcomes, I’m fixing two publication checks the reviewers found: a failed repeat reproduction could leave an old report visible, and a text value of `"false"` could be mistaken for review approval.
>
> <details><summary>Ran a command</summary>
>
> - Ran `git status --short && gh api repos/alistairkung/particle-filter-deployment-gate/issues/2/sub_issues --jq '.[] | [.number,.state] | @tsv' && sysctl -n hw.ncpu`
>
> </details>
>
> <details><summary>Explored 2 files, ran 2 commands</summary>
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./telemetry_sufficiency/audit.py`
> - Read `./telemetry_sufficiency/tests/test_report_gate.py`
>
> </details>
>
> - Ran `feasibility_pilot/.venv/bin/python - <<'PY'
> from telemetry_sufficiency.plant import simulate_root
> from telemetry_sufficiency.audit import audit_root
> from time import monotonic
> start = monotonic()
> total = 0
> for condition in ['reference','contention','publisher']:
>     for index in (5,14,39,91):
>         root = simulate_root(condition,'fixture',index)
>         result = audit_root(condition,'fixture',index,root)
>         total += result['branches']
> print(f'Independent fixture replay: 12 roots, {total} branches, {monotonic()-start:.1f}s')
> PY`
>
> - Ran `git status --short --branch && ls -la telemetry_sufficiency/results 2>/dev/null || true && git status --short --branch`
>
> </details>
>
> Subagent action
>
> Action: wait
> Status: completed
> Receiver threads: 0
>
> <details><summary>Explored a file, ran 8 commands</summary>
>
> - Ran `ls -lh [TMP]/aims5701-frozen-verification.json && git status --short --untracked-files=no -- feasibility_pilot`
>
> - Ran `git status --short --branch && git worktree list && git diff bb20ebe...HEAD --name-only | wc -l`
>
> - Ran `git diff --stat && sed -n '1,110p' telemetry_sufficiency/report.py | head -55`
>
> - Ran `mkdir -p telemetry_sufficiency/results/v1 && cp -n [TMP]/aims5701-frozen-verification.json telemetry_sufficiency/results/v1/pilot-reproduction.json && git status --short --branch && ls -l telemetry_sufficiency/results/v1`
>
> - Ran `feasibility_pilot/.venv/bin/python -c 'import os, platform; print(os.cpu_count(), platform.machine())' && git log -1 --oneline codex/outbox-custody`
>
> - Ran `git diff --stat && rg -n 'stratum_mean|overlap|surprise|finite|_require' telemetry_sufficiency/report.py | tail -10`
>
> - Ran `ls telemetry_sufficiency && cat telemetry_sufficiency/receipts.py 2>/dev/null | tail -100`
>
> <details><summary>Explored a file</summary>
>
> - Read `./telemetry_sufficiency/verification.py`
>
> </details>
>
> - Ran `git status --short --branch && git status --short --branch`
>
> </details>
>
> Subagent action
>
> Action: wait
> Status: completed
> Receiver threads: 0
>
> <details><summary>Ran a command</summary>
>
> - Ran `git log -1 --oneline codex/outbox-custody && ls telemetry_sufficiency/results/v1 && ls [TMP]/aims5701-outbox-custody/telemetry_sufficiency/tests | wc -l`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git log -1 --oneline codex/outbox-custody && git status --short --branch`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `rg -n 'verified_verdict|verify_report|dict\(result|replay_ledger|development_roots|def reproduce' [TMP]/aims5701-outbox-custody/telemetry_sufficiency/{report,workflow,reproduce}.py | tail -10 && git rev-parse --short codex/outbox-custody`
>
> </details>
>
> Subagent action
>
> Action: wait
> Status: completed
> Receiver threads: 0
>
> <details><summary>Ran a command</summary>
>
> - Ran `git diff --stat 6388acc..861d5b5 && cat telemetry_sufficiency/results/v1/pilot-reproduction.json | head -c 90`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git merge-base --is-ancestor 861d5b5 HEAD && git rev-parse --short HEAD`
>
> </details>
>
> Both reviewers cleared the fixes, and the integrated suite now has 68 passing tests. The study run has started. It will fit on the 1,200 development roots, lock the predictors, evaluate the 1,200 protected roots once, and independently replay every protected branch before publication.
>
> <details><summary>Ran 4 commands</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json
> run=Path('telemetry_sufficiency/results/v1')
> print(sorted(x.name for x in run.iterdir()))
> if (run/'manifest.json').exists():
>     m=json.loads((run/'manifest.json').read_bytes())
>     print(m.get('status'),list(m['completed']))
> print('Completed development roots:',len(list((run/'work/development').glob('*.json'))))
> PY`
> - Ran `git status --short --branch && git diff --exit-code bb20ebe -- feasibility_pilot && du -sh telemetry_sufficiency/results/v1/work && ls -1 telemetry_sufficiency/results/v1`
> - Ran `python3 - <<'PY'
> import json
> from pathlib import Path
> r=Path('telemetry_sufficiency/results/v1')
> print(json.loads((r/'manifest.json').read_text())['status'], 'dev roots',sum(1 for _ in (r/'work/development').glob('*.json')), 'protected roots',sum(1 for _ in (r/'work/protected').glob('*.json')))
> PY`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json
> r=Path('telemetry_sufficiency/results/v1')
> m=json.loads((r/'manifest.json').read_bytes())
> print(m['status'], sorted(m['completed']))
> print('protected completion markers',len(list((r/'work/protected').glob('*.json'))))
> if (r/'predictor-lock.json').exists(): print('locked development selections',json.loads((r/'predictor-lock.json').read_bytes())['selected'])
> PY`
>
> </details>
>
> Development is complete. The lock records the history model as the development-selected candidate for both information claims. Protected evaluation is underway. The comparison against the complete current snapshot will still be reported separately, whether or not either claim passes.
>
> <details><summary>Ran a command</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json
> r=Path('telemetry_sufficiency/results/v1')
> m=json.loads((r/'manifest.json').read_bytes())
> print(m['status'], sorted(m['completed']),len(list((r/'work/protected').glob('*.json'))))
> print('scores sealed', (r/'scores.json').exists())
> PY`
>
> </details>
>
> <details><summary>Ran 5 commands</summary>
>
> - Ran `python3 - <<'PY'
> import json
> r=json.load(open('telemetry_sufficiency/results/v1/scores.json'))
> print(r['claims'])
> for pop in ('reference','contention','publisher','all','surprise'):
>  p=r['populations'][pop]; print(pop,p['paired'],p['rates'])
> for v in r['comparisons']:
>  if v['population']=='all' and v['target'] in ('increment','promote','demand'): print(v)
> PY`
> - Ran `python3 - <<'PY'
> import json
> s=json.load(open('telemetry_sufficiency/results/v1/scores.json'))
> for r in s['comparisons']:
>  if r['baseline']=='stratum_mean' and r['candidate']=='history': print(r['population'],r['target'], *(round(r[x],6) for x in ('gain','lower','upper')))
> for k,m in s['populations']['all']['models'].items(): print(k,m['scores'])
> print(s['populations']['all']['models']['history']['confusion'])
> PY`
> - Ran `for stage in validate develop lock evaluate audit
> do
>   feasibility_pilot/.venv/bin/python -m telemetry_sufficiency "$stage" --run telemetry_sufficiency/results/v1 --workers 8 || exit 1
> done`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json
> r=Path('telemetry_sufficiency/results/v1')
> for p in ('independent-audit.json','manifest.json'):
>  m=json.loads((r/p).read_bytes())
>  print(m if p.startswith('independent') else (m['status'],list(m['completed'])))
> PY
> du -sh telemetry_sufficiency/results/v1/* | sort -h`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import gzip,json,hashlib
> r=Path('telemetry_sufficiency/results/v1')
> m=json.loads((r/'manifest.json').read_text())
> for stage,files in m['completed'].items():
>  for name,digest in files.items():
>   assert hashlib.sha256((r/name).read_bytes()).hexdigest()==digest,name
> with gzip.open(r/'protected/replay-audit.jsonl.gz') as f:
>  rows=[json.loads(l) for l in f]
> print('Independent replay:', len(rows),'root ledgers,', sum(x['receipt']['branches'] for x in rows),'branches')
> print('Lock check:',json.loads((r/'protected-access.json').read_text())['lock']==hashlib.sha256((r/'predictor-lock.json').read_bytes()).hexdigest())
> PY`
>
> </details>
>
> Subagent action
>
> Action: wait
> Status: completed
> Receiver threads: 0
>
> <details><summary>Ran a command</summary>
>
> - Ran `git status --short --branch && rg -n 'Interpret|improve|largest|SE|overlap|shock|floors|ceiling' telemetry_sufficiency/report.py | tail -18`
>
> </details>
>
> The protected results support both predeclared information claims. The historical outbox readings improved promotion-breach forecasts over the current snapshot, but their added value for the *incremental* risk remains uncertain. The independent audit replayed all 3,200 protected branches and reproduced the scores. I’m checking the final report and evidence bundle before closing the tickets.
>
> <details><summary>Explored a file, a search</summary>
>
> - Searched for `verify_pilot_receipt|original_receipt|commands|elapsed` in `verification.py`
> - Read `./telemetry_sufficiency/verification.py`
>
> </details>
>
> Subagent action
>
> Action: wait
> Status: completed
> Receiver threads: 0
>
> <details><summary>Ran 8 commands</summary>
>
> - Ran `feasibility_pilot/.venv/bin/python - <<'PY'
> from pathlib import Path
> from telemetry_sufficiency.custody import save,file_hash
> r=Path('telemetry_sufficiency/results/v1')
> audit=file_hash(r/'independent-audit.json')
> lock=file_hash(r/'predictor-lock.json')
> assert audit=='ad1deb7db2580b5b19708dfcdc726f496ff61f85b6e71bf4a6ece741f92b91fc'
> assert lock=='c184d8d30b15c02c4939b71563ac8e01990d2ad5e108e791b40c57c54a5d4914'
> save(r/'verification-review.json',dict(passed=True,audit=audit,lock=lock,
>   review_scope='Independent standards, spec and protected-evidence reviews',
>   findings=[
>   'Pre-unblinding public prediction reproduced with file access disabled after changes to private condition, score, physical targets and evaluator parameters. Four forecasts unchanged.',
>   'Standards and specification reviews rechecked failed-reproduction invalidation, frozen path guards, strict approval booleans, archived manifests, shared condition order, and quantitative reporting. All material findings closed.',
>   'Both out-of-fold selections independently reconstructed as history. Protected evaluation opened after lock. Each of the 1200 protected root IDs and 3200 branch endpoints agreed with the retained evidence.',
>   'Independent review matched the full ledger, 25491716 admissions, 64800 forecast quantities and 77 comparisons; pilot GO reproduced across 2430 compared files.',
>   'Realised-demand gain 0.000834329 with simultaneous lower bound 0.000725034, signed increment gain 0.003591205 with lower bound 0.000325930. Both passed. Within-condition gains over their own means were negative. Temporal gain versus current for signed risk remained unresolved.',
>   'Final independent evidence review passed and supported READY under the prespecified synthetic mixture.'
>   ]))
> PY
> feasibility_pilot/.venv/bin/python -m telemetry_sufficiency report --run telemetry_sufficiency/results/v1`
> - Ran `cat telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md && git status --short --branch`
> - Ran `feasibility_pilot/.venv/bin/python - <<'PY'
> from telemetry_sufficiency.custody import read
> from telemetry_sufficiency.workflow import verify_files
> from pathlib import Path
> import re
> r=Path('telemetry_sufficiency/results/v1')
> m=read(r/'manifest.json'); assert m['status']=='report complete'
> for entries in m['completed'].values():verify_files(r,entries)
> p=r/'Experimental_Readiness_Report.md'
> for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):assert (r/link).is_file(),link
> print('Validated all six stage inventories, report links and report-complete status')
> PY
> git diff --exit-code bb20ebe -- feasibility_pilot`
> - Ran `git ls-files --others --exclude-standard | wc -l && git -C [TMP]/aims5701-outbox-custody status --short && git -C [TMP]/aims5701-outbox-methods status --short && git -C [TMP]/aims5701-outbox-audit status --short && git -C [TMP]/aims5701-outbox-plant status --short`
> - Ran `git add telemetry_sufficiency/results/v1 && git diff --cached --check && git commit -m 'Retain audited outbox sufficiency evidence and READY report for #2 and #6' && git rev-parse --short HEAD`
> - Ran `git worktree remove [TMP]/aims5701-outbox-plant && git worktree remove [TMP]/aims5701-outbox-methods && git worktree remove [TMP]/aims5701-outbox-audit && git worktree remove [TMP]/aims5701-outbox-custody && git worktree list && git status --short --branch`
> - Ran `for ticket in 3 4 5 6 2; do gh issue close "$ticket" --reason completed || exit 1; done`
> - Ran `gh issue list --state all --limit 10 --json number,state --jq '.[] | [.number,.state] | @tsv' && git status --short --branch`
>
> </details>
>
> Viewed 3 images
</details>

**Verdict: READY.** Simulator v1 is suitable for the planned particle-filter experiment under the tested workload and five-second outbox observation contract. [Experimental Readiness Report](./telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md)

The simulator delivered time-causal outbox histories and fairly compared 25% hold with 60% promotion. Independent verification replayed all **3,200 protected branches** and reconstructed their observations and breach outcomes. Among 1,200 ordinary pairs, promotion breached in 835, and holding avoided 370 of those breaches. [Independent audit](./telemetry_sufficiency/results/v1/independent-audit.json)

**Both predeclared information claims passed.** Outbox history reduced mean squared error against the best constant forecast by **0.000834** for realised background demand and **0.003591** for incremental promotion risk. Their simultaneous lower bounds were positive. The gains came from distinguishing operating conditions. Within each condition, its own mean outperformed the selected model on both targets. [Protected results](./telemetry_sufficiency/results/v1/scores.json)

**Temporal history improved absolute breach forecasts for both actions.** Its added value over the complete current snapshot for *incremental* risk remains unresolved: the MSE gain was **0.00146**, with a descriptive 95% interval of **−0.00076 to +0.00362**. That is the comparison a later particle filter must earn on fresh protected histories.

All **68 study tests** and **47 pilot tests** passed. The frozen pilot reproduced its GO verdict across **2,430 compared files**. The report, plots, and machine-readable evidence are committed on the clean local branch `codex/outbox-telemetry-sufficiency` at `624541b`. All five study tickets are closed. [Reproduction receipt](./telemetry_sufficiency/results/v1/pilot-reproduction.json) · [Run guide](./telemetry_sufficiency/README.md)

> \# AIMS5701 — Telemetry Sufficiency Closeout, Parquet Migration and Simulator v1 Preparation\
> \
> Thank you. I accept the \*\*READY\*\* verdict as the reported outcome of the completed telemetry-sufficiency study, subject to the final repository and evidence review.\
> \
> Before starting particle filtering, I want to close out this research milestone properly and address the current experimental-results storage architecture.\
> \
> This is an authorised implementation and documentation assignment. Work autonomously on routine engineering decisions, but preserve the established scientific results and stop for review before merging or tagging.\
> \
> \## 1. Context and scope\
> \
> Repository: \`alistairkung/particle-filter-deployment-gate\`\
> \
> Current telemetry branch: \`codex/outbox-telemetry-sufficiency\`\
> \
> Reported commit: \`624541b\`\
> \
> Feasibility PR: https\://github.com/alistairkung/particle-filter-deployment-gate/pull/1\
> \
> Follow repository-root \`CODE_STYLE.md\`.\
> \
> We have completed:\
> \
> \- Feasibility pilot: \*\*GO\*\*.\
> \- Telemetry sufficiency study: \*\*READY\*\*.\
> \- Independent scientific verification of both milestones.\
> \
> Our next research milestone will be particle filtering and counterfactual risk forecasting.\
> \
> \*\*Do not begin that next milestone yet.\*\*\
> \
> \## 2. First, verify the current repository state\
> \
> Before making changes:\
> \
> 1\. Inspect the active branch, working tree, commits and outstanding PRs.\
> 2\. Verify that the reported telemetry-sufficiency commit exists and contains the complete study.\
> 3\. Confirm the dependency relationship between the feasibility and telemetry branches.\
> 4\. Confirm all relevant scientific specifications, reports, machine-readable outputs and reproducibility receipts are committed.\
> 5\. Identify any local-only files or references that would break after checkout on a fresh machine.\
> \
> Do not assume that locally committed work has already been pushed or merged.\
> \
> Preserve all existing scientific evidence.\
> \
> \## 3. Formal telemetry-sufficiency milestone closeout\
> \
> The existing report at:\
> \
> \`telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md\`\
> \
> must remain the authoritative quantitative report for this milestone.\
> \
> Review its contents against the retained machine-readable results and independent audit.\
> \
> Ensure the repository has a clear navigation path from the root README to:\
> \
> \- The feasibility-pilot report.\
> \- The telemetry-sufficiency specification.\
> \- The Experimental Readiness Report.\
> \- The study's reproducibility instructions.\
> \- The independent verification evidence.\
> \- The forthcoming particle-filter milestone.\
> \
> If the root README is missing, create a concise project overview.\
> \
> \### Required scientific findings\
> \
> Preserve the following results accurately.\
> \
> \*\*Experimental validity\*\*\
> \
> \- Time-causal five-second outbox observations.\
> \- Matched hold/promote counterfactual continuations.\
> \- Independent reconstruction of 3,200 protected branches.\
> \- 1,200 ordinary protected root pairs.\
> \- 835 promotion breaches, of which 370 were avoided by holding under the matched counterfactual futures.\
> \- All 68 telemetry-study tests and 47 feasibility-pilot tests passed.\
> \- The frozen feasibility pilot reproduced its GO verdict across 2,430 compared files.\
> \
> \*\*Supported information claims\*\*\
> \
> \- Realised background-demand MSE improvement against the best constant forecast: \*\*0.000834\*\*.\
> \- Incremental promotion-risk MSE improvement against the best constant forecast: \*\*0.003591\*\*.\
> \- Both predeclared claims passed their simultaneous lower-bound criteria.\
> \
> \*\*Important limitations\*\*\
> \
> \- Much of the pooled predictive improvement came from distinguishing operating conditions.\
> \- Within-condition prediction was weak; condition-specific constant predictors outperformed the selected outbox model on both primary information targets.\
> \- Publisher-specific slowdown was unusually distinguishable in the synthetic dataset.\
> \- Temporal history improved absolute hold and promote breach forecasts.\
> \- The incremental-risk improvement of history over the complete current snapshot was \*\*0.00146\*\*, with a descriptive 95% interval of \*\*−0.00076 to +0.00362\*\*.\
> \- Therefore, the added value of temporal history for incremental-risk prediction remains unresolved.\
> \- An evaluator-only model with access to privileged physical state performed better.\
> \- An unexpected post-decision background-demand increase cannot be anticipated from otherwise identical pre-decision telemetry.\
> \
> Do not present READY as evidence that particle filtering already works or improves deployment decisions.\
> \
> The READY result applies to experimental suitability under the tested synthetic workload and observation contract.\
> \
> \### Required milestone record\
> \
> Create a concise, durable milestone closeout document outside the generated results directory, following existing repository conventions.\
> \
> For example:\
> \
> \`docs/milestones/002-telemetry-sufficiency.md\`\
> \
> It should reference the authoritative readiness report rather than duplicate its full tables.\
> \
> Record the research question, experimental protocol, verdict, supported claims, unresolved questions, independent-review status, evidence locations and next milestone.\
> \
> Preserve the original report, plots and machine-readable scientific findings.\
> \
> \## 4. Refactor experimental evidence storage to Parquet\
> \
> The current implementation creates thousands of individual per-root JSON and NPZ files.\
> \
> I want a conventional, maintainable research-data layout before merging the outstanding milestones.\
> \
> Use:\
> \
> \- \*\*Parquet\*\* for canonical tabular experimental evidence.\
> \- \*\*JSON\*\* for small manifests, summaries, audit receipts and other metadata.\
> \- \*\*TOML\*\* for frozen scientific configuration.\
> \- \*\*PyArrow or DuckDB\*\* for consolidation and analysis where appropriate.\
> \
> No PostgreSQL, Docker Compose or persistent database service is required.\
> \
> \### Scope\
> \
> Apply the storage migration to both:\
> \
> \- \`feasibility_pilot/\`\
> \- \`telemetry_sufficiency/\`\
> \
> Do not change the simulator's scientific behaviour.\
> \
> \### Design requirements\
> \
> Inspect actual record schemas before designing tables.\
> \
> Preserve:\
> \
> \- Root, condition and branch identities.\
> \- Matched counterfactual relationships.\
> \- Development/protected partition membership.\
> \- Five-second observation measurements.\
> \- Measurement and availability timestamps.\
> \- Missing and undefined observation semantics.\
> \- Window-level breach counts.\
> \- Scored-cohort membership.\
> \- Individual write-latency values and censor flags.\
> \- Evaluator-only physical targets.\
> \- Prediction values and model identities.\
> \- Input seeds and configuration references.\
> \
> Maintain an explicit schema version.\
> \
> Do not silently convert exact integer nanosecond timestamps to lossy floating-point representations.\
> \
> Prefer a small set of typed, compressed datasets over thousands of tiny Parquet files.\
> \
> \### Execution architecture\
> \
> Refactor the output pipeline so future experiments may still use temporary per-root files for parallel execution and safe retries, but successful completed runs are consolidated into canonical datasets.\
> \
> Requirements:\
> \
> \- Deterministic root-to-seed mapping.\
> \- Safe interrupted-run recovery.\
> \- Atomic or otherwise verified publication.\
> \- Duplicate and missing-root detection.\
> \- Schema validation.\
> \- Independent audit compatibility.\
> \- Reproducible report generation.\
> \- Clear separation between controller-visible and evaluator-only records.\
> \
> Keep the changes proportionate to this research project. Avoid building a generic data-platform framework.\
> \
> \## 5. Preserve original evidence before migration\
> \
> Before replacing source result files:\
> \
> 1\. Identify the exact commits containing the original feasibility and telemetry evidence.\
> 2\. Record those commits in the migration documentation.\
> 3\. Preserve immutable references or independently verified archival copies of the original datasets.\
> 4\. Record source file counts, record counts, schemas and integrity hashes.\
> 5\. Verify that all required evidence has been migrated.\
> 6\. Ensure the original results remain recoverable.\
> \
> Do not rewrite Git history or force-push to eliminate historical blobs.\
> \
> If repository size remains large because historical Git objects remain, document that separately.\
> \
> \*\*Do not delete the original evidence until the converted outputs have passed independent equivalence verification.\*\*\
> \
> \## 6. Independent scientific equivalence\
> \
> The storage migration must not alter any scientific conclusions.\
> \
> \### Feasibility pilot\
> \
> Reconstruct and verify:\
> \
> \- All C0 analytical checks.\
> \- C1 equal-work placebo.\
> \- C2/C3 paired outcomes and risk differences.\
> \- C4 overload measurements.\
> \- C5 write-health and outbox-deterioration results.\
> \- Write latencies and censoring.\
> \- Confidence bounds.\
> \- Original GO verdict.\
> \
> \### Telemetry sufficiency\
> \
> Reconstruct and verify:\
> \
> \- All root and condition assignments.\
> \- All controller-visible observation histories.\
> \- Observation availability and missing-value semantics.\
> \- Matched hold/promote outcomes.\
> \- All stored diagnostic predictions.\
> \- Brier scores and incremental-risk MSE.\
> \- Confirmatory information claims and uncertainty bounds.\
> \- Within-condition analyses.\
> \- Surprise-condition comparisons.\
> \- Original READY verdict.\
> \
> Use exact equality for identities, discrete outcomes and stored numerical values wherever possible.\
> \
> For any floating-point differences, report the origin and apply a predeclared tight tolerance.\
> \
> Do not consider matching row counts alone sufficient.\
> \
> Produce a machine-readable equivalence receipt and a concise human-readable verification summary.\
> \
> The verification must be independent enough to detect errors in the converter, rather than relying entirely on the same conversion logic.\
> \
> \## 7. Update all affected tooling\
> \
> Refactor the relevant:\
> \
> \- Storage writers and readers.\
> \- Experiment runners.\
> \- Result manifests.\
> \- Report generators.\
> \- Independent audit tools.\
> \- Reproduction scripts.\
> \- Tests.\
> \- READMEs and result links.\
> \
> A fresh checkout should be able to regenerate the scientific reports from the consolidated evidence without requiring thousands of individual root JSON files.\
> \
> Preserve the original experiment configurations and random seeds.\
> \
> Do not rerun with new seeds and substitute those results for the original evidence.\
> \
> Add tests for schema validation, round trips, timestamp precision, missing observations, root pairing, partition separation, incomplete runs, retries and report equivalence.\
> \
> \## 8. Prepare simulator v1 for a later root-level promotion\
> \
> We have also decided that reusable simulator machinery should eventually live in a root-level package, rather than remaining conceptually owned by \`feasibility_pilot/\`.\
> \
> However, \*\*do not perform that extraction in this task\*\*.\
> \
> The intended future structure is approximately:\
> \
> \`\`\`text\
> particle-filter-deployment-gate/\
> ├── simulator/                 # Future reusable physical model\
> ├── feasibility_pilot/         # Historical research milestone\
> ├── telemetry_sufficiency/     # Historical research milestone\
> ├── docs/\
> ├── CODE_STYLE.md\
> └── README.md\
> \`\`\`\
> \
> The current task should document:\
> \
> \- Which simulation modules are reusable.\
> \- Which components are specific to experiments.\
> \- Which interfaces future particle filtering will need.\
> \- Which scientific invariants must remain unchanged.\
> \- Which regression tests will guard the extraction.\
> \
> Prepare a short simulator-v1 promotion plan, but leave implementation to a separate PR.\
> \
> \## 9. Simulator freeze policy\
> \
> The scientific content of simulator v1 is now ready to freeze, subject to completion of storage verification and milestone closeout.\
> \
> The frozen baseline must include:\
> \
> \- Shared FIFO database scheduling.\
> \- Ruby and Java synchronous workload semantics.\
> \- Shared transactional-outbox lifecycle.\
> \- Background-query workload assumptions.\
> \- Deterministic input streams.\
> \- Matched counterfactual replay.\
> \- Time-causal five-second outbox observation contract.\
> \- Separation of permitted telemetry and evaluator-only ground truth.\
> \
> Document the exact source commit and research specifications defining that baseline.\
> \
> Do not tag an incomplete or unmerged revision.\
> \
> After the relevant PRs are merged and the physical simulator has been promoted and verified, we can approve a stable simulator tag such as \`simulator-v1.0.0\`.\
> \
> Do not create that tag without explicit approval.\
> \
> Any future change to physical or observation semantics must be documented as a scientific revision with regression evidence.\
> \
> \## 10. Protected-data integrity\
> \
> The telemetry-sufficiency protected evaluation results have already been inspected.\
> \
> They are historical evidence, \*\*not an untouched final test set for the particle-filter experiment\*\*.\
> \
> The particle-filter phase must use fresh, independent protected roots.\
> \
> Keep complete root families together during partitioning.\
> \
> Do not use protected data to tune future estimators, observation likelihoods, thresholds or model selection.\
> \
> Document this restriction prominently in the milestone closeout and simulator-freeze notes.\
> \
> \## 11. Synchronise MSc learning records\
> \
> Review the separate repository:\
> \
> \`alistairkung/msc-ai-learning\`\
> \
> Follow its existing AIMS5701 learning-state synchronisation workflow.\
> \
> Prepare a focused PR recording:\
> \
> \- Feasibility pilot GO.\
> \- Telemetry sufficiency READY.\
> \- Supported statistical information claims.\
> \- Key negative and inconclusive findings.\
> \- Links to the original scientific reports.\
> \- Storage migration and simulator-v1 freeze status.\
> \- Next milestone: particle filtering and baseline comparisons.\
> \- AIMS5701 final-project deadline: 24 December 2026.\
> \
> Do not duplicate large experimental datasets into the learning repository.\
> \
> If the workflow requires updating project logs, progress files, handover records or a dashboard, follow the canonical instructions and run their validation checks.\
> \
> Do not claim the simulator tag exists until it has actually been created.\
> \
> \## 12. PR strategy\
> \
> Inspect branch dependencies first.\
> \
> Prefer small, reviewable changes while keeping the research timeline practical.\
> \
> At minimum, separate the logical concerns in commits:\
> \
> 1\. Scientific milestone documentation.\
> 2\. Dataset schemas and conversion.\
> 3\. Storage readers/writers and tooling migration.\
> 4\. Equivalence verification and regression tests.\
> 5\. Documentation and reproduction-command updates.\
> \
> Determine whether to amend the existing PRs or prepare a dedicated storage-migration PR based on their actual branch ancestry.\
> \
> Do not accidentally duplicate telemetry work on the feasibility PR.\
> \
> Push branches and open appropriately scoped PRs where permissions allow.\
> \
> Do not merge PRs or create the simulator tag without explicit approval.\
> \
> \## 13. Required completion report\
> \
> When finished, report:\
> \
> 1\. Exact repository branches and commits reviewed.\
> 2\. Scientific closeout files written.\
> 3\. Storage layout before and after.\
> 4\. File-count and byte-size reduction.\
> 5\. Full test results.\
> 6\. Scientific equivalence verification results.\
> 7\. Evidence that both original verdicts remain unchanged.\
> 8\. Simulator v1 promotion plan.\
> 9\. PR links and recommended merge order.\
> 10\. MSc learning-state synchronisation status.\
> 11\. Any unresolved scientific or engineering blockers.\
> \
> Do not merely state that conversion succeeded. Show the evidence.\
> \
> \## 14. Explicit exclusions\
> \
> Do not:\
> \
> \- Implement a particle filter.\
> \- Change the research hypotheses.\
> \- Retune the simulator.\
> \- Change random seeds or replicate budgets.\
> \- Modify the frozen scientific endpoints.\
> \- Add experiments.\
> \- Build real microservices or infrastructure.\
> \- Introduce Docker Compose or PostgreSQL.\
> \- Rewrite Git history.\
> \- Merge unapproved PRs.\
> \- Create an unapproved simulator tag.\
> \
> The objective is to leave us with \*\*two completed, reproducible research milestones; a manageable, conventional experimental-data format; and a clean foundation for the particle-filter study\*\*.\
> \
> Proceed autonomously with the authorised documentation and storage work.\
> \
> Stop after producing the completion report and PRs for my review.

<details><summary>25 previous messages</summary>

> I’ll verify the local and remote branch tips, PR bases, and committed evidence before changing anything. Then I’ll inventory the actual records, preserve their source commits, and use independent value-level comparisons to decide when the legacy files can be removed. I’ll use the PR skill for the research and MSc review submissions.
>
> <details><summary>Ran 4 commands</summary>
>
> - Ran `git ls-tree -r --name-only 624541b | rg '(SPEC\.md|REPORT\.md|Report\.md|reproduction.json|independent-audit.json|verification-review.json|scores.json|manifest.json|\.parquet$)' | tail -40 && git status --ignored --short | head -40 && rg -n '/Users/|[TMP]/|codex://|\.venv' -g '*.md' | cut -c 1-175 | head -32 && cat CODE_STYLE.md`
> - Ran `git status --short --branch && git remote -v && git branch -avv && git ls-remote --heads origin && git merge-base --is-ancestor bb20ebe 624541b && git log -1 --format='%H %T %s' 624541b && git log -1 --format='%H %T %s' bb20ebe && git worktree list`
> - Ran `ls [HOME]/projects && gh repo view alistairkung/msc-ai-learning --json nameWithOwner,defaultBranchRef,url && feasibility_pilot/.venv/bin/python -m pip show pyarrow duckdb && du -sh feasibility_pilot/results/* telemetry_sufficiency/results/v1`
> - Ran `gh pr list --state all --limit 50 --json number,url,baseRefName,headRefName,state,title && gh pr view 1 --json headRefOid,baseRefOid,mergeStateStatus && cat [HOME]/.agents/skills/pr/SKILL.md && cat AGENTS.md docs/agents/issue-tracker.md`
>
> </details>
>
> PR #1 contains only the feasibility pilot. The telemetry commit is a complete local descendant of that PR and has no remote branch yet. I’ll publish it as a stacked PR, then base a separate Parquet migration PR on the telemetry closeout. I’ll use the established implement-spec and code-review workflow with separate ownership for each study and an independent equivalence check. All PRs will remain open for review.
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran `git -C [HOME]/projects/msc-ai-learning status --short --branch && git -C [HOME]/projects/msc-ai-learning remote -v && ls -la [HOME]/projects/msc-ai-learning && rg --files --hidden -g '!.git' [HOME]/projects/msc-ai-learning | rg -i 'agents\.md|sync|progress|dashboard|handover|aims5701' | head -75`
> - Ran `cat README.md && git ls-files 'feasibility_pilot/results/frozen/*' | wc -l && git ls-files 'telemetry_sufficiency/results/v1/*' | wc -l && git show 624541b:telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md | head -38 && cat telemetry_sufficiency/__init__.py && ls [TMP] | rg 'aims5701' | head`
> - Ran `feasibility_pilot/.venv/bin/python -m pip index versions pyarrow | head -2 && git ls-files feasibility_pilot/results | cut -d/ -f3 | sort | uniq -c && git ls-files telemetry_sufficiency/results | head -35`
>
> </details>
>
> <details><summary>Explored 4 files, a search, a list, ran 27 commands</summary>
>
> - Ran `git clone --depth 1 https://github.com/alistairkung/msc-ai-learning.git [TMP]/aims5701-learning-closeout-nov25`
>
> - Ran `gh repo view --json nameWithOwner && gh issue list --state open --limit 40 --json title,number && git ls-files feasibility_pilot/results/frozen/summary && cat feasibility_pilot/results/frozen/summary/clean-reproduction.json && cat telemetry_sufficiency/results/v1/independent-audit.json`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json, hashlib, subprocess
> r=Path('telemetry_sufficiency/results/v1'); m=json.loads((r/'manifest.json').read_bytes())
> for s,files in m['completed'].items():
>  for name,h in files.items():
>   p=r/name; assert hashlib.sha256(p.read_bytes()).hexdigest()==h;subprocess.run(['git','ls-files','--error-unmatch',str(p)],stdout=subprocess.DEVNULL,check=True)
> s=json.loads((r/'scores.json').read_bytes()); print('all committed stage files verified',s['claims'],s['populations']['all']['paired'])
> PY`
>
> - Ran `feasibility_pilot/.venv/bin/python -m pip install --only-binary=:all: pyarrow==26.0.1`
>
> - Ran ``mkdir -p docs/milestones
> cat > README.md <<'EOF'
> # Particle-filter deployment gate research
>
> AIMS5701 studies whether transactional-outbox observations can inform a change in Java traffic from 25% to 60% when both routes share a FIFO database. The simulator represents a synthetic workload. The research separates the physical plant, the observations available at decision time, and the evaluator that knows the paired outcomes.
>
> | Milestone | Finding and evidence |
> |---|---|
> | 1 · Feasibility | **GO.** The routing intervention can change write-latency breach risk. [Pilot report](feasibility_pilot/FEASIBILITY_REPORT.md) · [Protocol](feasibility_pilot/SPEC.md) · [Reproduction](feasibility_pilot/README.md) · [Independent audit](feasibility_pilot/results/frozen/summary/independent-audit.json) |
> | 2 · Telemetry sufficiency | **READY** under the tested conditions. [Milestone closeout](docs/milestones/002-telemetry-sufficiency.md) · [Scientific specification](telemetry_sufficiency/SCIENTIFIC_SPEC.md) · [Experimental Readiness Report](telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md) · [Run guide](telemetry_sufficiency/README.md) · [Independent verification](telemetry_sufficiency/results/v1/verification-review.json) |
> | 3 · Particle filtering and counterfactual forecasting | Planned. Compare action-risk forecasts against the existing simple baselines on fresh protected roots. [Simulator v1 promotion and freeze plan](docs/simulator-v1-promotion.md) |
>
> The telemetry study’s protected data have been inspected. Preserve entire root families in every split and reserve fresh independent roots for future evaluation.
> EOF
> cat > docs/milestones/002-telemetry-sufficiency.md <<'EOF'
> # Milestone 2 · Outbox telemetry sufficiency
>
> **READY** for a controlled forecasting study under the tested synthetic workload and observation contract. The question was whether observations available before changing Java traffic could reveal hidden database demand and the reliability consequences of each available action. The [Experimental Readiness Report](../../telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md) is the authoritative quantitative record.
>
> ## Protocol and verification
>
> The study used 2,400 independent roots split equally between development and protected evaluation. Each condition had a nominal 30-second prefix followed by 30 seconds at reference load, established contention, or publisher slowdown. A passive outbox feed delivered five-second aggregates. Each root supplied matched hold and promote continuations, sharing external draws and the same physical state at decision time. Protected reference histories also supplied matched surprise-load continuations. [Scientific protocol](../../telemetry_sufficiency/SCIENTIFIC_SPEC.md) · [Implementation contract](../../telemetry_sufficiency/IMPLEMENTATION_SPEC.md)
>
> Independent reconstruction covered 3,200 protected branches. Among 1,200 ordinary protected pairs, promotion breached in 835 and holding avoided 370 of those breaches on the matched futures. Both actions breached in 465 pairs. The original verification passed 68 study tests and 47 feasibility tests, and reproduced the pilot’s GO across 2,430 compared files. [Scores](../../telemetry_sufficiency/results/v1/scores.json) · [Independent audit](../../telemetry_sufficiency/results/v1/independent-audit.json) · [Review](../../telemetry_sufficiency/results/v1/verification-review.json) · [Pilot receipt](../../telemetry_sufficiency/results/v1/pilot-reproduction.json)
>
> ## What the evidence supports
>
> Relative to the best constant forecast, outbox history reduced MSE by **0.000834** for realised background demand and **0.003591** for signed incremental promotion risk. The respective simultaneous lower bounds were **0.000725** and **0.000326**. Both predeclared information claims passed.
>
> Between-condition differences drove the pooled gains. Within each relevant condition its own constant mean outperformed the selected outbox model on both targets. Publisher slowdown was unusually easy to identify in this synthetic workload (400/400 correctly classified). A diagnostic with privileged physical variables forecast both action risks and their difference more accurately. These limits matter for interpreting what a future estimator could learn.
>
> History improved absolute hold and promote breach forecasts over the complete current observation. Its incremental-risk MSE gain over current was **0.00146**, with a descriptive 95% interval of **−0.00076 to +0.00362**. The additional value of temporal modelling for that target remains unresolved. An unexpected load increase beginning after the decision shares the ordinary reference prefix and its forecasts; pre-decision telemetry supplies no advance warning of which future occurs.
>
> ## Next milestone and data custody
>
> **The protected results are historical evidence.** Future particle-filter experiments must use fresh independent protected roots, keep every descendant of a root in the same partition, and exclude historical protected outcomes from estimator, likelihood, threshold and model-selection tuning.
>
> The next research question is whether particle filtering improves held-out counterfactual forecasts over current-value and simple temporal baselines. Deployment benefits depend on decision costs and a gate evaluation beyond this milestone. The [promotion plan](../simulator-v1-promotion.md) describes the proposed extraction and subsequent freeze approval.
> EOF
> cat > docs/simulator-v1-promotion.md <<'EOF'
> # Simulator v1 promotion and freeze plan
>
> The physical baseline is the frozen [feasibility implementation at bb20ebed72471f43443c873a11b2ac6e32fbbc00](https://github.com/alistairkung/particle-filter-deployment-gate/tree/bb20ebed72471f43443c873a11b2ac6e32fbbc00/feasibility_pilot). The study implementation that generated the telemetry lock was fbb64198686b75e5ffcd7dcabf4935527fa7a659. Its [completed evidence snapshot at 624541bae2405fe47a59a193a55482775a7e0d0a](https://github.com/alistairkung/particle-filter-deployment-gate/tree/624541bae2405fe47a59a193a55482775a7e0d0a/telemetry_sufficiency) includes the authoritative report. The [pilot specification](../feasibility_pilot/SPEC.md), [scientific protocol](../telemetry_sufficiency/SCIENTIFIC_SPEC.md) and [implementation contract](../telemetry_sufficiency/IMPLEMENTATION_SPEC.md) define the scientific semantics.
>
> | Future boundary | What belongs there | Regression evidence |
> |---|---|---|
> | Physical plant | Extract shared non-preemptive FIFO scheduling, Ruby/Java synchronous service, atomic commit and outbox insertion, claim, off-DB acknowledgement and completed mark from the pilot’s simulator/model.py. Preserve integer nanoseconds, tie ordering and inherited service. | Pilot C0 analytical queues, C1 route-blind placebo, DB/outbox conservation, residual service and in-flight acknowledgement fixtures. |
> | Workload and paired replay | Reuse named deterministic input streams, stable request identities, background queries, route uniforms and underlying service draws from simulator/inputs.py and telemetry_sufficiency/plant.py. Preserve matched hold/promote inputs and identical cut state. | Same-policy replay against uninterrupted execution, draw-to-admission audit, cutoff/onset ties, C2–C5 outcomes, protected replay ledger. |
> | Observation boundary | Expose immutable available-as-of histories from telemetry_sufficiency/observation.py. Retain five-second measurement windows, availability clock, pending count and age, mark throughput, completed delay, and distinct missing/empty/no-mark behaviour. | Exact public profiles across incompatible futures, delayed/missing delivery fixtures, unchanged physical trace with passive collection. |
> | Study and evaluator | Leave experimental condition assignment, breach scoring, hidden state, paired outcomes, storage, priors, diagnostic regressions, model locks, reports and bootstrap in their respective studies. A forecaster receives only permitted histories and candidate actions. | Existing deadline/cohort, held-out split, feature allowlist, scoring, reconstruction and publication tests. |
>
> Promote the shared machinery in a separate PR after the milestone and storage PRs merge. Keep the existing study entry points working while moving imports. Compare the resulting plant against both original evidence snapshots with the same seeds, including action-specific predictions and numerical receipts. Review the complete scientific and engineering diff before approving a stable tag such as `simulator-v1.0.0`. There is no approved release tag at this milestone. A subsequent change to physical or observation semantics requires a documented scientific revision with regression evidence.
>
> **Protected-data restriction.** The historical telemetry evaluation has been inspected. Reserve fresh independent protected roots for the particle-filter milestone, keep root families intact, and use development data for observation likelihoods, thresholds, tuning and selection.
> EOF
> git add README.md docs/milestones/002-telemetry-sufficiency.md docs/simulator-v1-promotion.md && git commit -m 'Close out telemetry sufficiency and document the simulator v1 promotion boundary'``
>
> - Ran `cat SYNC_LEARNING_STATE.md && cat AGENTS.md 2>/dev/null; ls -a; rg -n -i 'particle.filter|2026-12-24|24 December|AIMS5701.*project' LEARNING_STATE.md learning_progress.yaml deadlines.yaml lesson_logs/aims5701/README.md MSC_SYLLABUS_MAP.md | cut -c1-230 | head -60`
>
> - Ran `git push -u origin codex/outbox-telemetry-sufficiency`
>
> - Ran `cat > [TMP]/aims5701-telemetry-pr.md <<'EOF'
> ## Summary
>
> Frozen feasibility plant → time-causal five-second outbox history → matched hold/promote branches → protected scoring and independent reconstruction.
>
> This branch adds the completed telemetry study, its authoritative Experimental Readiness Report, milestone closeout and simulator-promotion plan. It builds directly on PR #1. Preserve the ancestry when integrating the stack.
>
> ## Evidence
>
> - Original implementation passed 68 study tests. All 1,200 protected roots and 3,200 branches were independently reconstructed. The pilot retained GO across 2,430 compared files.
> - Both predeclared information claims passed. Within-condition prediction remained weak. The incremental-risk benefit of history over a complete snapshot remained unresolved.
> - Verified committed stage artifacts against the run manifest during closeout. Original evidence commit is 624541bae2405fe47a59a193a55482775a7e0d0a.
>
> ## Code Quality Review
>
> Separate scientific and engineering reviews examined the observation boundary, pairing, fitting, audit and publication. Fixes made reproduction read-only against original evidence, invalidated stale verdicts on failure and required typed approval receipts. Independent reconstruction deliberately uses separate calculations.
>
> ## Merge Danger
>
> Review after the feasibility PR. Only the research pipeline and its evidence are affected. The following migration PR changes the reviewed storage representation.
> EOF
> gh pr create --base codex/feasibility-pilot --head codex/outbox-telemetry-sufficiency --title 'Close out outbox telemetry sufficiency and experimental readiness' --body-file [TMP]/aims5701-telemetry-pr.md`
>
> - Ran `git switch -c codex/parquet-evidence-closeout && git status --short --branch && git ls-remote origin refs/heads/codex/outbox-telemetry-sufficiency`
>
> - Ran `cat > [TMP]/aims5701-storage-issue.md <<'EOF'
> Migrate both completed milestones to schema-versioned Parquet, preserve their immutable source commits, verify exact value and scientific equivalence, and document checkout/reproduction and freeze status. See telemetry review PR #7 and feasibility PR #1. The release tag and simulator extraction require separate approval.
> EOF
> gh issue create --title 'Consolidate milestone evidence and independently verify scientific equivalence' --body-file [TMP]/aims5701-storage-issue.md --label ready-for-agent
> echo 'pyarrow==26.0.1' > requirements-storage.lock`
>
> - Ran `cat SYNC_LEARNING_STATE.md | tail -65 && head -60 LEARNING_STATE.md && head -100 learning_progress.yaml && tail -100 learning_progress.yaml`
>
> <details><summary>Explored 3 files, a list</summary>
>
> - Read `./deadlines.yaml`
> - Read `./lesson_logs/aims5701/README.md`
> - Listed files in `projects`
> - Read `./dashboard/test_projection_sync.py`
>
> </details>
>
> - Ran `gh pr list -R alistairkung/msc-ai-learning --state open --limit 25 --json number,headRefName,title,baseRefName && git rev-parse HEAD && ls dashboard && rg -n 'source_ref|hash|reviewed_on|evidence_through|timeline' dashboard/{build.py,test_build.py,test_projection_sync.py} | head -55`
>
> - Ran `head -52 learning_progress.yaml && rg -n 'source_ref|two commit|hash-object|reviewed blob|projection' dashboard/README.md SESSION_WORKFLOW.md | head -32 && sed -n '1038,1058p' learning_progress.yaml && head -14 deadlines.yaml && cat .github/workflows/{tests,dashboard}.yml | head -80 && cat SESSION_WORKFLOW.md | head -35`
>
> - Ran `mkdir -p [TMP]/aims5701-pre-parquet-624541b && git archive 624541b | tar -x -C [TMP]/aims5701-pre-parquet-624541b && [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests`
>
> - Ran `head -16 deadlines.yaml && sed -n '1044,1066p' learning_progress.yaml && ls -ld [HOME]/projects/msc-ai-learning/.venv/bin/python && cat dashboard/README.md | rg -n 'source_ref|hash' && rg -n 'HW4 completion|parallel|final_project|proposed particle' dashboard/test_build.py`
>
> - Ran `gh api repos/alistairkung/particle-filter-deployment-gate --jq '.private' && git ls-remote --heads origin codex/feasibility-pilot codex/outbox-telemetry-sufficiency && ls -lh evidence_migration/receipts && git status --short | head -28`
>
> - Ran `git switch -c sync/aims5701-simulator-readiness-2026-11-25 && git log -1 --oneline && cat dashboard/README.md | sed -n '60,78p' && sed -n '1006,1030p' learning_progress.yaml`
>
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests`
>
> - Ran `head -115 telemetry_sufficiency/parquet_evidence.py && sed -n '1,95p' feasibility_pilot/experiments/parquet.py && cat evidence_migration/receipts/source-inventory.json && du -sh feasibility_pilot/results/frozen/evidence/*`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import re
> for f in ['feasibility_pilot/FEASIBILITY_REPORT.md','telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md']:
>  print(f, re.findall(r'\]\(([^)]+)\)',Path(f).read_text()))
> PY
> ls evidence_migration`
>
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q tests`
>
> - Ran `cat > lesson_logs/aims5701/projects/simulator_readiness_2026_11_25.md <<'EOF'
> # AIMS5701 · Simulator readiness, 25 November 2026
>
> **Project evidence.** The feasibility pilot reached GO for the synthetic 25% to 60% Java routing intervention. The telemetry study reached READY for testing competing estimators under a five-second, outbox-only observation contract. An independent audit reconstructed 3,200 protected continuations. Among 1,200 ordinary protected pairs, promoting breached in 835 and holding avoided 370 of them on the matched futures. [Original pilot report](https://github.com/alistairkung/particle-filter-deployment-gate/blob/bb20ebed72471f43443c873a11b2ac6e32fbbc00/feasibility_pilot/FEASIBILITY_REPORT.md) · [Original readiness report](https://github.com/alistairkung/particle-filter-deployment-gate/blob/624541bae2405fe47a59a193a55482775a7e0d0a/telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md)
>
> **What the outbox revealed.** Held-out histories improved realised-demand MSE by 0.000834 and incremental-risk MSE by 0.003591 against the best constant. Both simultaneous lower bounds exceeded zero. Distinguishing operating conditions drove the gains. Within conditions the corresponding constant means performed better. Publisher slowdown was unusually easy to identify, and the evaluator with privileged physical inputs forecast risk better.
>
> **Open question.** History improved absolute breach forecasts for each action. Its incremental-risk MSE gain over the latest complete observation was 0.00146 (descriptive 95% interval −0.00076 to +0.00362). Identical prefixes could not warn of a surprise increase starting at the decision. Particle filtering must establish any additional value against these baselines on fresh independent protected root families.
>
> **Delivery and learning boundary.** These are independently verified research artifacts produced with engineering assistance. They supply no new assessment of individual particle-filter implementation or delayed recall. The project deadline is **24 December 2026**. The two research milestones and their evidence storage are under repository review. Simulator promotion and release-tag approval are separate future steps. [Research closeout](https://github.com/alistairkung/particle-filter-deployment-gate/blob/43777e6f6e8a687ba95ad79a81a2004358b953f2/docs/milestones/002-telemetry-sufficiency.md)
> EOF
> python3 - <<'PY'
> from pathlib import Path
> p=Path('LEARNING_STATE.md'); s=p.read_text().replace('Last maintained: 2026-11-24. Learning evidence through 2026-11-24.', 'Last maintained: 2026-11-25. Learning evidence through 2026-11-25.',1)
> s=s.replace('## Current handover — 24 Nov', '''## Current handover — 25 Nov (AIMS5701 final project)
>
> The feasibility pilot reached GO and the telemetry sufficiency study reached READY for controlled experiments. Outbox history carried information about realised demand and incremental promotion risk across the synthetic conditions. Within-condition prediction was weak, and the incremental-risk benefit of history over the complete latest reading remained inconclusive. The independent reconstruction and scientific limitations are recorded in the [project evidence log](lesson_logs/aims5701/projects/simulator_readiness_2026_11_25.md).
>
> The next research milestone is particle filtering against existing baselines on fresh protected roots after the storage review and simulator promotion. The deadline is **24 December 2026**. Keep Quiz 2 preparation and FTEC delivery in their existing lanes. This engineering milestone contributes project evidence; individual particle-filter implementation and spaced retrieval still need their own assessment.
>
> ## Previous handover — 24 Nov''',1);p.write_text(s)
> p=Path('deadlines.yaml');s=p.read_text().replace("reviewed_on: '2026-11-09'", "reviewed_on: '2026-11-25'",1).replace('Final project — proposed particle-filter progressive-rollout study','Final project — particle-filter progressive-rollout study').replace('    Learner is considering replacing the previously selected XJ10 proposal\n    with a simulated outbox-capacity and weighted-rollout risk experiment.\n    Not yet confirmed as an official topic change or submission. Coursework\n    competes with an unannounced AIMS5702 final project and the final FTEC5660\n    Private Client Graph iteration.', '''    Feasibility GO and telemetry sufficiency READY completed in the research
>     repository. Review the evidence migration and simulator freeze before the
>     particle-filter and baseline comparisons. Course submission remains pending.''')
> p.write_text(s)
> PY
> git add LEARNING_STATE.md deadlines.yaml lesson_logs/aims5701/projects/simulator_readiness_2026_11_25.md && git commit -m 'Record AIMS5701 simulator milestones, limitations and December delivery'`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import subprocess
> p=Path('learning_progress.yaml'); s=p.read_text()
> s=s.replace("reviewed_on: '2026-11-24'", "reviewed_on: '2026-11-25'",1).replace("evidence_through: '2026-11-24'", "evidence_through: '2026-11-25'",1)
> i=s.index('  review_note:');j=s.index('  stale_after_days:',i)
> s=s[:i]+'''  review_note: >-
>     25 Nov AIMS5701 research closeout recorded the feasibility GO and
>     outbox telemetry READY evidence, alongside unresolved within-condition
>     and temporal discrimination. Personal PF mastery remains at the previous
>     paper-based evidence boundary. AIMS5702 study evidence is preserved.
> '''+s[j:]
> def sha(p):return subprocess.check_output(['git','hash-object',p],text=True).strip()
> log='lesson_logs/aims5701/projects/simulator_readiness_2026_11_25.md'
> s=s.replace('sources:\n  aims5701_midterm',f'sources:\n  aims5701_readiness_20261125:\n    path: {log}\n    sha: {sha(log)}\n  aims5701_midterm',1).replace('sha: 8fc578ce62afc595620bb802688b5eb5956b0bba',f"sha: {sha('LEARNING_STATE.md')}",1)
> a=s.index('  particle_filtering:\n'); b=s.index('  neural_regression:',a)
> topic=s[a:b]
> i=topic.index('    next:');j=topic.index('    evidence_on:',i)
> topic=topic[:i]+'''    next: >-
>       Maintain paper-based retrieval. The separate research milestone
>       will compare particle filtering with existing action-risk baselines
>       using fresh protected roots after simulator review.
>     sources: [aims5701_bayes_nets_scope_pivot_20261007, state, syllabus, aims5701_midterm_revision_20261115, aims5701_readiness_20261125]
> '''+topic[j:];s=s[:a]+topic+s[b:]
> i=s.index('- id: parallel\n');j=s.index('- id: protect\n',i)
> s=s[:i]+'''- id: parallel
>   label: Parallel block · AIMS5701
>   title: Final-project simulator readiness and research handover
>   summary: >-
>     Feasibility GO and outbox telemetry READY are independently verified.
>     Review the Parquet evidence and simulator promotion before forecasting.
>   target: particle_filtering
>   tasks:
>   - title: Compare particle filtering with the simple baselines
>     when: After simulator review, ahead of 24 December
>     topics: [hmm, particle_filtering]
>     detail: >-
>       Preserve the hidden-state and two-action risk targets. Use fresh
>       protected root families. Added temporal value for incremental risk
>       remains unresolved.
> '''+s[j:]
> s+="""\n- label: 25 November · AIMS5701
>   detail: >-
>     The feasibility pilot reached GO and telemetry sufficiency reached READY.
>     Between-condition signal dominated and temporal gains for incremental
>     risk remained inconclusive. This is project evidence from an independently
>     audited simulator; learner-level implementation was not assessed.
> """
> import re
> s=re.sub(r'(?m)^  source_ref: [0-9a-f]{40}$','  source_ref: '+subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),s,count=1)
> p.write_text(s)
> PY
> [HOME]/projects/msc-ai-learning/.venv/bin/python -m pytest -q dashboard/test_build.py dashboard/test_projection_sync.py && [HOME]/projects/msc-ai-learning/.venv/bin/python dashboard/build.py && git diff --check && git status --short`
>
> - Ran `git status --short | head -50 && ls evidence_migration && head -100 feasibility_pilot/experiments/migrate.py && ls feasibility_pilot/results/frozen/evidence`
>
> - Ran `git hash-object lesson_logs/aims5701/midterm_revision_2026_11_14_15.md && head -24 lesson_logs/aims5701/midterm_revision_2026_11_14_15.md && git ls-remote origin refs/heads/main && git status --short && git diff --stat && git cat-file -t c1bf339dee98c834c26ec17f913d9d9fdf18e54b`
>
> - Ran `python3 - <<'PY'
> import base64, json, subprocess,difflib
> from pathlib import Path
> data=json.loads(subprocess.check_output(['gh','api','repos/alistairkung/msc-ai-learning/git/blobs/c1bf339dee98c834c26ec17f913d9d9fdf18e54b']))
> old=base64.b64decode(data['content']).decode(); new=Path('lesson_logs/aims5701/midterm_revision_2026_11_14_15.md').read_text()
> print(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),n=1))[:2600])
> PY`
>
> <details><summary>Explored a file, a search</summary>
>
> - Read `./lesson_logs/aims5701/midterm_revision_2026_11_14_15.md`
> - Searched for `aims5701_midterm_revision_20261115` in `learning_progress.yaml`
>
> </details>
>
> - Ran `git clone --quiet --shared --no-checkout . [TMP]/aims5701-original-review-checkout && git -C [TMP]/aims5701-original-review-checkout checkout --detach --quiet 624541b && cd [TMP]/aims5701-original-review-checkout/feasibility_pilot && [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q tests`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('learning_progress.yaml');s=p.read_text().replace('sha: c1bf339dee98c834c26ec17f913d9d9fdf18e54b','sha: 56eb618feba0a821648b4530429d0ef3287f5771');p.write_text(s)
> PY
> [HOME]/projects/msc-ai-learning/.venv/bin/python -m pytest -q dashboard/test_build.py dashboard/test_projection_sync.py && [HOME]/projects/msc-ai-learning/.venv/bin/python dashboard/build.py && git diff --check && git add learning_progress.yaml && git commit -m 'Reconcile the AIMS5701 Atlas lane and reviewed source hashes' && git push -u origin sync/aims5701-simulator-readiness-2026-11-25`
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `ls -l evidence_migration && git ls-files --others --exclude-standard telemetry_sufficiency/results/v1 | tail -20 && ls -lh feasibility_pilot/results/frozen/evidence/C23 && git diff --stat | tail -14`
> - Ran `cat > [TMP]/aims5701-learning-pr.md <<'EOF'
> ## Summary
>
> AIMS5701 feasibility GO → telemetry sufficiency READY → planned particle-filter comparison on fresh protected histories.
>
> Record project evidence, open scientific questions, and the 24 December final-project deadline in the course log, operational handover and Learning Atlas. The separate research repository retains the data and authoritative reports. The storage migration and simulator promotion have separate review gates.
>
> ## Evidence
>
> The original studies independently reconstructed 3,200 protected branches. The observed outbox improved both preregistered targets across conditions, while added temporal value for incremental risk remained inconclusive. The Atlas retains the learner’s prior paper-based performance assessment.
>
> Local Atlas validation passed 42 tests and built the dashboard. Reviewed the changed source blobs, preserved the three lanes and reconciled the handover and evidence dates.
>
> ## Merge Danger
>
> Reversible documentation and evidence-projection changes. Review alongside any concurrent study handover edits before merging.
> EOF
> gh pr create --base main --head sync/aims5701-simulator-readiness-2026-11-25 --title 'Sync AIMS5701 simulator milestones and final-project handover' --body-file [TMP]/aims5701-learning-pr.md`
>
> </details>
>
> <details><summary>Ran 4 commands</summary>
>
> - Ran `git add requirements-storage.lock feasibility_pilot/experiments/parquet.py feasibility_pilot/experiments/migrate.py feasibility_pilot/results/frozen/evidence telemetry_sufficiency/parquet_evidence.py telemetry_sufficiency/migrate.py ':(glob)telemetry_sufficiency/results/v1/**/*.parquet' telemetry_sufficiency/results/v1/inventory.parquet telemetry_sufficiency/results/v1/development/selection.json evidence_migration/source.py evidence_migration/receipts/source-files.csv evidence_migration/receipts/source-schemas.json evidence_migration/receipts/source-inventory.json && git diff --cached --check && git commit -m 'Inventory immutable sources and consolidate both milestones into typed Parquet datasets'`
> - Ran `du -hk feasibility_pilot/results/frozen/validation/* | sort -nr | head -7 && cat telemetry_sufficiency/migrate.py | head -125 && sed -n '1,135p' feasibility_pilot/experiments/compare.py`
> - Ran `tail -30 telemetry_sufficiency/migrate.py && cat feasibility_pilot/.gitignore && git status --short | tail -20 && cat evidence_migration/receipts/pilot* | head -c 550`
> - Ran `cat > [TMP]/aims5701-parquet-pr.md <<'EOF'
> ## Summary
>
> Historical root files → typed, compressed Parquet tables → value-level verification against the original Git snapshots → scientific audit.
>
> This storage-only follow-up is stacked on PR #7. It retains the GO and READY evidence and keeps the physical simulator in its existing location. Closes #8.
>
> ## Evidence
>
> The source inventory covers 2,433 feasibility files and 28 telemetry files. Independent equivalence checks and the final fresh-checkout reproduction are being completed before review.
>
> ## Code Quality Review
>
> Final review will cover both study entry points, their custody boundaries and the independent comparison code.
>
> ## Merge Danger
>
> Review the migration after the feasibility and telemetry PRs. The existing source snapshots remain recoverable by full Git commit ID. No simulator release tag is proposed here.
> EOF
> gh pr create --draft --base codex/outbox-telemetry-sufficiency --head codex/parquet-evidence-closeout --title 'Consolidate verified feasibility and telemetry evidence into Parquet' --body-file [TMP]/aims5701-parquet-pr.md`
>
> </details>
>
> The telemetry closeout is open as [PR #7](https://github.com/alistairkung/particle-filter-deployment-gate/pull/7), stacked on [PR #1](https://github.com/alistairkung/particle-filter-deployment-gate/pull/1). The independent checker has matched all 17,546,533 pilot write samples and reconstructed GO. The telemetry tables also reproduce the original report and all three plots byte-for-byte. I’m retaining the legacy files until the protected replay and the remaining equivalence checks finish.
>
> <details><summary>Explored 2 files, a list, ran 4 commands</summary>
>
> - Ran `du -h telemetry_sufficiency/results/v1/development/*.parquet | sort -h | tail -8 && git status --short --branch | head -32 && rg -n 'evidence/|work/|rmtree|publish_family' feasibility_pilot/experiments/{__main__,validation}.py`
>
> - Ran `gh pr checks 81 --repo alistairkung/msc-ai-learning && git remote -v && cat evidence_migration/verify.py | tail -130`
>
> - Ran `git push -u origin codex/parquet-evidence-closeout`
>
> <details><summary>Explored 2 files, a list</summary>
>
> - Read `./evidence_migration/verify.py`
> - Read `./evidence_migration/receipts/equivalence.json`
> - Listed files in `*.jsonl.gz`
>
> </details>
>
> - Ran `git rm -q -r -- feasibility_pilot/results/frozen/branches feasibility_pilot/results/frozen/samples feasibility_pilot/results/frozen/windows 'telemetry_sufficiency/results/v1/*.jsonl.gz' telemetry_sufficiency/results/v1/inventory.json && git diff --cached --name-only | wc -l`
>
> </details>
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran `git ls-remote origin refs/heads/codex/parquet-evidence-closeout && ls evidence_migration/receipts && git diff --numstat | tail -18 && git ls-files --others --exclude-standard | head -24`
> - Ran `gh pr create --draft --base codex/outbox-telemetry-sufficiency --head codex/parquet-evidence-closeout --title 'Consolidate verified feasibility and telemetry evidence into Parquet' --body-file [TMP]/aims5701-parquet-pr.md`
> - Ran `git add telemetry_sufficiency/archive.py && git commit --only -m 'Use canonical Parquet in study runners, reports, audits and reproduction' -- feasibility_pilot/experiments/__main__.py feasibility_pilot/experiments/audit.py feasibility_pilot/experiments/compare.py feasibility_pilot/experiments/integrity.py feasibility_pilot/experiments/report.py feasibility_pilot/experiments/parquet.py telemetry_sufficiency/archive.py telemetry_sufficiency/custody.py telemetry_sufficiency/workflow.py telemetry_sufficiency/__main__.py telemetry_sufficiency/report.py telemetry_sufficiency/reproduce.py telemetry_sufficiency/verification.py`
>
> </details>
>
> <details><summary>Explored 3 files, a search, ran 7 commands</summary>
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./telemetry_sufficiency/archive.py`
> - Read `./feasibility_pilot/README.md`
>
> </details>
>
> - Ran `cat telemetry_sufficiency/README.md | head -85 && cat evidence_migration/verify.py | tail -100 && git diff --name-only && git status --short | rg -v '^D ' | head -60`
>
> - Ran `gh pr checks 81 -R alistairkung/msc-ai-learning && git diff --name-only 43777e6..HEAD -- ':(exclude)**/*.parquet' | tail -20`
>
> - Ran `gh run view 45591922452 --repo alistairkung/msc-ai-learning --log-failed | tail -55 && cat .github/workflows/dashboard.yml`
>
> - Ran `gh api repos/alistairkung/msc-ai-learning/actions/jobs/139128030789/logs | tail -45`
>
> - Ran `gh api repos/alistairkung/msc-ai-learning/actions/jobs/139128030789/logs > [TMP]/aims5701-dashboard-job.log
> python3 - <<'PY'
> from pathlib import Path
> import re
> s=Path('[TMP]/aims5701-dashboard-job.log').read_bytes().decode('utf-8','replace')
> print(re.sub(r'\x1b\[[0-9;]*[a-zA-Z]', '',s)[-4500:])
> PY`
>
> - Ran `gh api --allow-escape-sequences repos/alistairkung/msc-ai-learning/actions/jobs/139128030789/logs > [TMP]/aims5701-dashboard-job.log
> python3 - <<'PY'
> from pathlib import Path
> import re
> s=Path('[TMP]/aims5701-dashboard-job.log').read_text(errors='replace')
> print(re.sub(r'\x1b\[[0-9;]*[a-zA-Z]', '',s)[-4100:])
> PY`
>
> <details><summary>Explored a file, a search</summary>
>
> - Searched for `browser_smoke.py|TimeoutError|waiting for locator` in `aims5701-dashboard-job.log`
> - Read `./dashboard/browser_smoke.py`
>
> </details>
>
> - Ran `nl -ba dashboard/browser_smoke.py | sed -n '42,111p' && ls -d '/Applications/Google Chrome.app' && [HOME]/projects/msc-ai-learning/.venv/bin/python -c 'import playwright; print(playwright.__path__)'`
>
> </details>
>
> <details><summary>Explored 3 files, a search, ran 2 commands</summary>
>
> - Ran `rg -n 'FROZEN|previous|frozen|report_path|plots|receipt|save_json|prior_report|out\.' feasibility_pilot/experiments/{__main__,report,compare,migrate}.py | tail -94 && sed -n '230,392p' feasibility_pilot/experiments/__main__.py && cat feasibility_pilot/experiments/migrate.py && tail -35 feasibility_pilot/experiments/compare.py`
>
> <details><summary>Explored a file, a search</summary>
>
> - Searched for `canonical|run|format` in `verification.py`
> - Read `[TMP]/aims5701-learning-closeout-nov25/dashboard/browser_smoke.py`
>
> </details>
>
> - Ran `cat > feasibility_pilot/experiments/publications.py <<'PY'
> """Paths reserved for the two independently verified scientific publications."""
> from pathlib import Path
>
> PILOT = Path(__file__).resolve().parents[1]
> RETAINED = (
>     PILOT / "results/frozen",
>     PILOT / "results/review",
>     PILOT / "FEASIBILITY_REPORT.md",
>     PILOT / "plots",
>     PILOT.parent / "telemetry_sufficiency/results/v1",
> )
>
>
> def retained(path):
>     resolved = Path(path).resolve()
>     return any(resolved.is_relative_to(publication) for publication in RETAINED)
>
>
> def require_output(path):
>     if retained(path):
>         raise ValueError(f"Choose an output outside the retained publications: {path}")
> PY
> python3 - <<'PY'
> from pathlib import Path
> p=Path('feasibility_pilot/experiments/__main__.py');s=p.read_text().replace('from experiments.storage import (','from experiments.publications import retained, require_output\nfrom experiments.storage import (').replace('if candidate == FROZEN_REPORT:', 'if retained(candidate):')
> a=s.index('        for destination in (args.plots.resolve()');b=s.index('    if out.resolve() == FROZEN:',a)
> s=s[:a]+'''        require_output(args.plots)
>         require_output(args.output)
> '''+s[b:];s=s.replace('    with exclusive_output(out):','    require_output(out)\n    with exclusive_output(out):')
> p.write_text(s)
> for file,needle,replace in [('migrate.py','    config = read_config(args.source','    require_output(args.destination)\n    config = read_config(args.source'),('compare.py','    result = compare(args.original','    if args.receipt:\n        require_output(args.receipt)\n    result = compare(args.original')]:
>  p=Path('feasibility_pilot/experiments')/file;s=p.read_text().replace('from experiments.config import','from experiments.publications import require_output\nfrom experiments.config import',1).replace(needle,replace);p.write_text(s)
> PY
> rg -n 'require_output|import retained' feasibility_pilot/experiments/{__main__,migrate,compare}.py
> cat >> feasibility_pilot/tests/test_storage.py <<'PY'
>
>
> def test_pilot_rejects_receipt_and_report_destinations_in_both_publications(tmp_path):
>     from experiments.publications import PILOT, require_output
>
>     telemetry = PILOT.parent / "telemetry_sufficiency/results/v1"
>     alias = tmp_path / "archive"
>     alias.symlink_to(telemetry, target_is_directory=True)
>     for path in (alias / "manifest.json", telemetry / "protected", PILOT / "results/frozen/evidence"):
>         with pytest.raises(ValueError, match="retained publications"):
>             require_output(path)
>     require_output(tmp_path / "new-report.md")
> PY
> head -15 feasibility_pilot/tests/test_storage.py
> cd feasibility_pilot && .venv/bin/python -m pytest -q tests`
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./feasibility_pilot/experiments/parquet.py`
> - Read `./telemetry_sufficiency/parquet_evidence.py`
>
> </details>
>
> </details>
>
> Context compaction
>
> Source: automatic
> Status: completed
>
> <details><summary>Explored a file, ran 2 commands</summary>
>
> <details><summary>Explored a file</summary>
>
> - Read `./feasibility_pilot/experiments/parquet.py`
>
> </details>
>
> - Ran `git status --short | tail -85`
>
> - Ran `sed -n '77,110p' dashboard/browser_smoke.py; git log -3 --oneline; git status --short; rg -n 'Parquet|storage|624541|source_ref|LEARNING_STATE.md' AIMS5701 LEARNING_STATE.md dashboard/data 2>/dev/null | tail -30`
>
> </details>
>
> The independent verifier matched all 17,546,533 pilot write samples and reconstructed all 3,200 protected telemetry branches. With that check complete, I’ve removed the duplicate legacy files from the migration branch. I’m now checking failure recovery, fresh-checkout report generation and the learning-dashboard update before handing over the PRs.
>
> <details><summary>Explored 5 files, 2 searches, ran 10 commands</summary>
>
> - Ran `git show --name-only --format= d1ea83e; git show --name-only --format= 1ffd09d; sed -n '1,22p' LEARNING_STATE.md; rg -n 'next milestone|under repository review|source_ref' lesson_logs/aims5701 dashboard --glob '!*.html' | tail -20; rg -n 'data-open' dashboard --glob '!*.html' | head -15`
>
> - Ran `cat README.md evidence_migration/README.md; cat CODE_STYLE.md | tail -65; ls [TMP] | rg 'pr-?9|pr-?81|learning.*body'`
>
> <details><summary>Explored 3 files, a search</summary>
>
> - Read `./learning_progress.yaml`
> - Searched for `simulator_readiness|path: LEARNING_STATE.md` in `learning_progress.yaml`
> - Read `./lesson_logs/aims5701/projects/simulator_readiness_2026_11_25.md`
> - Read `./dashboard/README.md`
>
> </details>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path("dashboard/browser_smoke.py")
> s=p.read_text().replace('        page.locator(\'#topic-rows [data-open="bayesian_networks"]:visible\').first.click()', '''        focus_topic = page.locator('#topic-rows .topic-button:visible').first
>         topic_name = focus_topic.inner_text()
>         focus_topic.click()
>         expect(page.locator('#detail-title')).to_have_text(topic_name)''')
> p.write_text(s)
> p=Path("lesson_logs/aims5701/projects/simulator_readiness_2026_11_25.md")
> p.write_text(p.read_text().replace('The two research milestones and their evidence storage are under repository review.', 'Independent verification of the Parquet migration reproduced GO and READY, including every stored pilot write and all protected telemetry forecasts. The research PRs await review.').rstrip()+' · [Storage migration and verification](https://github.com/alistairkung/particle-filter-deployment-gate/pull/9)\n')
> PY
> git add dashboard/browser_smoke.py lesson_logs/aims5701/projects/simulator_readiness_2026_11_25.md && git commit -m 'Record Parquet equivalence and exercise the current focus topic in Atlas'`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import subprocess
> p=Path('learning_progress.yaml')
> ref=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
> blob=subprocess.check_output(['git','hash-object','lesson_logs/aims5701/projects/simulator_readiness_2026_11_25.md'],text=True).strip()
> p.write_text(p.read_text().replace('d1ea83e26b05bbcfac879112c8c2035dd9268203',ref).replace('8d7449db8471adc484d4dd99cf58b18f7208c656',blob))
> PY
> git add learning_progress.yaml && git commit -m 'Pin the reviewed storage verification learning record'
> [HOME]/projects/msc-ai-learning/.venv/bin/python -m pytest -q dashboard/test_build.py && [HOME]/projects/msc-ai-learning/.venv/bin/python dashboard/build.py && git push`
>
> - Ran `cat docs/simulator-v1-promotion.md; cat docs/milestones/002-telemetry-sufficiency.md; cat requirements-storage.lock; cat feasibility_pilot/README.md | tail -82; tail -72 telemetry_sufficiency/README.md`
>
> - Ran `git log --oneline -7; git diff --name-only; gh pr view 9 --json body,baseRefName,headRefName,isDraft; gh pr view 81 -R alistairkung/msc-ai-learning --json body`
>
> - Ran `cat feasibility_pilot/experiments/publications.py; cat feasibility_pilot/results/frozen/manifest.json | head -32; sed -n '1,110p' evidence_migration/verify.py; cat telemetry_sufficiency/archive.py | head -150; git remote -v; ls -a | head -28`
>
> - Ran `gh pr checks 81 -R alistairkung/msc-ai-learning`
>
> - Ran `rg -n 'schema_version|parquet-v1' feasibility_pilot/experiments evidence_migration/receipts/{migration-verification,pilot-equivalence}.json | cut -c 1-200 | head -35; cat telemetry_sufficiency/__init__.py; cat feasibility_pilot/experiments/__main__.py | sed -n '155,290p'; rg -n 'Users/|codex://' telemetry_sufficiency/{IMPLEMENTATION_SPEC.md,SCIENTIFIC_SPEC.md} | cut -c 1-200; git tag`
>
> <details><summary>Explored 2 files, a search</summary>
>
> - Searched for `version|schema` in `source-inventory.json`
> - Read `./feasibility_pilot/experiments/__main__.py`
> - Read `./feasibility_pilot/experiments/migrate.py`
>
> </details>
>
> - Ran `sed -n '1,140p' feasibility_pilot/experiments/storage.py; cat evidence_migration/receipts/source-inventory.json; rg -n 'parquet-v1|schema.version|schemaVersion' feasibility_pilot evidence_migration -g '*.py' | head -40; git status --short --untracked-files=normal | rg -v '^D ' | head -65`
>
> </details>
>
> <details><summary>Edited 3 files, explored a file, a search, 4 lists, ran 2 commands</summary>
>
> - Wrote `./README.md` (+4 -0)
> - Wrote `./docs/milestones/002-telemetry-sufficiency.md` (+2 -0)
> - Wrote `./docs/simulator-v1-promotion.md` (+2 -0)
>
> - Ran `rg -n 'codex://|/Users/' telemetry_sufficiency/*.md feasibility_pilot/*.md | cut -c1-330; gh pr checks 81 -R alistairkung/msc-ai-learning; ls -d [TMP]/telemetry-parquet-fresh*; rg -n 'source.*test|write.*receipts' evidence_migration/verify.py`
>
> - Ran `sed -n '8,10p' telemetry_sufficiency/SCIENTIFIC_SPEC.md; git status --ignored --short | rg '^!!' | cut -c1-140 | head -45; sed -n '1,220p' telemetry_sufficiency/verification.py | tail -75; cat evidence_migration/receipts/telemetry-equivalence.json | head -45; gh pr list --json number,baseRefName,headRefName,title`
>
> - Wrote `./README.md` (+10 -0)
>
> <details><summary>Explored a file, a search, 4 lists</summary>
>
> - Listed files in `telemetry-parquet-fresh.ZznyXP5F`
> - Listed files in `pilot-parquet-replay.ZLHC8Cy7`
> - Listed files in `canonical-run`
> - Listed files in `pilot-parquet-replay.ZLHC8Cy7`
> - Searched for `/evidence/`
> - Read `./feasibility_pilot/experiments/compare.py`
>
> </details>
>
> </details>
>
> <details><summary>Explored a file, ran 7 commands</summary>
>
> - Ran `git diff --stat 43777e6 HEAD -- '*.py'; du -sh .git; cat evidence_migration/test_equivalence.py | head -90; rg --files docs | sort; cat docs/agents/issue-tracker.md`
>
> <details><summary>Explored a file</summary>
>
> - Read `./telemetry_sufficiency/parquet_evidence.py`
>
> </details>
>
> - Ran `[HOME]/projects/msc-ai-learning/.venv/bin/python -m pytest -q; gh pr checks 81 -R alistairkung/msc-ai-learning`
>
> - Ran `git diff --check; git diff --cached --check; sed -n '1,155p' evidence_migration/telemetry.py; cat docs/agents/domain.md`
>
> - Ran `gh pr checks 81 -R alistairkung/msc-ai-learning; gh pr view 1 --json mergeStateStatus,statusCheckRollup,reviewDecision; gh pr view 7 --json mergeStateStatus,statusCheckRollup,reviewDecision; gh pr view 9 --json mergeStateStatus,statusCheckRollup,reviewDecision`
>
> - Ran `git diff --stat -- feasibility_pilot/experiments; rg -n 'new_manifest|schema version|evidence_format|FORMAT' feasibility_pilot/experiments/{__main__,compare,parquet}.py; rg -n 'def |finally|failures' feasibility_pilot/experiments/{parquet,__main__,migrate}.py | tail -85; cat telemetry_sufficiency/tests/test_report_gate.py | tail -55`
>
> - Ran `git add feasibility_pilot/experiments/publications.py && git commit --only -m 'Validate raw types and guard study publications across recovery and report paths' -- feasibility_pilot/experiments telemetry_sufficiency/archive.py telemetry_sufficiency/custody.py telemetry_sufficiency/migrate.py telemetry_sufficiency/report.py telemetry_sufficiency/reproduce.py telemetry_sufficiency/verification.py telemetry_sufficiency/workflow.py`
>
> - Ran `git add evidence_migration/.gitignore evidence_migration/__init__.py evidence_migration/source.py evidence_migration/pilot.py evidence_migration/telemetry.py evidence_migration/verify.py evidence_migration/test_equivalence.py evidence_migration/receipts/migration-verification.json evidence_migration/receipts/pilot-equivalence.json evidence_migration/receipts/telemetry-equivalence.json feasibility_pilot/tests telemetry_sufficiency/tests && git diff --cached --stat | tail -1 && git commit -q -m 'Verify scientific equivalence, exercise regressions and retire verified legacy files' && git log -1 --oneline`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git clone --quiet --shared --branch codex/parquet-evidence-closeout . [TMP]/aims5701-final-parquet-review && git -C [TMP]/aims5701-final-parquet-review rev-parse HEAD && git -C [TMP]/aims5701-final-parquet-review status --porcelain`
>
> </details>
>
> <details><summary>Ran 6 commands</summary>
>
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests evidence_migration/test_equivalence.py`
> - Ran `MPLCONFIGDIR=[TMP]/aims5701-review-mpl-study [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m telemetry_sufficiency report --run telemetry_sufficiency/results/v1 --output [TMP]/aims5701-final-archived-study && cmp telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md [TMP]/aims5701-final-archived-study/Experimental_Readiness_Report.md`
> - Ran `git status --short; cat .github/workflows/learning-dashboard.yml 2>/dev/null | head -100; ls .github/workflows; gh pr checks 81 -R alistairkung/msc-ai-learning; ls -a [TMP]/telemetry-parquet-fresh.ZznyXP5F/canonical-run | head -28; gh pr view 7 -R alistairkung/particle-filter-deployment-gate --json body`
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q tests`
> - Ran `cat evidence_migration/receipts/fresh-reproduction.json; sed -n '1,150p' feasibility_pilot/experiments/parquet.py; git status --short`
> - Ran `MPLCONFIGDIR=[TMP]/aims5701-review-mpl-pilot [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m experiments report --from results/frozen --plots [TMP]/aims5701-final-archived-pilot/plots --output [TMP]/aims5701-final-archived-pilot/FEASIBILITY_REPORT.md && diff -rq plots [TMP]/aims5701-final-archived-pilot/plots`
>
> </details>
>
> <details><summary>Edited a file, ran 2 commands</summary>
>
> - Wrote `./evidence_migration/README.md` (+2 -0)
> - Ran `cat > [TMP]/aims5701-learning-pr81-final.md <<'EOF'
> ## Summary
>
> Record the feasibility GO, telemetry READY, independent Parquet equivalence and 24 December 2026 final-project deadline. The project log links the original reports and [storage migration PR](https://github.com/alistairkung/particle-filter-deployment-gate/pull/9). The handover and Atlas identify particle filtering on fresh protected roots as the next milestone. Simulator promotion and a release tag await separate approval.
>
> ## Evidence
>
> Both predeclared information claims passed. Within-condition gains were weak, and the contribution of temporal history to incremental-risk prediction was inconclusive. The project log preserves these distinctions and the learner’s existing assessment level.
>
> All 388 local repository tests passed. The dashboard built successfully. GitHub’s Tests and dashboard build jobs passed, including the browser smoke check.
>
> ## Code Quality Review
>
> The mobile smoke check used a fixed topic that had left the current-focus lane. It now opens a visible focus topic and verifies the selected title. Source hashes identify the reviewed handover and course log.
>
> ## Merge Danger
>
> Review the current handover and Atlas alongside concurrent course updates. The research repository retains all study datasets.
> EOF
> gh pr edit 81 -R alistairkung/msc-ai-learning --body-file [TMP]/aims5701-learning-pr81-final.md`
> - Ran `tail -125 feasibility_pilot/tests/test_storage.py; head -50 feasibility_pilot/tests/test_storage.py; cat feasibility_pilot/experiments/publications.py; git status --short`
>
> </details>
>
> <details><summary>Edited 2 files, ran 8 commands</summary>
>
> - Wrote `./feasibility_pilot/experiments/__main__.py` (+7 -0)
> - Wrote `./feasibility_pilot/tests/test_report.py` (+23 -0)
> - Ran `head -42 feasibility_pilot/tests/test_report.py; tail -32 feasibility_pilot/tests/test_report.py; command -v ruff; rg -n '^import pytest' feasibility_pilot/tests/test_report.py`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('feasibility_pilot/tests/test_report.py')
> t=p.read_text().replace('from pathlib import Path\n\n"""Acceptance examples for reports built from saved evidence."""','"""Acceptance examples for reports built from saved evidence."""\n\nfrom pathlib import Path\nimport sys').replace('import numpy as np','import numpy as np\nimport pytest',1).replace('    import sys\n    from experiments.__main__ import main','    from experiments.__main__ import main')
> p.write_text(t)
> PY
> ruff format feasibility_pilot/tests/test_report.py && ruff check feasibility_pilot/tests/test_report.py feasibility_pilot/experiments/__main__.py && cd feasibility_pilot && .venv/bin/python -m pytest -q tests/test_report.py`
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m evidence_migration.verify --require-cleanup --workers 5`
> - Ran `git diff --stat; diff -u feasibility_pilot/FEASIBILITY_REPORT.md [TMP]/aims5701-final-archived-pilot/FEASIBILITY_REPORT.md | cut -c1-270 | head -70; cat telemetry_sufficiency/results/v1/readiness.json; git rev-list --left-right --count bb20ebe...624541b; cat feasibility_pilot/experiments/migrate.py | head -55`
> - Ran `git add feasibility_pilot/experiments/__main__.py feasibility_pilot/tests/test_report.py && git commit -m 'Reject directory-valued report filenames before opening a run' && git add README.md docs/milestones/002-telemetry-sufficiency.md docs/simulator-v1-promotion.md feasibility_pilot/README.md telemetry_sufficiency/README.md evidence_migration/README.md evidence_migration/receipts/fresh-reproduction.json && git commit -m 'Document canonical report reproduction, archival recovery and same-seed verification' && git status --short --branch`
> - Ran `git -C [TMP]/aims5701-final-parquet-review pull --ff-only && git -C [TMP]/aims5701-final-parquet-review status --short && git diff --exit-code 624541b HEAD -- feasibility_pilot/simulator feasibility_pilot/configs/pilot.toml feasibility_pilot/SPEC.md feasibility_pilot/FEASIBILITY_REPORT.md feasibility_pilot/plots telemetry_sufficiency/plant.py telemetry_sufficiency/observation.py telemetry_sufficiency/SCIENTIFIC_SPEC.md telemetry_sufficiency/IMPLEMENTATION_SPEC.md telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md telemetry_sufficiency/results/v1/plots && git diff --check 43777e6..HEAD`
> - Ran `git log -7 --format='%h %H %s'; python3 - <<'PY'
> from subprocess import check_output
> for ref in ('624541b','HEAD'):
>  for directory in ('feasibility_pilot/results/frozen','telemetry_sufficiency/results/v1'):
>   size=[int(r.split(maxsplit=4)[3]) for r in check_output(['git','ls-tree','-rl',ref,'--',directory],text=True).splitlines()]
>   print(ref,directory,len(size),sum(size))
> PY`
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests evidence_migration/test_equivalence.py`
>
> </details>
>
> A same-seed run reproduced GO and READY. All 26 telemetry tables, the scores, the readiness report and its three plots matched byte for byte. The pilot’s nine plots also matched, and its regenerated Markdown differed only in relative links. Both required checks on the MSc learning PR are green.
>
> <details><summary>Ran 15 commands</summary>
>
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q tests && MPLCONFIGDIR=[TMP]/aims5701-review-mpl-pilot [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m experiments report --from results/frozen --plots [TMP]/aims5701-final-archived-pilot/plots --output [TMP]/aims5701-final-archived-pilot/FEASIBILITY_REPORT.md && diff -rq plots [TMP]/aims5701-final-archived-pilot/plots`
> - Ran `git push origin codex/parquet-evidence-closeout`
> - Ran `rg -n 'TODO|FIXME|breakpoint\(' evidence_migration/ feasibility_pilot/experiments/{parquet,migrate}.py telemetry_sufficiency/{archive,migrate,parquet_evidence}.py -g '*.py'; git diff --name-only 43777e6..HEAD | rg '\.py$' | xargs ruff check --output-format concise`
> - Ran `git status --short --branch; git branch -vv | rg 'main|feasibility-pilot|outbox-telemetry-sufficiency|parquet-evidence-closeout' | cut -c1-165; gh pr view 81 -R alistairkung/msc-ai-learning --json headRefOid,headRefName,state,baseRefName; git ls-remote --tags origin; python3 -c 'print(100*(2461-66)/2461,100*(113760018-76823726)/113760018)'`
> - Ran `rg -n '\b(I|F|S|B|VF)\b' telemetry_sufficiency/parquet_evidence.py | tail -20; rg -n 'from .*parquet_evidence import|\bp\.(I|F|S|B|VF)\b' telemetry_sufficiency | cut -c1-150 | head -18; git show --stat --oneline 02400b7 | head -12`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import re
> p=Path('telemetry_sufficiency/parquet_evidence.py')
> names=dict(I='INT64',F='FLOAT64',S='STRING',B='BOOL',VF='FLOAT_VECTOR')
> p.write_text(re.sub(r'\b(I|F|S|B|VF)\b',lambda m:names[m.group()],p.read_text()))
> p=Path('feasibility_pilot/tests/test_storage.py')
> p.write_text(p.read_text().replace('from pathlib import Path\n',''))
> PY
> ruff format telemetry_sufficiency/parquet_evidence.py && git diff --name-only 43777e6 | rg '\.py$' | xargs ruff check --output-format concise && git diff --check`
> - Ran `git add telemetry_sufficiency/parquet_evidence.py feasibility_pilot/tests/test_storage.py && git commit -m 'Name Arrow schema types explicitly in the telemetry contract' && git push origin codex/parquet-evidence-closeout`
> - Ran `git -C [TMP]/aims5701-final-parquet-review pull --ff-only && git rev-parse HEAD && git status --short --branch`
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q tests`
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m pytest -q telemetry_sufficiency/tests evidence_migration/test_equivalence.py && MPLCONFIGDIR=[TMP]/aims5701-review-mpl-study [HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m telemetry_sufficiency report --run telemetry_sufficiency/results/v1 --output [TMP]/aims5701-final-archived-study`
> - Ran `cat > [TMP]/aims5701-storage-pr9-final.md <<'EOF'
> ## Summary
>
> This stacked PR consolidates the two completed studies into 38 typed, compressed Parquet tables. It preserves the frozen physical model, hypotheses, seeds and protected root families. The original feasibility and telemetry evidence remains recoverable at the full SHAs in the [source inventory](../blob/codex/parquet-evidence-closeout/evidence_migration/receipts/source-inventory.json). Closes #8.
>
> | Published result directories | Original files | Canonical files | Original bytes | Canonical bytes |
> |---|---:|---:|---:|---:|
> | Feasibility | 2,433 | 26 | 106,897,262 | 68,707,184 |
> | Telemetry | 28 | 40 | 6,862,756 | 8,116,542 |
> | Combined | 2,461 | 66 | 113,760,018 | 76,823,726 |
>
> ## Evidence
>
> - The independent equivalence check passed against immutable Git blobs before retiring 2,434 duplicate source files. All 47 retained historical evidence artifacts matched their original bytes.
> - GO reproduced from C0–C5, 3,664 branches, 14,656 windows, and all 17,546,533 individual scored writes. The same-seed replay matched all 23 canonical evidence/summary/validation files and all nine plots. Regenerating the pilot report outside its original location changes its relative links.
> - READY reproduced from all 2,400 root assignments, 64,800 forecasts, 77 paired comparisons and 3,200 protected branches. A same-seed execution matched all 26 tables, selection, scores, report and plots. History’s incremental-risk advantage over current readings remains inconclusive.
> - Clean checkout regression results: 69 pilot tests, 76 telemetry tests and 4 migration tests with 10 mutation subtests passed. The write-up includes the commands, source counts, schemas and integrity digests. [Verification summary](https://github.com/alistairkung/particle-filter-deployment-gate/blob/codex/parquet-evidence-closeout/evidence_migration/README.md) · [Reproduction receipt](https://github.com/alistairkung/particle-filter-deployment-gate/blob/codex/parquet-evidence-closeout/evidence_migration/receipts/fresh-reproduction.json)
>
> ## Code Quality Review
>
> Independent review covered ingestion, schema and partition validation, custody, interrupted stages, regeneration and both audit paths. The resulting changes validate raw values before Arrow conversion, preserve failed placebo samples, verify stage output before publishing success, bind fresh receipts, and protect both publications against accidental output paths. Directory-valued report destinations have dedicated regression tests. The pilot verification separates queue, family, root and audit checks. Independent calculation and legacy decoding in the verifier are deliberate, so a shared conversion or scoring mistake can be detected.
>
> ## Merge Danger
>
> Review in order: pilot #1, then telemetry #7, then this PR. Preserve the original commits when integrating the stack and retarget each dependent PR once its parent is merged. The storage change reduces the published working tree. Historical Git objects remain in the repository. Simulator extraction and tagging require separate review. The telemetry protected histories have already been inspected.
> EOF
> python3 - <<'PY'
> from pathlib import Path
> p=Path('[TMP]/aims5701-storage-pr9-final.md')
> p.write_text(p.read_text().replace('../blob/codex/parquet-evidence-closeout/', 'https://github.com/alistairkung/particle-filter-deployment-gate/blob/codex/parquet-evidence-closeout/'))
> PY
> gh pr edit 9 --body-file [TMP]/aims5701-storage-pr9-final.md`
> - Ran `git ls-remote --heads origin main codex/feasibility-pilot codex/outbox-telemetry-sufficiency codex/parquet-evidence-closeout; gh pr list -R alistairkung/particle-filter-deployment-gate --json number,state,headRefOid,baseRefName,isDraft; gh pr view 81 -R alistairkung/msc-ai-learning --json state,headRefOid,statusCheckRollup --jq '{state:.state, head:.headRefOid, checks:[.statusCheckRollup[]|[.name,.conclusion]]}'; git -C [TMP]/aims5701-final-parquet-review status --short`
> - Ran `git diff --numstat bb20ebe..43777e6 -- feasibility_pilot | head; git diff --stat 43777e6..HEAD | tail -1; git diff --check 43777e6..HEAD; cat evidence_migration/receipts/pilot-equivalence.json | head -70; sed -n '115,155p' evidence_migration/verify.py`
> - Ran `[HOME]/projects/particle-filter-deployment-gate/feasibility_pilot/.venv/bin/python -m evidence_migration.verify --require-cleanup --workers 6`
> - Ran `gh pr ready 9 && gh pr view 9 --json url,state,isDraft,headRefOid,baseRefName && git status --porcelain=v1 --branch`
>
> </details>
</details>

**Both scientific verdicts reproduced from Parquet: feasibility remains GO, and telemetry sufficiency remains READY under the tested synthetic workload and five-second outbox observation contract.** The migration is pushed, the working tree is clean, and [storage PR #9](https://github.com/alistairkung/particle-filter-deployment-gate/pull/9) is ready for review. All PRs remain open. No simulator tag exists.

## Scientific closeout

The independent verifier reconstructed all C0–C5 pilot controls, paired outcomes and confidence bounds. It checked **17,546,533 individual writes** across 3,664 branches and 14,656 windows, including exact elapsed nanoseconds, route and censor flags. A same-seed run matched all 23 canonical pilot evidence, validation and summary files and all nine plots. Regenerating the pilot report in a different directory changed only its relative links. [Pilot equivalence receipt](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/evidence_migration/receipts/pilot-equivalence.json)

For telemetry, verification covered the time-causal observation histories, matched hold/promote continuations, **3,200 protected branches, 64,800 forecasts and 77 score comparisons**. Among 1,200 ordinary protected root pairs, promotion breached in 835, and holding avoided 370 of those breaches. The same-seed run reproduced all 26 telemetry tables, model selection, scores, READY report and three plots byte for byte. A separate review reproduced every public forecast using only permitted history. [Telemetry equivalence receipt](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/evidence_migration/receipts/telemetry-equivalence.json) · [Same-seed reproduction receipt](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/evidence_migration/receipts/fresh-reproduction.json)

Both predeclared information claims passed. Against the best constant forecast, MSE improved by **0.000834** for realised background demand and **0.003591** for incremental promotion risk. Operating-condition differences drove much of the gain. Within conditions, constant predictors performed better on both targets. Publisher slowdown was unusually distinguishable, and the privileged evaluator forecast risk better. History improved absolute hold and promote forecasts, but its incremental-risk gain over the complete current snapshot was **0.00146**, with a descriptive 95% interval of **−0.00076 to +0.00362**. That temporal benefit remains unresolved. Identical pre-decision histories also gave no warning of a surprise load increase. The original report remains authoritative. [Experimental Readiness Report](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md) · [Milestone closeout](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/docs/milestones/002-telemetry-sufficiency.md)

## Storage and verification

| Published result directory | Original files | Current files | Original bytes | Current bytes |
|---|---:|---:|---:|---:|
| Feasibility | 2,433 | 26 | 106,897,262 | 68,707,184 |
| Telemetry | 28 | 40 | 6,862,756 | 8,116,542 |
| **Combined** | **2,461** | **66** | **113,760,018** | **76,823,726** |

The published directories contain **2,395 fewer files** and use **36,936,292 fewer bytes** overall, a 97.3% file-count reduction and 32.5% byte reduction. Telemetry alone grew by 1,253,786 bytes when its compressed streams became separately typed tables. The combined layout uses 38 Parquet tables, with JSON metadata and the original frozen TOML. Historical Git objects remain recoverable. The independent comparison passed before 2,434 superseded files were retired, and all 47 retained historical artifacts matched their original bytes. [Verification summary and recovery instructions](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/evidence_migration/README.md) · [Machine-readable verification](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/evidence_migration/receipts/migration-verification.json)

**Final clean-checkout tests:** 69 pilot, 76 telemetry and 4 migration tests passed, including 10 mutation subtests. The independent verifier passed again at the pushed commit. The original baseline passed 47 pilot and 68 telemetry tests, and its historical GO reproduction compared 2,430 files. The same-seed execution used an isolated migration snapshot; the final checkout separately passed the publication-guard, recovery, reconstruction and report checks. [Reproduction commands](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/README.md)

## PRs and review order

| Order | Branch | Reviewed revision | PR |
|---|---|---|---|
| 1 | `codex/feasibility-pilot` | `bb20ebe`, original pilot evidence, based on `main` at `944053c` | [Feasibility #1](https://github.com/alistairkung/particle-filter-deployment-gate/pull/1) |
| 2 | `codex/outbox-telemetry-sufficiency` | `624541b`, original complete study; `43777e6`, milestone closeout | [Telemetry #7](https://github.com/alistairkung/particle-filter-deployment-gate/pull/7) |
| 3 | `codex/parquet-evidence-closeout` | `476fcd4`, verified migration | [Storage #9](https://github.com/alistairkung/particle-filter-deployment-gate/pull/9) |
| Independent | `sync/aims5701-simulator-readiness-2026-11-25` | `015436a`, based on learning `main` at `1926d10` | [MSc learning #81](https://github.com/alistairkung/msc-ai-learning/pull/81) |

The research PRs are stacked in that order. Preserve the original commit ancestry and retarget each dependent PR after its parent merges. The learning PR records both verdicts, limitations, storage status, next milestone and **24 December 2026** deadline. All 388 local learning-repository tests passed, and both required GitHub checks are green.

**No material scientific or engineering blocker remains for review.** The simulator-v1 plan identifies the reusable plant, deterministic input streams, paired replay and observation interface, together with the regression checks required for extraction. Extraction and tag approval remain separate steps. The later particle-filter comparison requires **fresh independent protected root families**. [Simulator v1 promotion and freeze plan](https://github.com/alistairkung/particle-filter-deployment-gate/blob/476fcd4/docs/simulator-v1-promotion.md)

> i'm happy with these prs. please manage the merges into main

<details><summary>2 previous messages</summary>

> I’ll check the four PRs against their current base branches, merge the research stack in dependency order, and verify both repositories’ `main` branches afterward.
>
> All four PRs have merged. I’ll verify that research `main` has the exact tree approved in PR #9 and contains both original evidence commits, then check the learning repository’s post-merge workflows.
</details>

All four PRs are merged into `main`.

- **Research repository:** Merged [feasibility #1](https://github.com/alistairkung/particle-filter-deployment-gate/pull/1), [telemetry #7](https://github.com/alistairkung/particle-filter-deployment-gate/pull/7), then [Parquet migration #9](https://github.com/alistairkung/particle-filter-deployment-gate/pull/9). The merged tree matches the approved migration exactly and preserves both original evidence commits. Your local checkout is clean on `main` at [`28be222`](https://github.com/alistairkung/particle-filter-deployment-gate/commit/28be222cf34414b200b23b5faf16f525d14cde88).
- **MSc learning repository:** Merged [learning-state sync #81](https://github.com/alistairkung/msc-ai-learning/pull/81) at `47b813f`. The [post-merge tests](https://github.com/alistairkung/msc-ai-learning/actions/runs/45594370416) passed and the [dashboard deployed successfully](https://github.com/alistairkung/msc-ai-learning/actions/runs/45594370372).

A fresh checkout of research `main` passed **149 tests plus 10 subtests**. The independent evidence verifier reproduced **GO** and **READY**. Simulator extraction and tagging remain pending separate review.

