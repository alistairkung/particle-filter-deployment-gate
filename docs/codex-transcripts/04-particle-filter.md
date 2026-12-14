# Define particle filter research specification

> \# AIMS5701 — Particle Filter Research Design\
> \
> [$grill-with-docs]([HOME]/.agents/skills/grill-with-docs/SKILL.md) \
> \
> \## Role\
> \
> Act as an adversarial scientific collaborator with expertise in Bayesian filtering, state-space models, discrete-event simulation and experimental evaluation.\
> \
> Repository: \`alistairkung/particle-filter-deployment-gate\`\
> \
> We are beginning the particle-filter research phase of an MSc AI module project.\
> \
> \*\*Your immediate task is to conduct a focused scientific specification grill, not to implement the particle filter.\*\*\
> \
> Follow our established workflow:\
> \
> Grill → Specification → Independent Scientific Review → Approval → Implementation → Independent Verification.\
> \
> \## 1. Read the established research evidence\
> \
> Start from the latest \`main\`.\
> \
> Read:\
> \
> \- \`CODE_STYLE.md\`\
> \- \`README.md\`\
> \- Simulator v1 documentation and interfaces.\
> \- Feasibility-pilot scientific specification and GO report.\
> \- Telemetry-sufficiency scientific specification and READY report.\
> \- Existing diagnostic predictors and their protected results.\
> \- Relevant independent scientific reviews.\
> \- The simulator-v1 freeze and reproducibility records.\
> \
> Inspect the actual implementation, not just the documentation.\
> \
> If simulator extraction is not yet merged or tagged, identify the precise baseline and dependency. Do not silently assume a release exists.\
> \
> Do not reopen the completed feasibility or telemetry-sufficiency designs without identifying a material scientific issue.\
> \
> \## 2. Research objective\
> \
> Our central question is:\
> \
> \> Can a bootstrap particle filter infer hidden shared-database conditions from transactional-outbox telemetry and improve counterfactual deployment-risk forecasts compared with simpler monitoring and prediction methods?\
> \
> The system represents a Ruby-to-Java strangler migration.\
> \
> Two functionally equivalent implementations may generate different synchronous database workloads because of implementation-specific SQL and transaction patterns.\
> \
> Both share a database and logical transactional-outbox publisher.\
> \
> Independent expensive background queries introduce hidden resource contention.\
> \
> We evaluate holding Java traffic at 25% versus promoting it to 60%.\
> \
> The experiment must be capable of showing that particle filtering offers no advantage.\
> \
> \## 3. Previously agreed modelling decisions\
> \
> \### Hidden state\
> \
> Our preferred compact representation is:\
> \
> \\[\
> X_t=(\lambda_t^{BG},W_t,P_t)\
> \\]\
> \
> Where:\
> \
> \- \\(\lambda_t^{BG}\\) represents hidden background-query arrival intensity.\
> \- \\(W_t\\) represents unfinished DB work.\
> \- \\(P_t\\) represents publisher operating condition.\
> \
> This is an \*\*approximate state representation\*\*, not a complete Markov description of the physical simulator.\
> \
> It omits details such as queue ordering, pending-event age distributions and the publisher's current phase.\
> \
> Challenge whether the approximation is sufficient for the intended predictions, but do not expand the state indiscriminately.\
> \
> If augmentation is necessary, justify the smallest additional representation.\
> \
> \### Observation boundary\
> \
> The filter's live observations must derive only from the transactional-outbox table and its observable record lifecycle.\
> \
> Permitted measurements include:\
> \
> \- Pending count.\
> \- Oldest pending age.\
> \- Completed publication throughput.\
> \- Completed commit-to-mark delay.\
> \
> These measurements are available at five-second intervals under the existing time-causal observation contract.\
> \
> Processed records and completion timestamps are retained in the intended outbox model.\
> \
> The filter must not receive:\
> \
> \- Actual background-query activity.\
> \- True database queue state.\
> \- Application latency.\
> \- Publisher regime labels.\
> \- Simulator condition labels.\
> \- Future outcomes.\
> \- Counterfactual ground truth.\
> \
> Known routing controls and appropriately calibrated model parameters are permitted.\
> \
> The observations are correlated measurements from one telemetry source.\
> \
> \### Background regime dynamics\
> \
> Use a small set of persistent background-intensity regimes, initially normal and elevated.\
> \
> The particle filter should permit probabilistic regime transitions at every five-second step.\
> \
> Its transition model should be time-homogeneous for the initial experiment.\
> \
> The simulator's existing fixed intervention times remain unchanged.\
> \
> The filter must not be given the experimental switching time or condition label.\
> \
> Transition probabilities must be justified using development data, physical assumptions or sensitivity analysis.\
> \
> Do not invent switching probabilities solely to improve results.\
> \
> \### Hybrid modelling approach\
> \
> Prefer:\
> \
> \- A physically motivated transition model based on the established stochastic workload.\
> \- An empirically calibrated joint outbox observation likelihood.\
> \- Model-based counterfactual forecasting from the posterior.\
> \
> The transition and observation models must be specified independently of protected outcomes.\
> \
> Do not give the filter direct access to the physical generator's hidden state.\
> \
> \## 4. Core questions for the grill\
> \
> Focus on consequential decisions.\
> \
> \### A. Transition dynamics\
> \
> 1\. How should background regime-transition probabilities be obtained when the frozen simulator uses fixed interventions?\
> 2\. How should unfinished DB work evolve under arrival and service uncertainty?\
> 3\. How should publisher condition persist or change?\
> 4\. What omitted queue and publisher memory materially affects prediction?\
> 5\. How will the approximate model be checked for physical plausibility?\
> \
> \### B. Observation likelihood\
> \
> 6\. How should we construct a joint likelihood for the four correlated outbox measurements?\
> 7\. How should we handle empty outboxes, no marks, missing samples and delayed observations?\
> 8\. How should the likelihood be calibrated from development histories?\
> 9\. How will we test calibration and identifiability?\
> 10\. How do we avoid a model that simply memorises the three experimental conditions?\
> \
> \### C. Particle-filter mechanics\
> \
> 11\. What bootstrap proposal should be used?\
> 12\. How many particles are sufficient for the initial experiment?\
> 13\. When should resampling occur?\
> 14\. How should numerical degeneracy and particle impoverishment be detected?\
> 15\. Which deterministic tests establish that Bayesian updates are implemented correctly?\
> \
> \### D. Counterfactual forecasting\
> \
> 16\. How will a posterior over approximate hidden states produce probabilities of write-SLO breaches?\
> 17\. How will the model forecast both 25% hold and 60% promote outcomes?\
> 18\. How will it propagate uncertainty in future arrivals, service demands and background conditions?\
> 19\. How do we avoid using simulator ground truth while generating forecasts?\
> 20\. How will we distinguish state-estimation accuracy from incremental deployment-risk prediction?\
> \
> \### E. Scientific evaluation\
> \
> 21\. Which existing prior, snapshot and temporal-history predictors must be retained?\
> 22\. What constitutes a credible queue-based comparator?\
> 23\. How many fresh independent protected roots are required?\
> 24\. Which metrics and confidence intervals will be used?\
> 25\. Which ablations and model-mismatch tests are essential within the remaining module-project timeframe?\
> \
> \## 5. Scientific safeguards\
> \
> Preserve the following distinctions:\
> \
> \- Predicting absolute promotion risk is not equivalent to predicting incremental promotion risk.\
> \- Estimating background demand accurately does not guarantee better deployment decisions.\
> \- Classifying simulator operating conditions does not establish individual-decision predictability.\
> \- A large population-average causal effect does not guarantee useful pre-decision information.\
> \- A particle filter must not be rewarded simply for learning a fixed experimental intervention schedule.\
> \- The observation model must not treat correlated outbox metrics as independent without justification.\
> \- The risk forecaster must not receive privileged simulator state.\
> \- The model must be evaluated on fresh protected roots, not the already-inspected telemetry-sufficiency evaluation set.\
> \
> The existing simulator is a synthetic FIFO approximation, not a calibrated production database.\
> \
> \## 6. Grill interaction\
> \
> Ask consequential questions sequentially.\
> \
> For each decision:\
> \
> 1\. Explain the modelling options in accessible terms.\
> 2\. State their mathematical and scientific implications.\
> 3\. Recommend a defensible default.\
> 4\. Identify what would make the assumption invalid.\
> 5\. Ask for my decision before proceeding.\
> \
> Avoid routine Python architecture questions.\
> \
> Prefer the smallest scientifically defensible model.\
> \
> Do not turn this into an open-ended research programme.\
> \
> The final-project deadline is 24 December 2026, with an internal completion target of 15 December.\
> \
> \## 7. Specification deliverables\
> \
> After the grill, prepare an implementation-ready specification and plan covering:\
> \
> \- The latent state and approximation boundary.\
> \- Transition distributions and parameter sources.\
> \- Joint observation likelihood.\
> \- Bootstrap particle-filter algorithm.\
> \- Posterior counterfactual forecasting.\
> \- Baselines.\
> \- Dataset splits and independent evaluation.\
> \- Reproducibility.\
> \- Acceptance criteria.\
> \- Scientific limitations.\
> \
> Arrange an independent scientific review focused particularly on transition-model validity, identifiability, information leakage and forecasting methodology.\
> \
> Resolve material issues and present the specification for approval.\
> \
> \*\*Do not implement the particle filter before approval.\*\*\
> \
> \## First action\
> \
> Inspect the frozen simulator and prior research evidence.\
> \
> Identify any contradiction between our proposed three-factor hybrid model and the actual data-generating process.\
> \
> Then ask the single most important remaining scientific question.\

<details><summary>4 previous messages</summary>

> I’ll use grill-with-docs, with the grilling and domain-modeling skills, to trace the proposed state through the simulator, the outbox measurements and the forecast target. Then I’ll bring you one design decision grounded in what the code actually does.
>
> <details><summary>Explored a list, ran 3 commands</summary>
>
> - Ran `cat docs/agents/issue-tracker.md docs/agents/triage-labels.md docs/agents/domain.md`
>
> - Ran `cat [HOME]/.agents/skills/grill-with-docs/SKILL.md [HOME]/.agents/skills/grilling/SKILL.md [HOME]/.agents/skills/domain-modeling/SKILL.md`
>
> <details><summary>Explored a list</summary>
>
> - Listed files
>
> </details>
>
> - Ran `pwd && git status --short --branch && git remote -v && git branch -avv && git tag --list`
>
> </details>
>
> <details><summary>Explored 8 files, 2 searches, ran 10 commands</summary>
>
> - Ran `cat CODE_STYLE.md README.md GLOSSARY.md docs/adr/*.md docs/simulator-v1-promotion.md docs/simulator-v1-verification.json simulator/README.md`
>
> - Ran `cat simulator/config.py simulator/inputs.py simulator/workload.py simulator/observations.py simulator/replay.py`
>
> - Ran `gh pr list --repo alistairkung/particle-filter-deployment-gate --state all --limit 10 --json number,title,state,headRefOid,mergedAt,mergeCommit,url`
>
> - Ran `git ls-remote origin refs/heads/main refs/heads/codex/extract-simulator-v1 'refs/tags/*'`
>
> <details><summary>Explored 6 files</summary>
>
> - Read `./feasibility_pilot/FEASIBILITY_REPORT.md`
> - Read `./simulator/model.py`
> - Read `./telemetry_sufficiency/plant.py`
> - Read `./docs/simulator-v1-promotion.md`
> - Read `./docs/milestones/002-telemetry-sufficiency.md`
> - Read `./telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md`
>
> </details>
>
> - Ran `git diff --name-status main...HEAD && git log --oneline main..HEAD`
>
> <details><summary>Explored 2 files, 2 searches</summary>
>
> - Read `./telemetry_sufficiency/plant.py`
> - Read `./simulator/model.py`
> - Searched for `^#|250 ms|pre-decision|regime|negative control` in `SPEC.md`
> - Searched for `^def |^LEVELS` in `methods.py`
>
> </details>
>
> - Ran `git show main:telemetry_sufficiency/plant.py | sed -n '1,275p'`
>
> - Ran `cat telemetry_sufficiency/SPEC_REVIEW.md && cat telemetry_sufficiency/results/v1/verification-review.json && git show main:docs/simulator-v1-promotion.md`
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./feasibility_pilot/SPEC.md`
> - Read `./telemetry_sufficiency/SCIENTIFIC_SPEC.md`
>
> </details>
>
> - Ran `cat telemetry_sufficiency/methods.py && git show main:README.md`
>
> - Ran `git diff --stat 141b0f2..HEAD && cat feasibility_pilot/results/frozen/summary/clean-reproduction.json | head -c 1100`
>
> - Ran `cat docs/simulator-v1-verification.json && gh issue view 10 --repo alistairkung/particle-filter-deployment-gate --json title,state,url`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `gh api -H 'Accept: application/vnd.github.raw+json' 'repos/alistairkung/msc-ai-learning/contents/lesson_logs/aims5701/projects/particle_filter_feasibility_review.md?ref=1926d104a81388387f9314308fa3e4f0cab886d3' | head -100`
>
> Tool call
>
> Tool: read_thread
> Status: completed
>
> </details>
</details>

The first decision is **what the 120-second forecast assumes about a change in background load after the routing decision**. The frozen experiment establishes what happens when an existing condition persists. It provides no estimate of how often that condition would change spontaneously.

**Baseline.** I verified remote `main` at `28be222`. The shared simulator extraction is still open in PR #11 at `d929b38`. Its reviewed implementation is `141b0f2`, and the remaining commit adds documentation and verification records. The candidate receipt records reproduction of both GO and READY. The release dependency is merge, verification of the merged revision, and tagging. `simulator-v1.0.0` does not yet exist. [Extraction PR](https://github.com/alistairkung/particle-filter-deployment-gate/pull/11) · [Freeze and reproduction record](./docs/simulator-v1-promotion.md)

**Two findings from the implementation matter for the three-factor model.**

- **Regime changes are assigned by the experimenter.** All ordinary histories start at 3.5 background queries/s with 2 ms acknowledgements. At −30 s, one group moves to 5.5 queries/s, another moves to 50 ms acknowledgements, and the reference group continues unchanged. Each setting persists through the ordinary forecast horizon. Counting those interventions would estimate the study design’s assignment frequency. It would tell us nothing about spontaneous recovery. Independently switching the two factors would also generate an elevated-load, slow-publisher combination for which the study has no calibration histories. [Workload and publisher assignment](./telemetry_sufficiency/plant.py:40) · [Study population](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:11)
- **\(W_t\) has a precise physical meaning, and a precise limit.** It determines how long a write joining the FIFO at that instant must wait. But consider two instants with the same \(\lambda_t^{BG}\), \(W_t=0\), and a slow publisher. In one, the outbox is empty. In the other, the publisher is waiting off-DB for an acknowledgement and owes a mark for an already committed row. Even with identical future external arrivals, the second system will submit DB work that the first will never submit. The public pending count distinguishes these two cases. That gives us a concrete development test of the approximation before adding a fourth latent variable. [FIFO reservation](./simulator/model.py:26) · [Publisher lifecycle](./simulator/model.py:81)

### Decision 1 · Which future should the primary forecast describe?

I recommend **persistence through the horizon for the primary hold and promote forecasts**. During the observed prefix, the filter can still change its regime belief every five seconds under a time-homogeneous transition prior, with no input marking −30 s. At the decision, draw a regime from the posterior and carry it through both matched action forecasts. Future arrivals, service demands and queue evolution remain stochastic. Every method gets the same declared persistence assumption. The forecaster receives neither the actual regime nor an indication that a particular future contains a surprise.

The alternative is to keep switching during the forecast. If the probability of leaving the current regime is \(q\) per five-second step, the probability of at least one departure over the horizon is \(1-(1-q)^{24}\). That choice can materially change both action risks even with exactly the same posterior at the cut. I would use it as a prespecified sensitivity analysis. It belongs in the primary forecast if the intended deployment question includes unscheduled changes during the next two minutes. In that case we need an independently justified range of dwell times.

This matters for the decision itself. In the historical protected results, contention raised absolute promotion risk to 100%, yet the incremental risk of promoting was **16.2 percentage points**, compared with **38.8 points** under reference conditions. Holding already breached often under contention. The history predictor’s incremental-risk advantage over the complete snapshot also remained unresolved. These are reasons to preserve a genuine possibility that a simpler forecast wins on fresh roots. [Protected readiness report](./telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md:13)

**Shall we define the primary target as hold and promote risk conditional on the inferred operating regime persisting for 120 seconds, with continued switching reserved for the model-mismatch analysis?**

> **Decision 1 — APPROVED.**
>
>
>
> Define the primary 120-second counterfactual forecast under the assumption that the inferred operating regime persists throughout the horizon.
>
>
>
> During the pre-decision observation period, retain time-homogeneous probabilistic regime transitions at every five-second update. Do not expose the experiment's fixed intervention time or its condition labels to the filter.
>
>
>
> At the decision point:
>
> 1. Retain the posterior uncertainty over background intensity, unfinished DB work and publisher condition.
> 2. Sample or integrate over the inferred operating regimes without revealing their true identities.
> 3. Keep background-intensity and publisher regimes fixed within each primary forecast continuation.
> 4. Continue simulating stochastic arrivals, service demands, queue evolution and publisher processing.
> 5. Produce separate 25% hold and 60% promote breach-risk forecasts from the same posterior.
>
> Apply the same declared future-persistence assumption and permitted information to all forecasting baselines.
>
>
>
> Document explicitly that persistence is a synthetic evaluation assumption, not a prediction that production background workloads remain unchanged.
>
>
>
> Reserve post-decision stochastic regime switching for a separately specified sensitivity or model-mismatch experiment. Its transition probabilities or dwell-time assumptions must be justified independently and frozen before evaluation.
>
>
>
> One important clarification: do not equate holding the regime fixed with holding DB workload or queue state fixed. The realised query arrivals, service demands and outstanding work continue to evolve.
>
>
>
> Please record this decision and proceed to the next consequential modelling question, particularly how our approximate three-factor state propagates unfinished DB work and publisher-related queue memory.
>
>
>
> I have merged the simulator into main now

<details><summary>1 previous message</summary>

> I’ll verify the merge and tag, record Decision 1 in the project’s ADRs, and use the merged FIFO and publisher code to frame the next question about unfinished work.
</details>

Recorded Decision 1 in [ADR 0003](./docs/adr/0003-regime-persistence-in-action-forecasts.md). It fixes each sampled background and publisher regime for the primary 120-second forecast while arrivals, service demands, publisher processing and unfinished work continue to evolve. I verified that PR #11 merged at `aa48b7a` and that its tree matches the reviewed candidate head. The ADR is on the local `codex/particle-filter-research-design` branch based on that merge. The remote has no simulator release tag yet. [Merged PR](https://github.com/alistairkung/particle-filter-deployment-gate/pull/11)

### Decision 2 · How much publisher memory should a particle carry?

**I recommend keeping the three latent factors, using pending count as observed context, and advancing unfinished DB work at the times visits join the FIFO.** Five seconds is the observation cadence. Work can arrive, drain completely, and begin accumulating again between readings.

For consecutive visit admissions \(j-1\) and \(j\), let \(W_{j-1}\) be the unfinished work just after the earlier admission, \(\delta_j\) the elapsed time, and \(S_j\) the new visit’s service demand. All three are measured in seconds. The FIFO update is

\[
W_j=\max(0,W_{j-1}-\delta_j)+S_j.
\]

The timing matters. If an idle DB receives a 100 ms query ten milliseconds before a reading, 90 ms of work remains at the reading. Subtracting five seconds of capacity from the interval’s total demand would report zero. The event-level update also gives the waiting time faced by each simulated write, which matters for the 250 ms deadline. [FIFO implementation](./simulator/model.py:26) · [Write-SLO definition](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:36)

**The approximation is deciding when the publisher submits its next visit.** A pending row might await its claim, be partway through an off-DB acknowledgement, or already have a mark queued. Adding claim and mark work for every pending row immediately would move future work into the present and could count an already queued visit twice. I propose using the latest available pending count at the **start** of an interval, then averaging over compatible publisher progress using development traces. The ending reading supplies the subsequent Bayesian update. During forecasts, each continuation evolves its own pending count from simulated commits and marks. [Publisher lifecycle](./simulator/model.py:81)

**What would change my recommendation.** On held-out development roots, compare predicted five-second mark counts and residual DB work with evaluator replay, especially when the same starting pending count occurs during different publisher phases. Then check whether carrying the phase and its residual wait materially improves hold or promote risk calibration. A repeatable error in the queue or mark predictions that affects action forecasts would justify that small augmentation. Until then, the compact model has a specific assumption we can test.

**Shall we adopt event-timed FIFO work with pending count as the initial publisher-memory approximation, and require development evidence before carrying publisher phase and residual wait between updates?**

> **Decision 2 — APPROVED WITH TWO SAFEGUARDS.**
>
>
>
> Retain our compact three-factor hidden-state model:
>
>
>
> [\
> X_t=(\lambda_t^{BG},W_t,P_t)\
> ]
>
>
>
> Use event-timed FIFO workload propagation:
>
>
>
> [\
> W_j=\max(0,W\_{j-1}-\delta_j)+S_j\
> ]
>
>
>
> This should operate within each five-second interval rather than applying only a coarse interval-total workload update.
>
>
>
> The physical recurrence must operate on each particle's hypothetical workload trajectory, never the simulator's evaluator-only queue state.
>
> ### Publisher-memory approximation
>
> Approve using the latest available outbox pending count as observed context for approximating publisher progress.
>
>
>
> Do not immediately add publisher phase and residual acknowledgement time as hidden-state dimensions.
>
>
>
> However, preserve the following requirements:
>
> 1. **Time causality:** Use only pending-count observations delivered by the start of the prediction interval. The ending observation must not influence the preceding prediction.
> 2. **No double-counting:** Explicitly document the conditional probability factorisation when an observed count conditions the transition and also appears in the observation vector. Avoid treating the same observation as independent evidence twice.
> 3. **Publisher work accounting:** Do not immediately enqueue all claim and mark work owed by pending events. Respect the fact that the publisher processes events sequentially, may be waiting off-DB, and may already have visits queued. Avoid counting an existing visit twice.
> 4. **Development validation:** Compare predicted five-second mark counts and residual DB work against evaluator ground truth, especially for histories with similar pending counts but different publisher phases.
> 5. **Approximation challenge:** Use development-only diagnostics to assess whether knowledge of publisher phase and residual acknowledgement time materially improves physical predictions or hold/promote risk calibration. Such privileged information must not enter the deployed filter.
> 6. **Minimal augmentation:** Add publisher-memory state only if the compact model exhibits a repeatable, consequential deficiency. Document the evidence and smallest justified correction before modifying the state representation.
>
> The three-factor model remains explicitly approximate. We do not claim it is a complete Markov representation of the simulator.
>
>
>
> Please record Decision 2 and continue to the next scientific modelling question.

<details><summary>1 previous message</summary>

> I’ll record Decision 2 with the probability factorisation and the development test for publisher memory. I’ll then check which combinations of background intensity and publisher condition the existing histories can support.
</details>

Recorded Decision 2 in [ADR 0004](./docs/adr/0004-particle-workload-and-publisher-memory.md). It specifies event-timed FIFO propagation on each particle’s own trajectory and gives the conditional probability factorisation. A count delivered at the start can guide publisher progress. The ending count enters once through the joint observation likelihood. The ADR also records the development evidence required before adding publisher memory.

### Decision 3 · Can a particle represent simultaneous background contention and publisher slowdown?

The frozen ordinary experiment contains three combinations of background query rate and off-DB acknowledgement time. It exercises \((3.5/\mathrm{s}, 2\ \mathrm{ms})\), \((5.5/\mathrm{s}, 2\ \mathrm{ms})\), and \((3.5/\mathrm{s}, 50\ \mathrm{ms})\). The two mechanisms could physically coexist, but the study supplies no histories at \((5.5/\mathrm{s}, 50\ \mathrm{ms})\). This choice determines which explanations a particle can entertain when it sees a growing backlog. [Study population](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:11)

**I recommend restricting the primary model to the three tested combinations.** Treat \((\lambda_t^{BG},P_t)\) as a joint discrete variable with three possible values, alongside continuous \(W_t\). A time-homogeneous transition matrix can then operate on those three values every five seconds. The filter infers their probabilities from outbox history. This decision sets the possible states and leaves the numerical transition probabilities open.

That restriction gives the model a consequential piece of prior knowledge: **within this experiment, evidence for a slow publisher is also evidence against elevated background intensity.** The historical temporal classifier identified all 400 protected publisher-slowdown roots. A three-combination filter could therefore improve pooled forecasts through regime recognition alone. The primary comparison should make the same workload assumption available to baselines, and a claim about the value of tracking \(W_t\) would need evidence beyond regime recognition. [Protected classification and within-condition results](./telemetry_sufficiency/results/v1/Experimental_Readiness_Report.md:38)

The alternative is to allow all four combinations. That becomes necessary if the intended claim includes a slow publisher masking *simultaneous* DB contention. It would require separate development histories to calibrate the joint outbox likelihood in that setting and fresh evaluation histories to test the claim. The three existing combinations cannot establish how the fourth behaves.

**Shall we restrict the primary filter to the three tested regime combinations and explicitly limit its conclusions to a workload where elevated background demand and publisher slowdown occur separately?**

> **Decision 3 — APPROVED WITH SAFEGUARDS.**
>
>
>
> Restrict the primary particle-filter model to the three operating-regime combinations supported by the completed telemetry-sufficiency study:
>
> - A: Reference background demand (3.5 queries/s), nominal publisher (2 ms).
> - B: Elevated background demand (5.5 queries/s), nominal publisher (2 ms).
> - C: Reference background demand (3.5 queries/s), slow publisher (50 ms).
>
> Represent these as one joint discrete regime variable (Z_t), alongside continuous unfinished DB work (W_t).
>
>
>
> This is a compact representation of our original three-factor model, not a change in the physical interpretation.
>
>
>
> Do not include simultaneous elevated contention and slow publishing in the primary state space without additional calibration data.
>
> ### Scientific safeguards
>
> 1. **Scope of inference:** Explicitly state that the primary model excludes simultaneous elevated background demand and publisher slowdown. This is an experimental restriction, not a production assumption.
> 2. **Fair comparisons:** Give all forecasting methods the same declared regime-space assumptions and workload-law information. Do not give the particle filter privileged knowledge unavailable to its baselines.
> 3. **Regime recognition versus queue inference:** Report per-condition forecasting results and evaluate whether estimating unfinished DB work adds predictive value beyond identifying A/B/C.
> 4. **No hidden regime labels:** The filter must infer the current regime from permitted outbox history. It must not receive the actual condition label or the experiment's intervention timing.
> 5. **Model mismatch:** Reserve simultaneous elevated contention and slow publishing as a separately specified robustness scenario if time permits. A filter that cannot represent that state may become miscalibrated, and this should be reported rather than concealed.
> 6. **Transition calibration:** The three-state transition probabilities remain unresolved. Do not derive them from the experimental condition frequencies or fixed intervention schedule.
> 7. **Forecast persistence:** Preserve Decision 1: sample or integrate over posterior regimes at the cut, then hold each regime fixed during the primary 120-second forecast while stochastic workloads and queue states continue evolving.
>
> Please record this decision and continue to the next consequential scientific question.

> One additional clarification for Decision 3.
>
>
>
> Please explicitly document **both deliberate modelling simplifications** in the ADR, forthcoming particle-filter scientific specification and final-report limitations plan.
>
>
>
> **1. Approximate Markov state**
>
>
>
> We use a compact state (X_t=(Z_t,W_t)), representing the operating regime and unfinished database work.
>
>
>
> This is not a complete Markov state for the physical simulator. It omits the ordered database queue, outstanding event timestamps, publisher phase and residual acknowledgement time.
>
>
>
> We accept this as an initial approximation to be evaluated, not as an established sufficient state representation.
>
>
>
> **2. Restricted operating-regime space**
>
>
>
> The primary model includes only:
>
> - Reference background demand with nominal publisher.
> - Elevated background demand with nominal publisher.
> - Reference background demand with slow publisher.
>
> It excludes simultaneous elevated background demand and slow publishing.
>
>
>
> This restriction reflects the calibration and evaluation conditions currently supported by our experiment. It is not a claim that these disturbances cannot coexist in production.
>
>
>
> **Scientific requirements**
>
> - Explain why each simplification was chosen: interpretability, experimental support and bounded MSc project scope.
> - State what information or physical behaviour is omitted.
> - Identify how each simplification could affect state estimation, observation likelihoods and hold/promote risk forecasts.
> - Evaluate the three-factor approximation using development diagnostics before introducing additional latent dimensions.
> - Report per-condition performance so regime recognition cannot be mistaken for accurate queue-state estimation.
> - Preserve the simultaneous-disturbance scenario as optional model-mismatch research, not required initial scope.
> - Do not add model complexity solely to make it resemble the physical simulator.
>
> Treat both simplifications as deliberate and testable research assumptions.
>
>
>
> Please incorporate these clarifications into Decision 3 and continue the scientific grill without expanding the primary model.

<details><summary>1 previous message</summary>

> I’ll record both assumptions in Decision 3 and carry them into the working specification and final-report limitations plan. Then I’ll turn to the transition prior, which the fixed intervention schedule cannot identify.
</details>

Recorded Decision 3 in [ADR 0005](./docs/adr/0005-compact-state-and-regime-support.md) and in the [working scientific specification and final-report limitations plan](./particle_filter/SCIENTIFIC_SPEC.md). Both documents distinguish two assumptions with different failure modes.

- **Approximate state.** Two particles with the same \(Z_t\), \(W_t\) and observed pending count can have different times to the next mark. The plan tests whether omitted queue and publisher memory produces repeatable errors in five-second predictions or action-risk calibration before adding a latent dimension.
- **Restricted regime space.** A/B/C cover the primary experiment. Under that restriction, recognising a slow publisher also rules out elevated background intensity. The report will show per-condition results and compare forecasts using the same regime probabilities with and without a history-specific estimate of \(W_t\). Simultaneous disturbances remain an optional mismatch test.

### Decision 4 · How persistent should the filter assume a regime is before the cut?

I recommend expressing persistence as a **half-life**: the time over which the prior assigns a 50% chance that the current regime has persisted without a change. This makes the assumption easier to judge than a matrix of five-second probabilities. For half-life \(h\) seconds, the probability of leaving the current regime at each five-second update is

\[
q(h)=1-2^{-5/h}.
\]

**My proposed default is a common two-minute half-life**, with one and four minutes as prespecified sensitivity cases. Those choices give five-second departure probabilities of **2.85%**, **5.61%**, and **1.43%**, respectively. The two-minute default has a concrete implication: over the full 60-second observation history, the prior gives about a **29% chance of at least one change**. Outbox evidence can move the posterior strongly in either direction. This proposal concerns only pre-decision filtering. Decision 1 still governs both forecast continuations.

The two-minute value is a declared modelling assumption. The existing experiment schedules an onset and supplies no spontaneous recoveries from which to estimate separate dwell times. A common half-life avoids inventing a different rate for each mechanism. Independent evidence that publisher slowdowns and background-load episodes persist on materially different timescales would justify separate values. If the filter’s apparent advantage changes sign across the prespecified range, the report should identify that dependence. [Frozen intervention design](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:11)

**Shall we use a common two-minute pre-decision regime half-life as the primary assumption and freeze the one- and four-minute sensitivity cases before evaluation?**

> **Decision 4 — APPROVED.**
>
>
>
> Use a common **120-second pre-decision regime half-life** as the primary modelling assumption.
>
>
>
> Freeze **60-second and 240-second half-lives** as predeclared sensitivity cases.
>
>
>
> Convert each half-life to its five-second departure probability using:
>
>
>
> [\
> q(h)=1-2^{-5/h}\
> ]
>
>
>
> The primary two-minute half-life therefore gives approximately 2.85% departure probability per five-second update.
>
>
>
> Please document the following:
>
> 1. The half-life describes persistence of the inferred operating regime, not the mean time between actual customer queries.
> 2. It is a declared modelling assumption, not a transition rate estimated from production telemetry or the frozen simulator's assigned intervention schedule.
> 3. Use the same half-life across the three supported regimes in the primary model. This avoids inventing separate persistence parameters without evidence.
> 4. Apply these transitions only during pre-decision inference. Preserve Decision 1: the inferred regime remains fixed during each primary 120-second counterfactual forecast.
> 5. Evaluate sensitivity using the predeclared 60-, 120- and 240-second settings without selecting the winner on protected test results.
> 6. Report whether conclusions about state estimation, action-risk calibration and incremental-risk improvement depend materially on the assumed half-life.
> 7. Do not introduce a hidden time-dependent transition probability around the experiment's fixed intervention time.
>
> **One transition-model detail remains unresolved:** the half-life specifies the probability of leaving a regime but not the destination.
>
>
>
> Please make the next grill question about the allowed transition graph and conditional destination probabilities for A, B and C.
>
>
>
> Prefer the smallest defensible transition structure consistent with our restricted regime space.
>
>
>
> Do not implement yet.

<details><summary>1 previous message</summary>

> I’ll record the approved half-lives and their interpretation, then compare the smallest transition graphs on what they let the filter infer in a single five-second update.
</details>

Recorded Decision 4 in [ADR 0006](./docs/adr/0006-pre-decision-regime-half-life.md) and the [working scientific specification](./particle_filter/SCIENTIFIC_SPEC.md). The 120-second half-life is primary. The 60- and 240-second cases are fixed sensitivity analyses. All three apply only before the decision cut.

### Decision 5 · Where can a particle go when it leaves a regime?

I recommend the graph **B ↔ A ↔ C**, where A is reference, B is elevated background demand, and C is slow publishing. Each edge changes one physical mechanism. **Conditional on departure**, a particle leaving A chooses B or C with probability ½ each. A particle leaving B or C returns to A. The equal split is an explicit assumption of symmetry between the two possible onsets. The experiment’s allocation frequencies supply no estimate of their relative occurrence.

With \(q=1-2^{-5/h}\), the full five-second transition probabilities are:

| From \ To | A · Reference | B · Elevated background | C · Slow publisher |
|---|---:|---:|---:|
| **A** | \(1-q\) | \(q/2\) | \(q/2\) |
| **B** | \(q\) | \(1-q\) | \(0\) |
| **C** | \(q\) | \(0\) | \(1-q\) |

Two consequences matter. First, with the common departure probability, the chain’s long-run regime proportions are **½ A, ¼ B, ¼ C**. A is more common because both disturbances recover through it. Those proportions are a property of the proposed prior. They determine neither the initial regime probabilities nor the evaluation weights.

Second, an individual particle in B needs at least two updates to reach C. The alternative is a fully connected graph that allows a disturbance to end and the other to begin within one five-second interval. That would be preferable if rapid handovers were part of the target workload. Under the frozen design there are no observed B-to-C or C-to-B handovers to justify assigning them direct probability. The proposed graph makes that limitation explicit and introduces no further fitted parameters. [Frozen regime assignments](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:11)

**Shall we adopt B ↔ A ↔ C, with a 50/50 split on departure from A and return to A on every departure from B or C, for all three pre-decision half-lives?**

> **Decision 5 — APPROVED.**
>
>
>
> Adopt the pre-decision transition graph:
>
>
>
> **B ↔ A ↔ C**
>
>
>
> Where:
>
> - A = reference background demand, nominal publisher.
> - B = elevated background demand, nominal publisher.
> - C = reference background demand, slow publisher.
>
> For each five-second update, use the previously approved departure probability:
>
>
>
> [\
> q(h)=1-2^{-5/h}\
> ]
>
>
>
> The transition matrix is:
>
>
>
> [\
> T(h)=\
> \begin{bmatrix}\
> 1-q & q/2 & q/2\\\
> q & 1-q & 0\\\
> q & 0 & 1-q\
> \end{bmatrix}\
> ]
>
>
>
> Use the same structure for the primary 120-second half-life and the predeclared 60- and 240-second sensitivity cases.
>
> ### Scientific qualifications
>
> 1. The equal split between A→B and A→C is an explicit symmetry assumption, not an empirically measured incident frequency.
> 2. The stationary distribution of (0.5, 0.25, 0.25) is a mathematical consequence of this transition model, not an estimate of production operating-condition prevalence.
> 3. The initial regime prior must be specified separately. Do not silently equate it with the stationary distribution or with the experiment's condition labels.
> 4. Direct B→C and C→B transitions are excluded as a scope-limiting approximation. Document the potential detection delay and inability to represent rapid handovers.
> 5. Preserve the existing restriction against simultaneous elevated background contention and slow publishing.
> 6. The filter must not receive the experiment's fixed intervention timing or true regime labels.
> 7. During the primary 120-second action forecasts, regimes remain fixed as approved in Decision 1.
>
> ### Verification
>
> Add deterministic transition-matrix tests covering normalisation, allowed edges, symmetry and the stationary distribution for all three half-lives.
>
>
>
> Document this decision in the ADR and scientific specification.

<details><summary>1 previous message</summary>

> I’ll record the approved graph and add executable checks for the specified matrix at all three half-lives. Then I’ll frame the initial-prior decision separately from the graph’s stationary distribution.
</details>

Recorded Decision 5 in [ADR 0007](./docs/adr/0007-regime-transition-destinations.md) and the [scientific specification](./particle_filter/SCIENTIFIC_SPEC.md). The deterministic checks passed for all three half-lives. They verify row normalisation, allowed and forbidden edges, symmetry, half-life persistence and the stationary distribution. These checks cover the specified matrix. Verification of the eventual filter will apply the same assertions to its actual transition matrices.

### Decision 6 · What should the filter believe before the first outbox reading?

I recommend **equal initial probability for each supported regime**, \(\Pr(Z_{\mathrm{start}}=A,B,C)=(1/3,1/3,1/3)\), for every root and all three half-lives. This gives the first reading a clear role: a likelihood ratio of 3 in favour of B over A produces posterior odds of 3:1 if applied directly to that prior. Equal weights express symmetry across the three named possibilities. They do imply a combined starting probability of \(2/3\) for either disturbance, so the choice has a substantive consequence.

Two alternatives make different information assumptions. Starting at \((1,0,0)\) would match the evaluator’s reference-only warm-up and give the filter the correct starting regime before any telemetry arrives. That would be defensible if a controller had an independently verified reference start available to every method. Starting at \((1/2,1/4,1/4)\) would suit a first observation taken at a random time in a process that had run under the proposed transition law long enough to reach stationarity. The frozen experiment starts a new history and assigns its initial condition directly. [Study initialisation](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:11)

The proposed uniform prior applies **once, at the start of the history**. Subsequent regime probabilities evolve through the approved transition matrix and the delivered outbox evidence. If independent operating information establishes a different starting distribution, that would supply a reason to revisit this assumption.

**Shall we initialise every history with \((1/3,1/3,1/3)\) over A/B/C before the first five-second interval, with the same initial information available to every baseline?**

> **Decision 6 — APPROVED.**
>
>
>
> Initialise the regime component of every particle with:
>
>
>
> [\
> P(Z\_{\mathrm{start}}=A,B,C)=(1/3,1/3,1/3)\
> ]
>
>
>
> Apply this prior once, before the first five-second observation interval, for every root and all three half-life configurations.
>
> ### Scientific qualifications
>
> 1. The uniform distribution expresses symmetry across the three supported hypotheses. It is not an empirically estimated production prevalence or a mathematically unique uninformative prior.
> 2. The combined initial probability of the two disturbance regimes is 2/3. Document this consequence explicitly.
> 3. Do not initialise the filter using the simulator's true reference-only starting regime or the experimentally assigned operating-condition labels.
> 4. Do not silently substitute the transition matrix's stationary distribution of (0.5, 0.25, 0.25).
> 5. All forecasting baselines should receive the same **permitted information**. They need not use mathematically identical priors if their model classes differ, but none may access privileged initial regime labels or future conditions.
> 6. Preserve the uniform initial regime prior across the predeclared transition-half-life sensitivity analyses.
> 7. Report potential sensitivity to the initial prior as a modelling limitation. Do not select a more favourable prior using protected results.
>
> ### Next unresolved question
>
> The regime prior is now defined, but the complete initial particle distribution is not.
>
>
>
> Please make the next scientific grill question address:
>
> - How to initialise unfinished DB work (W\_{\mathrm{start}}).
> - Whether an empty initial physical queue is permitted knowledge or evaluator-only information.
> - How the publisher-memory approximation should be initialised.
> - How to avoid inadvertently giving the filter privileged simulator initial conditions.
>
> Prefer the simplest defensible initialisation consistent with our outbox-only observation boundary.

<details><summary>1 previous message</summary>

> I’ll record the uniform regime prior and check what the simulator exposes before the first reading. That determines whether zero queue work and an idle publisher can be treated as known or need an explicit startup assumption.
</details>

Recorded Decision 6 in [ADR 0008](./docs/adr/0008-initial-regime-prior.md) and the [scientific specification](./particle_filter/SCIENTIFIC_SPEC.md). The uniform regime prior applies once per history across all three half-lives. The specification also records its \(2/3\) initial disturbance probability and the requirement that baselines receive the same permitted information.

### Decision 7 · May the forecaster assume a known empty start?

**I recommend declaring a common empty start as a synthetic experimental assumption.** The simulator creates the FIFO with zero reserved work, an empty pending deque and an idle publisher. The observer delivers its first five-second reading at −55 s under immediate delivery. At −60 s, it has supplied no measurement from which a forecaster could infer any of those physical facts. The justification for an empty start is therefore the declared study protocol. [Plant initialisation](./simulator/model.py:49) · [Observation timing](./simulator/replay.py:49)

Under that assumption, initialise every particle with \(W_{\mathrm{start}}=0\) seconds and \(Z_{\mathrm{start}}\) drawn from the approved uniform prior. Start its hypothetical publisher with zero inherited pending rows, zero claim or mark visits outstanding, and no acknowledgement in flight. This is compatible with all three regimes: a slow publisher can be idle before its first row arrives.

Two details preserve the observation boundary:

- **Before the first reading**, the measured pending count is *unavailable*. Use the declared empty start to propagate the particle’s own first interval. Do not insert a zero-valued observation or give it likelihood weight. If the first delivery is missing, continue the hypothetical trajectory without resetting it.
- **For every root**, construct those starting values from the same declared constants, without inspecting the evaluator’s queue, publisher, regime or tape. Give every baseline the same startup assumption. Apply it only at the beginning of the 60-second history. At the routing decision, both action forecasts inherit the inferred backlog and publisher progress.

The alternative is appropriate if the intended claim includes **attaching monitoring to a service already running**. In that setting, an empty outbox can coexist with a busy DB, and an absent reading tells us even less. We would need a development-calibrated *joint* starting distribution for unfinished work and inherited publisher obligations. The frozen cold-start histories cannot establish performance under that alternative.

**Shall we permit the common empty-start assumption for the primary synthetic experiment, with \(W_{\mathrm{start}}=0\), no inherited publisher obligations, and no fabricated initial outbox reading?**

> **Decision 7 — APPROVED.**
>
>
>
> Permit a common, declared empty-start assumption for the primary synthetic experiment.
>
>
>
> At the beginning of the 60-second observation history:
>
> - Initialise every particle with (W\_{\mathrm{start}}=0).
> - Initialise the publisher approximation with no inherited pending records, claims, marks or acknowledgements.
> - Draw the operating regime from the previously approved uniform A/B/C prior.
> - Construct these initial values from declared constants, not evaluator-only simulator state.
>
> ### Scientific safeguards
>
> 1. **Known experimental initialization:** The empty start is permitted information supplied by the study protocol. It is not an observation inferred from the outbox table.
> 2. **No fabricated observation:** Before the first five-second reading becomes available, pending count is unavailable. Do not substitute a synthetic zero reading or assign it likelihood weight.
> 3. **Missing first observation:** If the first reading is absent or delayed, continue propagating each particle's hypothetical state without resetting its backlog or publisher progress.
> 4. **Fair comparisons:** Give all baselines the same declared cold-start information.
> 5. **No privileged state after initialization:** At later updates and at the deployment decision, the filter must estimate unfinished DB work and publisher progress from permitted observations. Do not refresh them from the simulator's physical state.
> 6. **Scope of conclusions:** Explicitly state that the primary experiment assumes a known empty physical start. It does not establish performance when monitoring attaches to an already-running service with unknown queue and publisher state.
> 7. **Validation:** Include deterministic tests establishing correct initial conditions, first-observation timing, missing-first-reading handling and the absence of evaluator-only state access.
> 8. **Future extension:** An uncertain warm-start distribution is a possible robustness experiment, but is not required for the primary MSc project.
>
> Please record Decision 7 in the ADR and scientific specification.
>
>
>
> Continue the grill with the next consequential modelling decision, preferably how to construct and calibrate the **joint outbox observation likelihood**.

<details><summary>1 previous message</summary>

> I’ll record Decision 7 and its verification cases, then trace how the outbox collector produces the four readings. Their shared count and timing constraints determine which joint likelihoods are defensible.
</details>

Recorded Decision 7 in [ADR 0009](./docs/adr/0009-known-empty-start.md) and the [scientific specification](./particle_filter/SCIENTIFIC_SPEC.md:73). The specification includes deterministic acceptance cases for startup, first delivery, a missing or delayed first reading, and isolation from evaluator state. The three existing observation-boundary tests passed. The filter-specific cases await implementation.

### Decision 8 · How should one five-second outbox reading change a particle’s weight?

**I recommend one joint likelihood that scores counts first, then timing conditional on those counts.** Let \(M\) be completed marks in the interval, \(N\) the ending pending count, \(A\) the oldest pending age, and \(D\) the median completed delay. Throughput is exactly \(M/5\), so \(M\) uses the throughput measurement once. Let \(C\) denote the particle’s proposed state transition and permitted history available at the interval start. The proposed update uses

\[
g(M,N,A,D\mid C)
= p(M\mid C)\;p(N\mid M,C)\;p(A,D\mid M,N,C).
\]

This factorisation lets a large backlog change how surprising an old pending row is. It also preserves the collector’s exact rules. When \(N=0\), age is zero with certainty. When \(M=0\), delay is undefined. Neither adds a second piece of evidence. A missing *reading* supplies no likelihood update at that boundary. A single Gaussian over all four fields would need special treatment for each of these cases. [Collector implementation](./simulator/observations.py:44)

**The development evidence makes that distinction consequential.** Of 14,400 five-second readings across 1,200 development roots, **3,822 had an empty outbox and none had zero marks**. We can calibrate how often an empty outbox occurs under this workload. The sample gives much weaker evidence about the probability of a no-mark interval. I would preserve that physically possible outcome in the count model and report its probability as weakly constrained. [Development observations](./telemetry_sufficiency/results/v1/development/observations.parquet)

For calibration, I recommend replaying **development roots only** to pair each reading with the physical regime and unfinished work at its own interval boundaries. The retained physical target gives one cut value per root. Reusing it for all twelve readings would teach the likelihood the wrong relationship. Fit on whole roots and check on disjoint development roots whether the model reproduces empty-outbox frequency, the joint count distribution, and the age–delay relationship within each regime. A systematic failure on those checks would challenge the fitted likelihood before it could affect protected forecasts. At inference, each particle supplies its own hypothesised state to the fitted likelihood. [Physical target extraction](./telemetry_sufficiency/plant.py:66)

**Shall we adopt this counts-first joint likelihood and calibrate it on interval-aligned development replays, with the choice of fitted distributions as the next decision?**

> **Decision 8 — APPROVED WITH SAFEGUARDS.**
>
>
>
> Adopt the counts-first joint observation likelihood:
>
>
>
> p(M\mid C),\
> p(N\mid M,C),\
> p(A,D\mid M,N,C)\
> ]
>
>
>
> Where:
>
> - M is the number of completed marks during the five-second interval.
> - N is the ending pending count.
> - A is the oldest pending age.
> - D is the median completed commit-to-mark delay.
> - C represents the particle's proposed transition and permitted prior history.
>
> The factorisation follows the probability chain rule. The individual fitted conditional distributions remain approximations that require calibration and validation.
>
> ### Requirements
>
> 1. **Preserve conditional dependence.** Do not treat pending count, oldest age, throughput and completed delay as four independent observations.
> 2. **Avoid duplicate evidence.** Throughput is M/5 and must not receive a second likelihood factor. If observed pending count also conditions the particle's propagation, define the sequential factorisation carefully so that it is not counted twice.
> 3. **Preserve exact observation semantics.**
>    - N = 0 implies A = 0 deterministically.
>    - M = 0 implies D is undefined, not zero.
>    - A missing complete reading receives no likelihood update.
>    - Use only observations available at the current update time.
> 4. **Interval-aligned calibration.** Use development simulations to recover the physical regime and unfinished DB work at the boundaries relevant to each five-second observation. Do not reuse a root's final cut-state target as the state label for earlier readings.
> 5. **Prevent leakage.** Evaluator-only physical states may be used for development calibration but must never be supplied as inference-time features or accessed from protected evaluation roots.
> 6. **Zero-mark support.** The fitted count model must permit M = 0 even though the current development observations contain no such intervals. Document the distributional assumption or smoothing procedure and its uncertainty.
> 7. **Conditional likelihood coherence.** Specify how hypothetical publisher events generated during particle propagation relate to the fitted mark-count and pending-count likelihoods. Avoid simultaneously treating the same generated quantity as both a deterministic prediction and an independent stochastic emission.
> 8. **Development validation.** Check the model's reproduction of empty-outbox frequency, joint count distributions and the conditional age–delay relationship, broken down by operating regime. Use root-disjoint development validation.
> 9. **No model selection on protected data.** Choose and calibrate conditional distribution families using development data only.
>
> Record Decision 8 in the ADR and scientific specification.
>
>
>
> **Next grill question:** Recommend concrete, minimal probability distributions for the count and timing components, explain how their parameters will be estimated, and identify how we'll detect serious likelihood misspecification.
>
>
>
> Do not begin implementation yet.

<details><summary>1 previous message</summary>

> I’ll record Decision 8 and check the development readings for constraints on the distribution choices, including count dispersion, timing dependence, and cases where the FIFO lifecycle determines a value exactly.
</details>

Recorded Decision 8 in [ADR 0010](./docs/adr/0010-counts-first-outbox-likelihood.md) and the [scientific specification](./particle_filter/SCIENTIFIC_SPEC.md). The specification makes one distinction explicit: hypothetical marks affect a particle’s FIFO workload, while the fitted joint likelihood scores the delivered reading once. A discrepancy with that particle’s simulated mark count receives no additional penalty.

### Decision 9 · Which distributions should we fit first?

I recommend **exact integer counts and coarsened timing measurements**. This preserves the information in each completed mark and pending row while avoiding a precise continuous density for two strongly related durations. In development intervals wholly under publisher slowdown, the correlation between log-transformed age and delay was **0.995** when rows were pending. In reference intervals it was **0.278**. A single correlation for all regimes would conceal that difference. [Development observations](./telemetry_sufficiency/results/v1/development/observations.parquet)

| Component | Proposed conditional distribution |
|---|---|
| **Completed marks \(M\)** | A **discretised normal** with a fitted centre and regime-specific spread. Assign each feasible integer its interval probability and normalise over the feasible range, including zero. Unlike a Poisson model, this lets the spread vary independently of the mean. The probability at zero is a tail extrapolation: none of the 14,400 development readings had zero marks. |
| **Ending pending count \(N\mid M,C\)** | Use a **hurdle model at the smallest feasible count**. If the immediately preceding boundary count \(n_0\) is known, that minimum is \(L=\max(0,n_0-M)\): at most \(M\) previously pending rows could have left. Fit a logistic probability for \(N=L\) and a positive, zero-truncated negative binomial for \(N-L\) above it. A stale count cannot impose this bound. This gives the 3,822 observed empty outboxes an explicit probability without allowing impossible backlog clearance. |
| **Age and delay \((A,D)\mid M,N,C\)** | Use **ordered time bands**. Fit the age-band probabilities first, then the delay-band probabilities conditional on the observed age band, counts and particle context. A starting set of boundaries is 0, 25 ms, 100 ms, 500 ms, 2 s, 5 s, 10 s and 20 s, with an open upper band. Apply deterministic lifecycle rules first. For example, if a previously observed oldest row was pending and no marks completed, its age advances by exactly five seconds. |

**Parameter estimation.** Fit regularised conditional regressions by maximum likelihood on interval-aligned development replays. Start with regime-specific intercepts and shared slopes for start/end unfinished work and the most recent available pending count, accounting for its staleness. Each later factor also receives the quantities it conditions on in the table. Fit the timing bands with ordinal logistic regression. At inference, regime and workload values come from each particle. Only the delivered outbox measurements supply evidence.

**What would invalidate the choice.** On whole development roots excluded from fitting, check predicted versus observed empty frequency, joint mark/backlog tails, and delay-band frequencies within age bands for each regime. Check one-step predictive intervals and whether successive readings repeatedly land on the same side of their predictions. A model can match average throughput yet systematically miss backlog bursts or repeatedly score the same persistent lag as a fresh surprise. A discrepancy that recurs across held-out root folds beyond root-level sampling uncertainty warrants revising the affected factor before locking it. The main trade-off to test is whether timing bands discard useful variation within a regime. The zero-mark tail remains weakly constrained even if these checks pass.

**Shall we adopt the discretised-normal mark count, hurdle negative-binomial pending count, and conditional timing bands as the first likelihood family to validate on development roots?**

> **Decision 9 — APPROVED AS THE INITIAL LIKELIHOOD FAMILY.**
>
>
>
> Having reviewed the three components, I agree with the proposed modelling approach:
>
> 1. Use a discretised normal for completed marks (M), with a fitted mean and regime-specific spread.
> 2. Use a hurdle negative-binomial model for ending pending count (N), enforcing the smallest physically feasible count when the necessary previous observations are available.
> 3. Use ordered timing bands for oldest pending age (A) and completed publication delay (D), modelling delay conditional on age, counts and particle context.
>
> Fit the parameters using interval-aligned development replays and regularised conditional models.
>
> ### Required safeguards
>
> - Preserve the counts-first joint likelihood approved in Decision 8.
> - Enforce deterministic outbox lifecycle and conservation constraints.
> - Do not treat throughput and completed marks as independent evidence.
> - Preserve the dependence between oldest age and completed delay.
> - Handle empty outboxes, undefined completed delays and missing observations correctly.
> - Give physically possible zero-mark intervals nonzero probability, while acknowledging the weak calibration evidence for that tail.
> - Use only root-disjoint development histories for fitting and model selection.
> - Validate the count distributions, empty frequency, backlog tails, timing-band calibration and sequential residual behaviour before accepting the fitted likelihood.
> - Use root-level uncertainty estimates when assessing model fit.
> - If one component fails validation, investigate that component rather than performing an unrestricted search over alternative likelihood families.
> - Do not use protected evaluation outcomes to select distributions, parameters or timing-band boundaries.
>
> Please record Decision 9 in the ADR and scientific specification.
>
>
>
> The next question should address how we turn the particle posterior into **separate hold and promote SLO-breach probabilities**, including how future workload uncertainty is propagated without giving the filter access to simulator ground truth.
>
>
>
> Keep this focused on the smallest defensible approach for our MSc module project. Do not begin implementation yet.

<details><summary>1 previous message</summary>

> I’ll record Decision 9, then check the frozen breach endpoint and matched-future contract so the next proposal specifies exactly what each posterior rollout samples and scores.
</details>

Recorded Decision 9 in [ADR 0011](./docs/adr/0011-initial-outbox-likelihood-families.md) and the [scientific specification](./particle_filter/SCIENTIFIC_SPEC.md). The three families are approved for development validation. The numerical timing-band boundaries remain candidates until the development lock.

### Decision 10 · How should the posterior become two breach probabilities?

I recommend **one matched hold/promote rollout per posterior draw**. This averages over two uncertainties that matter to the decision: what state the system is in now, and what workload it will face next. A forecast from a single best estimate would discard the first uncertainty. Because a breach is a threshold event, forecasting from average unfinished work can give a different answer from averaging breach outcomes over plausible amounts of work.

1. **Draw one hypothetical starting point.** Sample \((Z_0,W_0)\) jointly from the weighted particle posterior. Use the approved publisher-memory approximation and available pending-count history to draw compatible outstanding publisher progress **once for the pair**. Both actions inherit that same hypothetical start. Work already included in \(W_0\) is charged once. This step uses the forecaster’s approximation throughout.
2. **Draw one fresh 120-second workload for the pair.** Use a forecast random stream independent of the evaluator. Sample foreground arrivals, routing uniforms, business-work draws, background arrivals and query service demands from the declared workload law. Hold \(Z_0\) fixed. Apply the 25% and 60% routing thresholds to the same uniforms and scale the same business-work draw by the selected route. Each branch then evolves its own FIFO waits, commits, claims and marks. No future outbox readings are needed. [Frozen workload construction](./simulator/workload.py:65)
3. **Score each branch with the frozen endpoint.** Include eligible writes arriving after the cut whose 250 ms deadline falls within the horizon. Assign writes to the four 30-second windows by **deadline**. A commit exactly at deadline is on time. A branch breaches if any nonempty window has **strictly more than 5%** misses. [Endpoint contract](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:36)

For \(K\) independently drawn forecast pairs, let \(Y_{a,k}\) be the simulated breach indicator for action \(a\). Report

\[
\widehat R_{25}=\frac{1}{K}\sum_k Y_{25,k},\qquad
\widehat R_{60}=\frac{1}{K}\sum_k Y_{60,k},\qquad
\widehat{\Delta R}=\frac{1}{K}\sum_k (Y_{60,k}-Y_{25,k}).
\]

A pair in which both actions breach contributes to **both absolute risks** and contributes zero to the increment. A hold-only breach contributes \(-1\) to the paired difference. The evaluator’s actual future tape, physical cut state and sibling outcomes stay private until forecasts are fixed.

**What would invalidate this approach.** Pairing cannot correct a biased reconstruction of the starting backlog or publisher progress. On held-out development roots, check calibration separately for hold and promote, including low- and high-backlog histories. Also repeat the forecasts with independent forecast streams to establish that Monte Carlo noise is small enough to resolve the comparison with baselines. Use those development checks to freeze \(K\). The \(K\) rollouts refine one forecast for one history; the independent evaluation unit remains the root.

**Shall we adopt one fresh, matched hold/promote workload per joint posterior draw, with separate branch breach frequencies and their signed paired difference as the three forecast outputs?**

> **Decision 10 — APPROVED.**
>
>
>
> Use one matched 25% hold / 60% promote rollout per joint posterior draw.
>
>
>
> For each of K forecast pairs:
>
> 1. Sample ((Z_0,W_0)) jointly from the weighted particle posterior.
> 2. Reconstruct compatible publisher progress and outstanding obligations using the approved approximate model and permitted outbox history.
> 3. Generate a fresh 120-second workload independently of evaluator futures.
> 4. Apply both routing shares to the same reconstructed starting state and matched future primitive draws.
> 5. Simulate both branches under the approved regime-persistence assumption.
> 6. Score the frozen application write-SLO endpoint separately for each branch.
>
> Report:
>
> - (R\_{\mathrm{hold}}): predicted breach probability under 25% Java.
> - (R\_{\mathrm{promote}}): predicted breach probability under 60% Java.
> - (\Delta R=R\_{\mathrm{promote}}-R\_{\mathrm{hold}}): signed incremental promotion risk.
>
> Preserve hold-only, promote-only, both-breach and neither-breach outcomes.
>
> ### Scientific safeguards
>
> - Do not initialise forecasts from the evaluator's true queue, publisher phase, hidden regime or future random streams.
> - Preserve joint posterior dependence between (Z_0) and (W_0).
> - Reconstruct publisher progress once per matched pair without counting already-included DB work twice.
> - Preserve the exact 250 ms write deadline, four 30-second windows, 120-second horizon and strict greater-than-5% breach criterion.
> - Use independent forecast randomness across pairs, while matching primitive inputs between hold and promote within each pair.
> - Choose K using development-only Monte Carlo convergence tests; report forecast stability across independent forecast seeds.
> - Keep independent evaluation roots distinct from the K forecast continuations.
> - Validate hold and promote calibration separately, including low- and high-backlog histories.
> - Use the same permitted information and declared future workload assumptions for all competing forecasting methods.
> - Document the consequences of approximating the initial DB backlog and publisher progress.
>
> Record Decision 10 in the ADR and scientific specification.
>
>
>
> Next, please address the **minimum credible baseline comparisons and protected evaluation protocol**, particularly how we distinguish gains from particle filtering itself versus gains from using the same queue-based forecasting model.
>
>
>
> Keep the scope bounded to the MSc module project. Do not begin implementation yet.

<details><summary>1 previous message</summary>

> I’ll record Decision 10, then check the existing predictors and evaluation rules so the next comparison can distinguish a filtering gain from a gain due to the shared FIFO forecaster.
</details>

Recorded Decision 10 in [ADR 0012](./docs/adr/0012-matched-posterior-action-rollouts.md) and the [scientific specification](./particle_filter/SCIENTIFIC_SPEC.md). Both now specify the joint posterior draw, matched forecast randomness, exact breach endpoint, all four paired outcomes and development-only selection of \(K\).

### Decision 11 · What comparison would show that filtering adds value?

**I recommend retaining the four existing predictors and adding one non-particle estimator that uses exactly the same FIFO forecaster.** A win over a direct risk regression alone would leave two explanations: the filter estimated the starting state better, or the queue model forecast the consequences of routing better.

| Comparison | What it establishes |
|---|---|
| **PF versus the existing prior, oldest-age, complete-snapshot and temporal-history predictors** | Whether the complete PF forecasting method improves on the existing alternatives. Retain all four locked public predictors and report their results. The temporal predictor already uses the latest reading plus means and slopes over six readings. [Predictor implementation](./telemetry_sufficiency/methods.py:13) |
| **PF versus a non-particle state estimate using the same FIFO rollouts** | Whether sequential filtering produces a more useful decision-time state estimate than a simpler use of outbox history, with the future workload law, publisher reconstruction, endpoint and \(K\) held fixed. |
| **PF with and without its history-specific \(W_0\) estimate** | Whether tracking unfinished work adds predictive value beyond recognising the regime. Preserve the PF’s regime probabilities and replace only the conditional workload draw with a development draw from the same regime. This fulfils the agreed queue-state check. |

For the **non-particle comparator**, I recommend a nearest-neighbour estimate. Summarise all twelve available-by-cut reading slots using the latest values, means, slopes and availability indicators. Find similar *development* histories using standardised summaries, then draw an intact \((Z_0,W_0)\) pair from their cut records. Choose the neighbourhood size on root-disjoint development folds. At inference, the lookup uses only public history and its locked development calibration. It preserves regime–work dependence and uncertainty without requiring a second filtering algorithm.

**Protected evaluation.** Lock the methods, comparison rules, \(K\) and sample size before opening fresh protected roots. Use equal numbers from A, B and C, with one evaluator-matched hold/promote pair per root. Score every method on the same roots. Report hold and promote Brier scores, action-specific calibration, and squared error for the signed increment against \(D=Y_{\mathrm{promote}}-Y_{\mathrm{hold}}\). Estimate paired loss differences with 95% intervals by resampling whole roots within condition. Show pooled and per-condition results. Size the study from the **development variance of the paired PF-versus-queue loss difference** and a prespecified precision target. The earlier study’s 400 roots per condition need their own justification here. [Prior evaluation and custody findings](./docs/milestones/002-telemetry-sufficiency.md)

If the PF beats the direct predictors but ties the shared-FIFO comparator, the study can report that the combined forecasting approach helped while the incremental value of filtering remains unresolved. If it beats the shared-FIFO comparator, that supports its **state-estimation procedure** under the tested workload. It would still take a comparison with another numerical solver for the same posterior to attribute the gain specifically to the particle algorithm.

**Shall we adopt the four existing predictors, one development-calibrated nearest-neighbour estimator feeding the shared FIFO forecaster, and the regime-preserving \(W_0\) ablation as the minimum comparison set?**

> **Decision 11 — APPROVED WITH SAFEGUARDS.**
>
>
>
> Adopt the following minimum comparison set.
>
> ### Existing direct predictors
>
> Retain the four previously locked public predictors:
>
> 1. Action prior.
> 2. Current oldest pending age.
> 3. Complete current outbox snapshot.
> 4. Outbox temporal-history predictor.
>
> Do not refit them using protected evaluation data.
>
>
>
> If they require calibration on the new development population, use the same declared model specifications and lock the new fitted versions before evaluation.
>
> ### Shared-FIFO comparator
>
> Implement one nearest-neighbour state estimator using permitted outbox-history features.
>
>
>
> It may retrieve intact joint ((Z_0,W_0)) states from labelled development histories.
>
>
>
> Choose feature standardisation and neighbourhood size using root-disjoint development folds.
>
>
>
> At inference, its query must contain only controller-permitted outbox information.
>
>
>
> Feed its estimated joint state distribution into the **same** matched FIFO forecaster used by the particle filter.
>
>
>
> Hold constant:
>
> - Future workload law.
> - Publisher-memory reconstruction.
> - Routing actions.
> - SLO endpoint.
> - Forecast-pair budget (K).
> - Permitted information.
>
> This comparison should isolate the value of the state-estimation procedure rather than the value of the forecasting simulator.
>
> ### Queue-state ablation
>
> Include a PF variant that preserves the full model's inferred regime probabilities but replaces the history-specific (W_0) posterior with a development-calibrated conditional distribution of unfinished work given regime.
>
>
>
> Do not use the evaluator's actual (W_0).
>
>
>
> Keep the forecasting machinery unchanged.
>
> ### Protected evaluation
>
> Use fresh independent root histories, balanced across A/B/C.
>
>
>
> Keep every matched hold/promote pair and any additional futures under the same root.
>
>
>
> Score all methods on identical roots using:
>
> - Hold-risk Brier score.
> - Promote-risk Brier score.
> - Incremental-risk MSE against the signed paired outcome.
> - Action-specific calibration.
> - Pooled and per-condition results.
> - Paired 95% uncertainty intervals from whole-root resampling.
> - State-estimation diagnostics where applicable.
> - Computational cost and forecasting runtime.
>
> Choose and freeze the protected-root count from development-only variance and a prespecified precision target.
>
>
>
> Do not reuse the telemetry-sufficiency study's already-inspected protected set.
>
> ### Scientific attribution
>
> Distinguish carefully:
>
> 1. The value of the full PF forecasting pipeline compared with direct regression baselines.
> 2. The value of PF-based state estimation compared with nearest-neighbour state estimation when both use the same FIFO forecaster.
> 3. The additional value of history-specific unfinished-work inference beyond regime recognition.
>
> A PF win over the shared-FIFO comparator supports the chosen sequential inference procedure under this workload. It does not prove that particle filtering is superior to every alternative numerical inference method.
>
>
>
> Do not add further model families solely to strengthen an attribution claim.
>
>
>
> Please record Decision 11 in the ADR and scientific specification.
>
>
>
> Continue the grill only for remaining implementation-blocking decisions, particularly forecast sample budget, protected-root precision, likelihood validation and essential ablations.
>
>
>
> Keep scope proportionate to our MSc module project. Do not begin implementation yet.

<details><summary>1 previous message</summary>

> I’ll record Decision 11, including what each comparison can establish. Then I’ll address protected-root precision, since it gives us a scale for deciding how much forecast Monte Carlo error is acceptable.
</details>

Recorded Decision 11 in [ADR 0013](./docs/adr/0013-baselines-and-protected-evaluation.md) and the [scientific specification](./particle_filter/SCIENTIFIC_SPEC.md#protected-evaluation). The shared-FIFO comparison holds the forecast machinery fixed. The queue-state ablation also holds the PF’s regime probabilities fixed, so it tests specifically what the history-dependent estimate of unfinished work contributes.

### Decision 12 · How precisely must we estimate the PF’s gain over nearest neighbours?

I recommend sizing the protected set for a **two-sided 95% interval with a target half-width of 0.0025** on the pooled difference in **signed incremental-risk MSE** between the PF and nearest-neighbour estimators. This is the comparison that asks whether sequential inference improves the forecast of what *changes* when Java traffic increases, with both methods using the same FIFO forecaster. Hold and promote calibration still receive separate assessments.

The target is in squared-risk units. For scale, a systematic error of five percentage points in every incremental-risk forecast contributes \(0.05^2=0.0025\) to expected MSE. A gain of 0.0025 can arise from many other error patterns. I propose it as a **precision target**, independent of the eventual superiority criterion.

For each out-of-fold development root, calculate the nearest-neighbour squared error minus the PF squared error against the same signed outcome \(D=Y_{60}-Y_{25}\). Let \(s_A^2,s_B^2,s_C^2\) be the within-condition variances of those **paired loss differences**. With equal numbers of roots per condition, the planning count per condition is

\[
n=\left\lceil\frac{1.96^2(s_A^2+s_B^2+s_C^2)}{9(0.0025)^2}\right\rceil.
\]

The cost trade-off is substantial. As a scale check, I applied this calculation to the existing **development-only** out-of-fold history-versus-snapshot forecasts. A half-width of 0.0025 gave **259 roots per condition**. Halving it to 0.00125 gave **1,036 per condition**. These illustrate the cost of tighter precision. The actual count must use the PF-versus-nearest-neighbour variance at the chosen forecast budget \(K\). [Development outcomes](./telemetry_sufficiency/results/v1/development/oof.parquet) · [Out-of-fold predictions](./telemetry_sufficiency/results/v1/development/oof-predictions.parquet)

The calculation predicts an interval width. The final analysis reports the **achieved** whole-root bootstrap interval, even if it is wider or spans zero. If development timings put the required count beyond the December 15 internal target, we can agree a feasible precision before opening protected roots. That preserves one fixed evaluation and an interpretable inconclusive result.

**Shall we adopt 0.0025 MSE units as the target 95% half-width for the balanced, pooled PF-versus-nearest-neighbour incremental-risk comparison, and freeze the actual root count from development evidence once \(K\) is set?**

> ## Revisit Decision 11 — Simplify the comparison methodology
>
> I'd like to reopen **Decision 11 (baselines and evaluation comparisons)** before implementation.
>
>
>
> I'm comfortable with the scientific methodology we've developed for the particle filter, including the hidden-state representation, observation model, Bayesian updates and posterior-predictive hold/promote forecasts.
>
>
>
> However, the comparison framework is becoming unnecessarily complex for my AIMS5701 taught MSc module project.
>
>
>
> In particular, introducing a **nearest-neighbour hidden-state estimator** creates another algorithm that I would need to learn, justify, implement and explain.
>
>
>
> I want a comparison methodology that's scientifically credible, but also intuitive enough that I can confidently explain why each baseline exists and what each result means.
>
> ### What I want you to reconsider
>
> Please critically review whether the nearest-neighbour comparator is genuinely necessary.
>
>
>
> We already have four predictors from the telemetry-sufficiency study:
>
> - Action-only prior.
> - Oldest pending age.
> - Complete current outbox snapshot.
> - Temporal outbox-history predictor.
>
> We also have a planned particle-filter ablation that removes history-specific unfinished-work inference while retaining the estimated operating-regime probabilities.
>
>
>
> Consider whether these are sufficient to support an appropriately scoped MSc project without introducing another estimator.
>
> ### Constraints
>
> - Preserve Decisions 1–10 and the approved particle-filter methodology.
> - Preserve the existing frozen simulator and matched hold/promote evaluation.
> - Preserve time-causal observations and protected evaluation.
> - Preserve a meaningful ablation study for the rubric.
> - Do not invent an additional sophisticated baseline solely to isolate the algorithmic contribution of particle filtering.
> - Do not automatically remove existing predictors or ablations.
> - Do not introduce a replacement algorithm for nearest neighbours.
>
> ### What I need from your review
>
> 1. Explain in plain English what scientific question each proposed comparison answers.
> 2. Identify which comparisons are essential, useful but optional, or redundant.
> 3. Recommend the **smallest clear baseline set** that still satisfies the AIMS5701 rubric's expectations for experimental rigour and analytic insight.
> 4. Explicitly state what conclusions we could and could not draw without the nearest-neighbour comparator.
> 5. Explain whether the existing queue-state ablation provides a useful partial alternative, without overstating what it establishes.
> 6. Explain how the simplified comparison affects Decision 12's protected-evaluation sample-size planning.
>
> ### Output format
>
> Please provide:
>
> - A concise comparison table.
> - Your recommended revised Decision 11, with reasoning.
> - Scientific limitations of the simplification.
> - Any necessary consequential changes to Decision 12.
>
> **Do not edit ADRs, specifications or code yet.**
>
>
>
> I want to review and approve the simpler comparison methodology before changing our scientific contract.
>
>
>
> Please keep the recommendation proportionate to a taught MSc Fundamentals in AI project, rather than designing a publication-scale benchmark.

<details><summary>2 previous messages</summary>

> I’ll check the available AIMS5701 assessment criteria and the existing predictors, then give you a read-only recommendation showing which claims survive if nearest neighbours are dropped.
>
> I found the Fall 2026 final-project scoring criterion. I’ll use the PDF skill to check its exact wording on baselines, ablation and statistical evaluation.
</details>

**I recommend dropping nearest neighbours, retaining all four existing predictors, and keeping the queue-state ablation.** Make **full PF versus temporal-history predictor** the primary comparison and **full PF versus queue-state ablation** the main explanatory comparison. That gives you two questions you can defend in the report and video: *Does the complete method forecast promotion risk better than a simple use of outbox history? Does estimating the backlog for this particular decision help?*

This fits the AIMS5701 scoring criterion. Experimental Rigor & Technical Depth carries 30 points and rewards appropriate baselines, a strong ablation, quantitative results and visual evidence. Novelty & Analytic Insight carries 20 points and explicitly recognises findings about behaviour, failure modes or efficiency. Neither criterion prescribes a second hidden-state estimator. A well-explained negative result can meet the scientific purpose of both comparisons. :codex-file-citation{path="[HOME]/Downloads/AIMS5701 2026 Fall Final Project Scoring Criterion.pdf" purpose="source"}

### Recommended revised Decision 11

| Comparison | Scientific question in plain English | Role |
|---|---|---|
| Action-only prior versus telemetry predictors | Does observing this particular history improve on always quoting the development breach rate for each action? | **Essential reference.** |
| Oldest pending age versus prior | How far can one easily understood outbox measurement get us? | **Useful, optional for the main claim.** Keep the existing result as a table row. |
| Complete snapshot versus oldest age and temporal history | What do the other three readings add? What does recent history add beyond knowing all four readings now? | **Useful diagnostic.** Keep it to explain the value of history. |
| Full PF versus temporal-history predictor | Does the complete PF-and-FIFO forecasting method outperform a simple predictor that already uses outbox trends? | **Essential primary comparison.** Declare it before protected evaluation. |
| Full PF versus queue-state ablation | Given the same inferred regime probabilities and the same FIFO forecaster, does a backlog estimate specific to this history improve the forecast? | **Essential ablation.** |
| Full PF versus nearest-neighbour estimator with shared FIFO | Is the PF a better way to initialise the same forecaster than this particular alternative estimator? | **Distinct question, optional for this project.** Omit it and narrow the claim accordingly. |

The smallest set that tells the main story is the **prior, temporal-history predictor, full PF and ablated PF**. I would still report oldest age and the complete snapshot: both already exist, and together they make the progression from one reading to four readings to history easy to explain. What would be redundant is treating every pairwise difference as a separate primary claim. The existing history predictor is a credible comparator because it already uses current values, recent means, slopes and availability. [Locked predictor definitions](./telemetry_sufficiency/SCIENTIFIC_SPEC.md:49)

### What the simplified design can establish

A PF win over temporal history would support **better forecasting by the complete method under the tested synthetic workload**. The two methods differ in how they summarise history, estimate hidden conditions and generate forecasts. That comparison cannot assign the gain specifically to sequential Bayesian updating, particle sampling or the FIFO rollout.

The ablation gives you a narrower attribution. Preserve each history’s inferred regime probabilities, replace its conditional \(W_0\) estimate with a development draw of unfinished work given regime, and keep publisher reconstruction, routing, workload law and forecast budget \(K\) fixed. A full-PF win then supports the value of **history-specific queue inference at the decision cut**. Both variants still use the PF to infer the regime. The ablation therefore leaves open how another estimator would perform with the same FIFO forecaster.

One particularly informative outcome is that the PF beats temporal history but shows little or uncertain gain over its ablation. You could report a pipeline advantage while acknowledging that the experiment did not establish an incremental benefit from its backlog estimate. Per-condition score differences and a calibration plot would help readers see whether the pooled result was driven by recognising the operating regime.

### Consequence for Decision 12

**Change the sample-size planning comparison to full PF versus the locked temporal-history predictor on signed incremental-risk MSE.** For each out-of-fold development root, compute the temporal predictor’s squared error minus the PF’s squared error against the same matched outcome \(D=Y_{60}-Y_{25}\). Once \(K\) is set, use the within-condition variances of those paired differences to size a fresh, balanced A/B/C protected set.

The previously proposed **0.0025 MSE half-width** can remain a candidate precision target, subject to your approval and development runtime estimates. The earlier illustration of **259 roots per condition** used history-versus-snapshot differences and cannot supply the revised count. Give the ablation its own paired 95% interval on the same roots and report its achieved precision. A wide interval leaves the backlog contribution unresolved.

This revision preserves Decisions 1–10, the frozen simulator, time-causal inputs, matched hold/promote futures, action-specific Brier scores and calibration, whole-root uncertainty, and runtime reporting. This was a read-only review; the existing scientific contract remains in force pending your approval.

> **Revised Decision 11 — APPROVED.**
>
> I accept your recommendation to remove the nearest-neighbour estimator from mandatory scope, retain all four existing direct predictors, and preserve the regime-conditional unfinished-work ablation.
>
> Adopt two central comparisons:
>
> **Primary:** Full particle-filter forecasting pipeline versus the locked temporal-history predictor, scored on signed incremental-risk MSE.
>
> **Main explanatory ablation:** Full particle filter versus the same PF with history-specific (W_0) inference removed, preserving the inferred regime probabilities and shared FIFO forecasting machinery.
>
> Retain the action-only prior, oldest-age predictor and complete snapshot predictor as contextual baselines. Report their performance without treating every pairwise difference as a separate primary hypothesis.
>
> For Decision 12, size the fresh protected evaluation using development-only paired loss differences between the full PF and temporal-history predictor. Retain 0.0025 MSE units as a candidate 95% interval half-width, subject to computational feasibility and my approval of the actual evaluation budget.
>
> Maintain action-specific Brier scores, calibration, pooled and per-condition results, paired whole-root uncertainty intervals and runtime reporting.
>
> Preserve Decisions 1–10, all existing simulator and information-boundary safeguards, and the agreed ablation and sensitivity-analysis plans.
>
> Interpret any PF improvement over temporal history as an improvement of the **complete PF-based forecasting pipeline**, not proof that the particle algorithm alone caused the gain.
>
> Please update ADR 0013, the scientific specification and the Decision 12 planning material to reflect this approval.
>
> Do not introduce a replacement nearest-neighbour estimator or reopen settled decisions.
>
> Proceed to finalise the remaining implementation-blocking details, then prepare the simplified scientific specification for independent review before implementation.

<details><summary>9 previous messages</summary>

> I’ll update ADR 0013 and the sample-size plan, then make the remaining filter, validation and compute rules concrete enough for independent review. I’ll distinguish proposed defaults from approved decisions and keep the actual protected-root budget reserved for your approval.
>
> <details><summary>Explored 2 files, a search, ran 4 commands</summary>
>
> <details><summary>Explored 2 files, a search</summary>
>
> - Read `./particle_filter/SCIENTIFIC_SPEC.md`
> - Read `./docs/adr/0013-baselines-and-protected-evaluation.md`
> - Searched for `nearest.neigh|decision 12|0\.0025|shared.fifo comparator|forecast budget|independent review` in `particle_filter`
>
> </details>
>
> - Ran `git status --short --branch && rg --files --hidden -g '!.git' | rg -i 'particle_filter/|001[0-9]|decision.?12|precision|research.design'`
>
> - Ran `cat docs/agents/issue-tracker.md && gh issue list --repo alistairkung/particle-filter-deployment-gate --state open --limit 40 --json number,title`
>
> - Ran `cat > docs/adr/0013-baselines-and-protected-evaluation.md <<'EOF'
> # Compare the complete PF forecast with temporal history and ablate its decision-time work estimate
>
> **Revised Decision 11, approved.** The primary comparison is the full PF-based forecasting pipeline versus the locked temporal-history predictor on signed incremental-risk MSE. Retain the action prior, latest oldest pending age and complete current snapshot as contextual predictors. Keep the previously declared predictor specifications and development-only fits. A gain supports the complete pipeline under the synthetic workload. This design does not isolate the numerical particle algorithm.
>
> For the main explanatory comparison, use the full PF regime probabilities and replace its history-specific conditional work distribution at the cut with the development distribution of cut work given regime. Hold the permitted publisher context, reconstruction rule, workload, routing, FIFO forecasts, endpoint and forecast-pair budget fixed. This measures the contribution of the history-specific work estimate at the decision cut. Both variants still infer the regime from the same outbox evidence.
>
> Evaluate on identical fresh protected roots balanced across A/B/C. Keep matched actions and every future in its root family. Report action-specific Brier scores and calibration, pooled and per-condition performance, state diagnostics, paired whole-root intervals and runtime. The primary contrast determines the sample-size calculation. [Decision 12 planning](../../particle_filter/EVALUATION_PLAN.md)
> EOF
> python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/SCIENTIFIC_SPEC.md')
> s=p.read_text().replace('**Working draft during the design grill.** Decisions 1–11 establish the following assumptions. The full specification, independent scientific review and approval are pending.', '**Pre-implementation review candidate.** Decisions 1–10 and revised Decision 11 are approved. The execution defaults in this specification and its linked plans are proposed for approval. The protected-root budget requires separate owner approval after development measurements.')
> i=s.index('## Baselines and attribution')
> j=s.index('## Final-report limitations plan',i)
> s=s[:i]+'''## Baselines and attribution
>
> **Primary comparison.** Compare the full PF-based forecasting pipeline with the locked temporal-history predictor on signed incremental-risk MSE. The latter uses the complete latest reading and the existing summaries of the final six scheduled intervals. Also report the locked action-only prior, latest oldest pending age and complete snapshot. These three supply context. A primary gain applies to the complete forecasting pipeline. The contribution of the particle algorithm in isolation remains unresolved. [Existing predictors](../telemetry_sufficiency/methods.py) · [Revised Decision 11](../docs/adr/0013-baselines-and-protected-evaluation.md)
>
> **Explanatory ablation.** Retain the PF's cut regime probabilities. Given each sampled regime, substitute a draw from the training roots' empirical cut-work distribution for that regime, with equal weight per root. Keep publisher context and reconstruction, matched future primitives, routing, endpoint and forecast budget identical. Pair the regime and future random draws across variants. Only the source of cut work changes. Use the ordinary primary half-life for this ablation. A gain measures what the history-specific estimate of unfinished work at the cut contributes under the shared rollout procedure.
>
> ## Protected evaluation
>
> Evaluate once on identical fresh independent root families, balanced across A/B/C. Each ordinary root supplies one evaluator-matched pair of action outcomes. Report hold and promote Brier scores and calibration, signed increment MSE, regime and unfinished-work diagnostics, and development, filtering and rollout runtimes. Give pooled and per-condition results and paired whole-root intervals. The signed-increment contrast is the sole primary hypothesis. Promotion Brier remains the primary *absolute-risk* metric. [Precision, scoring and custody plan](EVALUATION_PLAN.md)
>
> ## Implementation and independent verification plan
>
> The companion [methods and implementation plan](METHODS_PLAN.md) defines the approximate transition, likelihood checks, bootstrap algorithm, numerical budgets, reproducibility records and ordered acceptance checks. Specification approval precedes implementation. Development convergence and calibration precede budget approval and protected access.
>
> '''+s[j:]
> p.write_text(s)
> PY`
>
> - Ran ``cat > particle_filter/EVALUATION_PLAN.md <<'EOF'
> # Decision 12 · Protected precision and evaluation plan
>
> **Status.** The approved planning contrast is the full PF pipeline versus the locked temporal-history predictor. The candidate half-width is 0.0025 MSE units. Neither that target nor any protected-root count constitutes an approved compute budget. This plan proposes how to produce the budget request.
>
> ## Development evidence and model lock
>
> Use the frozen simulator tree merged at `aa48b7aabb2113be41eeba787b4c49af601f8c00` and the ordinary A/B/C law and weights of the telemetry study. Use its 1,200 development roots for interval-aligned emitter fits, publisher closure and ablation calibration. Retain the locked public direct predictors because the ordinary population is unchanged. If recalibration is necessary, document the population change, use the original feature and fitting specifications, and lock all fits before protected evaluation.
>
> For diagnostic fitting use the recorded five stratified folds, excluding all intervals and continuations of the validation roots from preprocessing, estimation and calibration. Reserve a separate fresh planning sample after development choices are fixed. Proposed size is 50 roots per condition in a PF-specific planning namespace. Score these roots with the final frozen PF and temporal predictor at the selected particle and forecast budgets. This gives paired loss differences independent of fitting for both methods. If any model is revised after seeing planning results, document the reason and use a fresh planning batch. Historical protected outcomes, features and seeds have no role in this calculation.
>
> ## Derive the budget before protected access
>
> For each root let D be the matched promote breach indicator minus the hold breach indicator. Calculate g = (temporal increment − D)² − (PF increment − D)². Positive gain favours the PF. Let s²_A, s²_B and s²_C denote the sample variances of these paired differences within condition. For candidate pooled half-width e, the normal planning approximation for equal allocation is
>
>     n per condition = ceil(1.96² × (s²_A + s²_B + s²_C) / (9 × e²)).
>     total independent protected roots = 3 × n.
>
> The 95% interval targets the equally weighted mixture. Subgroup intervals and the ablation can be wider. The target is precision, independent of any superiority margin. Historical snapshot-versus-history illustrations do not supply inputs. Report the variance estimates, predicted width, runtime per root by method, wall-time estimate including sensitivities and independent verification, and resource limits against the 15 December internal target. Flag unstable or degenerate planning variances and show uncertainty in the projected width by resampling the planning roots within condition. Do not derive a zero or trivial budget from degenerate estimates. If the target is infeasible, present feasible balanced counts with their expected widths for owner approval before generating protected roots. Lock the approved count, tolerance and protocol digest. No top-ups triggered by protected scores.
>
> ## Scoring and interpretation
>
> Commit a fresh root namespace, equal A/B/C counts, a complete inventory and disjoint evaluator and forecast RNG streams. Keep root families intact. The public forecaster receives the delivered readings, declared assumptions, controls and independent forecast randomness. Keep its randomness independent of condition, root keys and evaluator primitives. Freeze forecasts before joining evaluator labels and outcomes. Score all methods on exactly the same complete inventory.
>
> Report mean Brier loss for hold and promote, mean squared loss on the signed increment, and action calibration with the existing fixed probability deciles, counts, mean predictions and event fractions. Stratify calibration descriptively by low/high latest delivered pending count using a frozen development median and report unavailable readings separately. Report regime multiclass Brier and cut-work RMSE for estimators that produce those quantities. Separate pooled and per-condition results, including absolute run time, hardware, timed scope and peak memory. Preselect one trace per condition by inventory order for illustrating the inferred regime and work trajectory.
>
> Resample whole roots 10,000 times within each condition with fixed fits and forecasts. Preserve pairings across methods, actions and sensitivities. Report the percentile 95% interval and achieved half-width for the primary mean paired gain. An interval strictly above zero supports improved signed-risk prediction by the full pipeline. An interval strictly below zero favours temporal history. An interval including zero leaves superiority unresolved. Report full-minus-ablated performance as a distinct explanatory comparison with its own paired interval and explicit direction. Contextual comparisons, calibration, state accuracy and 60 s/240 s sensitivities are descriptive. Report all settings regardless of ranking. Keep a valid negative or inconclusive result. Missing required roots, nonfinite forecasts, unauthorised inputs or a failed reconstruction invalidate the affected comparison.
> EOF``
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `cat > particle_filter/METHODS_PLAN.md <<'EOF'
> # Methods and implementation plan for scientific review
>
> **Status.** These are proposed execution defaults for the approved scientific design. Work on the estimator starts after specification approval. The measured particle count, rollout count and protected-root count cannot be known at design time.
>
> ## Approximate propagation and publisher memory
>
> At each prefix step draw the regime for the coming five-second interval from the current regime's row of T. Interpret the development label as the physical setting for new arrivals and newly started acknowledgements during that interval. An acknowledgement in flight keeps its assigned residual. Use the frozen foreground Poisson rate, independent Poisson background rate indexed by regime, exponential per-query service, and the common routing uniforms and exponential business-work draws scaled by route, including the fixed insert. Use event times, one non-preemptive server and the original tie ordering. Advance workload at each admission and drain to the boundary. At the decision the regime in force over the last interval is the cut regime. [Frozen workload parameters](../feasibility_pilot/configs/pilot.toml) · [FIFO and publisher semantics](../simulator/README.md)
>
> The two retained coordinates do not specify callbacks owed by inherited work. Use a conditional development distribution for those omitted details. For each development boundary record a compact, anonymous description of outstanding *effects*: the ordered write-commit and publisher-visit completion times within the inherited service block as fractions of its remaining duration, the publisher phase and any off-DB residual acknowledgement. Drop identifiers, labels of future action outcomes and subsequent exogenous arrivals. Construct these descriptions from work and callbacks already scheduled at the boundary. For any positive pending count the single publisher services the oldest row. Row identities and historical commit timestamps are unnecessary to simulate future write deadlines. The empirical observation law handles the timing measurements.
>
> Group these descriptions by the regime in force just before the boundary, empty/positive pending count, and unfinished work bands {0}, (0,25 ms], (25,100 ms], above 100 ms. Draw one compatible description uniformly within the cell. Use the particle's own work magnitude and permitted pending count. Rescale the callback fractions to the particle's inherited service block. These visits have already contributed to W. Their callbacks may produce new visits, which enter the FIFO only when actually requested. Allow phase idle exactly when pending count is zero. W=0 disallows an already queued visit. If a work band is empty, pool positive work bands within the same regime and pending-count category, retaining the zero-work distinction. If that also lacks support, flag calibration failure before evaluation. At the known cold start the description is empty. This distribution reconstructs omitted progress conditional on a particle's own proposed state. It supplies neither cut-state estimates nor risks. Freeze it from training roots alone.
>
> Use the freshly delivered starting-boundary count when available. Without one, continue each particle's hypothetical pending count and publisher progress across the gap. A later reading is applied to its measurement interval using bounded replay from the start of the 12-step prefix, with fixed named draws and only observations available at the new cutoff. No previously issued forecast is revised retroactively. For an observed boundary initialise the next interval from the compact posterior and its compatible omitted progress. For a missing ending reading keep the simulated continuation. Draw the decision-time reconstruction once per forecast pair. Check that every inherited callback fires at most once, previously queued claims/marks add no new service, outstanding writes create future rows only on commit, and no pending row is marked before its acknowledgement.
>
> ## Bootstrap update and numerical checks
>
> Use the approved transition as the bootstrap proposal, initially equal log weights. For a delivered reading add the joint log likelihood conditional on the previous and proposed states. With input-independent delivery a missing interval adds zero log likelihood. Normalise by log-sum-exp. Compute ESS as one divided by the sum of squared normalised weights. If ESS falls below half the particle count, use systematic resampling with one fresh uniform offset and reset to equal weights. Preserve the weighted posterior before optional resampling for cut forecasts. Record ESS before resampling, maximum weight, unique ancestors and counts per regime after resampling. Recurring regime extinction, unstable estimates across seeds or concentration on a single ancestor triggers development diagnosis. All-zero mass, a nonfinite normaliser or an impossible delivered observation is an explicit failure. Never silently substitute equal weights.
>
> Use deterministic fixtures for an enumerable two-update posterior, an uninformative likelihood, a known likelihood ratio, invariance to a common log-weight offset, missing evidence, fixed-offset resampling and a 0/1 breach endpoint. Compare with exact enumeration on a tiny finite-state model and verify identical states and weights through a common prefix under incompatible evaluator futures. At equal route work the two actions must have identical physical outcomes for each matched forecast future. Verify a signed difference using all four paired cells, including a hold-only breach.
>
> ## Likelihood calibration and acceptance
>
> Fit within the five development folds. Use the generating regime for the interval, starting and ending log(1+W in seconds), last available log(1+count), its staleness and an unavailable indicator. Include observed M in the pending law and M, N and the age band as appropriate in the timing laws. Standardise continuous columns on training folds only. Use the prior study's mean-loss ridge convention with penalty 0.01 on nonintercept slopes as the initial default. Use positive scales and dispersions, ordered cutpoints, stable log-bin masses and support normalisation. Use an explicit singleton for zero age and an undefined-delay case. Enforce conservation and exact inherited-age cases before probabilistic factors. For mark support a conservative universal cap uses the 4 ms minimum complete publisher cycle, allowing an inherited first completion. Apply tighter regime-specific bounds only where valid for in-flight work. Freeze reproducible numerical conventions and fit-failure logs.
>
> Report physical invariants separately from empirical fit. Any impossible mass under a declared structural rule, nonfinite score for a physically possible reading, time leakage or custody failure requires repair. On held-out roots compare observed and predictive empty fractions, upper-tail mark and backlog frequencies (training 90th-percentile thresholds), and conditional timing-band frequencies. Use both teacher-forced checks at the true development boundary states and sequential one-step predictions using particles. Diagnose dependence with within-root lag-one randomised count residuals. For a proposed practical trigger, investigate an absolute frequency error above five percentage points with a whole-root 95% interval excluding zero in the same direction in at least two folds of a regime. Report rare or empty cells with counts and unresolved calibration. Report tail and serial residual plots even when this trigger is not reached. Compare predicted and actual cut work, five-second mark counts and action calibration on comparable pending counts across publisher phases. Document any material repeatable queue or publisher-memory deficiency and propose the smallest correction for review. A persistent material failure leaves the fit unvalidated. No unrestricted model search or protected tuning.
>
> ## Numerical budget and reproducibility
>
> First benchmark one prefix and one matched action rollout on the intended machine. Use a predetermined development panel of 12 held-out roots per regime with four independent seeds. Try particle counts 128, 256 and 512, then 1024 only if feasible. Compare adjacent doublings using coupled draws where possible. Select the smaller setting only when the root-mean-square change in cut regime probabilities is at most 0.03 and in cut mean work at most 0.01 seconds, reporting per-regime values and seed dispersion. Confirm by repeating the downstream forecast comparison at the next particle count. If bias or repeated collapse remains material, diagnose before locking.
>
> For fixed posteriors compare independent batches at K = 64, 128, 256, 512 and successive doublings only while feasible. For each output, estimate conditional variance of its forecast mean across seeds, averaged over roots with equal regime weight. Use the squared-error identity: independent unbiased rollout noise adds its variance to expected squared loss. Require this contribution for the signed increment to be at most one quarter of the candidate precision half-width (0.000625 at e=0.0025) for both full and ablated forecasts. Also require RMS seed error at most 0.03 for each absolute risk. Check stability at the next doubling and report per-regime stability and runtime. Repeat-seed checks target Monte Carlo error conditional on the model. They cannot establish physical calibration. If the numerical thresholds or wall-time target cannot be met, bring the measured trade-off to the owner before any protected access. Both variants use the same locked K. No extra protected roots are earned by drawing further rollouts.
>
> ## Delivery and verification sequence
>
> 1. After specification approval, implement the development replay adapter and the deterministic transition, observation, resampling and deadline fixtures. Reuse frozen generator semantics. Verify public input allowlists, including future-tape isolation and first, lost and delayed readings.
> 2. Run development fits, closure checks, state diagnostics, calibration checks and numerical convergence. Freeze training provenance, fits, hyperparameters, bands, half-lives, ablation distribution, budgets, source tree, runtime, dependency versions and seed derivation. Use distinct named streams for the evaluator, filter, forecast pairs and scorer.
> 3. Run the separate planning sample and obtain the owner's approval for the actual protected-root budget under [Decision 12](EVALUATION_PLAN.md). Verify that all predictions for a root can be produced with evaluator-private access denied. Lock the inventory and analysis before generating protected outcomes.
> 4. Run the frozen methods on ordinary fresh roots, preserving all outputs including negative results. Perform the regime-conditional work ablation and the two approved half-life sensitivities. Keep optional warm starts, simultaneous disturbances and post-cut switching outside the mandatory evaluation.
> 5. For independent verification, regenerate primitive draws and endpoints, replay public histories at cutoff, reconstruct forecasts and loss differences from the manifests, and check all root counts, pairings, scores, intervals and figures. Archive evidence and independent findings before declaring the study complete. Report validity separately from the direction and precision of the scientific effect.
> EOF`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/SCIENTIFIC_SPEC.md')
> s=p.read_text().replace('A primary gain applies to the complete forecasting pipeline.', 'The PF can assimilate up to twelve readings, whereas the locked temporal summaries use the final six scheduled intervals. A primary gain applies to the complete forecasting pipeline at its delivered finite rollout budget.').replace('Pair the regime and future random draws across variants.', 'Pair the regime and future random draws across variants. Reconstruct omitted obligations compatibly with each variant’s own work draw using the same conditional rule.').replace('Report full-minus-ablated', 'Report ablated-minus-full')
> p.write_text(s)
> p=Path('particle_filter/EVALUATION_PLAN.md')
> s=p.read_text().replace('Report full-minus-ablated performance as a distinct explanatory comparison with its own paired interval and explicit direction.', 'For the explanatory contrast report ablated increment MSE minus full-PF increment MSE with its own paired interval. Positive values favour history-specific work inference.').replace('An interval strictly above zero supports', 'Interpret bootstrap coverage as approximate, particularly in small strata. Require a complete nonempty sample in each stratum and positive estimated pooled sampling variance for directional inference. With zero estimated sampling variance, report the observed difference and its degeneracy without a superiority claim. Given these validity conditions, an interval strictly above zero supports').replace('Use the frozen simulator tree', 'The primary score evaluates the delivered finite-K pipeline and includes rollout noise. Estimate the contribution on development roots and report it without a protected-score correction. Use the frozen simulator tree')
> p.write_text(s)
> p=Path('particle_filter/METHODS_PLAN.md')
> s=p.read_text().replace('A later reading is applied to its measurement interval using bounded replay from the start of the 12-step prefix, with fixed named draws and only observations available at the new cutoff. No previously issued forecast is revised retroactively.', 'For delayed delivery retain the 12-step particle ancestry and each transition’s original starting context through resampling. On delivery score that measurement once against its own ancestral transition, updating the current weights. Never insert a late count into an earlier transition’s starting context. Only a newer measured boundary can replace the latest available count. With multiple newly delivered intervals apply factors in measurement order. Check the delayed update on an enumerable fixture with independent delivery, and record ancestry loss as a limitation for this sensitivity case. No previously issued forecast is revised retroactively.')
> p.write_text(s)
> PY`
>
> </details>
>
> The revised primary comparison is in the specification. Independent review identified three details that could change results: applying a transition before the first interval would alter the approved uniform prior, some publisher-memory calibration cells are empty, and a degenerate bootstrap interval could otherwise support a misleading superiority claim. I’m correcting those before presenting the draft for approval.
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/METHODS_PLAN.md')
> s=p.read_text().replace("At each prefix step draw the regime for the coming five-second interval from the current regime's row of T.", "Use the uniform initial draw for the first interval. At each subsequent five-second boundary before the cut, use the current regime's row of T for the next interval. Assimilate the measurement of the completed interval before drawing the next regime. A change just after a measurement boundary governs newly started work on its right. At the cut do not take an extra transition before forecasting.").replace("If that also lacks support, flag calibration failure before evaluation.", "At zero work and zero pending the only possible description is idle with no callbacks. At positive work and zero pending the publisher is idle, so if necessary pool inherited write/query descriptions across regimes within the work band. For a positive pending count with zero work only an off-DB acknowledgement is possible. If the corresponding regime has no residual-time samples, draw a residual uniformly in (0, assigned acknowledgement duration] as an explicit development-tested approximation, retaining the original duration for an already-started wait when known. Log every fallback and its regime. Unsupported positive-work, positive-pending cells after pooling require development diagnosis before locking.").replace("Use positive scales and dispersions, ordered cutpoints, stable log-bin masses and support normalisation.", "Use identity link for mark centre, a regime-specific log scale, a logit for the hurdle, and log links for negative-binomial mean and a shared dispersion. For each ordered timing model use cumulative logits with increasing cutpoints. Compute all probabilities in stable log arithmetic. For sparse legal bands, mix the fitted conditional law with 0.001 uniform mass over the feasible bands, after fitting the represented bands and restoring empty categories. Document that smoothing and test its effect on development before locking. For the primary analysis use immediate deliveries. For the missing/delay checks apply prespecified single-interval deletion and one-step delay to copies of development histories inside their existing folds. Keep root weights fixed. Use these histories to exercise missing context and unseen-level handling; distinguish the known cold start from later dropout.").replace("For mark support a conservative universal cap uses the 4 ms minimum complete publisher cycle, allowing an inherited first completion. Apply tighter regime-specific bounds only where valid for in-flight work.", "After allowing an inherited first mark, all subsequent marks need a complete claim, acknowledgement and mark cycle. A conservative upper bound is one plus floor(5 seconds / cycle duration), using 4 ms in A/B and 52 ms in C. With an exact starting count, if M is less than that count then the oldest survivor has age at least five seconds. Otherwise a positive ending count has oldest age at most five seconds. Mask and renormalise feasible timing bands, respecting exact band endpoints. If the oldest starting row survives with zero marks and its age is known, put unit mass at its advanced age.").replace("A persistent material failure leaves the fit unvalidated.", "For the serial check, report root-bootstrap intervals for per-regime lag-one residual products. Repeated same-direction discrepancies across folds with an interval excluding zero trigger examination of omitted memory. For the phase challenge use development-only paired predictions with the boundary phase and acknowledgement residual revealed to the diagnostic reconstruction; match other draws and compare mark/work errors and action reliability by backlog. Do not export these private features. Document whether the closure predicts physically distinct histories with sufficient calibration to interpret the primary scores. A persistent material failure leaves the fit unvalidated.")
> p.write_text(s)
> PY
> git ls-remote origin 'refs/tags/simulator*' 'refs/heads/main'`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/METHODS_PLAN.md')
> s=p.read_text()
> i=s.index('The two retained coordinates')
> j=s.index('Use the freshly delivered',i)
> s=s[:i]+'''The two retained coordinates do not specify callbacks owed by inherited work. Estimate a conditional development distribution for those omitted details. Before any new boundary admissions, describe the work already admitted as an ordered list of visit kinds and remaining service, including queries with no callback, together with the publisher phase and any off-DB acknowledgement residual. Use the convention that all plant events at the measurement endpoint have already completed. Drop identities, future exogenous arrivals, completed writes' histories and outcomes. The empirical emission law handles age and delay; pending-row identities are unnecessary for simulating future write deadlines.
>
> Group these anonymous descriptions by the regime in force over the completed interval, empty/positive pending count, and unfinished work bands {0}, (0,25 ms], (25,100 ms], above 100 ms. Sample uniformly among compatible training descriptions from the matching cell. A description supplies only the outstanding obligations conditional on a particle's own state. For positive W fit the ordered service durations into that particle's work budget in integer nanoseconds. Keep queued claims/marks at 1 ms and preserve the donor's active claim/mark residual (at most 1 ms). Reserve the fixed 1 ms insert for each queued write and at least one tick for each queued query and active write/query residual. Allocate remaining ticks among flexible visits in proportion to the donor's surplus service (equally when every surplus is zero). Assign rounding remainders in decreasing order of fractional remainder with FIFO tie breaks. Reject descriptions whose minimum exceeds W or whose fixed-only visits cannot sum to W. Cumulative sums locate callbacks. The inherited visits already account for exactly W. Only a subsequently requested visit joins as new work.
>
> Use the particle's pending count. Empty pending requires an idle publisher; positive pending with zero DB work requires an off-DB acknowledgement. A sampled claim or mark must have its unique corresponding admitted visit. If a cell is sparse, first pool positive work bands within regime and pending category, preserving those compatibility rules. With zero pending and positive work, a cross-regime pool of idle-publisher descriptions in the same work band is also admissible. If no compatible description exists, represent W as one hypothetical active query when W is positive. Initialise an idle publisher for zero pending or one outstanding acknowledgement for positive pending. For the latter draw a residual uniformly over the preceding regime's acknowledgement duration, or retain the residual when continuing a known hypothetical wait. This fallback can omit inherited write commits. Record its frequency and calibration by regime and backlog; material bias blocks the closure lock. The known cold start is deterministically empty. At the cut, use the same closure for full and ablated work, sampled once for both actions. Preserve original acknowledgement duration across a regime change.
>
> '''+s[j:]
> s=s.replace('Use these histories to exercise missing context and unseen-level handling; distinguish', 'Use these histories to exercise missing context and unseen-level handling. Distinguish').replace('paired predictions with the boundary phase and acknowledgement residual revealed to the diagnostic reconstruction; match','paired predictions with the boundary phase and acknowledgement residual revealed to the diagnostic reconstruction. Match').replace("For an observed boundary initialise the next interval from the compact posterior and its compatible omitted progress.", "When a boundary reading is available on time, initialise the next interval from that boundary count and the compact posterior. Keep a delayed starting count with its staleness as likelihood context. It cannot overwrite progress as if freshly measured.").replace("one-sided", "one-sided")
> p.write_text(s)
> PY`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/METHODS_PLAN.md')
> s=p.read_text().replace('Before any new boundary admissions, describe the work already admitted', 'At each completed prefix boundary, describe the work already admitted').replace('frequency and calibration by regime and backlog; material bias blocks the closure lock.', 'frequency and calibration by regime and backlog. Material bias blocks the closure lock.').replace('At the cut, use the same closure for full and ablated work, sampled once for both actions.', 'At the cut, use the same closure for full and ablated work, sampled once for both actions. If the cut count is absent, carry the hypothetical count from the selected full particle into both variants and draw compatible publisher progress for the supplied W.').replace('Confirm by repeating the downstream forecast comparison at the next particle count.', 'Confirm on the same panel with the chosen K and coupled rollout draws that doubling the particle count changes mean incremental-risk loss by at most one quarter of the candidate half-width and that no regime exceeds either state tolerance. Freeze the smaller passing particle count. Otherwise advance one doubling or report the resource constraint.').replace('Check stability at the next doubling and report per-regime stability and runtime.', 'Choose the smallest K that meets the limits and also meets them at its next doubling. Report per-regime stability and runtime.').replace('score the likelihood', 'score the likelihood')
> p.write_text(s)
> p=Path('particle_filter/EVALUATION_PLAN.md')
> s=p.read_text().replace('The primary score evaluates the delivered finite-K pipeline', 'The baseline is a verified merge with no remote simulator release tag at the time of this review. Record the exact SHA, dependency versions and the candidate verification receipt. The primary score evaluates the delivered finite-K pipeline').replace('Report regime multiclass Brier and cut-work RMSE for estimators that produce those quantities.', 'Report regime multiclass Brier and cut-work RMSE for estimators that produce those quantities. Show A-versus-B discrimination within nominal publishers, and within-regime work error against the development regime mean as an evaluator diagnostic. This tests whether the easier publisher disturbance dominates pooled state accuracy.').replace('a complete nonempty sample in each stratum','at least two complete roots in each stratum')
> p.write_text(s)
> PY`
>
> </details>
>
> <details><summary>Explored a file, ran 3 commands</summary>
>
> <details><summary>Explored a file</summary>
>
> - Read `./particle_filter/METHODS_PLAN.md`
>
> </details>
>
> - Ran `cat docs/simulator-v1-promotion.md | head -10 && git rev-parse HEAD && rg -n 'recalibr|root|finite.K' particle_filter/EVALUATION_PLAN.md | head -12`
>
> - Ran `rg -ni 'nearest|neighbour|knn|1–11|useful default|;|requires a separate decision' particle_filter docs/adr/0013* && git status --short --branch`
>
> - Ran `python3 -m doctest -v particle_filter/SCIENTIFIC_SPEC.md | tail -4 && git diff --check && python3 - <<'PY'
> from pathlib import Path
> import re
> files=list(Path('particle_filter').glob('*.md'))+list(Path('docs/adr').glob('*.md'))
> links=0
> for p in files:
>  for href in re.findall(r'\[[^\]]+\]\(([^)]+)\)',p.read_text()):
>   if '://' in href:continue
>   name,_,a=href.partition('#'); target=p.parent/name
>   assert target.is_file(),(p,href)
>   if a:assert any(s.lstrip('# ').lower().replace(' ','-')==a for s in target.read_text().splitlines() if s.startswith('#')),(p,href)
>   links+=1
> print('Relative links verified:',links)
> PY`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran ``python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/METHODS_PLAN.md')
> s=p.read_text().replace('The empirical emission law handles age and delay; pending-row identities are unnecessary for simulating future write deadlines.', 'The empirical emission law handles age and delay. Simulating future write deadlines requires only the number and order of outstanding obligations.').replace('Empty pending requires an idle publisher; positive pending with zero DB work requires an off-DB acknowledgement.', 'An empty outbox requires an idle publisher. Positive pending count with zero DB work requires an off-DB acknowledgement.').replace('Use the squared-error identity: independent unbiased rollout noise adds its variance to expected squared loss.', 'Independent unbiased rollout noise adds its variance to expected squared loss.')
> p.write_text(s)
> p=Path('particle_filter/SCIENTIFIC_SPEC.md')
> s=p.read_text().replace('**Pre-implementation review candidate.** Decisions 1–10 and revised Decision 11 are approved. The execution defaults in this specification and its linked plans are proposed for approval. The protected-root budget requires separate owner approval after development measurements.', '**Ready for owner specification approval.** Decisions 1–10 and revised Decision 11 are approved. Independent reviewers rechecked the proposed methods and evaluation plans after their findings were resolved. The protected-root budget requires separate owner approval after development measurements. [Scientific review record](SPEC_REVIEW.md)')
> p.write_text(s)
> PY
> cat > particle_filter/SPEC_REVIEW.md <<'EOF'
> # Independent scientific specification review
>
> **Disposition, 25 November 2026.** Two separate read-only agent reviewers assessed the design on simulator baseline `aa48b7a` and rechecked the revisions. Both judged their reviewed portions ready for owner approval. This review covers scientific design and implementation readiness. Physical calibration, runtime, numerical convergence and independent verification of a future implementation require experimental evidence.
>
> | Material review finding | Resolution verified by the reviewers |
> |---|---|
> | A transition before the first interval would change the approved starting regime law. Late evidence could also leak into its own preceding transition. | Use the uniform draw during interval one. Record each transition's original public context and score delayed evidence on retained ancestry at delivery. |
> | Rescaling callback times could shorten a queued write below its insert cost or stretch a fixed-duration publisher visit. Some regime, count and work combinations lack development examples. | Use typed residual visits, exact total-work conservation, fixed service constraints and compatible callbacks. Monitor use and bias of the sparse-cell fallback. Reconstruct both ablation and full draws under the same physical rules. |
> | Empty timing categories and impossible count/age combinations could create spurious or zero weights. Easy recognition of slow publishing could dominate state metrics. | Normalise on feasible support, smooth sparse legal timing bands, and check the regime-specific publisher capacity and FIFO age constraints. Examine A versus B and within-regime work estimation separately. |
> | Finite forecast simulation adds loss to the PF comparison, while the locked temporal predictor is deterministic. A bootstrap interval can have zero width on degenerate paired losses. | Evaluate the delivered finite-budget pipeline, measure its seed variance on development, and require positive estimated pooled sampling variance for directional inference. Report achieved precision. |
> | Different history summaries limit attribution, and changing work in the ablation can invalidate a copied publisher state. | Attribute the primary result to the complete pipeline. Retain the same regime probabilities and publisher reconstruction rule in the ablation, with obligations compatible with each work draw. Define positive ablation gain as ablated minus full signed-increment MSE. |
>
> The reviewers examined the [methods and implementation plan](METHODS_PLAN.md), [scientific specification](SCIENTIFIC_SPEC.md) and [evaluation plan](EVALUATION_PLAN.md). Outstanding empirical questions are whether the compact closure and likelihood validate on held-out development roots, which numerical budgets converge in time, and which balanced protected-root budget the owner approves. The independent post-implementation verification remains a separate milestone.
> EOF
> python3 -m doctest particle_filter/SCIENTIFIC_SPEC.md && git diff --check && python3 - <<'PY'
> from pathlib import Path
> import re
> files=list(Path('particle_filter').glob('*.md')) + list(Path('docs/adr').glob('*.md'))
> for p in files:
>  for href in re.findall(r'\[[^\]]+\]\(([^)]+)\)',p.read_text()):
>   if '://' in href:continue
>   name,_,a=href.partition('#'); t=p.parent/name
>   assert t.is_file(),(p,href)
>   if a: assert any(s.lstrip('# ').lower().replace(' ','-')==a for s in t.read_text().splitlines() if s.startswith('#')),(p,href)
> print('Links and local anchors verified.')
> PY``
>
> </details>
</details>

The simplified particle-filter specification is **ready for your approval before implementation**. I updated ADR 0013, the scientific specification and the Decision 12 budget plan. Two independent reviewers rechecked the revisions and closed their material findings. [Revised ADR 0013](./docs/adr/0013-baselines-and-protected-evaluation.md) · [Scientific specification](./particle_filter/SCIENTIFIC_SPEC.md) · [Review record](./particle_filter/SPEC_REVIEW.md)

The **sole primary comparison** is the full PF pipeline versus the locked temporal-history predictor on signed incremental-risk MSE. The main ablation preserves the inferred regime probabilities and replaces only the history-specific unfinished-work draw, reconstructing compatible publisher obligations under the same rule. The prior, age and snapshot predictors remain contextual baselines. A primary gain supports the complete pipeline under the tested workload.

The [methods plan](./particle_filter/METHODS_PLAN.md) now specifies the bootstrap update, resampling, delayed readings, likelihood validation and development-only selection of particle and rollout budgets. Its principal empirical risk is reconstructing publisher progress where development examples are sparse. The fallback can omit inherited write commits, so its frequency and calibration must be checked before locking the model.

For **Decision 12**, 0.0025 MSE units remains a *candidate* 95% half-width. The plan proposes 50 fresh **development planning roots per regime** to estimate paired PF-versus-temporal loss variance once the models and numerical budgets are fixed. You will receive the resulting protected-root count, expected precision and runtime for separate approval. [Evaluation and budget plan](./particle_filter/EVALUATION_PLAN.md)

The specification’s executable checks passed. Implementation and protected evaluation have not started.

**Do you approve the reviewed specification and its proposed execution defaults for implementation and development validation, with the actual protected-evaluation budget reserved for your later approval?**

> I'd like to simplify Decision 12.
>
>
>
> I understand why we need fresh protected evaluation roots, paired comparisons and confidence intervals.
>
>
>
> However, I don't see a strong scientific justification for the proposed 0.0025 MSE confidence-interval half-width, and I don't want to treat an arbitrary numerical precision target as a requirement.
>
>
>
> Please remove 0.0025 as a mandatory or preferred target.
>
>
>
> Instead:
>
> 1. Recommend a practical, fixed protected-evaluation sample size based on development runtime measurements, available computational resources and our December 15 internal deadline.
> 2. Preserve balanced A/B/C operating conditions and independent root-level evaluation.
> 3. Compare the full PF against the temporal-history predictor using paired incremental-risk MSE differences.
> 4. Report the achieved 95% confidence interval, whether narrow, wide or inconclusive.
> 5. Retain the queue-state ablation and supporting diagnostics.
> 6. Freeze the evaluation sample size and all methods before accessing protected results.
> 7. Do not increase the sample size after seeing results merely to achieve statistical significance.
>
> Please make the minimum necessary updates to Decision 12 and its evaluation plan. Do not reopen the particle-filter methodology or other approved decisions.
>
>
>
> I want a defensible, reproducible MSc experiment, not a precision target chosen without a clear practical justification.

<details><summary>1 previous message</summary>

> I’ll remove the 0.0025 target and trace its dependencies in the budget and methods plans. I’ll check the available machine and time a small development-only replay so the sample-size recommendation has a measured basis, with any remaining runtime uncertainty made explicit.
</details>

I recommend **300 fresh protected roots, 100 each in A, B and C**. I removed the 0.0025 MSE half-width target, the variance-based sizing formula and the separate 150-root planning sample. [Revised Decision 12 and evaluation plan](./particle_filter/EVALUATION_PLAN.md)

Four workers on the local 10-core M5 replayed 96 matched development roots in **3.79 seconds**. At that simulator rate, 300 roots across the full PF, queue-state ablation and two half-life sensitivities would represent about **6.7 hours** of rollout work at an illustrative \(K=512\). The complete PF runtime remains unmeasured. Before protected access, the plan therefore calls for timing the locked methods on the existing development panel and confirming that evaluation, verification and reporting fit the **15 December** deadline.

The root count and all methods will be frozen before protected access. The primary result remains the paired incremental-risk MSE difference between the full PF and locked temporal-history predictor. The report will give the achieved stratified whole-root **95% confidence interval**, including a wide or inconclusive result. The ablation and supporting diagnostics are retained, and protected results cannot trigger a sample increase.

Only development histories were replayed. The specification checks passed.

> approved

<details><summary>1 previous message</summary>

> I’ll record approval of the 300-root budget and update the pre-run checklist so a feasible run can proceed to the freeze without another sample-size sign-off.
</details>

Decision 12 is recorded as approved: **300 fresh protected roots, 100 each in A, B and C**. Development timing will confirm feasibility before the methods and inventory are frozen. The study will report the achieved paired 95% confidence interval, including an inconclusive result. Only a proposed change to the approved count requires another budget decision. [Evaluation plan](./particle_filter/EVALUATION_PLAN.md)

> okay what do we need now to conclude the grill

**The grill is complete.** Decisions 1–12 are recorded, the independent scientific review is complete, and its material findings have been resolved. The primary comparison, queue-state ablation and fixed evaluation budget of 300 fresh roots are settled.

**The only remaining step before implementation is your approval of the full scientific specification.** The particle count, forecast-pair budget \(K\), likelihood calibration and end-to-end runtime will be determined on development roots under the agreed rules. They do not require another design round. [Scientific specification](./particle_filter/SCIENTIFIC_SPEC.md) · [Methods plan](./particle_filter/METHODS_PLAN.md) · [Independent review](./particle_filter/SPEC_REVIEW.md)

Do you approve the reviewed specification for implementation and development validation, with protected evaluation following the agreed model and inventory freeze?

> okay i approve

<details><summary>2 previous messages</summary>

> I’ll record your approval and start implementation on the design branch. I’ll use development roots for the first end-to-end checks and keep the protected set sealed until the validation and freeze conditions are met.
>
> <details><summary>Explored 5 files, a search, ran 6 commands</summary>
>
> <details><summary>Explored a file</summary>
>
> - Read `./particle_filter/METHODS_PLAN.md`
>
> </details>
>
> - Ran `cat simulator/model.py simulator/config.py && sed -n '1,118p' telemetry_sufficiency/plant.py`
>
> <details><summary>Explored 4 files, a search</summary>
>
> - Read `./particle_filter/EVALUATION_PLAN.md`
> - Read `./particle_filter/SPEC_REVIEW.md`
> - Read `./simulator/workload.py`
> - Read `./simulator/replay.py`
> - Searched for `def |NAMESPACE` in `reproduce.py`
>
> </details>
>
> - Ran `git status --short --branch && ls -la && ls -la particle_filter && cat pyproject.toml`
>
> - Ran `cat AGENTS.md docs/agents/*.md && cat CODE_STYLE.md | tail -52 && git remote -v && gh issue list --repo alistairkung/particle-filter-deployment-gate --state open --limit 25 --json number,title && ls -l feasibility_pilot/.venv/bin/python`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/SCIENTIFIC_SPEC.md')
> s=p.read_text().replace('**Ready for owner specification approval.**','**Owner approved for implementation and development validation, 25 November 2026.**').replace('Specification approval precedes implementation. Development convergence, calibration and runtime checks precede the protected evaluation freeze.', 'Development convergence, calibration and runtime checks precede the protected evaluation freeze.')
> p.write_text(s)
> p=Path('particle_filter/METHODS_PLAN.md')
> p.write_text(p.read_text().replace('**Status.** These are proposed execution defaults for the approved scientific design. Work on the estimator starts after specification approval.', '**Status.** Approved for implementation and development validation on 25 November 2026.'))
> PY
> rg -n 'def |class ' simulator/observations.py feasibility_pilot/experiments/observations.py && sed -n '1,66p' telemetry_sufficiency/plant.py && sed -n '1,65p' feasibility_pilot/experiments/observations.py && rg -n 'folds|resources|development' telemetry_sufficiency/parquet_evidence.py | tail -12`
>
> - Ran `gh repo view --json nameWithOwner && git ls-remote origin refs/heads/main && sed -n '1,20p' simulator/observations.py && feasibility_pilot/.venv/bin/python - <<'PY'
> import pyarrow.parquet as pq
> base='telemetry_sufficiency/results/v1/development'
> for name in ('oof','observations','targets'):
>  t=pq.ParquetFile(f'{base}/{name}.parquet')
>  print(name,t.schema.names,t.read_row_group(0,columns=['key'])['key'][0].as_py())
> import shutil
> print(shutil.which('clang++'))
> PY`
>
> - Ran `gh issue create --repo alistairkung/particle-filter-deployment-gate --title 'Implement and validate the approved bootstrap particle-filter study' --label ready-for-agent --body-file /dev/stdin <<'EOF'
> Implement the AIMS5701 particle-filter specification approved on 25 November, using the shared simulator at aa48b7a. The study compares signed incremental-risk MSE against the locked temporal-history predictor and tests the effect of history-specific unfinished work.
>
> Validate the public inference boundary, interval likelihood, publisher reconstruction and numerical stability on development roots. Freeze the fitted models, numerical budgets, inventory and scoring protocol before evaluating the 300 fresh protected roots. Preserve failure evidence if the development gates do not pass.
> EOF`
>
> </details>
</details>

> approve but don't start implementation yet

The scientific specification is approved, and implementation is on hold until you give the go-ahead. I recorded the approval and opened [tracking issue #12](https://github.com/alistairkung/particle-filter-deployment-gate/issues/12). No particle-filter code was written, and the 300 protected roots remain sealed.

> write a pr with our decisions and our finalised plan

<details><summary>1 previous message</summary>

> I’ll use the PR skill to prepare a documentation-only pull request. I’ll check the decision records and final plan against the approvals, including the implementation hold, before publishing it.
</details>

Opened [PR #13 — Approved particle-filter study design and evaluation plan](https://github.com/alistairkung/particle-filter-deployment-gate/pull/13) against `main`. It records all 12 decisions, the independent scientific review, the queue-state ablation and the fixed evaluation budget of 300 fresh protected roots.

The PR is documentation-only and ready for review. The specification doctests passed, and all 57 local documentation links were verified. Implementation remains on hold.

> # Handover — Finalise and Merge Particle-Filter Design PR #13
>
> ## Context
>
> Repository: `alistairkung/particle-filter-deployment-gate`
>
>
>
> PR: [https://github.com/alistairkung/particle-filter-deployment-gate/pull/13](https://github.com/alistairkung/particle-filter-deployment-gate/pull/13)
>
>
>
> Branch: `codex/particle-filter-research-design`
>
>
>
> PR #13 documents the approved AIMS5701 particle-filter scientific design, including Decisions 1–12, the implementation methodology, baselines, ablations and protected-evaluation plan.
>
>
>
> An independent review of the PR found no material design-level blockers to merging.
>
>
>
> However, several documents still incorrectly state that implementation is on hold.
>
> ## Task
>
> Make the minimum necessary documentation correction, verify the PR, and merge it into `main`.
>
> ### 1. Correct implementation status
>
> Inspect the following files:
>
> - `README.md`
> - `particle_filter/SCIENTIFIC_SPEC.md`
> - `particle_filter/METHODS_PLAN.md`
>
> Find statements such as:
>
> - "Implementation on hold"
> - "Implementation is on hold at the owner's request"
>
> Update them to reflect the current authorization:
>
>
>
> **Approved:** Particle-filter implementation and development-only validation may proceed under the reviewed scientific specification.
>
>
>
> **Not yet approved:** Protected evaluation remains gated on development validation, method lock, runtime verification and separate owner approval.
>
>
>
> Check the remainder of the PR for any contradictory status statements.
>
>
>
> Do not change the scientific methodology, modelling assumptions, baselines, ablations or approved evaluation budget.
>
> ### 2. Verify
>
> Run the appropriate repository checks, including:
>
> - Scientific specification doctests.
> - Markdown link and anchor validation.
> - Whitespace/diff checks.
> - Documentation consistency checks where available.
>
> Confirm that:
>
> - Decision 11 retains the full PF versus temporal-history primary comparison.
> - The nearest-neighbour estimator is not required.
> - The regime-preserving queue-state ablation remains intact.
> - Decision 12 fixes 300 protected roots, balanced 100/100/100 across A/B/C.
> - Protected evaluation remains prohibited until the separate approval gate.
> - No implementation or simulator code has changed.
>
> ### 3. Merge PR #13
>
> If the checks pass and the diff contains only the intended documentation corrections:
>
> 1. Commit and push the correction to the existing PR branch.
> 2. Confirm PR #13 is mergeable and required checks pass.
> 3. Merge PR #13 into `main` using the repository's normal merge convention.
> 4. Verify the resulting `main` commit and clean working tree.
>
> Do not begin particle-filter implementation as part of this task.
>
> ### 4. Report back
>
> Provide a concise completion report containing:
>
> - Files changed.
> - Checks executed and their results.
> - PR merge status and resulting commit SHA.
> - Confirmation that protected evaluation remains gated.
> - Any outstanding issues.
>
> ## Scope boundary
>
> This is a **documentation finalisation and merge task only**.
>
>
>
> Do not reopen scientific decisions, introduce additional experiments, change the 300-root budget, or expand the implementation plan.
>
>
>
> If a material discrepancy or failing check prevents a safe merge, report the blocker rather than silently changing the approved scientific contract.

<details><summary>2 previous messages</summary>

> I’ll check PR #13 against its current head, correct the authorization language, and verify the scientific decisions before merging. I’ll also update the PR description if it still says implementation is on hold.
>
> The three specification doctests, all 57 local documentation links and the whitespace checks passed. I verified the primary comparison, queue-state ablation and 300-root budget against the decision records. The correction changes four Markdown files, and the full PR contains only documentation.
</details>

Merged [PR #13](https://github.com/alistairkung/particle-filter-deployment-gate/pull/13) into `main` at [`ecbf3851d61cbab0106711e3550295590b496ffa`](https://github.com/alistairkung/particle-filter-deployment-gate/commit/ecbf3851d61cbab0106711e3550295590b496ffa). Local and remote `main` match, and the working tree is clean.

**Implementation and development-only validation may proceed.** Generating or accessing protected roots still requires successful development validation, method lock, runtime verification and separate owner approval. The correction updates the README, scientific specification, methods plan, evaluation plan and PR description.

**Verification passed.** All three specification doctests, 57 local links including six anchor targets, whitespace checks and documentation consistency checks passed. GitHub reported no required CI checks. All 17 files in the merged PR are Markdown. No implementation or simulator code changed.

Decision 11 retains the full PF pipeline versus locked temporal-history predictor on signed incremental-risk MSE, with the regime-preserving queue-state ablation and no required nearest-neighbour estimator. Decision 12 retains **300 fresh independent protected roots, 100 each in A, B and C**. No merge issues remain.

> [$to-spec]([HOME]/.agents/skills/to-spec/SKILL.md)

<details><summary>3 previous messages</summary>

> I’ll use the to-spec skill to turn the merged design into an implementation issue. I’ll check the existing tracker item and the approved verification plan first so the issue uses the same scope and test boundaries.
>
> The to-spec skill asks me to check the test boundary with you. Does this match your intent for issue #12? The main acceptance test gives the forecaster only the outbox history available at the cut and checks both action risks and their signed difference. Small deterministic fixtures check the Bayesian updates, FIFO accounting and deadline rules underneath.
> - Use the reviewed test boundaries
> - I’d like to adjust the test boundaries
>
> **The to-spec skill asks me to check the test boundary with you. Does this match your intent for issue #12? The main acceptance test gives the forecaster only the outbox history available at the cut and checks both action risks and their signed difference. Small deterministic fixtures check the Bayesian updates, FIFO accounting and deadline rules underneath.**
>
> Use the reviewed test boundaries
</details>

Published the implementation specification to [issue #12](https://github.com/alistairkung/particle-filter-deployment-gate/issues/12) and verified its `ready-for-agent` label.

The main acceptance test uses only outbox history available at the decision cut to verify hold risk, promote risk and their signed difference. Deterministic fixtures cover Bayesian updates, FIFO work accounting and write deadlines.

Implementation and development-only validation are authorised. The 300-root protected evaluation still requires successful development validation, method lock, runtime verification and separate owner approval. The repository working tree remains clean.

> [$implement-spec]([HOME]/.agents/skills/implement-spec/SKILL.md)

<details><summary>59 previous messages</summary>

> I’ll use the implement-spec skill to check issue #12 and its ticket dependencies against the merged design, then start the authorised development work. The separate approval gate for protected roots still applies.
>
> <details><summary>Explored 4 files, a search, a list, ran 3 commands</summary>
>
> <details><summary>Explored 5 files, a search, a list</summary>
>
> - Read `[HOME]/.agents/skills/implement-spec/SKILL.md`
> - Read `./docs/agents/issue-tracker.md`
> - Read `./AGENTS.md`
> - Read `./CODE_STYLE.md`
> - Read `./particle_filter/METHODS_PLAN.md`
> - Listed files in `particle_filter`
> - Searched for `results|parquet`
>
> </details>
>
> - Ran `gh issue view 12 --json body --jq .body`
>
> - Ran `git status --short --branch && git ls-remote origin refs/heads/main && git branch --list && ls -a && cat pyproject.toml`
>
> - Ran `gh issue list --state open --limit 100 --json number,title,labels && gh api repos/alistairkung/particle-filter-deployment-gate/issues/12/sub_issues --jq '.[]|[.number,.title]' && gh api repos/alistairkung/particle-filter-deployment-gate/issues/12/dependencies/blocked_by --jq '.[]|[.number,.title]'`
>
> </details>
>
> Issue #12 is the only open ticket and has no linked blockers. I’ll use the reviewed acceptance boundaries to split the work across isolated branches, with the TDD skill guiding each implementation.
>
> <details><summary>Ran a command</summary>
>
> - Ran `git switch -c codex/particle-filter-implementation && git worktree add -b codex/pf-physical [TMP]/aims5701-pf-physical HEAD && git worktree add -b codex/pf-emissions [TMP]/aims5701-pf-emissions HEAD && git worktree add -b codex/pf-inference [TMP]/aims5701-pf-inference HEAD`
>
> </details>
>
> <details><summary>Explored 9 files, 6 searches, 3 lists, ran 5 commands</summary>
>
> <details><summary>Explored 7 files, 2 searches, 2 lists</summary>
>
> - Read `./telemetry_sufficiency/methods.py`
> - Read `[HOME]/.agents/skills/tdd/SKILL.md`
> - Read `[HOME]/.agents/skills/code-review/SKILL.md`
> - Read `./telemetry_sufficiency/scoring.py`
> - Read `./requirements-storage.lock`
> - Listed files in `feasibility_pilot`
> - Read `./telemetry_sufficiency/plant.py`
> - Read `./simulator/replay.py`
> - Searched for `venv|python3|pytest|convergence|fold` in `README.md`
> - Listed files in `tmp`
> - Searched for `venv|particle|aims|telemetry`
>
> </details>
>
> - Ran `du -sh telemetry_sufficiency/results/v1/* && rg -n 'def |class ' telemetry_sufficiency/parquet_evidence.py telemetry_sufficiency/plant.py`
>
> - Ran `cat telemetry_sufficiency/__init__.py simulator/observations.py && sed -n '379,418p' telemetry_sufficiency/parquet_evidence.py && cat telemetry_sufficiency/plant.py | head -120 && rg -in 'convergence panel|12 per condition|12 roots|convergence' telemetry_sufficiency docs | cut -c1-250 | head -80`
>
> <details><summary>Explored a file, 3 searches</summary>
>
> - Searched for `def .*key|def inventory|def .*inventory|def .*condition|FOLD_SEED` in `custody.py`
> - Searched for `panel|benchmark` in `particle_filter`
> - Read `./simulator/workload.py`
> - Searched for `test.*protected|simulate_root\(` in `tests`
>
> </details>
>
> - Ran `head -70 telemetry_sufficiency/custody.py && sed -n '120,180p' telemetry_sufficiency/parquet_evidence.py && rg -n -i 'benchmark|panel' telemetry_sufficiency/results/v1/development/selection.json | cut -c1-200 && feasibility_pilot/.venv/bin/python -c 'import numpy,scipy,pyarrow,sys;print(sys.version,numpy.__version__,scipy.__version__,pyarrow.__version__)' && cat feasibility_pilot/.gitignore && ls -al particle_filter`
>
> - Ran `mkdir -p particle_filter/tests
> cat > particle_filter/tests/test_analysis.py <<'PY'
> import pytest
>
> from particle_filter.analysis import score_roots
>
>
> def test_matched_hold_only_breaches_contribute_to_paired_gain():
>     rows = []
>     for condition in "ABC":
>         for index, endpoints in enumerate(((1, 0), (0, 1))):
>             rows.append(dict(key=f"{condition}{index}", regime=condition, hold=endpoints[0],
>                              promote=endpoints[1], pending=0, work_s=0.25,
>                              predictions={name: {"hold": 0.5, "promote": 0.5}
>                                           for name in ("history", "prior", "current", "age", "ablated")}))
>             rows[-1]["predictions"]["full"] = dict(hold=endpoints[0], promote=endpoints[1])
>     report = score_roots(rows, backlog_median=0, seed=13)
>     assert report["primary"]["gain"] == 1
>     assert report["ablation"]["gain"] == 1
>     assert report["primary"]["interpretation"] == "degenerate"
>     assert report["populations"]["A"]["models"]["full"]["hold_brier"] == 0
>     assert report["populations"]["all"]["n"] == 6
>     with pytest.raises(ValueError, match="duplicate"):
>         score_roots(rows + rows[:1], backlog_median=0, seed=13)
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_analysis.py`
>
> - Ran `cat > particle_filter/analysis.py <<'PY'
> """Score frozen predictions after a whole-root join to evaluator outcomes."""
>
> import numpy as np
>
> from telemetry_sufficiency.scoring import BOOTSTRAPS
>
> METHODS = ("full", "ablated", "history", "age", "current", "prior")
>
>
> def _calibration(actual, probability):
>     indices = np.searchsorted(np.arange(1, 10) / 10, probability, side="right")
>     result = []
>     for i in range(10):
>         selected = indices == i
>         n = int(selected.sum())
>         result.append(dict(n=n, prediction=float(probability[selected].mean()) if n else None,
>                            event_fraction=float(actual[selected].mean()) if n else None))
>     return result
>
>
> def _losses(rows, method):
>     predictions = np.asarray([[r["predictions"][method][a] for a in ("hold", "promote")]
>                               for r in rows], dtype=float)
>     outcomes = np.asarray([[r[a] for a in ("hold", "promote")] for r in rows])
>     if not np.isin(outcomes, (0, 1)).all():
>         raise ValueError("action outcomes must be binary")
>     if not ((0 <= predictions) & (predictions <= 1)).all():
>         raise ValueError("invalid action risk")
>     error = predictions - outcomes
>     return predictions, outcomes, (error[:, 1] - error[:, 0]) ** 2
>
>
> def _population(rows, backlog_median):
>     models = {}
>     for method in METHODS:
>         pred, truth, signed_loss = _losses(rows, method)
>         masks = dict(all=np.ones(len(rows), dtype=bool),
>                      low=np.array([r["pending"] is not None and r["pending"] <= backlog_median for r in rows]),
>                      high=np.array([r["pending"] is not None and r["pending"] > backlog_median for r in rows]),
>                      unavailable=np.array([r["pending"] is None for r in rows]))
>         hold, promote = np.mean((pred - truth) ** 2, axis=0)
>         models[method] = dict(hold_brier=float(hold), promote_brier=float(promote),
>                               increment_mse=float(signed_loss.mean()), calibration={
>                                   group: {action: _calibration(truth[mask, j], pred[mask, j])
>                                           for j, action in enumerate(("hold", "promote"))}
>                                   for group, mask in masks.items()})
>     return dict(n=len(rows), models=models)
>
>
> def _paired_interval(groups, comparator, seed):
>     rng = np.random.default_rng(seed)
>     draws = np.zeros(BOOTSTRAPS)
>     means = []
>     degenerate = True
>     for group in groups:
>         diff = _losses(group, comparator)[2] - _losses(group, "full")[2]
>         means.append(diff.mean())
>         degenerate &= np.ptp(diff) == 0
>         indices = rng.integers(len(diff), size=(BOOTSTRAPS, len(diff)))
>         draws += diff[indices].mean(axis=1) / len(groups)
>     lo, hi = np.quantile(draws, [.025, .975])
>     interpretation = "inconclusive"
>     if degenerate:
>         interpretation = "degenerate"
>     elif lo > 0:
>         interpretation = "favours full PF"
>     elif hi < 0:
>         interpretation = "favours comparator"
>     return dict(gain=float(np.mean(means)), interval=[float(lo), float(hi)],
>                 achieved_half_width=float((hi - lo) / 2), interpretation=interpretation)
>
>
> def score_roots(rows, *, backlog_median, seed):
>     """Use identical root resamples for both predeclared contrasts."""
>     if len({r["key"] for r in rows}) != len(rows):
>         raise ValueError("duplicate evaluation root")
>     groups = [sorted((r for r in rows if r["regime"] == z), key=lambda r: r["key"]) for z in "ABC"]
>     sizes = [len(g) for g in groups]
>     if min(sizes) < 2 or len(set(sizes)) != 1 or sum(sizes) != len(rows):
>         raise ValueError("expected complete, balanced A/B/C root groups with at least two each")
>     populations = {z: _population(g, backlog_median) for z, g in zip("ABC", groups, strict=True)}
>     populations["all"] = _population(rows, backlog_median)
>     return dict(populations=populations, primary=_paired_interval(groups, "history", seed),
>                 ablation=_paired_interval(groups, "ablated", seed))
> PY
> cat > particle_filter/.gitignore <<'EOF'
> __pycache__/
> .pytest_cache/
> EOF
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_analysis.py`
>
> <details><summary>Explored 3 files, a search, a list</summary>
>
> - Read `[TMP]/aims5701-pf-physical/particle_filter/development_replay.py`
> - Listed files in `particle_filter`
> - Read `./feasibility_pilot/requirements.lock`
> - Searched for `def protect_destination` in `archive.py`
> - Read `./pyproject.toml`
>
> </details>
>
> </details>
>
> <details><summary>Ran 7 commands</summary>
>
> - Ran `cat > particle_filter/tests/test_development.py <<'PY'
> from particle_filter.development import development_inventory
>
>
> def test_replayed_roots_match_the_recorded_development_folds():
>     roots = development_inventory()
>     assert len({r.key for r in roots}) == 1200
>     for condition in ("reference", "contention", "publisher"):
>         for fold in range(5):
>             assert sum(r.condition == condition and r.fold == fold for r in roots) == 80
>         assert sum(r.condition == condition and r.panel for r in roots) == 12
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_development.py`
> - Ran `cat > particle_filter/development.py <<'PY'
> """Reproduce interval labels from the frozen development population only."""
>
> from dataclasses import dataclass
> from pathlib import Path
>
> from simulator.config import SECOND
> from telemetry_sufficiency import CONDITIONS
> from telemetry_sufficiency.custody import digest
> from telemetry_sufficiency.parquet_evidence import rows
>
> DEVELOPMENT = Path(__file__).resolve().parents[1] / "telemetry_sufficiency/results/v1/development"
>
>
> @dataclass(frozen=True)
> class DevelopmentRoot:
>     key: str
>     condition: str
>     index: int
>     fold: int
>     hold: int
>     promote: int
>     cut_work_s: float
>
>     @property
>     def panel(self):
>         """First 12 ordinary development indices in each condition, before observing fits."""
>         return self.index < 12
>
>
> def development_inventory():
>     records = {r["key"]: r for r in rows(DEVELOPMENT, "oof")}
>     roots = []
>     for condition in CONDITIONS:
>         for index in range(400):
>             key = digest(f"envelope-v1/{condition}/development/{index}".encode())[:32]
>             record = records.pop(key)
>             if record["condition"] != condition or record["fold"] not in range(5):
>                 raise ValueError("development fold or condition mismatch")
>             roots.append(DevelopmentRoot(key, condition, index, record["fold"], record["hold"],
>                                          record["promote"], record["unfinished"]))
>     if records:
>         raise ValueError("unexpected development roots")
>     return roots
>
>
> def replay_root(root):
>     from .development_replay import replay_development
>
>     intervals = replay_development(root.condition, root.index)
>     if intervals[-1].end.work_ns / SECOND != root.cut_work_s:
>         raise ArithmeticError(f"cut-work replay disagreement for development root {root.key}")
>     return intervals
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_development.py
> cat > [TMP]/pf-validate-replay-issue12.py <<'PY'
> from collections import Counter
> from concurrent.futures import ProcessPoolExecutor
> from particle_filter.development import development_inventory, replay_root
> from telemetry_sufficiency.parquet_evidence import histories
> from particle_filter.development import DEVELOPMENT
> from dataclasses import asdict
> import time
> if __name__ == "__main__":
>     start = time.perf_counter()
>     roots = development_inventory()
>     by_key = dict(histories(DEVELOPMENT, [{"key": r.key} for r in roots]))
>     counts = Counter()
>     with ProcessPoolExecutor(4) as pool:
>         for root, intervals in zip(roots, pool.map(replay_root, roots, chunksize=10), strict=True):
>             assert [asdict(i.reading) for i in intervals] == by_key[root.key], root.key
>             counts.update(i.regime for i in intervals)
>     print(counts, time.perf_counter()-start)
> PY
> sed -n '230,250p' telemetry_sufficiency/parquet_evidence.py`
> - Ran `sed -n '185,200p' telemetry_sufficiency/parquet_evidence.py && feasibility_pilot/.venv/bin/python - <<'PY'
> from particle_filter.development import *
> print(development_inventory()[:1])
> print(next(rows(DEVELOPMENT,"history-index")))
> PY
> ls [TMP]/aims5701-pf-physical/particle_filter`
> - Ran `sed -i '' 's/by_key = dict(histories(DEVELOPMENT, \[{"key": r.key} for r in roots\]))/by_key = {v["key"]: v["history"] for v in histories(DEVELOPMENT, [{"key": r.key} for r in roots])}/' [TMP]/pf-validate-replay-issue12.py
> PYTHONPATH="$PWD:[TMP]/aims5701-pf-physical" feasibility_pilot/.venv/bin/python [TMP]/pf-validate-replay-issue12.py`
> - Ran `cat > particle_filter/tests/test_budgets.py <<'PY'
> import numpy as np
> import pytest
>
> from particle_filter.budgets import particle_change, rollout_variation
>
>
> def test_one_unstable_regime_prevents_particle_budget_lock():
>     smaller = np.zeros((3, 12, 4, 4))
>     larger = smaller.copy()
>     larger[2, :, :, -1] = 0.011
>     report = particle_change(smaller, larger)
>     assert report["passes"] is False
>     assert report["C"]["work_rms_s"] == pytest.approx(0.011)
>
>
> def test_rollout_noise_is_estimated_within_history_and_across_seeds():
>     risks = np.ones((3, 12, 4, 3))
>     risks[:, 0] = 0
>     fixed = rollout_variation(risks)
>     assert fixed["passes"] and fixed["increment_variance"] == 0
>     risks[1, :, 2:, 2] -= 0.2
>     assert not rollout_variation(risks)["passes"]
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_budgets.py`
> - Ran `cat > particle_filter/budgets.py <<'PY'
> """Apply the predeclared numerical tolerances to the held-out development panel."""
>
> import numpy as np
>
>
> def _panel(values, width):
>     a = np.asarray(values, dtype=float)
>     if a.shape != (3, 12, 4, width) or not np.isfinite(a).all():
>         raise ValueError("expected finite A/B/C × 12 roots × 4 seeds panel")
>     return a
>
>
> def particle_change(smaller, larger):
>     rms = np.sqrt(np.mean((_panel(smaller, 4) - _panel(larger, 4)) ** 2, axis=(1, 2)))
>     report = {z: dict(regime_rms=row[:3].tolist(), work_rms_s=float(row[3]))
>               for z, row in zip("ABC", rms, strict=True)}
>     report["passes"] = bool((rms[:, :3] <= .03).all() and (rms[:, 3] <= .01).all())
>     return report
>
>
> def rollout_variation(risks):
>     """Finite-K noise conditional on one posterior per root across independent batches."""
>     variance = np.var(_panel(risks, 3), axis=2, ddof=1).mean(axis=1)
>     pooled = variance.mean(axis=0)
>     return dict(per_regime_rms={z: np.sqrt(row).tolist() for z, row in zip("ABC", variance, strict=True)},
>                 pooled_rms=np.sqrt(pooled).tolist(), increment_variance=float(pooled[2]),
>                 passes=bool((np.sqrt(pooled) <= .03).all()))
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_budgets.py
> cat simulator/config.py | head -60
> cat [TMP]/aims5701-pf-physical/particle_filter/physical.py | head -150`
> - Ran `cat >> particle_filter/development.py <<'PY'
>
>
> def training_samples(replays):
>     from .emissions import Context
>
>     for intervals in replays:
>         previous = None
>         for interval in intervals:
>             reading = interval.reading
>             context = Context(interval.regime, interval.start.work_ns / SECOND,
>                               interval.end.work_ns / SECOND, previous, reading.interval_start_ns)
>             yield context, reading
>             previous = reading
>
>
> @dataclass
> class FoldFit:
>     likelihood: object
>     closure: object
>     cut_work_ns: dict
>     thresholds: dict
>     training_digest: str
>
>
> def fit_fold(training, replays):
>     from .emissions import fit_emission
>     from .emission_diagnostics import training_thresholds
>     from .physical import Closure
>
>     samples = list(training_samples(replays[r.key] for r in training))
>     donors = ((i.regime, i.end) for r in training for i in replays[r.key])
>     work = {z: [] for z in "ABC"}
>     for r in training:
>         cut = replays[r.key][-1]
>         work[cut.regime].append(cut.end.work_ns)
>     return FoldFit(fit_emission(samples), Closure(donors), work, training_thresholds(samples),
>                    digest("\n".join(sorted(r.key for r in training)).encode()))
> PY
> git status --short`
>
> </details>
>
> The development replay reproduced all 14,400 five-second readings and the cut-time unfinished work for all 1,200 roots. That gives the likelihood fit interval-aligned labels and preserves the original five development folds.
>
> <details><summary>Explored 3 files, ran 4 commands</summary>
>
> - Ran `ls [TMP]/aims5701-pf-{emissions,inference}/particle_filter && git worktree list && rg -n '^def |^class ' [TMP]/aims5701-pf-*/particle_filter/*.py | head -100 && ls -ld [TMP]/aims5701-pf-evidence*`
>
> <details><summary>Explored 2 files</summary>
>
> - Read `[TMP]/aims5701-pf-physical/particle_filter/physical.py`
> - Read `[TMP]/aims5701-pf-inference/particle_filter/inference.py`
>
> </details>
>
> - Ran `cat > [TMP]/pf-trial-fit.py <<'PY'
> from particle_filter.development import development_inventory, replay_root, training_samples
> from particle_filter.emissions import fit_emission
> from concurrent.futures import ProcessPoolExecutor
> import time
> if __name__ == "__main__":
>     roots = development_inventory()
>     with ProcessPoolExecutor(4) as pool:
>         data = list(pool.map(replay_root, roots, chunksize=10))
>     start=time.perf_counter()
>     training = list(training_samples(i for r,i in zip(roots,data) if r.fold != 0))
>     fitted = fit_emission(training)
>     print("fitted", len(training), time.perf_counter()-start, flush=True)
>     valid = list(training_samples(i for r,i in zip(roots,data) if r.fold == 0))
>     import numpy as np
>     scores = fitted._score(*zip(*valid))
>     print("log score range", scores.min(), scores.max(), np.isfinite(scores).all())
> PY
> PYTHONPATH="$PWD:[TMP]/aims5701-pf-physical:[TMP]/aims5701-pf-emissions" VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python [TMP]/pf-trial-fit.py`
>
> - Ran `ls -l [TMP]/aims5701-pf-emissions/particle_filter && ps -Ao pid,pcpu,etime,command | rg 'pf-trial|pf-emissions' | cut -c1-200 | head -10
> rg -n 'fixture|state_|score' telemetry_sufficiency/tests/test_custody.py | head -35`
>
> <details><summary>Explored a file</summary>
>
> - Read `[TMP]/aims5701-pf-emissions/particle_filter/emission_diagnostics.py`
>
> </details>
>
> - Ran `rg -n 'def .*diagnostic|def repeatable|def fold_' [TMP]/aims5701-pf-emissions/particle_filter/emission_diagnostics.py && sed -n '45,82p' [TMP]/aims5701-pf-inference/particle_filter/inference.py
> gh pr list --state merged --limit 4 --json title,body --jq '.[].body' | rg -i 'closes|fixes' | cut -c1-160`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git add -- particle_filter/.gitignore particle_filter/analysis.py particle_filter/budgets.py particle_filter/development.py particle_filter/tests/test_analysis.py particle_filter/tests/test_budgets.py particle_filter/tests/test_development.py && git diff --cached --check && git commit -m 'Bind development replays and paired evaluation to whole roots (#12)'`
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `rg -n '^def ' [TMP]/aims5701-pf-emissions/particle_filter/emission_diagnostics.py && rg -n '^def ' [TMP]/aims5701-pf-inference/particle_filter/inference.py && git status --porcelain=v1`
> - Ran `sed -n '150,240p' [TMP]/aims5701-pf-emissions/particle_filter/emission_diagnostics.py && rg -n '^def protect|^def save' telemetry_sufficiency/{custody,archive}.py`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `cat [HOME]/.agents/skills/pr/SKILL.md && git log --all --oneline -9 && git status --short && ls -lah [TMP]/aims5701-pf-sequential-12 && rg -n 'strict|style|format|ruff' CODE_STYLE.md | tail -12 && rg -n 'def test_' feasibility_pilot/tests | wc -l`
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `rg -n 'protected|PROTECTED|results/v1|historical|V1|verify_inputs' telemetry_sufficiency/tests/test*.py | head -170 && rg -n 'protected|telemetry_sufficiency' simulator/tests feasibility_pilot/tests evidence_migration/tests | head -60 && rg -n '^def |json|protected' telemetry_sufficiency/archive.py | head -100 && ls -l [TMP]/aims5701-pf-*12 | head -20`
> - Ran `git log -1 --oneline && ls [TMP]/aims5701-pf-sequential-12 && ls [TMP]/aims5701-pf-emissions/particle_filter && cat [HOME]/.agents/skills/tdd/tests.md | head -22 && rg -n 'def protect_destination' -A9 telemetry_sufficiency/archive.py`
>
> </details>
>
> <details><summary>Explored 2 searches, 3 lists</summary>
>
> - Listed files in `aims5701-pf-sequential-12`
> - Listed files in `aims5701-pf-teacher-12`
> - Listed files in `particle_filter`
> - Searched for `def _fit_pending` in `emissions.py`
> - Searched for `class _Design|class _Ordinal|class Emission` in `emissions.py`
>
> </details>
>
> <details><summary>Explored 3 files, ran a command</summary>
>
> - Ran `cat >> particle_filter/development.py <<'PY'
>
>
> def study_source_digest():
>     from hashlib import sha256
>     source = Path(__file__).parent
>     combined = sha256()
>     for path in sorted(source.glob("*.py")):
>         combined.update(path.name.encode() + b"\0" + sha256(path.read_bytes()).digest())
>     return combined.hexdigest()
> PY
> git status --short --branch
> ls -l [TMP]/aims5701-pf-sequential-12`
>
> <details><summary>Explored 3 files</summary>
>
> - Read `[TMP]/aims5701-pf-emissions/particle_filter/teacher_validation.py`
> - Read `[TMP]/aims5701-pf-physical/particle_filter/phase_challenge.py`
> - Read `[TMP]/aims5701-pf-inference/particle_filter/inference.py`
>
> </details>
>
> </details>
>
> The filter and forecast fixtures now cover delayed observations, paired outcomes and the exact write deadline. Frozen-model replay also matched the window counts from development cuts in all four publisher phases. I’ll use the PR skill to open the draft while the held-out calibration checks run.
>
> <details><summary>Ran 6 commands</summary>
>
> - Ran ````cat > [TMP]/aims5701-pf-implementation-pr.md <<'EOF'
> ## Summary
>
> Closes #12 when the authorised implementation and development validation work is complete.
>
> ```text
> delivered outbox history → weighted regime and unfinished DB work
>                          → matched hold/promote action risks and signed increment
> development-only replay → calibration checks, numerical stability and measured runtime
> ```
>
> ## Evidence
>
> The 1,200 development replays reproduced all 14,400 frozen outbox readings and the cut-time unfinished DB work. Development fold checks and independent code review are in progress. The 300-root protected evaluation requires separate owner approval.
>
> ## Code Quality Review
>
> Pending the integrated diff review and final test run.
>
> ## Merge Danger
>
> **Door** · Two-way
>
> **Blast radius** · Research pipeline
> EOF
> git push -u origin codex/particle-filter-implementation````
> - Ran `gh pr create --repo alistairkung/particle-filter-deployment-gate --base main --head codex/particle-filter-implementation --title 'Implement and validate outbox particle-filter forecasts on development roots' --draft --body-file [TMP]/aims5701-pf-implementation-pr.md`
> - Ran `command -v ruff && git status --short --branch && ls [TMP]/aims5701-pf-*12/ && ls [TMP]/aims5701-pf-emissions/particle_filter/tests && rg -n 'lock|fold' [TMP]/aims5701-pf-inference/particle_filter/*converg* | head -40
> ls -la particle_filter && ls -la feasibility_pilot/.venv/bin/ruff`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json
> for p in sorted(Path('[TMP]/aims5701-pf-teacher-12').glob('fold*.json')):
>     d=json.loads(p.read_text())
>     # print the main metrics for interpreting the scientific gate
>     print(p.name,[(k,round(s['backlog_tail']['observed']-s['backlog_tail']['predicted'],3), round(s['pending_pit_lag1']['observed'],3)) for k,s in d['diagnostics'].items()])
> PY
> rg -n 'def test_' telemetry_sufficiency/tests/test_custody.py | head -15 && sed -n '1,75p' telemetry_sufficiency/tests/test_custody.py && ruff check particle_filter/sequential_validation.py particle_filter/development.py particle_filter/budgets.py particle_filter/analysis.py`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json,collections
> files=sorted(Path('[TMP]/aims5701-pf-teacher-12').glob('fold*.json'))
> hits=collections.defaultdict(list)
> for p in files:
>     for reg,metrics in json.loads(p.read_text())['diagnostics'].items():
>         for k,s in metrics.items():
>             err=s['observed']-s['predicted']
>             ci=s['error_ci95']
>             if ci and ci[0]*ci[1]>0 and (abs(err)>.05 or 'lag1' in k):
>                 hits[reg,k].append((p.stem,round(err,3),s['observations']))
> for k,v in sorted(hits.items()):
>     if len(v)>1: print(k,v)
> PY`
> - Ran `ruff check --fix particle_filter/sequential_validation.py && ruff format particle_filter/{analysis,budgets,development,sequential_validation}.py particle_filter/tests/test_{analysis,budgets,development}.py
> sed -n '1,100p' [TMP]/aims5701-pf-emissions/particle_filter/teacher_validation.py
> git diff --stat && ls [TMP]/aims5701-pf-sequential-12`
>
> </details>
>
> Development checks have flagged a scientific issue. Even when the likelihood receives the true development state, it repeatedly misestimates publication-delay bands under slow publishing, and successive mark-count residuals are correlated. I’m checking the final fits and whether the same errors appear during filtering. The method lock remains open.
>
> <details><summary>Ran a command</summary>
>
> - Ran `rg -n 'scoped|protected' feasibility_pilot/tests/test_storage.py && cat [TMP]/aims5701-pf-inference/particle_filter/convergence.py | head -70 && git log -1 --oneline && rg --files -g 'AGENTS.md' && ls -l [TMP]/aims5701-pf-sequential-12`
>
> </details>
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran `cat > particle_filter/validation_report.py <<'PY'
> """Summarise held-out development evidence before the method lock."""
>
> import argparse
> import json
> from pathlib import Path
>
> from telemetry_sufficiency.custody import file_hash, save
>
> from .development import study_source_digest
>
>
> def _diagnostic_plot(folds, dest):
>     import matplotlib
>     matplotlib.use("Agg")
>     import matplotlib.pyplot as plt
>
>     fig, axes = plt.subplots(2, 3, figsize=(11, 6), layout="constrained")
>     metrics = ("mark_tail", "backlog_tail", "empty", "mark_pit_lag1", "pending_pit_lag1")
>     for j, regime in enumerate("ABC"):
>         for i, metric in enumerate(metrics):
>             ax = axes[int(i >= 3), j]
>             for fold, report in enumerate(folds):
>                 check = report["diagnostics"][regime][metric]
>                 centre = check["observed"] - check["predicted"]
>                 x = i % 3 + (fold-2)*.095
>                 ax.plot(x, centre, ".", color=f"C{fold}")
>                 if bounds := check["error_ci95"]:
>                     ax.vlines(x, *bounds, color=f"C{fold}", lw=1)
>         for row, labels in enumerate((("Marks tail", "Backlog tail", "Empty"), ("Marks", "Pending"))):
>             ax = axes[row, j]
>             ax.set_xticks(range(len(labels)), labels, fontsize=9)
>             ax.axhline(0, color="0.4", lw=.7)
>             if row == 0:
>                 ax.set_title(f"Regime {regime}")
>         axes[0, 0].set_ylabel("Observed − predicted fraction")
>         axes[1, 0].set_ylabel("Lag-one centred residual product")
>     fig.suptitle("Held-out development diagnostics by fold (whole-root 95% intervals)")
>     fig.savefig(dest, dpi=160)
>     plt.close(fig)
>
>
> def summarise(teacher, sequential, phase, output):
>     teacher_summary = json.loads((teacher/"summary.json").read_text())
>     sequence = json.loads((sequential/"sequential.json").read_text())
>     phase_report = json.loads(phase.read_text())
>     if teacher_summary["roots"] != 1200 or teacher_summary["intervals"] != 14400:
>         raise ValueError("incomplete teacher-forced evidence")
>     if phase_report["development_roots"] != 1200 or sequence["roots"] != 36:
>         raise ValueError("incomplete phase or sequential evidence")
>     output.mkdir(parents=True, exist_ok=False)
>     paths = dict(teacher=teacher/"summary.json", sequential=sequential/"sequential.json", phase=phase)
>     for fold in range(5):
>         a, b = teacher/f"fold-{fold}.json", sequential/f"fold-{fold}.json"
>         if json.loads(a.read_text())["training_digest"] != json.loads(b.read_text())["training_digest"]:
>             raise ValueError("held-out teacher and sequential fits have different training roots")
>         paths[f"teacher_fold_{fold}"], paths[f"sequential_fold_{fold}"] = a, b
>     for name, directory in (("teacher", teacher), ("sequential", sequential)):
>         folds = [json.loads((directory/f"fold-{i}.json").read_text()) for i in range(5)]
>         _diagnostic_plot(folds, output/f"{name}.png")
>     flags = teacher_summary["repeatable_discrepancies"]
>     status = "requires-review"
>     if flags or sequence["flags"]:
>         status = "investigate"
>     result = dict(status=status, source_digest=study_source_digest(),
>                   evidence_digests={k:file_hash(p) for k,p in paths.items()},
>                   teacher_flags=flags, sequential_flags=sequence["flags"],
>                   development_roots=teacher_summary["roots"], panel_roots=sequence["roots"])
>     save(output/"validation.json", result)
>     return result
>
>
> if __name__ == "__main__":
>     parser = argparse.ArgumentParser(description=__doc__)
>     for name in ("teacher", "sequential", "phase", "output"):
>         parser.add_argument(name, type=Path)
>     args = parser.parse_args()
>     print(json.dumps(summarise(args.teacher, args.sequential, args.phase, args.output), indent=2))
> PY
> ruff format particle_filter/validation_report.py && ruff check particle_filter/validation_report.py
> git status --short`
> - Ran `ls -l [TMP]/aims5701-pf-sequential-12 [TMP]/aims5701-pf-teacher-12/final && git status --short && git branch -vv | rg 'pf-emissions|pf-physical|pf-inference|particle-filter-implementation'`
> - Ran `rg -n 'trace=|regime_counts|Update\(' particle_filter/{sequential_validation,inference}.py && sed -n '200,228p' particle_filter/inference.py && ls -lah [TMP]/aims5701-pf-emissions/particle_filter/tests`
>
> </details>
>
> One further implementation-quality requirement for the current ticket: **keep the repository structure exceptionally clear and easy for a human researcher to navigate.**
>
>
>
> This project is part of my MSc learning, so I need to understand the code myself, not simply run agent-generated software.
>
>
>
> Please ensure:
>
> 1. Clear separation between the frozen physical simulator, approximate hidden-state model, particle-filter algorithm, forecasting, evaluation, configurations and generated evidence.
> 2. Small, cohesive modules with descriptive names. Avoid giant orchestration files and unnecessary abstraction layers.
> 3. A discoverable entry point for running the main experiment and individual ablations.
> 4. A concise `particle_filter/README.md` explaining the directory structure, main execution flow and reproduction commands.
> 5. Validated, named configuration files for the full model and approved experimental variants.
> 6. Generated evidence and plots kept separate from implementation source.
> 7. Tests organised around the same conceptual components as the implementation.
> 8. No duplicated algorithm implementations for ablations.
> 9. No unnecessary frameworks, plugin architectures, generic factories or excessive indirection.
> 10. Follow the repository's existing `CODE_STYLE.md` and conventions rather than imposing a new architecture.
>
> Please provide a short **code navigation guide** in the final handover showing which files I should read, in order, to understand how an outbox observation becomes a particle posterior and then a deployment-risk forecast.
>
>
>
> Treat code readability and researcher comprehension as acceptance criteria, alongside scientific correctness and reproducibility.
>
>
>
> This is not a scope expansion or request to rewrite the existing simulator. Continue the current implementation ticket.
>
> <details><summary>Ran a command</summary>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/sequential_validation.py')
> s=p.read_text().replace('trace=[asdict(step) for step in posterior.steps]', 'trace=[asdict(step) | {"regime_counts": list(map(int, step.regime_counts))}\n               for step in posterior.steps]')
> p.write_text(s)
> PY
> rg -n 'smoothing|mix' [TMP]/aims5701-pf-emissions/particle_filter/emissions.py | head -18
> ls -lah [TMP]/aims5701-pf-teacher-12/final | head
> feasibility_pilot/.venv/bin/python -m pytest -q feasibility_pilot/tests simulator/tests telemetry_sufficiency/tests`
>
> </details>
>
> I’ll make the observation-to-posterior-to-forecast path the reading order in the README. The full model and its three approved variants will have named configurations and share one forecast implementation. I’ll include the navigation guide and reproduction commands in the review criteria for PR #14.
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `cat > particle_filter/tests/test_config.py <<'PY'
> import pytest
>
> from particle_filter.config import load_variant, read_variant
>
>
> @pytest.mark.parametrize("name,half_life,ablate", [
>     ("full", 120, False), ("regime-conditional-work", 120, True),
>     ("half-life-60", 60, False), ("half-life-240", 240, False),
> ])
> def test_reviewed_variants_select_only_the_declared_difference(name, half_life, ablate):
>     variant = load_variant(name)
>     assert (variant.half_life, variant.replace_cut_work) == (half_life, ablate)
>
>
> def test_reject_a_modified_primary_half_life(tmp_path):
>     candidate = tmp_path / "full.toml"
>     candidate.write_text('name = "full"\nhalf_life_seconds = 30\ncut_work = "posterior"\n')
>     with pytest.raises(ValueError, match="reviewed"):
>         read_variant(candidate)
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_config.py`
> - Ran `mkdir -p particle_filter/configs
> python3 - <<'PY'
> from pathlib import Path
> for name,half,source in [('full',120,'posterior'),('regime-conditional-work',120,'development-given-regime'),('half-life-60',60,'posterior'),('half-life-240',240,'posterior')]:
>     Path('particle_filter/configs', name+'.toml').write_text(f'name = "{name}"\nhalf_life_seconds = {half}\ncut_work = "{source}"\n')
> PY
> cat > particle_filter/config.py <<'PY'
> """Named, reviewed experimental variants of the same forecast pipeline."""
>
> from dataclasses import dataclass
> from pathlib import Path
> import tomllib
>
> CONFIGS = Path(__file__).with_name("configs")
> REVIEWED = {
>     "full": (120, "posterior"),
>     "regime-conditional-work": (120, "development-given-regime"),
>     "half-life-60": (60, "posterior"),
>     "half-life-240": (240, "posterior"),
> }
>
>
> @dataclass(frozen=True)
> class Variant:
>     name: str
>     half_life: int
>     replace_cut_work: bool
>
>
> def read_variant(path):
>     with path.open("rb") as stream:
>         settings = tomllib.load(stream)
>     if set(settings) != {"name", "half_life_seconds", "cut_work"}:
>         raise ValueError("variant must name its reviewed half-life and cut-work source")
>     name, half, source = settings["name"], settings["half_life_seconds"], settings["cut_work"]
>     if type(name) is not str or type(half) is not int or REVIEWED.get(name) != (half, source):
>         raise ValueError("configuration differs from the reviewed experimental variant")
>     return Variant(name, half, source == "development-given-regime")
>
>
> def load_variant(name):
>     if name not in REVIEWED:
>         raise ValueError(f"unknown experimental variant: {name}")
>     result = read_variant(CONFIGS / f"{name}.toml")
>     if result.name != name:
>         raise ValueError("configuration filename and variant disagree")
>     return result
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_config.py
> rg -n 'except Exception|try:|fit,|subparser|seed' [TMP]/aims5701-pf-inference/particle_filter/convergence.py | tail -35
> ls [TMP]/aims5701-pf-sequential-12`
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `git status --short && git log -1 codex/pf-inference --oneline && ls [TMP]/aims5701-pf-sequential-12 && ls [TMP]/aims5701-pf-teacher-12/final | head && rg -n 'source_digest|validation_sha256|diagnostics-only' [TMP]/aims5701-pf-inference/particle_filter/convergence.py`
> - Ran `cat > particle_filter/experiment.py <<'PY'
> """Compare the approved forecast variants on the held-out development panel."""
>
> from dataclasses import asdict
> from pathlib import Path
>
> import numpy as np
>
> from telemetry_sufficiency.custody import save
> from telemetry_sufficiency.parquet_evidence import read_fit
>
> from .config import load_variant
> from .development import DEVELOPMENT, development_inventory, fit_fold, replay_root
> from .forecast import forecast
> from .inference import infer
>
>
> def predict_variants(history, fit, variants, *, particles, pairs, seed):
>     """The same posterior feeds full and ablated forecasts at a given half-life."""
>     posteriors = {}
>     results = {}
>     for variant in variants:
>         if variant.half_life not in posteriors:
>             posteriors[variant.half_life] = infer(
>                 history, fit.closure, fit.likelihood, particles=particles,
>                 half_life=variant.half_life, seed=seed)
>         posterior = posteriors[variant.half_life]
>         risk = forecast(posterior, fit.closure, pairs=pairs, seed=seed,
>                         work_by_regime=fit.cut_work_ns if variant.replace_cut_work else None)
>         results[variant.name] = dict(cells=asdict(risk), hold=risk.hold, promote=risk.promote,
>                                      increment=risk.delta, mean_work_s=posterior.mean_work_s,
>                                      regime_probabilities=posterior.regime_probabilities)
>     return results
>
>
> def run_experiment(output, names, *, particles, pairs, seed):
>     """Fit on four folds, predict the held-out fold, then join development outcomes."""
>     from .analysis import score_roots
>     from telemetry_sufficiency.parquet_evidence import histories
>
>     output = Path(output)
>     variants = [load_variant(name) for name in names]
>     if not variants or len(set(names)) != len(names) or min(particles, pairs) <= 0:
>         raise ValueError("choose distinct variants and positive numerical budgets")
>     output.mkdir(parents=True, exist_ok=False)
>     roots = development_inventory()
>     replays = {r.key: replay_root(r) for r in roots}
>     panel = [r for r in roots if r.panel]
>     seeds = np.random.default_rng(seed).bit_generator.random_raw(len(panel)).tolist()
>     seeds = dict(zip((r.key for r in panel), seeds, strict=True))
>     direct = {r["key"]: r["predictions"] for r in read_fit(DEVELOPMENT)["oof"]}
>     scored = []
>     for fold in range(5):
>         training = [r for r in roots if r.fold != fold]
>         fit = fit_fold(training, replays)
>         predictions = []
>         for root in panel:
>             if root.fold != fold:
>                 continue
>             history = [i.reading for i in replays[root.key]]
>             estimates = predict_variants(history, fit, variants, particles=particles, pairs=pairs, seed=seeds[root.key])
>             predictions.append(dict(key=root.key, variants=estimates))
>             if "full" in estimates and "regime-conditional-work" in estimates:
>                 predictions_for_score = {m: direct[root.key][m] for m in ("prior", "age", "current", "history")}
>                 predictions_for_score.update(full=estimates["full"], ablated=estimates["regime-conditional-work"])
>                 scored.append(dict(key=root.key, regime=replays[root.key][-1].regime,
>                                    pending=history[-1].pending_count, hold=root.hold,
>                                    promote=root.promote, predictions=predictions_for_score))
>         save(output / f"fold-{fold}.json", dict(training_digest=fit.training_digest, predictions=predictions))
>     report = dict(partition="development", roots=len(panel), variants=names, seed=seed,
>                   particles=particles, forecast_pairs=pairs)
>     if scored:
>         counts = [r["history"][-1]["pending_count"] for r in histories(DEVELOPMENT, [{"key": x.key} for x in roots])]
>         report["comparison"] = score_roots(scored, backlog_median=float(np.median(counts)), seed=seed)
>     save(output / "experiment.json", report)
> PY
> cat > particle_filter/__main__.py <<'PY'
> """Run the AIMS5701 development experiment from the repository root."""
>
> import argparse
> from pathlib import Path
>
> from .config import REVIEWED
>
>
> def main():
>     parser = argparse.ArgumentParser(description=__doc__)
>     parser.add_argument("output", type=Path, help="new directory for development evidence")
>     parser.add_argument("--variant", action="append", choices=REVIEWED,
>                         help="repeat to compare variants (default: all four)")
>     parser.add_argument("--particles", type=int, required=True, help="development particle count")
>     parser.add_argument("--pairs", type=int, required=True, help="matched forecast pairs per posterior")
>     parser.add_argument("--seed", type=int, default=570112)
>     args = parser.parse_args()
>     from .experiment import run_experiment
>     run_experiment(args.output, args.variant or list(REVIEWED), particles=args.particles,
>                    pairs=args.pairs, seed=args.seed)
>
>
> if __name__ == "__main__":
>     main()
> PY
> ruff format particle_filter/{__main__,experiment,config,sequential_validation}.py particle_filter/tests/test_config.py
> ruff check particle_filter/{__main__,experiment,config,sequential_validation}.py
> git status --short && ls [TMP]/aims5701-pf-sequential-12`
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `python3 - <<'PY'
> import json,subprocess,tempfile
> issue=json.loads(subprocess.check_output(['gh','issue','view','12','--json','body']))['body']
> marker='## Out of Scope'
> note='''### Researcher navigation and readability
>
> Acceptance includes a researcher walkthrough from one delivered observation to a posterior and both action risks. Keep the frozen simulator, approximate model, filtering, forecasts, evaluation, named variant configurations, tests and generated evidence easy to locate. Provide a short study README with the reading order and runnable commands for the main experiment and each approved variant. Validate configurations and reuse the same filtering and forecasting code for the queue-state ablation. Review the complete implementation against the repository's code style.
>
> '''
> assert marker in issue and '### Researcher navigation' not in issue
> with tempfile.NamedTemporaryFile(mode='w') as f:
>     f.write(issue.replace(marker,note+marker))
>     f.flush()
>     subprocess.run(['gh','issue','edit','12','--body-file',f.name],check=True)
> PY
> ls [TMP]/aims5701-pf-sequential-12
> git log -1 --oneline
> rg -n 'Implementation|Particle filtering' README.md | head -3`
> - Ran `rg -n 'from .inference import' particle_filter/sequential_validation.py && ls -l [TMP]/aims5701-pf-sequential-12 && rg -n 'phase_challenge|plot' [TMP]/aims5701-pf-physical/particle_filter/phase_challenge.py | head -15 && git branch -vv | rg 'pf-inference|particle-filter-implementation'
> ls [TMP]/aims5701-pf-physical/particle_filter/results/development
> wc -l particle_filter/*.py`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git add -- particle_filter/__main__.py particle_filter/analysis.py particle_filter/budgets.py particle_filter/config.py particle_filter/configs particle_filter/development.py particle_filter/experiment.py particle_filter/sequential_validation.py particle_filter/validation_report.py particle_filter/tests/test_analysis.py particle_filter/tests/test_config.py && git diff --cached --check && git commit -m 'Run named development variants and assess their held-out forecasts (#12)'`
>
> </details>
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran `PYTHONPATH="$PWD:$PWD/feasibility_pilot" MPLCONFIGDIR=[TMP]/aims5701-pf-review-mpl feasibility_pilot/.venv/bin/python -m pytest -q feasibility_pilot/tests simulator/tests telemetry_sufficiency/tests particle_filter/tests`
> - Ran `cat > particle_filter/sequential_validation.py <<'PY'
> """Held-out development validation at the public forecast boundary."""
>
> import argparse
> from concurrent.futures import ProcessPoolExecutor
> from dataclasses import asdict, replace
> import json
> from pathlib import Path
> import platform
> from time import perf_counter
>
> import numpy as np
>
> from simulator.config import SECOND
> from simulator.observations import INTERVAL
> from telemetry_sufficiency.custody import file_hash, save
> from telemetry_sufficiency.parquet_evidence import read_fit
>
> from .analysis import score_roots
> from .development import DEVELOPMENT, development_inventory, fit_fold, replay_root
> from .emission_diagnostics import diagnostic_rows, fold_diagnostics, repeatable_discrepancies
> from .inference import forecast, infer
>
> # Declared diagnostic settings. Convergence and method lock are separate stages.
> PARTICLES = 128
> PAIRS = 64
> SEED = 570112
> # Perturb the same scheduled reading for each diagnostic copy.
> PERTURBED_INTERVAL = 6
>
>
> def _diagnose_history(root, intervals, fit, seed):
>     records = []
>     history = [i.reading for i in intervals]
>     by_end = {i.reading.interval_end_ns: i for i in intervals}
>     diagnostic_rng = np.random.default_rng([SEED, seed, 1])
>
>     def observe(end, contexts, weights, marks, work_s):
>         truth = by_end[end]
>         statistics = diagnostic_rows(fit.likelihood, contexts, truth.reading, weights,
>                                      fit.thresholds[truth.regime], diagnostic_rng)
>         records.append((root.key, truth.regime, end - INTERVAL, statistics))
>
>     start = perf_counter()
>     posterior = infer(history, fit.closure, fit.likelihood, particles=PARTICLES,
>                       seed=seed, on_prediction=observe)
>     filtering_s = perf_counter() - start
>     # Distinct filter/forecast streams; identical forecast seeds for full and ablated work.
>     forecast_seed = int(np.random.default_rng([seed, SEED, 2]).bit_generator.random_raw())
>     start = perf_counter()
>     predictions = {
>         name: forecast(posterior, fit.closure, pairs=PAIRS, seed=forecast_seed, work_by_regime=law)
>         for name, law in (("full", None), ("ablated", fit.cut_work_ns))
>     }
>     time_s = perf_counter() - start
>     cells = {name: asdict(prediction) for name, prediction in predictions.items()}
>     risks = {name: dict(hold=p.hold, promote=p.promote) for name, p in predictions.items()}
>     result = dict(key=root.key, regime=intervals[-1].regime, hold=root.hold, promote=root.promote,
>                   pending=history[-1].pending_count, work_s=root.cut_work_s, predictions=risks,
>                   paired_cells=cells, posterior_regime=posterior.regime_probabilities,
>                   posterior_work_s=posterior.mean_work_s, truth_regime=intervals[-1].regime,
>                   conditional_mean_work_s=float(np.mean(fit.cut_work_ns[intervals[-1].regime])) / SECOND,
>                   trace=[asdict(step) for step in posterior.steps],
>                   filtering_s=filtering_s, forecast_s=time_s)
>     return records, result
>
>
> def _delivery_checks(intervals, fit, seed):
>     history = [i.reading for i in intervals]
>     r = PERTURBED_INTERVAL - 1
>     delayed = history.copy()
>     delayed[r] = replace(history[r], available_at_ns=history[r].available_at_ns + INTERVAL)
>     copies = dict(missing_first=history[1:], deleted=history[:r] + history[r+1:], delayed=delayed)
>     result = {}
>     for kind, readings in copies.items():
>         post = infer(readings, fit.closure, fit.likelihood, particles=PARTICLES, seed=seed)
>         result[kind] = dict(mean_work_s=post.mean_work_s, regime=post.regime_probabilities,
>                             surviving_ancestors=post.steps[-1].unique_ancestors)
>     return result
>
>
> def _validate_fold(fold, output):
>     roots = development_inventory()
>     rng = np.random.default_rng([SEED, 0])
>     seeds = {r.key: int(rng.bit_generator.random_raw()) for r in roots}
>     training = [r for r in roots if r.fold != fold]
>     held = [r for r in roots if r.fold == fold and r.panel]
>     fit = fit_fold(training, {r.key: replay_root(r) for r in training})
>     records, results, delivery = [], [], {}
>     # Retrieve existing out-of-fold direct predictions, keyed only on the evaluator side.
>     frozen = read_fit(DEVELOPMENT)
>     direct = {r["key"]: r["predictions"] for r in frozen["oof"]}
>     for root in held:
>         intervals = replay_root(root)
>         observations, result = _diagnose_history(root, intervals, fit, seeds[root.key])
>         for name in ("history", "prior", "current", "age"):
>             result["predictions"][name] = {a: direct[root.key][name][a] for a in ("hold", "promote")}
>         records.extend(observations)
>         results.append(result)
>         if root.condition not in delivery:
>             delivery[root.condition] = _delivery_checks(intervals, fit, seeds[root.key])
>     report = dict(training_digest=fit.training_digest, held_out=[r.key for r in held],
>                   diagnostics=fold_diagnostics(records, seed=SEED+fold), roots=results,
>                   delivery_checks=delivery)
>     save(output / f"fold-{fold}.json", report)
>     return report
>
>
> def _state_diagnostics(rows):
>     results = {}
>     for regime in ("all", "A", "B", "C"):
>         group = [r for r in rows if regime == "all" or r["regime"] == regime]
>         truth = np.asarray([r["work_s"] for r in group])
>         probs = np.asarray([r["posterior_regime"] for r in group])
>         target = np.asarray([[r["regime"] == z for z in "ABC"] for r in group])
>         results[regime] = dict(
>             regime_brier=float(np.mean(np.sum((probs - target)**2, axis=1))),
>             work_rmse_s=float(np.sqrt(np.mean((truth - [r["posterior_work_s"] for r in group])**2))),
>             regime_mean_work_rmse_s=float(np.sqrt(np.mean((truth - [r["conditional_mean_work_s"] for r in group])**2))),
>         )
>     nominal = [r for r in rows if r["regime"] in "AB"]
>     results["nominal_discrimination"] = {
>         z: [sum(r["regime"] == z and int(np.argmax(r["posterior_regime"][:2])) == i for r in nominal)
>             for i in range(2)] for z in "AB"}
>     return results
>
>
> def run(output, workers):
>     output = Path(output)
>     output.mkdir(exist_ok=False, parents=True)
>     start = perf_counter()
>     try:
>         with ProcessPoolExecutor(workers) as pool:
>             folds = list(pool.map(_validate_fold, range(5), [output]*5))
>         rows = [r for fold in folds for r in fold["roots"]]
>         flags = repeatable_discrepancies([f["diagnostics"] for f in folds])
>         # Each OOF root is scored against exactly its own held-out action outcomes.
>         all_roots = development_inventory()
>         from telemetry_sufficiency.parquet_evidence import histories
>         counts = [r["history"][-1]["pending_count"] for r in histories(DEVELOPMENT, [asdict(r) for r in all_roots])]
>         report = dict(status="requires-review", particles=PARTICLES, forecast_pairs=PAIRS, roots=len(rows),
>                       flags=flags, state=_state_diagnostics(rows),
>                       actions=score_roots(rows, backlog_median=float(np.median(counts)), seed=SEED),
>                       hardware=platform.machine(), workers=workers, elapsed_s=perf_counter()-start,
>                       fold_evidence={str(i): file_hash(output/f"fold-{i}.json") for i in range(5)})
>         save(output / "sequential.json", report)
>     except Exception as exc:
>         save(output / "failure.json", dict(status="failed", error=str(exc), elapsed_s=perf_counter()-start))
>         raise
>
>
> if __name__ == "__main__":
>     parser = argparse.ArgumentParser(description=__doc__)
>     parser.add_argument("output", type=Path)
>     parser.add_argument("--workers", type=int, default=4)
>     args = parser.parse_args()
>     run(args.output, args.workers)
> PY
> PYTHONPATH="$PWD:[TMP]/aims5701-pf-emissions:[TMP]/aims5701-pf-inference:[TMP]/aims5701-pf-physical" VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python -m particle_filter.sequential_validation [TMP]/aims5701-pf-sequential-12`
> - Ran `du -sh [TMP]/aims5701-pf-*12/* 2>/dev/null | tail -22 && git status --short --branch && rg -n '^def _|^def [^_]' particle_filter/convergence.py && rg -n '^def |^class ' particle_filter/emissions.py && cat [TMP]/aims5701-pf-physical/particle_filter/results/development/phase_challenge.md`
>
> </details>
>
> <details><summary>Explored a file, 3 searches</summary>
>
> - Read `[TMP]/aims5701-pf-sequential-12/failure.json`
> - Searched for `def _delay` in `emissions.py`
> - Searched for `def _restore` in `physical.py`
> - Searched for `^class |^def ` in `forecast.py`
>
> </details>
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran ````cat > particle_filter/README.md <<'MD'
> # Outbox particle-filter study
>
> At the 60-second decision cut, this study estimates the chance of a write-SLO breach if Java traffic stays at 25% or increases to 60%. The forecast reports both probabilities and their signed difference, promote minus hold. Implementation and development validation are authorised. Generating or accessing the 300 protected roots requires successful development validation, locked methods, verified runtime and separate owner approval.
>
> ## Follow one observation
>
> 1. **Read the outbox.** A five-second reading carries a measurement interval and a delivery time. The controller can use it from delivery onwards. An empty outbox has oldest age zero. When no publication marks completed, median completed delay is undefined. [Frozen public reading contract](../simulator/observations.py)
> 2. **Propose the next hidden state.** Each particle has an operating regime and an amount of unfinished DB work. The approximate model reconstructs anonymous obligations, then uses the frozen FIFO event rules to advance a hypothetical queue. The actual simulator queue stays with the evaluator. [Approximate physical model](physical.py) · [Frozen simulator](../simulator/README.md)
> 3. **Score the reading.** The likelihood first scores completed marks, then pending count given marks, then age and completed delay given the counts. Inference uses the particle’s proposed boundary states. [Joint observation likelihood](emissions.py)
> 4. **Update the posterior.** The bootstrap filter adjusts the particle weights in log space, checks effective sample size and resamples when necessary. Late readings are scored against the transitions that originally produced their measurement intervals. [Particle filter](inference.py)
> 5. **Forecast both actions.** Each weighted draw supplies one regime and queue workload. One reconstructed starting state and one set of fresh arrival and demand draws feed both action branches. The regime persists for 120 seconds while the queue and publisher keep moving. The four paired breach counts yield hold risk, promote risk and incremental promotion risk. [Matched forecasts](forecast.py)
> 6. **Compare with temporal history.** The primary paired score subtracts full-PF squared error from the locked temporal-history predictor’s squared error on the signed outcome. A positive gain favours the complete PF pipeline. The queue-state ablation measures the contribution of the history-specific work estimate. [Experiment](experiment.py) · [Paired scoring](evaluation.py)
>
> ## Run the development experiment
>
> Run from the **repository root** with the existing study environment. Choose a fresh output directory for each run. Particle and forecast-pair counts below are development settings. The convergence study determines whether a budget can be locked.
>
> ```sh
> PYTHON=feasibility_pilot/.venv/bin/python
> "$PYTHON" -m particle_filter --help
> "$PYTHON" -m particle_filter [TMP]/pf-all --particles 128 --pairs 64
> "$PYTHON" -m particle_filter [TMP]/pf-work-ablation --variant regime-conditional-work --particles 128 --pairs 64
> ```
>
> The default run fits on four development folds and forecasts the preselected panel roots in the fifth, repeating for all five folds. Each fold output contains the paired outcomes counted by the forecaster and the predicted risks. The combined run also scores the full and ablated forecasts against the four existing direct predictors. Each independent development root supplies one matched pair of evaluator outcomes regardless of the number of forecast continuations.
>
> | Configuration | Pre-cut regime half-life | Decision-time work used by the shared forecaster |
> |---|---:|---|
> | [full](configs/full.toml) | 120 s | Joint posterior draw |
> | [regime-conditional-work](configs/regime-conditional-work.toml) | 120 s | Development cut-work draw given the same inferred regime |
> | [half-life-60](configs/half-life-60.toml) | 60 s | Joint posterior draw |
> | [half-life-240](configs/half-life-240.toml) | 240 s | Joint posterior draw |
>
> Use one or more `--variant` arguments to run a subset. Each file is checked against the reviewed configuration before the experiment begins. [Configuration checks](config.py)
>
> ## Reproduce the development checks
>
> The validation package owns interval-aligned development labels, fold assignments, empirical fit diagnostics and numerical convergence. Public filtering and forecasting consume only permitted observations, calibrated models and independent randomness.
>
> ```sh
> "$PYTHON" -m pytest -q particle_filter/tests
> "$PYTHON" -m doctest particle_filter/SCIENTIFIC_SPEC.md
> mkdir -p [TMP]/pf-validation
> "$PYTHON" -m particle_filter.validation.teacher_validation [TMP]/pf-validation/teacher --workers 4
> "$PYTHON" -m particle_filter.validation.sequential_validation [TMP]/pf-validation/sequential --workers 4
> "$PYTHON" -m particle_filter.validation.phase_challenge > [TMP]/pf-validation/phase.json
> "$PYTHON" -m particle_filter.validation.validation_report [TMP]/pf-validation/teacher [TMP]/pf-validation/sequential [TMP]/pf-validation/phase.json [TMP]/pf-validation/report
> "$PYTHON" -m particle_filter.validation.convergence --help
> ```
>
> Teacher-forced validation supplies the **true development boundary state** to the observation likelihood. Sequential validation tests the same likelihood with **inferred states**. Comparing their errors helps distinguish emission misspecification from particle approximation error. The phase challenge asks whether revealing publisher phase and the residual acknowledgement improves held-out physical predictions. These private development inputs end at the diagnostic boundary.
>
> The tests mirror the scientific components. Start with the public forecast and inference tests, then follow a failed assertion to the physical, emission, variant, budget or scoring fixture. Generated evidence and plots live separately from the implementation. [Tests](tests/) · [Development evidence](results/development/) · [Reviewed specification](SCIENTIFIC_SPEC.md) · [Methods and acceptance checks](METHODS_PLAN.md) · [Protected protocol](EVALUATION_PLAN.md)
> MD
> python3 - <<'PY'
> from pathlib import Path
> p=Path('README.md')
> s=p.read_text().replace('Compare the full PF forecast with the locked temporal-history predictor on signed incremental-risk MSE. [Scientific specification]', 'Compare the full PF forecast with the locked temporal-history predictor on signed incremental-risk MSE. [Study guide and run commands](particle_filter/README.md) · [Scientific specification]')
> p.write_text(s)
> PY
> git status --short````
> - Ran `ls -l [TMP]/aims5701-pf-state-doubling-20261125* [TMP]/aims5701-pf-sequential-final-12 [TMP]/aims5701-pf-variants-smoke-12 && git diff --check && git status --short
> head -40 [TMP]/aims5701-pf-emissions/particle_filter/emissions.py`
> - Ran `MPLCONFIGDIR=[TMP]/aims5701-pf-review-mpl feasibility_pilot/.venv/bin/python -m pytest -q simulator/tests telemetry_sufficiency/tests particle_filter/tests`
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `rg -n 'sys.path|pytest' feasibility_pilot/README.md | head -18 && rg -n 'weights|return' particle_filter/inference.py | head -30 && rg -n 'defer|stage|fail|output' particle_filter/__main__.py particle_filter/experiment.py
> head -c 400 [TMP]/aims5701-pf-state-doubling-20261125/convergence.json
> ls -l [TMP]/aims5701-pf-emissions/particle_filter/results/development 2>/dev/null || true`
> - Ran `MPLCONFIGDIR=[TMP]/aims5701-pf-review-mpl .venv/bin/python -m pytest -q tests`
>
> </details>
>
> <details><summary>Explored 2 searches, a list</summary>
>
> - Searched for `intervals.*report|compare|mse` in `experiment.py`
> - Listed files in `aims5701-pf-sequential-final-12`
> - Searched for `dynamo|comparisons|partition.*development` in `teacher_validation.py`
>
> </details>
>
> <details><summary>Explored 3 files, ran 3 commands</summary>
>
> <details><summary>Explored 3 files</summary>
>
> - Read `./particle_filter/analysis.py`
> - Read `./particle_filter/experiment.py`
> - Read `./particle_filter/sequential_validation.py`
>
> </details>
>
> - Ran `cat >> particle_filter/tests/test_analysis.py <<'PY'
>
>
> def test_full_only_run_keeps_primary_without_requesting_the_ablation():
>     rows = [dict(key=f"{z}{i}", regime=z, pending=1, backlog_median=i, hold=i, promote=1-i,
>                  predictions={name: dict(hold=0.25, promote=0.75)
>                               for name in ("full", "history", "half-life-60")})
>             for z in "ABC" for i in range(2)]
>     report = score_roots(rows, seed=1)
>     assert "primary" in report and "ablation" not in report
>     calibration = report["populations"]["all"]["models"]["half-life-60"]["calibration"]
>     assert sum(b["n"] for b in calibration["low"]["hold"]) == 3
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_analysis.py`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/analysis.py')
> s=p.read_text().replace('METHODS = ("full", "ablated", "history", "age", "current", "prior")','')
> s=s.replace('for method in METHODS:', 'for method in rows[0]["predictions"]:').replace(' <= backlog_median', ' <= r.get("backlog_median", backlog_median)').replace(' > backlog_median', ' > r.get("backlog_median", backlog_median)')
> s=s.replace('def score_roots(rows, *, backlog_median, seed):','def score_roots(rows, *, seed, backlog_median=None):')
> start=s.index('    return dict(\n        populations=populations,')
> s=s[:start]+'''    result = dict(populations=populations)
>     methods = rows[0]["predictions"].keys()
>     if any(r["predictions"].keys() != methods for r in rows):
>         raise ValueError("methods differ between scored roots")
>     for name, comparator in (("primary", "history"), ("ablation", "ablated")):
>         if {"full", comparator} <= methods:
>             result[name] = _paired_interval(groups, comparator, seed)
>     return result
> '''
> s=s.replace('    populations = {','    methods = rows[0]["predictions"].keys()\n    if any(r["predictions"].keys() != methods for r in rows):\n        raise ValueError("methods differ between scored roots")\n    populations = {',1)
> s=s.replace('    result = dict(populations=populations)\n    methods = rows[0]["predictions"].keys()\n    if any(r["predictions"].keys() != methods for r in rows):\n        raise ValueError("methods differ between scored roots")','    result = dict(populations=populations)')
> s=s.replace('        hold, promote =', '        hold, promote =')
> needle='    return dict(n=len(rows), models=models)'
> s=s.replace(needle,'''        if "regime_probabilities" in rows[0]["predictions"][method]:
>             estimated = np.asarray([r["predictions"][method]["regime_probabilities"] for r in rows])
>             labels = np.asarray([[r["regime"] == z for z in "ABC"] for r in rows])
>             error = [r["predictions"][method]["mean_work_s"] - r["work_s"] for r in rows]
>             models[method].update(regime_brier=float(np.mean(np.sum((estimated-labels)**2, axis=1))),
>                                   posterior_work_rmse_s=float(np.sqrt(np.mean(np.square(error)))))
> '''+needle)
> p.write_text(s)
> p=Path('particle_filter/development.py')
> s=p.read_text().replace('from simulator.config import SECOND','import numpy as np\n\nfrom simulator.config import SECOND').replace('    training_digest: str','    training_digest: str\n    backlog_median: float')
> s=s.replace('digest("\\n".join(sorted(r.key for r in training)).encode()),','digest("\\n".join(sorted(r.key for r in training)).encode()),\n        float(np.median([replays[r.key][-1].reading.pending_count for r in training])),')
> s+='''
>
> def development_seeds(roots, seed):
>     """Assign independent seeds to inventory slots before forecasts or scoring."""
>     random = np.random.default_rng([seed, 0])
>     return {r.key: int(random.bit_generator.random_raw()) for r in roots}
> '''
> p.write_text(s)
> p=Path('particle_filter/experiment.py')
> s=p.read_text().replace('import numpy as np','from telemetry_sufficiency.archive import protect_destination').replace('development_inventory, fit_fold','development_inventory, development_seeds, fit_fold')
> s=s.replace('    from telemetry_sufficiency.parquet_evidence import histories\n','')
> s=s.replace('    output.mkdir','    protect_destination(output)\n    output.mkdir')
> a=s.index('    seeds = np.random.')
> b=s.index('    direct = ',a)
> s=s[:a]+'    seeds = development_seeds(roots, seed)\n'+s[b:]
> a=s.index('            if "full" in estimates')
> b=s.index('        save(',a)
> s=s[:a]+'''            estimates_for_score = {("ablated" if name == "regime-conditional-work" else name): value
>                                    for name, value in estimates.items()}
>             scored.append(dict(key=root.key, regime=replays[root.key][-1].regime,
>                                work_s=root.cut_work_s, pending=history[-1].pending_count,
>                                backlog_median=fit.backlog_median, hold=root.hold, promote=root.promote,
>                                predictions={m: direct[root.key][m] for m in ("prior","age","current","history")}
>                                            | estimates_for_score))
> '''+s[b:]
> a=s.index('    if scored:')
> b=s.index('    save(output / "experiment.json"',a)
> s=s[:a]+'    report["comparison"] = score_roots(scored, seed=seed)\n'+s[b:]
> p.write_text(s)
> p=Path('particle_filter/sequential_validation.py')
> s=p.read_text().replace('development_inventory, fit_fold','development_inventory, development_seeds, fit_fold')
> a=s.index('    forecast_seed = int(')
> b=s.index('    start = perf_counter()',a)
> s=s[:a]+s[b:]
> s=s.replace('seed=forecast_seed,','seed=seed,').replace('        work_s=root.cut_work_s,','        work_s=root.cut_work_s,\n        backlog_median=fit.backlog_median,')
> a=s.index('    rng = np.random.default_rng([SEED, 0])'); b=s.index('    training =',a)
> s=s[:a]+'    seeds = development_seeds(roots, SEED)\n'+s[b:]
> a=s.index('        all_roots = development_inventory()');b=s.index('        report = dict(',a)
> s=s[:a]+s[b:]
> s=s.replace('rows, backlog_median=float(np.median(counts)), seed=SEED','rows, seed=SEED')
> p.write_text(s)
> PY
> rg -n 'development_seeds|training_digest|np.median' particle_filter/{sequential_validation,development,experiment}.py
> ruff format particle_filter/{development,analysis,experiment,sequential_validation}.py particle_filter/tests/test_analysis.py
> ruff check particle_filter/{development,analysis,experiment,sequential_validation}.py
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_analysis.py`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/experiment.py')
> s=p.read_text().replace('from telemetry_sufficiency.archive import protect_destination','from simulator.config import SECOND\nfrom statistics import fmean\n\nfrom telemetry_sufficiency.archive import protect_destination')
> s=s.replace('        results[variant.name] = dict(','        mean_work_s = posterior.mean_work_s\n        if variant.replace_cut_work:\n            mean_work_s = sum(p * fmean(fit.cut_work_ns[z]) / SECOND for z, p in\n                              zip("ABC", posterior.regime_probabilities, strict=True))\n        results[variant.name] = dict(').replace('mean_work_s=posterior.mean_work_s,','mean_work_s=mean_work_s,')
> p.write_text(s)
> PY
> ruff format particle_filter/experiment.py
> git add -- particle_filter/analysis.py particle_filter/development.py particle_filter/experiment.py particle_filter/sequential_validation.py particle_filter/tests/test_analysis.py README.md particle_filter/README.md && git diff --cached --check && git commit -m 'Document the study and score each requested development variant (#12)'`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git log --oneline -6 && ls -l [TMP]/aims5701-pf-state-doubling-20261125 [TMP]/aims5701-pf-sequential-final-12 [TMP]/aims5701-pf-variants-smoke-12 && rg -n 'genfrom|Protected|serialize' particle_filter/teacher_validation.py | head -8
> rg -n 'require|pytest|freeze' feasibility_pilot/README.md | head -20`
>
> </details>
>
> The phase diagnostic found no clear improvement from revealing publisher phase on the 13,967 intervals where both reconstructions had support. The likelihood check did uncover a concrete error: it assigned probability to some median publication delays that FIFO ordering makes impossible. That bound is now enforced. I’m rerunning the held-out checks before judging the remaining calibration errors.
>
> <details><summary>Ran a command</summary>
>
> - Ran `rg -n 'def _context_columns|prior_age.append|def _delay' -A32 particle_filter/emissions.py | head -80
> rg -n 'def _run_panel|max_hours|state_check' particle_filter/convergence.py
> git diff --numstat main...HEAD | sort -rn | head -15
> cat [TMP]/aims5701-pf-state-doubling-20261125/convergence.json | cut -c1-500`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `rg -n 'def test' particle_filter/tests/test_{inference,physical,emissions}.py && ls -l [TMP]/aims5701-pf-sequential-final-12/ && ls -1 [TMP]/aims5701-pf-teacher-12/corrected/ | head -20 && git worktree list`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `cat [TMP]/aims5701-pf-teacher-12/corrected/summary.json | head -100 && du -sh [TMP]/aims5701-pf-sequential-final-12 && gh pr view 14 --json isDraft,headRefOid`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `sed -i '' 's/from .inference import forecast, infer/from .forecast import forecast\
> from .inference import infer/' particle_filter/sequential_validation.py
> VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python -m particle_filter.sequential_validation [TMP]/aims5701-pf-sequential-final-12`
>
> </details>
>
> The main command now accepts all four named variants, including a full-only run that still reports the primary comparison. I’ll use the code-review skill to check both scientific fidelity and researcher readability, then rerun the documented commands on the integrated layout.
>
> <details><summary>Ran a command</summary>
>
> - Ran `VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python -m particle_filter [TMP]/aims5701-pf-variants-smoke-12 --particles 32 --pairs 2`
>
> </details>
>
> <details><summary>Ran 7 commands</summary>
>
> - Ran `rg -n 'did not|mark|phase|fallback' [TMP]/aims5701-pf-physical/particle_filter/validation/phase_challenge.py | head -20
> ls -l [TMP]/aims5701-pf-sequential-final-12 [TMP]/aims5701-pf-variants-smoke-12
> rg 'def test_' particle_filter/tests/test_inference.py | tail -7
> git status --porcelain && gh issue view 12 --json state,labels,body --jq '{state,labels:[.labels[].name],navigation:(.body|contains("Researcher navigation and readability"))}'`
> - Ran `rg -n '^def |^class ' [TMP]/aims5701-pf-physical/particle_filter/validation/development.py && git log --oneline --all -13 && cat [TMP]/aims5701-pf-teacher-12/corrected/summary.json | tail -17
> ls -l [TMP]/aims5701-pf-physical/particle_filter/validation`
> - Ran `sed -n '139,220p' [TMP]/aims5701-pf-physical/particle_filter/validation/development.py && head -55 [TMP]/aims5701-pf-physical/particle_filter/validation/validation_report.py
> rg -n 'state-only|state-check-only|status' [TMP]/aims5701-pf-physical/particle_filter/validation/convergence.py | head -24`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import json
> f=Path('[TMP]/aims5701-pf-sequential-final-12/sequential.json')
> a=json.loads(f.read_text())
> print(a['state']['all'])
> print('pre-repair',a['actions']['primary'],len(a['flags']))
> PY
> git diff --numstat ecbf385...HEAD | awk '{print $3}' | rg -v '^(particle_filter/|README.md)' || true
> ls -a [TMP]/aims5701-pf-emissions/particle_filter | head -35`
> - Ran `git diff --stat ecbf385...HEAD | tail -3 && gh pr view 14 --json state,isDraft,mergeable && ls [TMP]/aims5701-pf-state-doubling-20261125
> cat [TMP]/aims5701-pf-physical/particle_filter/validation/validation_report.py | tail -70`
> - Ran `rg -n 'study_source_digest\(|class FoldFit|cut_work_ns' [TMP]/aims5701-pf-physical/particle_filter/validation/development.py
> ls -l [TMP]/aims5701-pf-physical/particle_filter/results/development
> git status --short --branch && git diff ecbf385...HEAD --check`
> - Ran `cat [TMP]/aims5701-pf-state-doubling-20261125/convergence.json | python3 -c 'import json,sys;r=json.load(sys.stdin);print(r["stages"].keys())' && git log --all --format='%h %s' -9 && gh pr view 14 --json url --jq .url`
>
> </details>
>
> <details><summary>Explored a search, a list, ran a command</summary>
>
> <details><summary>Explored a search, a list</summary>
>
> - Listed files in `validation`
> - Searched for `TODO|FIXME` in `particle_filter`
>
> </details>
>
> - Ran `git log --all --oneline -5 && cat [TMP]/aims5701-pf-physical/particle_filter/validation/convergence.py | tail -96 && cat [TMP]/aims5701-pf-physical/particle_filter/tests/test_development.py | tail -50`
>
> </details>
>
> <details><summary>Explored 2 files, a list, ran a command</summary>
>
> - Ran `cat [TMP]/aims5701-pf-emissions/particle_filter/outbox_support.py && git log -1 --oneline && git status --short`
>
> <details><summary>Explored 2 files, a list</summary>
>
> - Read `./particle_filter/validation/validation_report.py`
> - Read `./particle_filter/validation/teacher_validation.py`
> - Listed files in `particle_filter`
>
> </details>
>
> </details>
>
> <details><summary>Explored a file, ran 2 commands</summary>
>
> <details><summary>Explored a file</summary>
>
> - Read `./particle_filter/tests/test_inference.py`
>
> </details>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> import ast
> p=Path('particle_filter/tests/test_inference.py'); text=p.read_text()
> lines=text.splitlines(keepends=True)
> names=['test_all_four','test_matched_forecast','test_common_public','test_fitted_forecast']
> moved=[]; ranges=[]
> for node in ast.parse(text).body:
>     if isinstance(node,ast.FunctionDef) and any(node.name.startswith(k) for k in names):
>         moved.append(''.join(lines[node.lineno-1:node.end_lineno]))
>         ranges.append((node.lineno-1,node.end_lineno))
> for a,b in reversed(ranges):
>     del lines[a:b]
> p.write_text(''.join(lines))
> p.with_name('test_forecast.py').write_text('import numpy as np\nimport pytest\n\n\n'+'\n\n'.join(moved))
> PY
> ruff format particle_filter/tests/test_{inference,forecast}.py
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_{forecast,inference}.py
> feasibility_pilot/.venv/bin/python -m particle_filter --help | head -18`
>
> - Ran `rg -n 'test public|test.*structure|##' CODE_STYLE.md | tail -12
> git remote -v | head -2
> gh api repos/alistairkung/particle-filter-deployment-gate/issues/12/sub_issues --jq 'length'
> ls -l [TMP]/aims5701-pf-state-doubling-20261125`
>
> </details>
>
> <details><summary>Ran 4 commands</summary>
>
> - Ran `rg -n 'extinct|regime_counts|unique_ancestors|extinction' particle_filter && cat particle_filter/validation/panel_execution.py | head -105 && git status --short`
> - Ran `cat >> particle_filter/tests/test_inference.py <<'PY'
>
>
> def test_zero_weight_regime_is_extinct_before_resampling_threshold():
>     from particle_filter.inference import infer
>     from simulator.observations import START, INTERVAL, Reading
>
>     class ExcludeSlowPublisher:
>         def log_likelihoods(self, contexts, reading):
>             return np.array([-np.inf if c.regime == "C" else 0.0 for c in contexts])
>
>     reading = Reading(START, START+INTERVAL, START+INTERVAL, 0, 0, 98/5, .01)
>     post = infer([reading], None, ExcludeSlowPublisher(), particles=96, seed=731,
>                  cutoff=START+INTERVAL)
>     step = post.steps[0]
>     assert not step.resampled and step.ess >= 48
>     assert step.regime_counts[2] > 0 and step.regime_probabilities[2] == 0
>     assert step.unique_ancestors == 96 - step.regime_counts[2]
> PY
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_inference.py -k zero_weight`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/inference.py')
> s=p.read_text().replace('        steps.append(\n', '        surviving_ancestors = ancestors if resample else ancestors[weights > 0]\n        steps.append(\n').replace('len(np.unique(ancestors)),', 'len(np.unique(surviving_ancestors)),')
> p.write_text(s)
> p=Path('particle_filter/validation/convergence.py')
> s=p.read_text().replace('sum(0 in u.regime_counts for u in p.steps)', 'sum(0 in u.regime_counts or 0.0 in u.regime_probabilities for u in p.steps)')
> p.write_text(s)
> p=Path('particle_filter/README.md')
> s=p.read_text().replace('[Joint observation likelihood](emissions.py)', '[Joint observation likelihood](emissions.py) · [FIFO count and timing constraints](outbox_support.py) · [Fitted distributions](emission_families.py)').replace('The tests mirror the scientific components. Start with the public forecast and inference tests, then follow a failed assertion to the physical, emission, variant, budget or scoring fixture.', 'The tests mirror the scientific components. Start with the [forecast boundary tests](tests/test_forecast.py) and the [posterior update tests](tests/test_inference.py). The remaining fixtures cover physical propagation, emissions, variant configuration, budgets and scoring.')
> p.write_text(s)
> PY
> ruff format particle_filter/{inference.py,validation/convergence.py,tests/test_inference.py}
> feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_{inference,forecast}.py
> git status --short`
> - Ran `git add -- particle_filter/README.md particle_filter/inference.py particle_filter/validation/convergence.py particle_filter/tests/test_forecast.py particle_filter/tests/test_inference.py && git diff --cached --check && git commit -m 'Track surviving posterior mass and separate forecast acceptance tests (#12)' && git merge --no-edit d33c011`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git worktree add -b codex/pf-review-fixes [TMP]/aims5701-pf-review-fixes HEAD`
>
> </details>
>
> <details><summary>Ran 7 commands</summary>
>
> - Ran `git status --short --branch && cat particle_filter/experiment.py && sed -n '105,165p' particle_filter/validation/panel_execution.py && sed -n '60,133p' particle_filter/README.md`
> - Ran ````python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/README.md')
> s=p.read_text().replace('Run from the **repository root** with the existing study environment.', 'Run from the **repository root** with the existing Python 3.14 study environment. On a fresh checkout, follow the [pilot environment setup](../feasibility_pilot/README.md) with the [numerical](../feasibility_pilot/requirements.lock) and [Parquet](../requirements-storage.lock) dependency locks.')
> s=s.replace('Use one or more `--variant` arguments to run a subset.', '''Use one or more `--variant` arguments to run a subset. To produce a separate directory per variant:
>
> ```sh
> for variant in full regime-conditional-work half-life-60 half-life-240; do
>   "$PYTHON" -m particle_filter "[TMP]/pf-single-$variant" --variant "$variant" --particles 128 --pairs 64
> done
> ```
>
> '''.rstrip()+'\n\n')
> p.write_text(s.replace('\n\n Each file','\n\nEach file'))
> PY
> git diff --check && git add -- particle_filter/README.md && git commit -m 'Show environment setup and individual variant commands' && git push origin codex/particle-filter-implementation````
> - Ran `git status --short --branch && ls [TMP]/aims5701-pf-state-doubling-20261125 && ls [TMP]/aims5701-pf-physical/particle_filter/results/development && rg --files particle_filter --hidden | rg -v '(__pycache__|\.pytest_cache|\.json$)' | wc -l
> rg -n 'time_all_variants|np\.std' particle_filter/validation/{convergence,panel_execution}.py`
> - Ran `feasibility_pilot/.venv/bin/python -m doctest particle_filter/SCIENTIFIC_SPEC.md && ruff check particle_filter && git diff --check ecbf385...HEAD && gh pr view 14 --json headRefOid,isDraft --jq '{headRefOid,isDraft}'`
> - Ran `ls -l [TMP]/aims5701-pf-state-doubling-20261125 && git -C [TMP]/aims5701-pf-review-fixes status --short && git -C [TMP]/aims5701-pf-emissions status --short && git status --short --branch`
> - Ran `head -21 feasibility_pilot/README.md && cat particle_filter/README.md | tail -33 && cat particle_filter/validation/development.py | sed -n '115,145p' && cat particle_filter/tests/test_development.py | tail -40`
> - Ran `git merge --no-edit 0730805decb66ae95a29af62e2ae5949c508b923 && git diff --check HEAD^1 HEAD && git rev-parse HEAD`
>
> </details>
>
> <details><summary>Explored 2 files, ran 3 commands</summary>
>
> - Ran `ls -l [TMP]/aims5701-pf-state-doubling-20261125 && ls -l particle_filter/results/development && git log -1 --oneline && git status --short && rg -n 'return|np\.full' particle_filter/outbox_support.py | tail -8`
>
> - Ran `git -C [TMP]/aims5701-pf-review-fixes status --short && cat [TMP]/aims5701-pf-state-doubling-20261125/convergence.json | python3 -c 'import sys,json; r=json.load(sys.stdin); print(r["status"],r["stages"].keys())' && rg 'def test_' particle_filter/tests | wc -l && date -u`
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./particle_filter/validation/convergence.py`
> - Read `[TMP]/aims5701-pf-review-fixes/particle_filter/validation/development.py`
>
> </details>
>
> - Ran `rg --files -g CONTRIBUTING.md -g CODING_STANDARDS.md -g CODE_STYLE.md -g AGENTS.md && git status --short && ls [TMP]/aims5701-pf-state-doubling-20261125`
>
> </details>
>
> <details><summary>Ran 4 commands</summary>
>
> - Ran `git merge --no-edit 0d2fe1e && git diff --check HEAD^1 HEAD && git rev-parse HEAD`
> - Ran `cat [TMP]/aims5701-pf-state-doubling-20261125/convergence.json | python3 -c 'import json,sys; r=json.load(sys.stdin); print(r["status"],r.get("particle_change",{}));print(r["stages"])' && head -55 particle_filter/validation/teacher_validation.py && git status --short --branch`
> - Ran `feasibility_pilot/.venv/bin/python - <<'PY'
> from urllib.parse import urlsplit, unquote
> from pathlib import Path
> from re import findall
> for file in [Path('README.md'), *Path('particle_filter').rglob('*.md')]:
>     links=findall(r'\[[^\]]*\]\(([^)]+)\)',file.read_text())
>     for link in links:
>         u=urlsplit(link)
>         if not u.scheme and u.path:
>             assert (file.parent/unquote(u.path)).exists(), (file,link)
> print('README and particle-filter documentation link targets exist.')
> PY
> git -C [TMP]/aims5701-pf-review-fixes status --short && git status --short`
> - Ran `git -C [TMP]/aims5701-pf-emissions diff --stat && ls -l [TMP]/aims5701-pf-state-doubling-20261125 && gh pr view 14 --json isDraft,url`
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
> - Ran `git merge --ff-only 147627d56195a887b336bed6edb7a7781f645f2c && git rev-parse HEAD && git status --short`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git merge --no-edit 1e588e8 && git diff --check HEAD^1 HEAD && git rev-parse HEAD`
>
> </details>
>
> The reviewed code now separates filtering, forecasting, evaluation and development validation. The all-variant CLI and the final development checks are running. The independent scientific check also confirmed that the revised FIFO constraints admit all 43,200 tested observation/context combinations. Calibration is a separate question, and its results will be reported with the exact code that produced them.
>
> <details><summary>Ran a command</summary>
>
> - Ran `ls -l [TMP]/aims5701-pf-evidence-issue12/phase_challenge.json [TMP]/aims5701-pf-state-doubling-20261125 && git status --short --branch`
>
> </details>
>
> <details><summary>Explored a file, a list, ran 12 commands</summary>
>
> - Ran `MPLCONFIGDIR=[TMP]/aims5701-pf-review-mpl .venv/bin/python -m pytest -q tests`
>
> <details><summary>Explored a file, a list</summary>
>
> - Read `[TMP]/aims5701-pf-evidence-issue12/convergence/convergence.json`
> - Listed files in `147627d`
>
> </details>
>
> - Ran `for tree in [TMP]/aims5701-pf-physical [TMP]/aims5701-pf-inference [TMP]/aims5701-pf-review-fixes; do git -C "$tree" status --short --branch; done`
>
> - Ran `git branch --merged HEAD --list 'codex/pf-*' && git worktree list && git log -1 codex/pf-inference --format=%H && git diff --stat HEAD codex/pf-inference | tail -1`
>
> - Ran `git log --no-merges HEAD..codex/pf-inference --oneline && git log --no-merges HEAD..codex/pf-review-fixes --oneline && git ls-files --others --exclude-standard`
>
> - Ran `git worktree remove [TMP]/aims5701-pf-inference && git worktree remove [TMP]/aims5701-pf-physical && git worktree remove [TMP]/aims5701-pf-review-fixes`
>
> - Ran `MPLCONFIGDIR=[TMP]/aims5701-pf-review-mpl feasibility_pilot/.venv/bin/python -m pytest -q simulator/tests telemetry_sufficiency/tests particle_filter/tests && feasibility_pilot/.venv/bin/python -m doctest particle_filter/SCIENTIFIC_SPEC.md && ruff check particle_filter && git diff --check ecbf385...HEAD`
>
> - Ran `mkdir -p [TMP]/aims5701-pf-evidence-issue12
> VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python -m particle_filter.validation.phase_challenge > [TMP]/aims5701-pf-evidence-issue12/phase_challenge.json`
>
> - Ran `feasibility_pilot/.venv/bin/python - <<'PY'
> from pathlib import Path
> from particle_filter.validation.development import physical_digest, protocol_digest
> import json,shutil
> generated=Path('[TMP]/aims5701-pf-evidence-issue12/phase_challenge.json')
> archived=Path('particle_filter/results/development/phase_challenge.json')
> a,b=(json.loads(p.read_text()) for p in (generated,archived))
> print('new keys',a.keys()-b.keys())
> assert a['physical_digest']==physical_digest() and a['protocol_digest']==protocol_digest('phase')
> assert all(a[k]==v for k,v in b.items())
> shutil.copyfile(generated,archived)
> print('Phase-challenge results and protocol verified.')
> PY
> rg -n '^def' particle_filter/validation/phase_challenge.py | tail -5
> ls -l [TMP]/aims5701-pf-evidence-issue12 [TMP]/aims5701-pf-teacher-12/147627d | tail -13`
>
> - Ran `git ls-files particle_filter | rg -v 'results|tests' | sort
> git diff --check HEAD && git status --short --branch
> ls -l [TMP]/aims5701-pf-evidence-issue12/cli-smoke [TMP]/aims5701-pf-evidence-issue12/sequential [TMP]/aims5701-pf-evidence-issue12/convergence`
>
> - Ran `git log --oneline ecbf385..HEAD --no-merges | head -24 && rg -n '^def main|^def predict_variants|^def infer\(|^def forecast\(|^class Emission|^def score_roots|^def propagate' particle_filter/{__main__,experiment,inference,forecast,emissions,physical,evaluation}.py`
>
> - Ran `git merge --ff-only 5dcbda46da145b4eac3f8e67641993b47b8ffaab && git status --short && git diff --check ecbf385...HEAD`
>
> - Ran `cat particle_filter/results/development/TEACHER_VALIDATION.md && ls -l [TMP]/aims5701-pf-evidence-issue12/{convergence,sequential,cli-smoke}
> rg -n 'protocol_digest|evidence_digests' particle_filter/validation/validation_report.py`
>
> </details>
>
> <details><summary>Ran 6 commands</summary>
>
> - Ran `python3 - <<'PY'
> import json
> from pathlib import Path
> f=[json.loads(p.read_text()) for p in sorted(Path('particle_filter/results/development/teacher').glob('fold-*.json'))]
> for i,fold in enumerate(f):
>     r=fold["diagnostics"]["C"]["backlog_tail"]
>     print(i,r["observed"],r["predicted"],r["error_ci95"])
> PY
> git -C [TMP]/aims5701-pf-emissions status --short && git worktree list`
> - Ran `git worktree remove [TMP]/aims5701-pf-emissions && git worktree list && git status --short --branch`
> - Ran `ls -lah [TMP]/aims5701-pf-evidence-issue12/convergence/ && curl_version=unused
> git diff --numstat ecbf385...HEAD | rg '^(.*simulator|.*telemetry_sufficiency)' || true
> rg -n 'name|half_life' particle_filter/configs/*.toml`
> - Ran `feasibility_pilot/.venv/bin/python -m pytest --collect-only -q particle_filter/tests | tail -1 && git rev-parse HEAD && git diff --name-only ecbf385...HEAD | cut -d/ -f1 | sort -u && gh issue view 12 --json state --jq .state`
> - Ran `ls -l [TMP]/aims5701-pf-evidence-issue12/{cli-smoke,ablation-smoke,sequential,convergence} && git status --short
> python3 - <<'PY'
> from pathlib import Path
> import json
> p=Path('[TMP]/aims5701-pf-evidence-issue12/sequential/fold-2.json')
> if p.exists():
>     a=json.loads(p.read_text())['roots'][0]
>     print(a['paired_cells'],a['regime'],a['posterior_regime'],a['posterior_work_s'])
> PY`
> - Ran `cat > [TMP]/pf_verify_issue12.py <<'PY'
> from pathlib import Path
> import json
> import numpy as np
> from particle_filter.validation.development import study_source_digest
> from telemetry_sufficiency.custody import file_hash
> root=Path('[TMP]/aims5701-pf-evidence-issue12')
> reports=sorted((root/'sequential').glob('fold-*.json'))
> rows=[r for p in reports for r in json.loads(p.read_text())['roots']]
> assert len(rows)==len(set(r['key'] for r in rows))==36
> seq=json.loads((root/'sequential/sequential.json').read_text())
> for key in ('primary','ablation'):
>     comparator = 'history' if key=='primary' else 'ablated'
>     groups = []
>     draws = []
>     sampler = np.random.default_rng(570112)
>     for z in 'ABC':
>         group=sorted((r for r in rows if r['regime']==z),key=lambda r:r['key'])
>         assert len(group)==12
>         diff=[]
>         for r in group:
>             counts=r['paired_cells']['full']
>             K=counts['both']+counts['hold_only']+counts['promote_only']+counts['neither']
>             assert K==64
>             h=(counts['both']+counts['hold_only'])/K
>             p=(counts['both']+counts['promote_only'])/K
>             assert r['predictions']['full']==dict(hold=h,promote=p)
>             truth=r['promote']-r['hold']
>             other=r['predictions'][comparator]
>             diff.append((other['promote']-other['hold']-truth)**2-(p-h-truth)**2)
>         groups.append(np.mean(diff))
>         draws.append(sampler.choice(diff,size=(10000,len(group))).mean(axis=1))
>     result=seq['actions'][key]
>     np.testing.assert_allclose(result['gain'],np.mean(groups),atol=1e-15)
>     np.testing.assert_allclose(result['interval'],np.quantile(np.mean(draws,axis=0),[.025,.975]))
> def predictions(directory):
>     return {r['key']:r['variants'] for p in (root/directory).glob('fold-*.json')
>             for r in json.loads(p.read_text())['predictions']}
> all_runs,only=predictions('cli-smoke'),predictions('ablation-smoke')
> assert all_runs.keys()==only.keys()==set(r['key'] for r in rows)
> for k,methods in all_runs.items():
>     assert set(methods)=={'full','half-life-60','half-life-240','regime-conditional-work'}
>     assert only[k]=={'regime-conditional-work':methods['regime-conditional-work']}
> run=json.loads((root/'cli-smoke/experiment.json').read_text())
> assert len(run['comparison']['populations']['all']['models'])==8
> print('Both paired gains, bootstrap intervals, all forecast cells and 36 single-versus-combined ablation predictions verified.')
> c=json.loads((root/'convergence/convergence.json').read_text())
> assert c['source_digest']==study_source_digest()
> assert c['status']=='diagnostics-only' and 'candidate' not in c
> for path,h in c['evidence_digests'].items():
>     assert file_hash(root/'convergence'/path)==h
> print('State-doubling receipt and hashes verified.')
> PY
> ls -l [TMP]/aims5701-pf-evidence-issue12/convergence | head`
>
> </details>
>
> All 211 repository tests passed, along with the specification doctests, lint and whitespace checks. Both independent reviewers cleared the implementation. The corrected likelihood still missed the slow-publisher backlog tail in three held-out folds, predicting about 15–16% above the threshold when 8–9% were observed. I’m finishing the numerical checks and verifying that the standalone ablation reproduces its results from the combined run.
>
> <details><summary>Ran 15 commands</summary>
>
> - Ran `git ls-remote origin refs/heads/main && gh pr view 14 --json headRefName,baseRefName,mergeable && ls [TMP]/aims5701-pf-evidence-issue12/{convergence,sequential,cli-smoke,ablation-smoke} && git worktree list`
> - Ran `VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python -m particle_filter [TMP]/aims5701-pf-evidence-issue12/cli-smoke --particles 32 --pairs 2`
> - Ran `VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python -m particle_filter.validation.sequential_validation [TMP]/aims5701-pf-evidence-issue12/sequential --workers 4`
> - Ran `ls [TMP]/aims5701-pf-evidence-issue12/{cli-smoke,sequential,convergence,ablation-smoke}
> python3 - <<'PY'
> import json
> from pathlib import Path
> p=Path('[TMP]/aims5701-pf-evidence-issue12/convergence/convergence.json')
> x=json.loads(p.read_text())
> for name, m in x['stages'].items():
>     print(name, m)
> print(Path('[TMP]/aims5701-pf-evidence-issue12/cli-smoke/experiment.json').exists())
> PY
> git log -1 --format='%h %s' && git status --short`
> - Ran `VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python -m particle_filter [TMP]/aims5701-pf-evidence-issue12/ablation-smoke --variant regime-conditional-work --particles 32 --pairs 2`
> - Ran `cp -R [TMP]/aims5701-pf-evidence-issue12/sequential particle_filter/results/development/sequential
> MPLCONFIGDIR=[TMP]/aims5701-pf-review-mpl feasibility_pilot/.venv/bin/python -m particle_filter.validation.validation_report particle_filter/results/development/teacher particle_filter/results/development/sequential particle_filter/results/development/phase_challenge.json particle_filter/results/development/report > [TMP]/aims5701-pf-report-issue12.json
> python3 - <<'PY'
> from pathlib import Path
> import json
> d=Path('particle_filter/results/development')
> r=json.loads((d/'sequential/sequential.json').read_text())
> print("flags",len(r['flags']),r['state']['all'])
> print("action comparison", r['actions']['primary'],r['actions']['ablation'])
> for name in ('full','ablated','history','prior','age','current'):
>     m=r['actions']['populations']['all']['models'][name]
>     print(name, [round(m[q],5) for q in ['increment_mse','hold_brier','promote_brier']])
> print(json.loads((d/'report/validation.json').read_text())['status'])
> PY`
> - Ran `cat > particle_filter/results/development/README.md <<'MD'
> # Development validation of the outbox particle filter
>
> **Method lock is withheld.** The fitted joint likelihood gives repeatable timing and count errors on held-out development roots, including when the diagnostic supplies the correct physical regime and unfinished work. A larger particle population cannot by itself correct those conditional probabilities. No protected roots were generated or accessed. [Validation disposition and file hashes](report/validation.json)
>
> | Check | Population | Finding |
> |---|---|---|
> | Observation likelihood given the true development states | All 1,200 roots, 14,400 intervals, five root-disjoint folds | Every observation had finite log mass. Seventeen frequency or serial-residual checks triggered investigation across at least two folds. For slow publishing, the predicted high-backlog frequency was 15.0–16.0% in the three flagged folds, compared with 8.3–9.0% observed. [Likelihood diagnosis](TEACHER_VALIDATION.md) |
> | Observation likelihood during filtering | Twelve held-out roots per condition, 36 total | Twenty-one frequency or serial-residual checks triggered investigation. Cut-work RMSE was 47.7 ms for the PF and 58.6 ms for the diagnostic using the true regime’s training mean. This development result alone cannot establish improved action forecasts. [Sequential checks](sequential/sequential.json) |
> | Revealing publisher phase | All 1,200 development roots | On 13,967 supported intervals, revealing phase and residual acknowledgement gave a paired decrease in absolute mark-count error of −0.011 marks (95% interval −0.029 to 0.006). The other 433 intervals lacked compatible phase-specific donors. [Phase challenge](phase_challenge.md) |
>
> ## What the forecasts did on the development panel
>
> The table uses held-out predictions for the same 36 roots. For this check the PF used 128 particles and 64 matched hold/promote pairs per root. These are diagnostic settings. The protected budget remains 300 roots, and its separate approval gate remains closed.
>
> | Predictor | Signed increment MSE | Hold Brier | Promote Brier |
> |---|---:|---:|---:|
> | Full PF pipeline | 0.19915 | 0.17369 | 0.20299 |
> | PF with regime-conditional work | 0.19906 | 0.17394 | 0.20283 |
> | Temporal outbox history | 0.19106 | 0.14272 | 0.17788 |
> | Complete snapshot | 0.19571 | 0.18130 | 0.19274 |
> | Oldest age | 0.19956 | 0.19236 | 0.19197 |
> | Action prior | 0.21145 | 0.24324 | 0.20060 |
>
> The paired gain on signed incremental-risk MSE was −0.00809 for temporal history minus full PF (development 95% interval −0.02729 to +0.01153). The ablated-minus-full difference was −0.00009 (−0.00220 to +0.00204). Both intervals include zero. The fold files retain per-root predictions, paired cells, time-causal delivery checks and particle traces. The aggregate file includes action calibration, scores for each condition and the frozen bootstrap procedure. [Development panel evidence](sequential/)
>
> For a worked example, the first root in fold 2 had 8 both-breach pairs, 30 promote-only pairs, zero hold-only pairs and 26 neither pairs. Its predicted hold risk was 8/64, its promote risk was 38/64 and its incremental promotion risk was 30/64. All 64 pairs contribute to one root's forecast. [Worked root and trace](sequential/fold-2.json)
>
> ## Reproduction and interpretation
>
> Follow the study guide for the run commands. The teacher, sequential and phase receipts bind their scientific inputs and producing code. The report verifies the individual fold files before combining them. The development evidence supports examining the conditional pending-excess and age-conditioned delay laws in the affected strata before another attempt at method lock. [Researcher guide](../../README.md) · [Teacher-forced residual plot](report/teacher.png) · [Sequential residual plot](report/sequential.png)
> MD
> python3 - <<'PY'
> from pathlib import Path
> import json
> path=Path('particle_filter/results/development/sequential/fold-2.json')
> print(json.loads(path.read_text())['roots'][0]['paired_cells']['full'])
> PY
> git status --short | head -24`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/README.md')
> s=p.read_text().replace('## Follow one observation','**Current development result.** The fitted likelihood missed the slow-publisher backlog tail on held-out roots. The development comparison with temporal history was inconclusive. Method lock is withheld. [Results, uncertainty intervals and a worked forecast](results/development/README.md)\n\n## Follow one observation')
> p.write_text(s)
> p=Path('particle_filter/results/development/README.md')
> s=p.read_text().replace('the frozen bootstrap procedure','paired bootstrap intervals')
> p.write_text(s)
> PY
> python3 - <<'PY'
> from pathlib import Path
> import json,hashlib
> path=Path('particle_filter/results/development/report/validation.json')
> r=json.loads(path.read_text())
> for name,h in r['evidence_digests'].items(): assert hashlib.sha256((path.parent/name).read_bytes()).hexdigest()==h
> print('Verified', len(r['evidence_digests']), 'scientific input receipts.')
> PY
> ls -l [TMP]/aims5701-pf-evidence-issue12/convergence/ && ls [TMP]/aims5701-pf-evidence-issue12/ablation-smoke/`
> - Ran `PYTHONPATH="$PWD" feasibility_pilot/.venv/bin/python - <<'PY'
> from pathlib import Path
> text=Path('[TMP]/pf_verify_issue12.py').read_text()
> exec(text.split("c=json.loads((root/'convergence/convergence.json')")[0])
> PY
> git diff --check && git status --short --branch`
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/results/development/README.md')
> s=p.read_text().replace('Follow the study guide for the run commands.', 'In each diagnostic plot, the five points for a quantity are folds 0 through 4 from left to right. A vertical bar gives its whole-root 95% interval where estimable. The zero line indicates agreement for frequency errors and zero lag-one residual product.\n\nFollow the study guide for the run commands.')
> p.write_text(s)
> PY
> ls -lh particle_filter/results/development/report/
> git check-ignore -v particle_filter/results/development/report/validation.json || true`
> - Ran ````cat > [TMP]/aims5701-pf-implementation-pr-final.md <<'EOF'
> ## Summary
>
> Implements the bootstrap particle filter and development validation tracked in #12. The current fit failed the reviewed calibration gate. Keep #12 open for the method-lock decision.
>
> ```text
> delivered outbox readings → weighted regime and unfinished DB work
>                           → matched 25% hold and 60% promote forecasts
>                           → signed incremental-risk comparison
> ```
>
> Start at the [researcher guide](https://github.com/alistairkung/particle-filter-deployment-gate/blob/codex/particle-filter-implementation/particle_filter/README.md). It follows one observation through the code and gives commands for the full pipeline, regime-conditional work ablation, and both half-life sensitivities. Each named configuration uses the same filtering and forecasting functions. Generated development evidence is separate from source and tests.
>
> ## Evidence
>
> - All 211 repository tests passed, including 55 particle-filter tests. The scientific specification doctests, Ruff and diff whitespace checks passed.
> - Development replay matched all 14,400 frozen five-second readings and cut workloads across 1,200 roots. Scientific review checked 43,200 immediate, delayed-context and missing-context support cases.
> - With true development boundary states supplied to the likelihood, 17 discrepancies recurred in at least two held-out folds. The slow-publisher backlog tail was overpredicted even after FIFO timing-support corrections. The numerical study does not authorise a method lock.
> - On the 36-root development panel the temporal-minus-PF signed MSE difference was −0.00809 (paired 95% interval −0.02729 to +0.01153). Ablated-minus-full MSE was −0.00009 (−0.00220 to +0.00204). The achieved intervals include zero. All four contextual/direct predictors are retained.
> - Independently reconstructed paired scores and intervals from the stored forecasts and outcomes. The single-ablation command reproduced all 36 ablated predictions from the combined command. [Results, receipts and plots](https://github.com/alistairkung/particle-filter-deployment-gate/blob/codex/particle-filter-implementation/particle_filter/results/development/README.md)
>
> ## Code Quality Review
>
> Independent standards and scientific reviewers examined the full implementation. Review led to corrected FIFO support and zero-weight ancestry diagnostics, a two-step exact posterior fixture, verification of producer-recorded fold hashes, and reuse of the experiment’s variant execution for runtime measurement. The final checks covered those changes and the researcher-facing run guide.
>
> ## Merge Danger
>
> **Door** · Two-way  
> **Blast radius** · Development research pipeline
>
> The frozen simulator is unchanged. This PR contains development evidence only. Generating or accessing the 300 protected roots still requires validated methods, method lock, verified runtime and separate owner approval.
> EOF
> git diff --stat && git status --short````
> - Ran `VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python -m particle_filter.validation.convergence --diagnostics-only --state-check-only --workers 4 --max-hours 12 --output [TMP]/aims5701-pf-evidence-issue12/convergence`
> - Ran `PYTHONPATH="$PWD" feasibility_pilot/.venv/bin/python [TMP]/pf_verify_issue12.py
> python3 - <<'PY'
> from pathlib import Path
> import json
> p=Path('[TMP]/aims5701-pf-evidence-issue12/convergence/convergence.json')
> r=json.loads(p.read_text())
> print({k:r[k] for k in ('particle_change','elapsed_s','stages','status')})
> PY
> du -sh [TMP]/aims5701-pf-evidence-issue12/convergence`
> - Ran ````cp -R [TMP]/aims5701-pf-evidence-issue12/convergence particle_filter/results/development/convergence
> python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/results/development/README.md')
> s=p.read_text()
> note='''## Particle-count check and runtime
>
> The first planned doubling, from 128 to 256 particles, **failed the development stability criteria**. Each setting covered the same 36 held-out roots with four seeds. In B the largest RMS change in a cut regime probability was 0.073. In C it was 0.438, and the cut mean work changed by 0.0149 s RMS. The tolerances are 0.03 for a regime probability and 0.01 s for mean work. These measurements and the separately observed likelihood errors leave both particle count and forecast-pair count unlocked.
>
> On four local workers, the 144 filtering runs took 106.2 s at 128 particles and 146.9 s at 256. Peak measured worker memory was 176.3 MiB at 256. A single timed forecast pair took 0.10 s. These timings cover development runs under the recorded conditions. A verified runtime projection for the full protected run, independent verification and reporting remains outstanding. The panel command below reproduces the state-doubling check in the study environment. [Numerical diagnostics and runtime](convergence/convergence.json)
>
> ```sh
> "$PYTHON" -m particle_filter.validation.convergence --diagnostics-only --state-check-only --workers 4 --max-hours 12 --output [TMP]/pf-numerical-check
> ```
>
> '''
> p.write_text(s.replace('## Reproduction and interpretation',note+'## Reproduction and interpretation'))
> p=Path('[TMP]/aims5701-pf-implementation-pr-final.md')
> s=p.read_text().replace('- Independently reconstructed','- Doubling from 128 to 256 particles failed the prespecified tolerances. The largest RMS change in a regime probability was 0.438 in C. The 144 filtering runs per setting took 106.2 s and 146.9 s on four workers. Particle and rollout budgets remain unlocked.\n- Independently reconstructed')
> p.write_text(s)
> PY
> git add -- particle_filter/README.md particle_filter/results/development/README.md particle_filter/results/development/convergence particle_filter/results/development/report particle_filter/results/development/sequential particle_filter/results/development/phase_challenge.json && git diff --cached --check && git commit -m 'Record ordinary development forecasts and the failed calibration and stability gates (#12)' && git push origin codex/particle-filter-implementation````
> - Ran `gh pr edit 14 --body-file [TMP]/aims5701-pf-implementation-pr-final.md && gh pr ready 14 && gh pr view 14 --json state,isDraft,headRefOid,url,statusCheckRollup,closingIssuesReferences && git status --short --branch && git diff --check ecbf385...HEAD`
>
> </details>
>
> Viewed an image
</details>

[PR #14](https://github.com/alistairkung/particle-filter-deployment-gate/pull/14) is ready for review. It includes the implementation, four validated variant configurations, reproduction commands and development evidence. All 211 tests passed. The standalone queue-state ablation reproduced all 36 predictions from the combined run.

**Method lock is withheld.** In three held-out folds, the model predicted a slow-publisher backlog-tail frequency of 15–16%, while 8–9% was observed. Doubling from 128 to 256 particles also failed the stability check. On the 36-root development panel, the PF’s paired MSE gain over temporal history was −0.0081 (95% interval −0.0273 to +0.0115), leaving superiority unresolved. Issue #12 remains open, and no protected roots were generated or accessed. [Development results](particle_filter/results/development/README.md)

**Code navigation guide**

1. Start with the [researcher README](./particle_filter/README.md) for the experiment commands and variant choices.
2. Follow a five-second [outbox reading](./simulator/observations.py) into the [approximate FIFO model](./particle_filter/physical.py), which proposes each particle’s next state.
3. Read how the [joint likelihood](./particle_filter/emissions.py) scores the reading and how the [filter](./particle_filter/inference.py) turns those scores into a weighted posterior.
4. Finish with the [matched forecaster](./particle_filter/forecast.py) for hold and promote risks, then the [evaluator](./particle_filter/evaluation.py) for the paired comparison.

> ## PR #14 — Request focused code-structure review and refactor
>
> Before merging PR #14, I'd like to revisit the code organisation.
>
>
>
> The implementation appears to have good functional separation, but its flat `particle_filter/` layout doesn't quite match the researcher-oriented structure we agreed on.
>
>
>
> My goal is to make the project intuitive for me to navigate, study and maintain as an MSc student.
>
> ### Preferred organisation
>
> Please review whether the following structure would improve discoverability:
>
> - `particle_filter/model/` — hidden-state representation, regime transitions, approximate physical state propagation, observation likelihood, likelihood distributions and outbox support constraints.
> - `particle_filter/filter.py` — bootstrap particle-filter algorithm.
> - `particle_filter/forecast.py` — matched hold/promote forecasting.
> - `particle_filter/experiment.py` — experiment orchestration.
> - `particle_filter/evaluation.py` — comparison and scoring.
> - `particle_filter/configs/` — named experiment configurations.
> - `particle_filter/validation/` — development validation and scientific diagnostics.
> - `particle_filter/tests/` — tests.
> - `particle_filter/results/` — retained experimental evidence.
>
> Retain the existing standalone `simulator/` unchanged.
>
> ### Requirements
>
> 1. First review the actual dependency graph and recommend the smallest coherent restructuring. Do not mechanically split every function into another file.
> 2. Make the principal conceptual flow easy to follow: outbox observation → state propagation → likelihood weighting → posterior → matched forecast → evaluation.
> 3. Prefer descriptive, familiar module names and shallow imports.
> 4. Avoid circular imports, wrappers with no purpose, generic frameworks or unnecessary abstractions.
> 5. Keep the approved scientific behaviour and configuration semantics unchanged.
> 6. Preserve all existing tests, reproduction commands and results.
> 7. Re-run the complete test suite and development reproducibility checks after the refactor.
> 8. Update the README's code navigation guide and all affected import paths.
>
> ### Configuration review
>
> We previously discussed using named configurations for the approved ablations.
>
>
>
> Please identify which approved variants are currently implemented and which are missing, particularly individual outbox measurement ablations.
>
>
>
> Report any discrepancy separately rather than silently expanding the scientific model during this refactor.
>
> ### Scientific validation boundary
>
> The likelihood calibration and particle stability failures are separate issues.
>
>
>
> Do not attempt to resolve them through the structural refactor, alter scientific parameters or regenerate protected evidence.
>
>
>
> Keep method lock withheld.
>
> ### Deliverable
>
> First provide a concise proposed file tree and migration plan for approval. Explain what would move, what would remain unchanged and why.
>
>
>
> Once approved, perform the minimal structural refactor on PR #14, preserving scientific behaviour and reproducibility.
>
>
>
> Do not merge until the structural changes and scientific-review requirements have been checked.

<details><summary>1 previous message</summary>

> I’ll inspect the imports, variant definitions and reproducibility checks on PR #14, then propose a migration for your approval.
</details>

I recommend the `model/` package and the rename from `inference.py` to `filter.py`. I checked the imports at PR #14 head `5e52549`. The clearest improvement is to move the A/B/C regime definitions and transition matrix into the model. Today, `forecast.py` imports the filter just to obtain the regime names. Both the filter and forecaster can depend directly on the model instead.

### Proposed tree

```text
simulator/                         frozen physical simulator
particle_filter/
├── README.md
├── __main__.py                    python -m particle_filter
├── config.py                      validates named variants
├── configs/
├── model/
│   ├── __init__.py
│   ├── regimes.py                 A/B/C definitions and transition matrix
│   ├── physical.py                FIFO workload, publisher reconstruction and replay
│   ├── likelihood.py              scores one delivered outbox reading
│   ├── emission_families.py       fitted count and timing distributions
│   └── outbox_support.py          feasible counts, ages and delays
├── filter.py                      propagation, weighting, resampling and posterior
├── forecast.py                    posterior draws and matched action risks
├── experiment.py                  runs the selected variants
├── evaluation.py                  scores forecasts against paired outcomes
├── validation/                    development replay and scientific diagnostics
├── tests/
└── results/                       retained evidence and plots
```

`physical.py`, `emission_families.py` and `outbox_support.py` can move as cohesive units. `emissions.py` becomes `model/likelihood.py`, where the counts-first factorisation is easiest to find. I would keep the FIFO boundary representation beside the code that advances it, and `Posterior` beside the algorithm that produces it. A separate `state.py` would add another stop for the reader with little benefit.

### Configuration finding

| Experimental role | Current implementation |
|---|---|
| Primary PF | `full.toml` |
| Approved queue-state ablation | `regime-conditional-work.toml` |
| Approved persistence sensitivities | `half-life-60.toml`, `half-life-240.toml` |
| Drop one outbox measurement at a time | No named variants or implementation |

The four named configurations cover the merged scientific specification. **Individual measurement ablations are absent from both the implementation and the approved plan.** The oldest-age and snapshot predictors are direct baselines. The missing-reading diagnostic removes a whole interval. Neither answers what happens when one measurement is withheld from the PF. Adding that comparison would require a separate scientific decision, particularly because marks and pending count also condition later likelihood factors. [Approved comparison design](./docs/adr/0013-baselines-and-protected-evaluation.md)

### Migration and verification

1. Move the model modules, extract `regimes.py`, and rename `inference.py`. Update imports, tests and README links directly. Preserve the CLI, TOML files, reproduction commands and standalone simulator.
2. Update the source-fingerprint inventory. **The fingerprints include repository-relative paths**, so a correct move will change them. Preserve the original receipts at their producing revision and generate post-refactor receipts in a fresh development output directory.
3. Run the complete repository test suite, specification doctests, lint, link and whitespace checks. Repeat the development calibration, phase, sequential, particle-doubling and variant reproduction checks. Compare fold membership, posterior summaries, paired forecast counts, scores, intervals and gate findings against the pre-refactor outputs. Report timing and provenance differences separately.
4. Put the structural diff and equivalence results on PR #14 for review. Method lock remains withheld, and the protected evaluation gate stays closed.

The working tree is clean. **Do you approve this tree and migration plan?**

> **Approved — proceed with the proposed structural refactor on PR #14.**
>
>
>
> I approve the `model/` package, extraction of `regimes.py`, renaming `inference.py` to `filter.py`, and the proposed module responsibilities.
>
>
>
> Please follow the migration and verification plan exactly.
>
> ### Scope
>
> - This is a structural refactor only.
> - Preserve all scientific assumptions, likelihood behaviour, filtering semantics, forecasting behaviour and approved experiment configurations.
> - Keep the standalone simulator unchanged.
> - Preserve the CLI and reproduction commands.
> - Do not introduce a separate `state.py` unless a genuine technical need emerges.
> - Do not add individual outbox-measurement ablations. They are not part of the currently approved scientific contract.
>
> ### Verification
>
> - Run the full test suite, doctests, lint and repository checks.
> - Regenerate source-fingerprint receipts in a fresh development output directory, preserving the original evidence.
> - Compare pre- and post-refactor fold assignments, posterior outputs, paired forecast counts, scores, confidence intervals and validation findings.
> - Investigate any unexplained differences before declaring equivalence.
> - Update all imports, documentation links and the researcher code-navigation guide.
>
> ### Scientific status
>
> Method lock remains withheld because of the identified likelihood-calibration and particle-stability failures.
>
>
>
> Do not generate or access protected evaluation roots.
>
> ### Deliverable
>
> Update PR #14 with the completed structural changes, equivalence evidence and a concise revised code-navigation guide.
>
>
>
> Report any discrepancies or unresolved issues explicitly.
>
>
>
> Do not merge automatically; return PR #14 for review.

<details><summary>4 previous messages</summary>

> I’ll use the current PR head as the comparison baseline, move the modules, then rerun the development workflows in fresh directories. I’ll compare the scientific outputs separately from the path-sensitive fingerprints and measured timings.
>
> The module moves are complete, and all 211 repository tests passed. The development reruns are under way in a fresh directory. I’ll compare their outputs with the original evidence before updating PR #14.
>
> All 14,400 interval records matched the originals, as did the publisher-phase diagnostic and both CLI runs, including the standalone queue-state ablation. The full sequential and particle-doubling checks are still running. Particle-filter lint passed. Repository-wide lint found three pre-existing unused imports in the pilot and telemetry packages.
>
> All 37 evidence comparisons matched, including posterior diagnostics, paired forecast counts, scores, confidence intervals and plot bytes. I’ll use the PR-writing skill to add the verification record and navigation guide to PR #14.
</details>

[PR #14](https://github.com/alistairkung/particle-filter-deployment-gate/pull/14) is open for review at `bb15f9b`. The refactor is pushed, the working tree is clean, and the PR has not been merged.

**Development equivalence passed.** All 37 artifacts matched on scientific content, including fold assignments, posterior diagnostics, paired forecast counts, scores, confidence intervals and validation findings. All three plots matched byte for byte. The fresh source fingerprints and runtime measurements are recorded alongside the original evidence. [Equivalence report](https://github.com/alistairkung/particle-filter-deployment-gate/blob/bb15f9b/particle_filter/results/structure-refactor/README.md)

**Repository verification.** All 211 tests passed, along with the scientific doctests, particle-filter lint, whitespace checks and all 34 link and anchor checks in the revised guides. Repository-wide lint reported three pre-existing unused imports in the pilot and telemetry packages. The simulator, four approved configurations and original evidence have no diff.

**Reading order.** Start with the outbox contract in `simulator/observations.py`. Then read `model/regimes.py` and `model/physical.py` for state propagation, `model/likelihood.py` for scoring a reading, `filter.py` for the posterior update, and `forecast.py` for the matched hold/promote risks. Finish with `evaluation.py` for the paired comparison. [Researcher navigation guide](https://github.com/alistairkung/particle-filter-deployment-gate/blob/bb15f9b/particle_filter/README.md#follow-one-observation)

**Method lock remains withheld.** The rerun reproduced the likelihood-calibration and particle-stability failures. No protected roots were generated or accessed.

> \# AIMS5701 Particle Filtering — Post-Merge Handover\
> \
> \## Current status\
> \
> \*\*PR #14 has been merged into \`main\`.\*\*\
> \
> The bootstrap particle-filter implementation, researcher-friendly code structure, four named experiment configurations, development validation infrastructure and reproducibility evidence are now part of the main branch.\
> \
> The structural refactor was reviewed and approved. Its scientific outputs were verified as equivalent to the pre-refactor implementation.\
> \
> The implementation is complete, but \*\*the scientific method is not yet validated or locked\*\*.\
> \
> \### Completed work\
> \
> \- Frozen FIFO simulator and feasibility pilot.\
> \- Outbox telemetry-sufficiency study.\
> \- Scientific specification and Decisions 1–11.\
> \- Bootstrap particle filter with joint hidden state \\((Z_t,W_t)\\).\
> \- Fitted joint outbox observation likelihood.\
> \- Matched 25% hold / 60% promote forecasts.\
> \- Four existing direct prediction baselines.\
> \- Regime-conditional unfinished-work ablation.\
> \- Transition half-life sensitivity configurations.\
> \- Development-only experiments, tests and reproducibility evidence.\
> \- Researcher-oriented \`particle_filter/model/\` package and \`filter.py\` structure.\
> \
> Do not reopen these design decisions without a material scientific reason.\
> \
> \## New GitHub issues\
> \
> We have created three focused follow-up issues under the existing implementation tracker, #12.\
> \
> \### Issue #15 — Observation-likelihood calibration\
> \
> https\://github.com/alistairkung/particle-filter-deployment-gate/issues/15\
> \
> \*\*Priority: First. Scientific validation blocker.\*\*\
> \
> Development validation found systematic errors in the fitted outbox observation likelihood.\
> \
> In three flagged slow-publisher folds, the predicted high-backlog frequency was 15–16%, compared with 8.3–9.0% observed.\
> \
> Seventeen frequency or serial-residual checks were flagged across multiple folds, including in diagnostics supplied with true development hidden states.\
> \
> Investigate which conditional likelihood components produce the discrepancy, particularly pending-excess counts and age-conditioned publication delays.\
> \
> Reproduce the existing evidence before proposing changes.\
> \
> Any correction must have a scientific justification, not merely improve the PF's comparison score.\
> \
> \### Issue #16 — Particle stability and convergence\
> \
> https\://github.com/alistairkung/particle-filter-deployment-gate/issues/16\
> \
> \*\*Priority: Second. Numerical validation blocker.\*\*\
> \
> Increasing the particle count from 128 to 256 failed the approved stability criteria.\
> \
> The largest RMS change in a regime-C probability was 0.438, compared with the 0.03 tolerance.\
> \
> Investigate particle degeneracy, effective sample size, resampling behaviour, regime extinction, seed sensitivity and Monte Carlo convergence.\
> \
> Distinguish numerical instability from observation-model misspecification.\
> \
> Do not assume that simply increasing the particle count will correct a biased likelihood.\
> \
> Select computational budgets using development evidence and the existing project constraints.\
> \
> \### Issue #17 — Forecasting performance and backlog contribution\
> \
> https\://github.com/alistairkung/particle-filter-deployment-gate/issues/17\
> \
> \*\*Priority: Third. Scientific interpretation.\*\*\
> \
> The initial 36-root development panel reported:\
> \
> \| Method | Signed incremental-risk MSE |\
> \|---|---:|\
> \| Temporal-history predictor | 0.19106 |\
> \| Full particle filter | 0.19915 |\
> \| PF without history-specific backlog | 0.19906 |\
> \
> The temporal-minus-PF paired gain was −0.00809, with a 95% interval of −0.02729 to +0.01153.\
> \
> Neither superiority nor equivalence has been established.\
> \
> The backlog ablation also produced essentially identical forecasting performance.\
> \
> After the likelihood and numerical issues are addressed, reassess these comparisons using development data.\
> \
> Two optional explanatory diagnostics were identified:\
> \
> \- Supply true unfinished DB work \\(W_0\\) to the forecaster in a strictly evaluator-only development diagnostic to investigate whether accurate backlog information would improve risk forecasts.\
> \- Compare performance across the existing four 30-second windows to investigate whether the predictive value of initial backlog decreases over time.\
> \
> These are optional diagnostics, not changes to the approved scientific endpoint.\
> \
> \## Researcher discussion — important insights\
> \
> We reviewed the development findings conceptually and established the following:\
> \
> \*\*1. Outbox backlog is an ambiguous signal.\*\*\
> \
> Both database contention and slow downstream publication can reduce completed mark throughput and increase pending events.\
> \
> Slow publishing can also reduce the publisher's database claim/mark activity while application writes remain healthy.\
> \
> \*\*2. Likelihood error and Monte Carlo error are different.\*\*\
> \
> More particles can reduce sampling error but cannot repair systematically incorrect observation probabilities.\
> \
> \*\*3. Hidden-state accuracy and deployment-risk accuracy are different objectives.\*\*\
> \
> More accurate estimates of unfinished DB work do not necessarily improve incremental promotion-risk forecasts.\
> \
> Errors that change hold and promote risks equally may cancel in the signed increment.\
> \
> \*\*4. Initial backlog may have a short-lived effect but remain decision-relevant.\*\*\
> \
> The frozen 120-second endpoint classifies the entire continuation as a breach if any one of its four 30-second windows exceeds the 5% deadline-miss threshold.\
> \
> Therefore, an early disturbance can determine the overall outcome even if the initial queue clears quickly.\
> \
> \*\*5. Negative results are acceptable.\*\*\
> \
> If a validated and numerically stable PF does not outperform temporal history, that is a legitimate research finding.\
> \
> Do not tune the method solely to manufacture a positive result.\
> \
> \## Required workflow\
> \
> Continue using:\
> \
> \*\*Issue → Investigation → Scientific explanation → Proposed correction → Review → Implementation → Development validation → Independent verification.\*\*\
> \
> Start with \*\*issue #15\*\*.\
> \
> For each issue:\
> \
> 1\. Reproduce and understand the existing evidence.\
> 2\. Identify the smallest relevant scientific or numerical problem.\
> 3\. Present a concise explanation and recommended solution.\
> 4\. Obtain approval before materially changing the scientific model.\
> 5\. Implement focused changes with regression tests.\
> 6\. Retain reproducibility receipts and before/after development results.\
> 7\. Report unresolved failures explicitly.\
> \
> Avoid reopening the full design grill or introducing additional estimators, ablations or workload scenarios.\
> \
> \## Non-negotiable boundaries\
> \
> \- The frozen physical simulator remains unchanged.\
> \- Decisions 1–11 remain authoritative unless a material issue requires explicit revision.\
> \- The nearest-neighbour estimator remains out of scope.\
> \- The four existing direct baselines remain.\
> \- The agreed queue-state ablation remains.\
> \- All inference uses time-causal, controller-permitted outbox observations.\
> \- Evaluator ground truth remains private during forecasting.\
> \- The protected evaluation set must not be generated or accessed.\
> \- Method lock remains withheld until the validation requirements are satisfied.\
> \- The December 15 internal project completion target remains important.\
> \
> \## Immediate next step\
> \
> Please inspect the merged \`main\` branch and \*\*issue #15\*\*.\
> \
> Conduct a focused, evidence-led diagnostic review of the observation-likelihood calibration failure.\
> \
> I want to understand:\
> \
> 1\. Exactly which conditional probability distributions are failing.\
> 2\. Why the failures occur under the existing simulation.\
> 3\. Whether this represents model misspecification, a coding defect, an unsupported approximation or some combination.\
> 4\. The smallest scientifically justified correction.\
> 5\. How we can verify improvement without compromising our protected evaluation.\
> \
> \*\*Do not implement changes yet.\*\*\
> \
> First return a concise diagnosis, your recommended correction and a bounded validation plan for approval.

<details><summary>2 previous messages</summary>

> I’ll trace issue #15 from the retained fold results back to the fitted likelihood and its diagnostics, then reproduce the development evidence before recommending a correction.
>
> <details><summary>Explored 9 files, a search, 2 lists, ran 6 commands</summary>
>
> - Ran `pwd; git status -sb; git log -1 --oneline; ls -a; ls [TMP] | head`
>
> - Ran `gh issue view 15 --repo alistairkung/particle-filter-deployment-gate --json title,body; git ls-remote origin refs/heads/main`
>
> - Ran `git fetch origin main && git diff --stat HEAD FETCH_HEAD -- particle_filter simulator && git show -s --oneline FETCH_HEAD; cat particle_filter/model/{likelihood,emission_families,outbox_support}.py`
>
> - Ran `git fetch origin main && git diff --stat HEAD FETCH_HEAD && git show -s --oneline FETCH_HEAD`
>
> <details><summary>Explored 9 files, a search, 2 lists</summary>
>
> - Read `./particle_filter/validation/emission_diagnostics.py`
> - Read `./particle_filter/results/development/TEACHER_VALIDATION.md`
> - Read `./particle_filter/validation/teacher_validation.py`
> - Read `./particle_filter/validation/development.py`
> - Listed files in `147627d`
> - Read `./particle_filter/validation/development_replay.py`
> - Read `./particle_filter/results/development/teacher/summary.json`
> - Read `./telemetry_sufficiency/plant.py`
> - Read `./feasibility_pilot/configs/pilot.toml`
> - Searched for `publisher|def mark|def claim|admission|write` in `replay.py`
> - Read `./particle_filter/results/development/phase_challenge.md`
> - Listed files in `teacher`
>
> </details>
>
> - Ran `run=$(mktemp -d [TMP]/pf-issue15-XXXXXX)
> echo "$run"
> VECLIB_MAXIMUM_THREADS=1 MPLCONFIGDIR="$run/mpl" feasibility_pilot/.venv/bin/python -m particle_filter.validation.teacher_validation "$run/teacher" --workers 4 > "$run/stdout"`
>
> - Ran `cat > [TMP]/pf-issue15-Xz4TCA/probe.py <<'PY'
> from concurrent.futures import ProcessPoolExecutor
> from collections import defaultdict
> import numpy as np
> from scipy.special import expit,log_expit
> from particle_filter.validation.development import development_inventory,replay_root,training_samples,fit_fold
> from particle_filter.model.likelihood import _context_columns
> from particle_filter.validation.emission_diagnostics import _pending_survival
> from particle_filter.model.emission_families import nb_log_parameters
>
> def inspect(arg):
>  f,roots,reps=arg
>  fit=fit_fold([r for r in roots if r.fold!=f],reps)
>  m=fit.likelihood;t=fit.thresholds['C'][1]
>  data=[(c,r) for root in roots if root.fold==f for c,r in training_samples([reps[root.key]]) if c.regime=='C']
>  cs,rs=zip(*data);reg,base,prev,_=_context_columns(cs)
>  marks=np.array([round(r.publication_throughput_per_s*5) for r in rs]); n=np.array([r.pending_count for r in rs]);low=np.maximum(0,prev-marks)
>  x=m.designs[1].matrix(reg,np.column_stack((base,marks))); mu=x@m.nb[:-1]; logpos=log_expit(-x@m.hurdle); pred=_pending_survival(np.floor(t)-low,logpos,mu,m.nb[-1]); pos=n>low
>  # substitute observed hurdle outcome and preserve its fitted positive-count law
>  givenpos=np.where(low>t,1.,pos*_pending_survival(np.floor(t)-low,np.zeros_like(mu),mu,m.nb[-1]))
>  additions=n+marks-prev
>  rows=np.c_[n>t,pred,givenpos,pos,np.exp(logpos),low,prev,marks,additions,n]
>  return f,rows.reshape(-1,6,rows.shape[1]), int(t),marks.min(),marks.max()
> if __name__=='__main__':
>  roots=development_inventory()
>  with ProcessPoolExecutor(4) as pool:
>   reps=dict(zip((r.key for r in roots),pool.map(replay_root,roots,chunksize=8)))
>  with ProcessPoolExecutor(4) as pool:
>   out=list(pool.map(inspect,[(f,roots,reps) for f in range(5)]))
>  for f,rows,t,mi,ma in out: print(f,t,mi,ma,rows.mean(axis=(0,1)).round(4))
>  print('by C interval',np.concatenate([r[1] for r in out]).mean(axis=0).round(4))
> PY
> PYTHONPATH=. VECLIB_MAXIMUM_THREADS=1 feasibility_pilot/.venv/bin/python [TMP]/pf-issue15-Xz4TCA/probe.py > [TMP]/pf-issue15-Xz4TCA/probe.txt`
>
> </details>
</details>

> \# AIMS5701 Particle Filtering — Post-Merge Handover\
> \
> \## Current status\
> \
> \*\*PR #14 has been merged into \`main\`.\*\*\
> \
> The bootstrap particle-filter implementation, researcher-friendly code structure, four named experiment configurations, development validation infrastructure and reproducibility evidence are now part of the main branch.\
> \
> The structural refactor was reviewed and approved. Its scientific outputs were verified as equivalent to the pre-refactor implementation.\
> \
> The implementation is complete, but \*\*the scientific method is not yet validated or locked\*\*.\
> \
> \### Completed work\
> \
> \- Frozen FIFO simulator and feasibility pilot.\
> \- Outbox telemetry-sufficiency study.\
> \- Scientific specification and Decisions 1–11.\
> \- Bootstrap particle filter with joint hidden state \\((Z_t,W_t)\\).\
> \- Fitted joint outbox observation likelihood.\
> \- Matched 25% hold / 60% promote forecasts.\
> \- Four existing direct prediction baselines.\
> \- Regime-conditional unfinished-work ablation.\
> \- Transition half-life sensitivity configurations.\
> \- Development-only experiments, tests and reproducibility evidence.\
> \- Researcher-oriented \`particle_filter/model/\` package and \`filter.py\` structure.\
> \
> Do not reopen these design decisions without a material scientific reason.\
> \
> \## New GitHub issues\
> \
> We have created three focused follow-up issues under the existing implementation tracker, #12.\
> \
> \### Issue #15 — Observation-likelihood calibration\
> \
> https\://github.com/alistairkung/particle-filter-deployment-gate/issues/15\
> \
> \*\*Priority: First. Scientific validation blocker.\*\*\
> \
> Development validation found systematic errors in the fitted outbox observation likelihood.\
> \
> In three flagged slow-publisher folds, the predicted high-backlog frequency was 15–16%, compared with 8.3–9.0% observed.\
> \
> Seventeen frequency or serial-residual checks were flagged across multiple folds, including in diagnostics supplied with true development hidden states.\
> \
> Investigate which conditional likelihood components produce the discrepancy, particularly pending-excess counts and age-conditioned publication delays.\
> \
> Reproduce the existing evidence before proposing changes.\
> \
> Any correction must have a scientific justification, not merely improve the PF's comparison score.\
> \
> \### Issue #16 — Particle stability and convergence\
> \
> https\://github.com/alistairkung/particle-filter-deployment-gate/issues/16\
> \
> \*\*Priority: Second. Numerical validation blocker.\*\*\
> \
> Increasing the particle count from 128 to 256 failed the approved stability criteria.\
> \
> The largest RMS change in a regime-C probability was 0.438, compared with the 0.03 tolerance.\
> \
> Investigate particle degeneracy, effective sample size, resampling behaviour, regime extinction, seed sensitivity and Monte Carlo convergence.\
> \
> Distinguish numerical instability from observation-model misspecification.\
> \
> Do not assume that simply increasing the particle count will correct a biased likelihood.\
> \
> Select computational budgets using development evidence and the existing project constraints.\
> \
> \### Issue #17 — Forecasting performance and backlog contribution\
> \
> https\://github.com/alistairkung/particle-filter-deployment-gate/issues/17\
> \
> \*\*Priority: Third. Scientific interpretation.\*\*\
> \
> The initial 36-root development panel reported:\
> \
> \| Method | Signed incremental-risk MSE |\
> \|---|---:|\
> \| Temporal-history predictor | 0.19106 |\
> \| Full particle filter | 0.19915 |\
> \| PF without history-specific backlog | 0.19906 |\
> \
> The temporal-minus-PF paired gain was −0.00809, with a 95% interval of −0.02729 to +0.01153.\
> \
> Neither superiority nor equivalence has been established.\
> \
> The backlog ablation also produced essentially identical forecasting performance.\
> \
> After the likelihood and numerical issues are addressed, reassess these comparisons using development data.\
> \
> Two optional explanatory diagnostics were identified:\
> \
> \- Supply true unfinished DB work \\(W_0\\) to the forecaster in a strictly evaluator-only development diagnostic to investigate whether accurate backlog information would improve risk forecasts.\
> \- Compare performance across the existing four 30-second windows to investigate whether the predictive value of initial backlog decreases over time.\
> \
> These are optional diagnostics, not changes to the approved scientific endpoint.\
> \
> \## Researcher discussion — important insights\
> \
> We reviewed the development findings conceptually and established the following:\
> \
> \*\*1. Outbox backlog is an ambiguous signal.\*\*\
> \
> Both database contention and slow downstream publication can reduce completed mark throughput and increase pending events.\
> \
> Slow publishing can also reduce the publisher's database claim/mark activity while application writes remain healthy.\
> \
> \*\*2. Likelihood error and Monte Carlo error are different.\*\*\
> \
> More particles can reduce sampling error but cannot repair systematically incorrect observation probabilities.\
> \
> \*\*3. Hidden-state accuracy and deployment-risk accuracy are different objectives.\*\*\
> \
> More accurate estimates of unfinished DB work do not necessarily improve incremental promotion-risk forecasts.\
> \
> Errors that change hold and promote risks equally may cancel in the signed increment.\
> \
> \*\*4. Initial backlog may have a short-lived effect but remain decision-relevant.\*\*\
> \
> The frozen 120-second endpoint classifies the entire continuation as a breach if any one of its four 30-second windows exceeds the 5% deadline-miss threshold.\
> \
> Therefore, an early disturbance can determine the overall outcome even if the initial queue clears quickly.\
> \
> \*\*5. Negative results are acceptable.\*\*\
> \
> If a validated and numerically stable PF does not outperform temporal history, that is a legitimate research finding.\
> \
> Do not tune the method solely to manufacture a positive result.\
> \
> \## Required workflow\
> \
> Continue using:\
> \
> \*\*Issue → Investigation → Scientific explanation → Proposed correction → Review → Implementation → Development validation → Independent verification.\*\*\
> \
> Start with \*\*issue #15\*\*.\
> \
> For each issue:\
> \
> 1\. Reproduce and understand the existing evidence.\
> 2\. Identify the smallest relevant scientific or numerical problem.\
> 3\. Present a concise explanation and recommended solution.\
> 4\. Obtain approval before materially changing the scientific model.\
> 5\. Implement focused changes with regression tests.\
> 6\. Retain reproducibility receipts and before/after development results.\
> 7\. Report unresolved failures explicitly.\
> \
> Avoid reopening the full design grill or introducing additional estimators, ablations or workload scenarios.\
> \
> \## Non-negotiable boundaries\
> \
> \- The frozen physical simulator remains unchanged.\
> \- Decisions 1–11 remain authoritative unless a material issue requires explicit revision.\
> \- The nearest-neighbour estimator remains out of scope.\
> \- The four existing direct baselines remain.\
> \- The agreed queue-state ablation remains.\
> \- All inference uses time-causal, controller-permitted outbox observations.\
> \- Evaluator ground truth remains private during forecasting.\
> \- The protected evaluation set must not be generated or accessed.\
> \- Method lock remains withheld until the validation requirements are satisfied.\
> \- The December 15 internal project completion target remains important.\
> \
> \## Immediate next step\
> \
> Please inspect the merged \`main\` branch and \*\*issue #15\*\*.\
> \
> Conduct a focused, evidence-led diagnostic review of the observation-likelihood calibration failure.\
> \
> I want to understand:\
> \
> 1\. Exactly which conditional probability distributions are failing.\
> 2\. Why the failures occur under the existing simulation.\
> 3\. Whether this represents model misspecification, a coding defect, an unsupported approximation or some combination.\
> 4\. The smallest scientifically justified correction.\
> 5\. How we can verify improvement without compromising our protected evaluation.\
> \
> \*\*Do not implement changes yet.\*\*\
> \
> First return a concise diagnosis, your recommended correction and a bounded validation plan for approval.

<details><summary>2 previous messages</summary>

> I’ll use the diagnosing-bugs skill to check whether the failure comes from the fitted distributions, the diagnostic calculation, or the state approximation. The merged source matches the checkout, and the development-only replay is already under way.
>
> The replay reproduced all 17 flags. When I condition on the actual mark count, the slow-publisher backlog bias barely changes. Substituting the observed hurdle outcome also leaves it unchanged. That localises the main count error to how the model distributes positive pending excess.
</details>

## Diagnosis for issue #15

The main calibration failure is in **the size of positive pending excess under the slow publisher**. I reran the merged `main` source at `2b492da` on all 1,200 development roots. The 14,400 interval records matched the retained run exactly, and all 17 repeated flags reproduced. [Issue #15](https://github.com/alistairkung/particle-filter-deployment-gate/issues/15) · [Fold evidence](https://github.com/alistairkung/particle-filter-deployment-gate/tree/2b492da/particle_filter/results/structure-refactor/teacher)

| Likelihood factor | What failed |
|---|---|
| Ending pending count given marks | In the three flagged slow-publisher folds, the predicted high-backlog frequency was **15.0–16.0%**, versus **8.3–9.0%** observed. Conditioning on the actual mark count left almost the same gap. Every slow-publisher interval had positive excess, and forcing the hurdle open made negligible difference. The fitted distribution above the hurdle accounts for the gap. |
| Completed delay given age and counts | In two slow-publisher folds with oldest pending age in **(2, 5] s**, **65.4%** of median delays fell in **(0.5, 2] s**, versus about **53%** predicted. This is a feasible band under the FIFO bounds. Reference and elevated-background histories also had repeated conditional-delay errors. Oldest age itself had no repeated teacher-forced flag. |
| Completed mark count and count residuals | Mark residuals had negative lag-one products in every reference and elevated-background fold. Pending-count residuals had positive lag-one products in every slow-publisher fold and two elevated-background folds. The fitted context leaves serial dependence that can affect how much evidence accumulates across readings. |

The physical accounting explains the dominant error. With a fresh starting count, ending pending equals **starting pending + new commits − marks**. Once the slow publisher has enough inherited rows to cover the interval’s marks, positive excess above the physical lower bound is exactly the number of new commits. Across the final five slow-publisher intervals, commits averaged **200–201 per interval**, with a standard deviation of about **14–15**. The fitted excess mean rose from **193 to 253**, and its predictive standard deviation rose from **169 to 221**. The current regression lets accumulated backlog drive its estimate of new commits and shares one dispersion parameter across regimes. This is direct evidence of **conditional model misspecification**. The replay found no support or alignment defect that explains it. The causes of the timing and serial errors remain open. [Likelihood features](./particle_filter/model/likelihood.py:34) · [Pending-excess fit](./particle_filter/model/emission_families.py:96)

## Recommended correction for approval

Change only the **positive-excess component for a slow-publisher particle with a fresh starting count**. Fit the negative-binomial law on the implied number of new commits, give that law its own dispersion, and map it back to pending excess using conservation and the existing hurdle. This also handles intervals where some marks consume newly committed rows. Use the existing count law when the starting count is stale or missing. The proposal uses the particle’s hypothesised regime and time-causal outbox information. It adds no latent state or intervention clock.

## Bounded development validation

1. Test conservation, truncation and normalisation, including cases where marks exceed the starting count and where a reading is stale or absent.
2. Refit the single candidate on the same five training folds. On held-out roots, compare observed-mark conditional tail error, the original mark-integrated backlog check and conditional log score. Use the existing tail thresholds and whole-root intervals. Check both the penultimate and final slow-publisher intervals so opposite errors cannot cancel.
3. Rerun the existing teacher-forced and sequential diagnostics. Require repeatable improvement in the targeted count error and check for material regressions elsewhere. Report remaining delay and serial flags explicitly. Select on likelihood calibration, independently of forecast performance.

This is the proposed scope for approval. Method lock remains withheld, and the protected evaluation remains gated.

> **Issue #15 — Targeted likelihood correction APPROVED.**
>
>
>
> I approve the proposed bounded correction to the positive pending-excess likelihood for slow-publisher particles with a fresh starting pending count.
>
>
>
> The diagnosis provides a clear scientific justification: the existing positive-excess regression appears to overstate the mean and dispersion of new commits as inherited backlog accumulates.
>
> ### Approved scope
>
> - Fit a regime-C-specific negative-binomial law for the implied new-commit count where the starting pending count is fresh.
> - Use the exact pending-count conservation identity to map the commit-count distribution back into the existing pending-excess likelihood.
> - Preserve the approved hurdle formulation and physical support constraints, including cases where marks exceed the starting pending count.
> - Retain the existing likelihood for stale or missing starting counts.
> - Keep the bootstrap filter, hidden state, regime transitions, matched forecasting and frozen simulator unchanged.
>
> ### Validation requirements
>
> 1. Add deterministic tests for count conservation, probability normalisation, truncation, zero excess and marks exceeding inherited pending count.
> 2. Refit using the existing five root-disjoint development folds.
> 3. Compare held-out conditional log scores and both observed-mark and mark-integrated backlog-tail frequencies.
> 4. Examine the penultimate and final slow-publisher intervals separately.
> 5. Check for material regressions under A and B, and in other likelihood components.
> 6. Rerun teacher-forced and sequential diagnostics.
> 7. Preserve and report outstanding conditional-delay and serial-residual failures.
> 8. Retain reproducible before/after evidence and request independent scientific verification.
>
> ### Scientific boundaries
>
> Select and evaluate this correction based on likelihood calibration, **not whether PF forecasts outperform temporal history**.
>
>
>
> Do not add new latent states, introduce another estimator, alter simulator physics or access protected roots.
>
>
>
> Method lock remains withheld.
>
>
>
> Please implement this correction on a focused issue #15 branch, run the bounded development validation and return a PR with quantitative before/after evidence.
>
>
>
> Do not merge automatically.

<details><summary>14 previous messages</summary>

> I’ll implement the approved correction on an issue #15 branch, then rerun the same development folds and compare calibration with the merged baseline. I’ll request independent scientific verification once the evidence is ready.
>
> <details><summary>Edited 5 files, explored 2 files, a search, ran 7 commands</summary>
>
> - Ran `cat [HOME]/.agents/skills/{code-review,pr}/SKILL.md; rg -n 'def |add_argument' particle_filter/validation/{sequential_validation,validation_report}.py; ls particle_filter/tests`
>
> - Ran `git status -sb; git log -3 --oneline origin/main; cat docs/agents/issue-tracker.md; cat CODE_STYLE.md | tail -33; ls [TMP]/pf-issue15-Xz4TCA`
>
> - Ran `git switch -c codex/issue-15-pending-excess origin/main`
>
> <details><summary>Explored 2 files, a search</summary>
>
> - Read `./particle_filter/tests/test_emissions.py`
> - Searched for `Emission\(|\.nb\b|\.hurdle\b|fit_pending\(` in `particle_filter`
> - Read `./particle_filter/validation/validation_report.py`
>
> </details>
>
> - Wrote `./particle_filter/model/emission_families.py` (+77 -18)
>
> - Wrote `./particle_filter/model/likelihood.py` (+45 -11)
>
> - Wrote `./particle_filter/model/emission_families.py` (+6 -3)
>
> - Wrote `./particle_filter/model/likelihood.py` (+1 -1)
>
> - Wrote `./particle_filter/validation/emission_diagnostics.py` (+14 -42)
>
> - Wrote `./particle_filter/validation/teacher_validation.py` (+48 -0)
>
> - Ran `ruff format particle_filter/model/{likelihood,emission_families}.py particle_filter/validation/{emission_diagnostics,teacher_validation}.py && ruff check particle_filter && feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests`
>
> - Wrote `./particle_filter/validation/emission_diagnostics.py` (+1 -1)
>
> - Wrote `./particle_filter/tests/test_emissions.py` (+67 -0)
>
> - Ran `ruff format particle_filter/tests/test_emissions.py && feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_emissions.py`
>
> - Ran `git diff --stat; rg -n 'case|SMOOTH|fit_cache' particle_filter/validation/sequential_validation.py`
>
> - Ran `mktemp -d [TMP]/pf15-validation-XXXXXX`
>
> </details>
>
> <details><summary>Edited a file, ran 4 commands</summary>
>
> - Ran `sed -n '85,124p' particle_filter/SCIENTIFIC_SPEC.md; git diff --stat; rg -n 'protocol_digest|physical_digest' particle_filter/validation/phase_challenge.py; cat .gitignore 2>/dev/null`
> - Ran `.venv/bin/python -m pytest -q tests`
> - Wrote `./particle_filter/SCIENTIFIC_SPEC.md` (+4 -0)
> - Ran `git diff --check; ls -lh [TMP]/pf15-validation-Zey6xW/{teacher,sequential}; git status -sb`
> - Ran `feasibility_pilot/.venv/bin/python -m doctest particle_filter/SCIENTIFIC_SPEC.md && feasibility_pilot/.venv/bin/python -m pytest -q simulator/tests telemetry_sufficiency/tests particle_filter/tests && ruff check particle_filter && git diff --check`
>
> </details>
>
> The deterministic tests pass for conservation, truncation and fallback to the existing law. The fitted commit-count term uses boundary work for its mean. Starting backlog enters through conservation and the existing hurdle. Both development reruns are under way.
>
> <details><summary>Edited 2 files, ran 5 commands</summary>
>
> - Ran `ls -lh [TMP]/pf15-validation-Zey6xW/{teacher,sequential}; git diff -- particle_filter/model/emission_families.py`
> - Ran `VECLIB_MAXIMUM_THREADS=1 MPLCONFIGDIR=[TMP]/pf15-validation-Zey6xW/mpl feasibility_pilot/.venv/bin/python -m particle_filter.validation.teacher_validation [TMP]/pf15-validation-Zey6xW/teacher --workers 4 > [TMP]/pf15-validation-Zey6xW/teacher.stdout`
> - Wrote `./particle_filter/model/emission_families.py` (+22 -7)
> - Wrote `./particle_filter/tests/test_emissions.py` (+3 -2)
> - Ran `ruff format particle_filter/model/emission_families.py particle_filter/tests/test_emissions.py && feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_emissions.py`
> - Wrote `./particle_filter/model/emission_families.py` (+5 -7)
> - Ran `ruff check particle_filter && feasibility_pilot/.venv/bin/python -m pytest -q particle_filter/tests/test_emissions.py
> feasibility_pilot/.venv/bin/python - <<'PY'
> from particle_filter.model.emission_families import positive_nb_logmass
> import numpy as np
> rng=np.random.default_rng(123)
> n=100000
> mass=positive_nb_logmass(rng.integers(1,401,n),rng.uniform(-100,40,n),rng.uniform(-8,10,n),rng.integers(0,98,n))
> assert np.all(np.isfinite(mass))
> print('100,000 finite truncated log masses within stress bounds')
> PY`
> - Wrote `./particle_filter/tests/test_emissions.py` (+6 -2)
> - Ran `mktemp -d [TMP]/pf15-validation-XXXXXX`
>
> </details>
>
> Independent verification found a numerical edge case in the truncated count law. In extremely small tails, the first implementation could return a non-finite likelihood. I replaced that calculation, added a regression test, and restarted both development runs against the corrected source.
>
> <details><summary>Ran 5 commands</summary>
>
> - Ran `git diff --check; gh repo view --json nameWithOwner; git diff --numstat; cat particle_filter/results/structure-refactor/README.md`
> - Ran `feasibility_pilot/.venv/bin/python -m doctest particle_filter/SCIENTIFIC_SPEC.md && feasibility_pilot/.venv/bin/python -m pytest -q simulator/tests telemetry_sufficiency/tests particle_filter/tests && ruff check particle_filter && git diff --check`
> - Ran `cat > [TMP]/pf15-validation-Yhzbmk/compare.py <<'PY'
> from pathlib import Path
> import json
> from math import isclose
> from statistics import mean
> from hashlib import sha256
>
> after = Path(__file__).parent
> before = Path('particle_filter/results/structure-refactor')
> def read(path):
>     return json.loads(path.read_text())
> keys = 'integrated_before integrated_after given_marks_before given_marks_after'.split()
> for i in range(5):
>     path = after / f'teacher/fold-{i}.json'
>     if not path.exists(): continue
>     old = read(before / f'teacher/fold-{i}.json')
>     new = read(path)
>     assert old['training_digest'] == new['training_digest']
>     assert old['thresholds'] == new['thresholds']
>     for r in 'AB':
>         assert old['diagnostics'][r].keys() == new['diagnostics'][r].keys()
>         for name, values in old['diagnostics'][r].items():
>             actual = new['diagnostics'][r][name]
>             for field, x in values.items():
>                 y = actual[field]
>                 if type(x) == list:
>                     assert all(isclose(a,b,abs_tol=1e-12) for a,b in zip(x,y))
>                 elif x is not None:
>                     assert isclose(x,y,abs_tol=1e-12), (i,r,name,field,x,y)
>                 else:
>                     assert y is None
>         assert new['pending_comparison'][r]['conditional_log_mass_after_minus_before']['observed'] == new['pending_comparison'][r]['conditional_log_mass_after_minus_before']['predicted']
>     c = new['pending_comparison']['C']
>     for name in old['diagnostics']['C']:
>         if name.startswith(('mark_', 'age_', 'delay_')) or name=='empty':
>             assert isclose(old['diagnostics']['C'][name]['predicted'],new['diagnostics']['C'][name]['predicted'],abs_tol=1e-12), name
>     assert isclose(old['diagnostics']['C']['backlog_tail']['predicted'],c['integrated_before']['predicted'], abs_tol=1e-12)
>     print(i, 'baseline verified; C tail', *[round(c[k]['predicted'],5) for k in keys], 'observed', round(c[keys[0]]['observed'],5),'C scores',c['conditional_log_mass_after_minus_before'])
> paths = sorted((after/'teacher').glob('fold-*.json'))
> if len(paths)==5:
>     c = [read(p)['pending_comparison']['C'] for p in paths]
>     for prefix in ['', 'penultimate_', 'final_']:
>         names = [prefix+k for k in keys]
>         n = names[0]
>         log = [v[prefix+'conditional_log_mass_after_minus_before'] for v in c]
>         print(prefix or 'all','tail obs, integrated before/after, given-marks before/after',
>               *(round(x,6) for x in [mean(v[n]['observed'] for v in c)] + [mean(v[k]['predicted'] for v in c) for k in names]),
>               'logmass before/after', *(round(mean(v[k] for v in log),4) for k in ('predicted','observed')))
> for section, receipt in [('teacher','summary.json'),('sequential','sequential.json')]:
>     path=after / section / receipt
>     if not path.exists(): continue
>     new,old=read(path),read(before/section/receipt)
>     for i,h in new['fold_evidence'].items():
>         fp=path.with_name(f'fold-{i}.json')
>         assert sha256(fp.read_bytes()).hexdigest()==h
>         if section=='sequential':
>             original=read(before / section / fp.name)
>             current=read(fp)
>             assert original['held_out']==current['held_out']
>             assert original['training_digest']==current['training_digest']
>     attr='flags' if section=='sequential' else 'repeatable_discrepancies'
>     identity=lambda d: tuple(d[k] for k in ('regime','quantity','direction'))
>     a,b=([{identity(v):v['folds'] for v in r[attr]} for r in (old,new)])
>     print(section, len(a),len(b))
>     print('resolved', sorted(a.keys()-b.keys()))
>     print('new', sorted(b.keys()-a.keys()))
>     print('still flagged', b)
> PY
> python3 [TMP]/pf15-validation-Yhzbmk/compare.py
> ls -lh [TMP]/pf15-validation-Yhzbmk/{teacher,sequential}`
> - Ran `git add particle_filter/SCIENTIFIC_SPEC.md particle_filter/model/emission_families.py particle_filter/model/likelihood.py particle_filter/tests/test_emissions.py particle_filter/validation/emission_diagnostics.py particle_filter/validation/teacher_validation.py && git diff --cached --check && git commit -m 'Calibrate positive pending excess through slow-publisher commit counts' -m 'Refs #15'`
> - Ran `python3 [TMP]/pf15-validation-Yhzbmk/compare.py; ls -lh [TMP]/pf15-validation-Yhzbmk/{teacher,sequential}; git diff --exit-code origin/main -- simulator particle_filter/filter.py particle_filter/forecast.py particle_filter/configs`
>
> </details>
>
> The first four held-out folds show the slow-publisher tail moving much closer to the observed frequency. Conditional log mass improved by roughly two nats per interval in each fold. The independent reviewer also confirmed that the reference and elevated-background teacher-forced diagnostics match the baseline.
>
> <details><summary>Edited a file, ran 7 commands</summary>
>
> - Ran `VECLIB_MAXIMUM_THREADS=1 MPLCONFIGDIR=[TMP]/pf15-validation-Yhzbmk/mpl feasibility_pilot/.venv/bin/python -m particle_filter.validation.teacher_validation [TMP]/pf15-validation-Yhzbmk/teacher --workers 4 > [TMP]/pf15-validation-Yhzbmk/teacher.stdout`
> - Ran `python3 [TMP]/pf15-validation-Yhzbmk/compare.py; ls -lh [TMP]/pf15-validation-Yhzbmk/sequential; git status -sb`
> - Ran `VECLIB_MAXIMUM_THREADS=1 MPLCONFIGDIR=[TMP]/pf15-validation-Zey6xW/mpl feasibility_pilot/.venv/bin/python -m particle_filter.validation.sequential_validation [TMP]/pf15-validation-Zey6xW/sequential --workers 4`
> - Ran ````evidence=particle_filter/results/issue-15
> mkdir -p "$evidence/teacher" "$evidence/sequential"
> cp [TMP]/pf15-validation-Yhzbmk/teacher/*.json [TMP]/pf15-validation-Yhzbmk/teacher/*.png "$evidence/teacher/"
> python3 - <<'PY'
> import gzip, hashlib, json
> from pathlib import Path
> p = Path('[TMP]/pf15-validation-Yhzbmk') / 'teacher'
> digests = {
>  name.name: hashlib.sha256(gzip.decompress(name.read_bytes())).hexdigest()
>  for name in sorted(p.glob('intervals-*.jsonl.gz'))
> }
> assert len(digests) == 5
> out = Path('particle_filter/results/issue-15/teacher/interval-payload-digests.json')
> out.write_text(json.dumps(digests, indent=2) + '\n')
> PY
> cat > "$evidence/README.md" <<'EOF'
> # Issue #15 development validation
>
> The correction fits the positive part of the slow-publisher pending-count law on implied new commits when the starting reading is fresh. The comparison uses the same 1,200 roots, 14,400 readings, five training inventories and fold-specific tail thresholds as merged baseline `2b492da`. The corrected source is `e78c582`. All comparisons use development data. The likelihood decision is based on calibration and conditional log mass. [Issue #15](https://github.com/alistairkung/particle-filter-deployment-gate/issues/15) · [Approved likelihood](../../SCIENTIFIC_SPEC.md#slow-publisher-pending-count-correction) · [Baseline receipts](../structure-refactor/)
>
> ## Teacher-forced validation
>
> Each row uses the fold-specific training threshold for the ending pending count. The penultimate and final labels are evaluator-only strata. Each pools 400 slow-publisher histories. The overall row pools all six slow-publisher intervals per history.
>
> | Slow-publisher intervals | Observed tail | Predicted tail with marks integrated, before → after | Predicted tail given observed marks, before → after | Mean conditional pending log mass, before → after (nats) |
> |---|---:|---:|---:|---:|
> | All | 10.08% | 15.93% → 9.86% | 16.18% → 10.00% | −6.125 → −4.075 |
> | Penultimate | 0.75% | 25.99% → 0.18% | 26.52% → 0.34% | −6.168 → −4.116 |
> | Final | 59.75% | 51.00% → 58.97% | 51.37% → 59.69% | −6.176 → −4.055 |
>
> The paired gain in mean conditional log mass was positive in all five folds. Lower whole-root 95% interval bounds ranged from +1.912 to +2.038 nats per interval. Each fold receipt records the paired log-mass difference and whole-root 95% intervals for the frequency errors under `pending_comparison`. For log mass, the receipt fields `observed` and `predicted` contain corrected and baseline log mass respectively, so `error_ci95` is the interval for the paired gain. The baseline calculation uses the original fitted pending law and reproduces the archived mark-integrated tail and interval in each fold. [Teacher receipt and remaining flags](teacher/summary.json)
>
> The repeated flags fell from 17 to 15. The backlog tail and positive lag-one pending residual no longer triggered under the slow publisher. Conditional delay flags persist in all regimes. The lag-one mark residual flags in A/B and the pending residual flag in B persist. The full A/B teacher-forced diagnostics, along with C mark, empty and timing diagnostics, reproduced the baseline to within `1e-12`. All corrected interval log masses were finite. [Teacher diagnostic plot](teacher/tail-and-serial-residuals.png)
>
> ## Reproduce
>
> From the repository root with the pinned study environment, use a fresh output directory.
>
> ```sh
> PYTHON=feasibility_pilot/.venv/bin/python
> RUN=$(mktemp -d)
> VECLIB_MAXIMUM_THREADS=1 "$PYTHON" -m particle_filter.validation.teacher_validation "$RUN/teacher" --workers 4
> VECLIB_MAXIMUM_THREADS=1 "$PYTHON" -m particle_filter.validation.sequential_validation "$RUN/sequential" --workers 4
> ```
>
> The producer receipts bind the source and fold files. The interval digest manifest hashes the decompressed teacher records, so compression timestamps do not affect reproduction. [Teacher payload digests](teacher/interval-payload-digests.json)
> EOF
> git diff --check
> ls -lh [TMP]/pf15-validation-Yhzbmk/sequential````
> - Wrote `./particle_filter/README.md` (+1 -1)
> - Ran `git diff --check; ls -lh [TMP]/pf15-validation-Yhzbmk/sequential; git diff origin/main --stat; git log -2 --oneline`
> - Ran `ps -axo pid,etime,%cpu,command | rg 'pf15-validation|spawn_main' | head -25`
> - Ran `cp particle_filter/results/structure-refactor/phase_challenge.json [TMP]/pf15-validation-Yhzbmk/phase_challenge.json
> ls -lh [TMP]/pf15-validation-Yhzbmk/sequential
> rg -n 'def model_digest|cache-fits|save' particle_filter/validation/teacher_validation.py | tail -12
> git status --short`
>
> </details>
>
> All five teacher-forced folds are complete. The pooled slow-publisher backlog-tail prediction moved from 15.93% to 9.86%, against 10.08% observed. Conditional-delay errors and some serial-residual flags persist. The sequential rerun will show how those discrepancies behave when the filter estimates the state.
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran `ls -lh [TMP]/pf15-validation-Yhzbmk/sequential; git diff origin/main --name-only; feasibility_pilot/.venv/bin/python -m doctest particle_filter/SCIENTIFIC_SPEC.md; git diff --check`
> - Ran `VECLIB_MAXIMUM_THREADS=1 MPLCONFIGDIR=[TMP]/pf15-validation-Yhzbmk/mpl feasibility_pilot/.venv/bin/python -m particle_filter.validation.sequential_validation [TMP]/pf15-validation-Yhzbmk/sequential --workers 4`
> - Ran `MPLCONFIGDIR=[TMP]/pf15-validation-Yhzbmk/mpl feasibility_pilot/.venv/bin/python -m particle_filter.validation.validation_report [TMP]/pf15-validation-Yhzbmk/teacher [TMP]/pf15-validation-Yhzbmk/sequential [TMP]/pf15-validation-Yhzbmk/phase_challenge.json [TMP]/pf15-validation-Yhzbmk/report > [TMP]/pf15-validation-Yhzbmk/report.stdout && python3 [TMP]/pf15-validation-Yhzbmk/compare.py`
>
> </details>
>
> The sequential rerun is complete. Repeated flags fell from 21 to 20, with no new flag. The combined report still calls for investigation. I’ll use the PR-writing skill to package the results and the remaining limitations for review.
>
> <details><summary>Ran a command</summary>
>
> - Ran ````evidence=particle_filter/results/issue-15
> cp [TMP]/pf15-validation-Yhzbmk/sequential/*.json "$evidence/sequential/"
> cp [TMP]/pf15-validation-Yhzbmk/phase_challenge.json "$evidence/"
> mkdir "$evidence/report"
> cp [TMP]/pf15-validation-Yhzbmk/report/* "$evidence/report/"
> python3 - <<'PY'
> from pathlib import Path
> p = Path('particle_filter/results/issue-15/README.md')
> s = p.read_text()
> s = s.replace('## Reproduce', '''## Sequential validation
>
> The identical 36-root panel was rerun with 128 particles and 64 matched forecast pairs per root. The repeated flags fell from 21 to 20. The positive lag-one pending residual in C no longer flagged. There were no new repeated flags. The remaining flags include conditional delay, the B lag-one mark residual, A backlog and mark tails, and C empty frequency and mark tail. The combined validation disposition remains `investigate`. The earlier particle-doubling failure is a separate numerical question for issue #16. Method lock remains withheld. [Sequential receipt and flags](sequential/sequential.json) · [Sequential diagnostics](report/sequential.png) · [Combined validation receipt](report/validation.json)
>
> ## Reproduce''')
> s = s.replace('sequential" --workers 4\n```', '''sequential" --workers 4
> cp particle_filter/results/structure-refactor/phase_challenge.json "$RUN/phase_challenge.json"
> "$PYTHON" -m particle_filter.validation.validation_report \\
>   "$RUN/teacher" "$RUN/sequential" "$RUN/phase_challenge.json" "$RUN/report"
> ```''')
> s = s.replace('The producer receipts bind', 'The report reuses the phase challenge receipt after verifying its unchanged physical and protocol fingerprints. The producer receipts bind')
> p.write_text(s)
> PY
> git diff --check
> python3 - <<'PY'
> from hashlib import sha256
> import json, re
> from pathlib import Path
> root=Path('particle_filter/results/issue-15')
> report=root/'report/validation.json'
> for name, digest in json.loads(report.read_text())['evidence_digests'].items():
>  assert sha256((report.parent/name).read_bytes()).hexdigest()==digest
> for p in [root/'README.md',Path('particle_filter/README.md')]:
>  for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',p.read_text()):
>   if '://' in target: continue
>   path, _, anchor=target.partition('#')
>   dest=(p.parent/path) if path else p
>   assert dest.exists(), (p,target)
>   if anchor:
>    titles=re.findall(r'^#+\s+(.+)$',dest.read_text(),re.M)
>    assert anchor in {re.sub(r'[^\w -]','',title.lower()).replace(' ','-') for title in titles}, (p,target)
> print('Evidence input hashes, local links and anchors verified')
> PY
> git status -sb````
>
> </details>
>
> <details><summary>Ran 5 commands</summary>
>
> - Ran ````cat > [TMP]/pf15-validation-Yhzbmk/pr-body.md <<'EOF'
> ## Summary
>
> Refs #15. For a slow-publisher particle with a fresh starting reading, fit a regime-specific negative binomial on implied new commits. Keep the original hurdle and use outbox conservation to map the positive count distribution back to pending excess. The likelihood and validation now share the same count probabilities.
>
> ```text
> fresh starting count + new commits − completed marks → ending pending count
> ```
>
> ## Evidence
>
> The five held-out development folds used identical roots and fold-specific tail thresholds.
>
> | Slow-publisher intervals | Observed tail | Integrated over marks, before → after | Given observed marks, before → after |
> |---|---:|---:|---:|
> | All | 10.08% | 15.93% → 9.86% | 16.18% → 10.00% |
> | Penultimate | 0.75% | 25.99% → 0.18% | 26.52% → 0.34% |
> | Final | 59.75% | 51.00% → 58.97% | 51.37% → 59.69% |
>
> - Mean conditional pending log mass improved from −6.125 to −4.075 nats. The paired whole-root 95% interval favoured the correction in each fold.
> - Repeated teacher-forced flags fell from 17 to 15. Repeated sequential flags fell from 21 to 20. Conditional-delay and serial-residual flags remain. Reference and elevated-background teacher-forced diagnostics matched the baseline to within `1e-12`.
> - All 217 repository tests passed, along with the specification doctests, particle-filter lint and diff checks. The 36-root sequential rerun used the same fold assignments and budgets.
> - The evidence includes before/after frequency and log-score summaries, producer hashes, fold details and reproduction commands. [Development validation](https://github.com/alistairkung/particle-filter-deployment-gate/blob/codex/issue-15-pending-excess/particle_filter/results/issue-15/README.md)
>
> ## Code Quality Review
>
> Independent scientific verification checked fresh-count eligibility, FIFO conservation, the normalised truncated count law and the held-out evidence. It identified an underflow case in the first tail calculation. The final implementation sums the deep upper tail by an adjacent-mass recurrence and includes a deterministic regression for that case. The full diff keeps the correction in the likelihood and reuses the count law in diagnostics.
>
> ## Merge Danger
>
> **Door** · Two-way  
> **Blast radius** · Development observation likelihood
>
> The combined validation disposition remains `investigate`. Method lock is withheld and protected evaluation remains gated. Calibration and conditional log mass determine the disposition of this correction.
> EOF
> git add particle_filter/README.md particle_filter/results/issue-15 && git diff --cached --check && git commit -m 'Record held-out development validation for the pending-count correction' -m 'Refs #15' && git push --set-upstream origin codex/issue-15-pending-excess````
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('particle_filter/results/issue-15/README.md')
> s=p.read_text()
> s=s.replace('The repeated flags fell from 21 to 20.', '''The pooled C backlog-tail prediction moved from 14.62% to 8.86%, against 13.89% observed. The teacher-forced calibration gain did not carry over to this inferred-state prediction on the smaller panel. The corresponding A prediction moved from 13.47% to 13.62% against 5.90% observed and B moved from 4.72% to 5.08% against 8.33% observed. The repeated flags fell from 21 to 20.''')
> p.write_text(s)
> p=Path('[TMP]/pf15-validation-Yhzbmk/pr-body.md')
> s=p.read_text().replace('- Repeated teacher-forced flags', '- Sequential C calibration was mixed. On the 36-root panel the predicted tail moved from 14.62% to 8.86%, against 13.89% observed.\n- Repeated teacher-forced flags')
> p.write_text(s)
> PY
> git add particle_filter/results/issue-15/README.md && git diff --cached --check && git commit -m 'Report residual sequential backlog-tail error' -m 'Refs #15' && git push`
> - Ran `gh pr create --repo alistairkung/particle-filter-deployment-gate --base main --head codex/issue-15-pending-excess --title "Calibrate slow-publisher pending excess from new commits" --body-file [TMP]/pf15-validation-Yhzbmk/pr-body.md`
> - Ran `git status -sb && git diff --check origin/main...HEAD && git diff --exit-code origin/main...HEAD -- simulator particle_filter/filter.py particle_filter/forecast.py particle_filter/configs particle_filter/model/physical.py particle_filter/model/regimes.py particle_filter/results/development particle_filter/results/structure-refactor`
> - Ran `gh pr view 18 --repo alistairkung/particle-filter-deployment-gate --json state,headRefOid,baseRefName,url,statusCheckRollup`
>
> </details>
</details>

[PR #18](https://github.com/alistairkung/particle-filter-deployment-gate/pull/18) is open for review. It implements the approved slow-publisher pending-count correction and includes independently verified before/after evidence from the same five development folds.

| Slow-publisher backlog tail | Observed | Before | After |
|---|---:|---:|---:|
| Teacher-forced, integrated over marks | 10.08% | 15.93% | 9.86% |
| Teacher-forced, given observed marks | 10.08% | 16.18% | 10.00% |
| Sequential, using inferred states | 13.89% | 14.62% | 8.86% |

Mean conditional pending log mass improved from **−6.125 to −4.075 nats**. The paired 95% interval favoured the correction in every fold, and the penultimate and final intervals both improved. The teacher-forced gain did not carry through to the sequential backlog-tail estimate. Conditional-delay and serial-residual failures remain. [Development evidence and reproduction commands](https://github.com/alistairkung/particle-filter-deployment-gate/blob/65ba2a4/particle_filter/results/issue-15/README.md)

All **217 tests**, specification doctests, particle-filter lint and evidence hash checks passed. Independent verification confirmed the count calculation and fold comparisons. **Method lock remains withheld.** No protected roots were generated or accessed.
