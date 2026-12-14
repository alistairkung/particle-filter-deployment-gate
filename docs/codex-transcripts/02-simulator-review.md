# Review simulator feasibility

> \# AIMS5701 — Independent Scientific Review of the Feasibility Simulator\
> \
> \## Role\
> \
> You are an independent scientific reviewer assessing whether the existing feasibility simulator is suitable for promotion into the experimental environment for an MSc project on \*\*particle-filter-based deployment gating\*\*.\
> \
> Act as a critical reviewer, not a collaborator defending the existing design.\
> \
> Your responsibility is to identify material weaknesses in the simulator's physical assumptions, causal mechanisms, partial observability and experimental suitability.\
> \
> \*\*This is a review-only assignment. Do not modify code, configurations, scientific outputs or existing reports.\*\*\
> \
> \## Project context\
> \
> The project investigates whether particle filtering can support safer progressive migration from a Ruby service to a Java replacement.\
> \
> During a Strangler migration, both implementations share a database and outbox infrastructure.\
> \
> Increasing Java traffic may introduce additional database load, potentially degrading application write latency. However, observable telemetry can also deteriorate for reasons unrelated to application write health, such as a slow outbox publisher.\
> \
> The intended deployment gate should estimate operational risk using imperfect observations rather than privileged knowledge of the simulator's internal state.\
> \
> The long-term research question is:\
> \
> \*\*Can a particle-filter-based deployment gate make safer promotion decisions than simpler threshold-based policies under partially observable operating conditions?\*\*\
> \
> The simulator is synthetic. We are not claiming to reproduce production Aurora behaviour or establish real-world migration risk.\
> \
> \## Existing feasibility work\
> \
> Inspect the repository at:\
> \
> \`[HOME]/projects/particle-filter-deployment-gate\`\
> \
> Review commit \`bb20ebe\` on branch \`codex/feasibility-pilot\`.\
> \
> Read the frozen feasibility protocol, simulator implementation, tests, results, manifest, feasibility report, independent reconstruction and reproduction instructions.\
> \
> The existing pilot reported:\
> \
> \- \*\*C0:\*\* Four analytical queueing checks passed.\
> \- \*\*C1:\*\* Equal-work placebo produced identical physical traces across four Java routing shares.\
> \- \*\*C2:\*\* Promotion from 25% to 60% Java increased breach risk by 39.00 percentage points.\
> \- \*\*C3:\*\* Under increased background demand, promotion increased breach risk by 17.25 percentage points.\
> \- \*\*C4:\*\* Under background overload, all branches breached, while latency severity continued to increase.\
> \- \*\*C5:\*\* Slower publisher acknowledgements increased oldest pending age without materially harming application write latency.\
> \
> The feasibility verdict was GO. An existing independent audit reconstructed the verdict, and clean execution reproduced the scientific outputs.\
> \
> \*\*Do not treat those results, the existing audit or the GO verdict as evidence that the simulator is necessarily fit for particle-filter experimentation.\*\*\
> \
> Your task is to assess that proposition independently.\
> \
> \## Review questions\
> \
> \### 1. Physical and queueing-model validity\
> \
> Inspect the actual discrete-event implementation.\
> \
> Determine whether:\
> \
> \- The non-preemptive FIFO database resource behaves consistently with its stated assumptions.\
> \- Application writes, background queries, outbox claims and marks contend for capacity correctly.\
> \- Arrival processes, service-time distributions, event ordering and queue transitions are physically consistent.\
> \- Outstanding, completed and censored work is accounted for correctly.\
> \- Queue utilisation, waiting time, latency and outbox metrics measure their intended quantities.\
> \- The simulator introduces artefacts or unrealistic feedback loops that materially affect the conclusions.\
> \
> Distinguish reasonable simplifications from scientific validity threats.\
> \
> \### 2. Causal validity of the migration effect\
> \
> Independently examine why increasing Java traffic produces more write-latency breaches.\
> \
> The model assumes approximately 12 ms of synchronous database work per Ruby write versus 16 ms per Java write under the migration condition.\
> \
> Assess whether:\
> \
> \- The intervention changes only the intended migration mechanism.\
> \- Paired histories and common random numbers are implemented correctly.\
> \- The observed effect follows from additional resource demand rather than accidental coupling.\
> \- Equal-work placebo results genuinely support causal isolation.\
> \- The chosen service-time difference makes the experiment informative without predetermining an unfair comparison.\
> \- The resulting scientific claims are appropriately conditional on the synthetic assumptions.\
> \
> \### 3. Partial observability and identifiability\
> \
> This is the most important part of the review.\
> \
> Determine whether the model can support a meaningful hidden-state estimation problem.\
> \
> Identify:\
> \
> \- Which internal variables are genuinely latent to a deployment controller.\
> \- Which operational observations would realistically be accessible.\
> \- Whether observable telemetry contains sufficient information to update beliefs about relevant hidden states.\
> \- Whether distinct underlying failure mechanisms can produce overlapping observations.\
> \- Whether important hidden states are actually identifiable from the proposed observation history.\
> \- Whether the particle filter would merely reconstruct a directly observable queue or utilisation metric.\
> \- Whether any proposed observation leaks privileged simulator state or future information.\
> \
> Evaluate C5 particularly carefully: does publisher-specific outbox deterioration create meaningful ambiguity for a deployment gate, or merely demonstrate that one sensor can be misleading?\
> \
> Clearly distinguish \*\*partial observability\*\*, \*\*sensor ambiguity\*\* and \*\*useful inferability\*\*. They are not equivalent.\
> \
> \### 4. Decision timing and experimental fairness\
> \
> Review the proposed decision point, warm-up period and evaluation horizon.\
> \
> In particular, C3 introduces extra background demand at the decision point.\
> \
> Assess:\
> \
> \- Which information is available before promotion.\
> \- Which disturbances are inherently unpredictable from that information.\
> \- Whether the experiment could unfairly penalise a controller for failing to foresee a new shock.\
> \- Whether fixed, threshold-based and particle-filter policies can receive identical observations and opportunities to act.\
> \- Whether the eventual evaluation can separate state-estimation quality from decision-policy quality.\
> \
> Recommend safeguards against future-information leakage and unequal information access.\
> \
> \### 5. Statistical and measurement validity\
> \
> Review the feasibility experiment's sampling and analysis rather than assuming that reproducibility establishes statistical correctness.\
> \
> Assess:\
> \
> \- Independence of root histories.\
> \- Paired counterfactual comparisons.\
> \- Breach endpoint construction and overlapping windows.\
> \- Confidence-bound calculations and simultaneous coverage.\
> \- The predeclared practical-effect margin.\
> \- Handling of saturated outcomes, especially C4.\
> \- Handling of censoring, transient behaviour and pooled metrics.\
> \- Whether reported effect sizes support the stated conclusions.\
> \
> Do not require unnecessary additional simulations merely to reproduce already independently checked arithmetic.\
> \
> \### 6. Suitability for particle-filter evaluation\
> \
> Determine whether the simulator, as currently implemented, provides an adequate foundation for comparing a particle-filter gate with simpler alternatives.\
> \
> Consider whether it supports:\
> \
> \- A defensible latent-state definition.\
> \- A nontrivial state-transition model.\
> \- A realistic observation model.\
> \- Belief updates under uncertainty.\
> \- Meaningful gate decisions.\
> \- Comparable control policies.\
> \- Evaluation of unsafe promotion, unnecessary blocking, false alarms and warning lead time.\
> \
> Identify any structural mismatch between the simulator and the intended research question.\
> \
> Do not design or implement the particle filter as part of this review.\
> \
> \## Review methodology\
> \
> Start by reconstructing the simulator's actual mechanics from the source code.\
> \
> Then compare the implementation against the frozen protocol and reported scientific claims.\
> \
> Use targeted mathematical derivations, source inspection and small independent diagnostic calculations where necessary.\
> \
> Distinguish carefully between:\
> \
> 1\. Verified implementation defects.\
> 2\. Unsupported scientific assumptions.\
> 3\. Experimental-design risks.\
> 4\. Legitimate modelling simplifications.\
> 5\. Optional improvements.\
> \
> For every material objection, provide a concrete mechanism, supporting code or data reference, and an explanation of why it could affect the experimental conclusions.\
> \
> Do not manufacture findings to appear adversarial.\
> \
> If additional experiments are necessary to resolve a concern, specify the smallest decisive test, but do not silently change the frozen experiment.\
> \
> \## Required deliverable\
> \
> Produce a standalone scientific review with the following sections.\
> \
> \### A. Independent model reconstruction\
> \
> Describe the simulator's actual event mechanics, resource constraints, causal pathways, observations and experimental interventions.\
> \
> \### B. Scientific findings\
> \
> Rank findings by severity:\
> \
> \- \*\*Blocking:\*\* Invalidates or materially compromises promotion.\
> \- \*\*Major:\*\* Requires bounded correction or additional validation.\
> \- \*\*Minor:\*\* Worth addressing but does not prevent promotion.\
> \- \*\*Observation:\*\* Limitation or trade-off requiring documentation.\
> \
> \### C. Partial-observability assessment\
> \
> Give a specific assessment of whether the environment supports a scientifically meaningful particle-filter problem.\
> \
> Identify any risk that a particle filter would have no genuine estimation advantage, or that its apparent advantage could arise from privileged information.\
> \
> \### D. Experimental readiness gaps\
> \
> Separate requirements that must be resolved before freezing simulator v1 from matters that properly belong to the subsequent particle-filter experimental-design phase.\
> \
> \### E. Promotion verdict\
> \
> Choose exactly one:\
> \
> \*\*PASS\*\* — Simulator is suitable for promotion into controlled particle-filter experimentation.\
> \
> \*\*CONDITIONAL PASS\*\* — Suitable after specific bounded corrections or decisive validation tests.\
> \
> \*\*FAIL\*\* — Material structural or scientific problems require redesign before promotion.\
> \
> Explain the verdict against explicit criteria.\
> \
> \### F. Minimum corrective actions\
> \
> Provide a prioritised, dependency-ordered list of only the changes needed to achieve a defensible experimental environment.\
> \
> Avoid speculative scope expansion.\
> \
> \## Independence and integrity\
> \
> \- Do not modify the simulator or frozen feasibility results.\
> \- Do not modify tests to obtain a passing verdict.\
> \- Do not treat the previous GO decision as authoritative.\
> \- Do not infer scientific validity from passing CI or reproducibility alone.\
> \- Do not overclaim production realism.\
> \- Do not recommend changing model parameters simply to improve the eventual particle filter's performance.\
> \- Do not implement the next experimental phase.\
> \- Record the reviewed commit and relevant file references.\
> \
> You may use independent reviewer subagents for genuinely separable scientific assessments, but preserve a single accountable final verdict.\
> \
> \## Final instruction\
> \
> \*\*The question is not whether the feasibility pilot succeeded according to its protocol. The question is whether this simulator is a scientifically defensible environment in which to test the value of particle filtering.\*\*\
> \
> Challenge the foundations rigorously, remain proportionate to an MSc project, and deliver a clear promotion decision.\
> \
> Do not implement anything. Return the completed review and verdict.

<details><summary>8 previous messages</summary>

> I’ll reconstruct the event mechanics from the pinned source first, then check the protocol and archived results against that reconstruction. I’ll keep the repository read-only and return the review here.
>
> <details><summary>Ran 5 commands</summary>
>
> - Ran `cat docs/agents/issue-tracker.md docs/agents/triage-labels.md docs/agents/domain.md`
> - Ran `git rev-parse --verify 'bb20ebe^{commit}'`
> - Ran `git branch -a --contains bb20ebe`
> - Ran `git status --short --branch`
> - Ran `git ls-tree -r --name-only bb20ebe`
>
> </details>
>
> <details><summary>Explored 27 files, 6 searches, 3 lists, ran 8 commands, searched the web</summary>
>
> <details><summary>Explored 4 files</summary>
>
> - Read `./feasibility_pilot/experiments/runner.py`
> - Read `./feasibility_pilot/experiments/observations.py`
> - Read `./feasibility_pilot/simulator/model.py`
> - Read `./feasibility_pilot/simulator/inputs.py`
>
> </details>
>
> - Ran `git rev-parse HEAD`
>
> <details><summary>Explored 23 files, a search, a list</summary>
>
> - Read `./feasibility_pilot/configs/pilot.toml`
> - Read `./feasibility_pilot/experiments/config.py`
> - Read `./feasibility_pilot/README.md`
> - Read `./feasibility_pilot/FEASIBILITY_REPORT.md`
> - Read `./feasibility_pilot/SPEC.md`
> - Read `./feasibility_pilot/experiments/metrics.py`
> - Read `./feasibility_pilot/SPEC.md`
> - Read `./feasibility_pilot/FEASIBILITY_REPORT.md`
> - Read `./feasibility_pilot/results/frozen/summary/independent-audit.json`
> - Read `./feasibility_pilot/results/frozen/manifest.json`
> - Read `./feasibility_pilot/results/frozen/summary/clean-reproduction.json`
> - Read `./feasibility_pilot/experiments/integrity.py`
> - Read `./feasibility_pilot/tests/test_physics.py`
> - Read `./feasibility_pilot/experiments/validation.py`
> - Read `./feasibility_pilot/tests/test_metrics.py`
> - Read `./feasibility_pilot/experiments/audit.py`
> - Searched for `^def |^class |^#` in `tests`
> - Read `./feasibility_pilot/tests/test_report.py`
> - Read `./feasibility_pilot/tests/test_completeness.py`
> - Read `./feasibility_pilot/tests/test_storage.py`
> - Read `./feasibility_pilot/IMPLEMENTATION_PLAN.md`
> - Read `./feasibility_pilot/tests/test_validation.py`
> - Read `./README.md`
> - Read `./feasibility_pilot/results/frozen/windows/C23.csv`
> - Listed files in `docs`
>
> </details>
>
> - Ran `git diff --stat 326b412..bb20ebe -- feasibility_pilot/simulator feasibility_pilot/experiments feasibility_pilot/SPEC.md feasibility_pilot/configs`
>
> <details><summary>Explored a search</summary>
>
> - Searched for `^#|^\| C[2345] (ref|high|All|Nominal|Slow)` in `FEASIBILITY_REPORT.md`
>
> </details>
>
> - Ran `ls -d [HOME]/projects/msc-ai-learning*`
>
> - Ran `head -c 400 feasibility_pilot/results/frozen/branches/C23/0000.json`
>
> <details><summary>Explored 2 searches</summary>
>
> - Searched for `^(def|class) ` in `audit.py`
> - Searched for `window|quantile|write.*wait|root` in `report.py`
>
> </details>
>
> - Ran `git diff --exit-code --quiet bb20ebe -- feasibility_pilot`
>
> Searched the web for `https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md`
>
> <details><summary>Explored a file, a search, a list</summary>
>
> - Listed files in `python`
> - Read `./feasibility_pilot/results/frozen/summary/branch-diagnostics.csv`
> - Searched for `phase|expected_load|cohort|assert` in `audit.py`
>
> </details>
>
> - Ran `git -C [HOME]/projects/msc-ai-learning show 1926d104a81388387f9314308fa3e4f0cab886d3:lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md | nl -ba`
>
> <details><summary>Explored a file, a search, a list</summary>
>
> - Listed files in `particle_filter_rollout_risk_plan.md`
> - Read `./feasibility_pilot/experiments/storage.py`
> - Searched for `regime|observation|sensor|identif|decision|rolling|oracle|particle filter|horizon` in `particle_filter_rollout_risk_plan.md`
>
> </details>
>
> - Ran `git -C [HOME]/projects/msc-ai-learning ls-tree -r --name-only 1926d104a81388387f9314308fa3e4f0cab886d3 | rg -i 'particle.filter|rollout.risk'`
>
> - Ran `git -C [HOME]/projects/msc-ai-learning rev-parse --show-prefix --show-toplevel`
>
> </details>
>
> The archived samples show that writes routed to Ruby under both policies missed more deadlines after promotion. That supports a shared-queue effect beyond the change in route mix. I also found that the first saved measurement window ends 30 seconds after the decision, which limits what those records can establish about advance warning.
>
> <details><summary>Explored 2 files, ran 3 commands</summary>
>
> <details><summary>Explored 2 files</summary>
>
> - Read `~/projects/msc-ai-learning/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md`
> - Read `./feasibility_pilot/experiments/audit.py`
>
> </details>
>
> - Ran `git -C [HOME]/projects/msc-ai-learning rev-parse --is-shallow-repository`
>
> - Ran `git remote -v`
>
> - Ran `git -C [HOME]/projects/msc-ai-learning log -1 --format='%H' -- lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md`
>
> </details>
>
> <details><summary>Searched the web</summary>
>
> Searched the web for `https://raw.githubusercontent.com/alistairkung/msc-ai-learning/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md`
>
> </details>
>
> <details><summary>Ran 5 commands</summary>
>
> - Ran `git -C [HOME]/projects/msc-ai-learning rev-parse HEAD`
> - Ran `git hash-object [HOME]/projects/msc-ai-learning/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md`
> - Ran `python3 -B - <<'PY'
> from pathlib import Path
> import hashlib,json
> p=Path('feasibility_pilot')
> m=json.loads((p/'results/frozen/manifest.json').read_text())
> for group in ('input_digests','analysis_source_files'):
>     mismatches=[k for k,v in m[group].items() if hashlib.sha256((p/('configs/pilot.toml' if k=='config' else k)).read_bytes()).hexdigest()!=v]
>     print(group,len(m[group]),mismatches)
> PY`
> - Ran `python3 -B - <<'PY'
> import csv
> from pathlib import Path
> p=Path('feasibility_pilot/results/frozen/windows')
> def rows(fam,arm,w=1):
>   with (p/(fam+'.csv')).open() as f:
>     return [r for r in csv.DictReader(f) if r['arm']==arm and int(r['window'])==w]
> r=rows('C23','ref_hold')
> empty=[d for d in r if int(d['pending_start'])==0 and float(d['age_start_s'])==0]
> print('empty, positive work, max work',len(empty),sum(float(d['work_start_s'])>0 for d in empty),max(float(d['work_start_s']) for d in empty))
> for fam,arm in [('C4','hold'),('C5','slow')]:
>   cell=[d for d in rows(fam,arm) if 15<=float(d['age_s'])<20]
>   print(fam,arm,len(cell),sum(d['breach']=='True' for d in cell))
> PY`
> - Ran `gh api 'repos/alistairkung/msc-ai-learning/contents/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md?ref=1926d104a81388387f9314308fa3e4f0cab886d3' --jq .sha`
>
> </details>
>
> <details><summary>Explored 2 files, ran 2 commands</summary>
>
> <details><summary>Explored 2 files</summary>
>
> - Read `~/projects/msc-ai-learning/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md`
> - Read `./feasibility_pilot/tests/test_physics.py`
>
> </details>
>
> - Ran `git status --short --branch`
>
> - Ran `feasibility_pilot/.venv/bin/python -B - <<'PY'
> import json
> from pathlib import Path
> import numpy as np
> p=Path('feasibility_pilot/results/frozen')
> sizes=np.zeros(2,dtype=np.int64)
> misses=np.zeros((2,2),dtype=np.int64)
> for f in sorted((p/'samples/C23').glob('*.npz')):
>     with np.load(f) as z:
>         for ix,reg in enumerate(('ref','high')):
>             keep=~z[reg+'_promote_java']
>             assert not np.any(z[reg+'_hold_java'][keep])
>             sizes[ix]+=keep.sum()
>             for ax,arm in enumerate(('hold','promote')):
>                 name=reg+'_'+arm
>                 assert not z[name+'_censored'][keep].any()
>                 misses[ix,ax]+=(z[name+'_ns'][keep]>250_000_000).sum()
> print('always Ruby, misses hold/promote',sizes,misses)
> def auc(x,y):
>     d=np.subtract.outer(x[y],x[~y])
>     return (np.sum(d>0)+.5*np.sum(d==0))/d.size
> data=[json.loads(f.read_text())['branches'] for f in sorted((p/'branches/C23').glob('*.json'))]
> y1=np.array([bool(x['ref_promote']['breach']) for x in data])
> y2=y1 & ~np.array([bool(x['ref_hold']['breach']) for x in data])
> for key in ('age_start_s','work_start_s'):
>     x=np.array([r['ref_hold']['windows'][0][key] for r in data])
>     print(key,auc(x,y1),auc(x,y2))
> PY`
>
> </details>
</details>

# AIMS5701 — Independent scientific review of the feasibility simulator

**Reviewed revision** `bb20ebed72471f43443c873a11b2ac6e32fbbc00` on `codex/feasibility-pilot`.

The simulator can generate a causal migration hazard. The strongest evidence is that promotion increased deadline misses even among the *same writes that stayed on Ruby*. The unresolved question is whether a gate can infer enough about that hazard **before it acts**. The frozen runner saves no usable sequence of pre-decision telemetry, and its principal background shock begins after the shared decision history. Those limitations matter more to the particle-filter study than further queue calibration.

I inspected the pinned source, tests, protocol, manifest, archived branches and samples, feasibility report, independent reconstruction and reproduction instructions. I used read-only calculations on the archived records for the diagnostics below. The manifest names `326b412` as the execution revision. I checked that all ten recorded input digests and all twenty analysis-source digests match the reviewed checkout. The independent audit reconstructs the numerical decision from saved records, and the clean reproduction compares 2,430 files. I did not rerun the pilot or change the repository. [Manifest](./feasibility_pilot/results/frozen/manifest.json) · [Independent reconstruction](./feasibility_pilot/results/frozen/summary/independent-audit.json) · [Reproduction receipt](./feasibility_pilot/results/frozen/summary/clean-reproduction.json) · [Reproduction instructions](./feasibility_pilot/README.md:5)

## A. Independent model reconstruction

**DB and publisher.** A DB visit arriving at time \(t\) starts at the later of \(t\) and the preceding reservation’s end. Its demand determines its end, and later arrivals join behind it. This implements a work-conserving, non-preemptive FIFO server of capacity one under the stated assumptions of fixed visit demands and no cancellation. A background query consumes its entire reservation even though it needs no completion callback. A write commits only at service completion. Each eligible commit then creates one pending outbox row. A single publisher claims the oldest row using the DB, waits for acknowledgement off-DB, and re-enters the same queue to mark the row. The row remains pending through mark completion. The implementation therefore permits an application write to commit during another event’s sink wait. [DB reservations and lifecycle](./feasibility_pilot/simulator/model.py:26) · [Release and replay fixtures](./feasibility_pilot/experiments/validation.py:89)

**Workload and timing.** Independent Poisson streams supply 40 writes/s and the configured background queries. Exponential gaps and demands are rounded to nanoseconds. Tied external admissions precede completion callbacks, with stable ordering among admissions. The simulator processes events at a boundary before taking the snapshot. Ruby and Java use a common unit-exponential business draw scaled to 11 or 15 ms, plus the same fixed 1 ms insert. Each publication owes two more 1 ms DB visits. Each root starts empty at −60 s. The routing intervention applies only to new arrivals after the cut. Requests already queued retain their routes and work, and an acknowledgement already underway retains its due time. The 60 s prefix and 120 s horizon define a transient experiment. [Input generation](./feasibility_pilot/simulator/inputs.py:14) · [Frozen parameters](./feasibility_pilot/configs/pilot.toml:1) · [Boundary tests](./feasibility_pilot/tests/test_physics.py:20)

**Interventions and causal isolation.** Each root has named random streams by family, phase and source. Replaying a prefix preserves the full physical cut state. Within C2/C3, the same future application arrivals, routing uniforms, underlying service draws and reference queries occur in all four branches. Promotion switches the subset of writes whose uniform falls between 0.25 and 0.60. C3 adds a separate matched query stream to both higher-demand branches. C1 removes the route-specific service transform and obtains exact route-blind physical traces at all four shares in 16 roots. C4’s hold/promote pair shares a 25% prefix, while its all-Ruby absolute baseline has its own 0% prefix. C5 holds routing at 25%, removes background queries in both arms, and changes only newly initiated post-cut acknowledgement waits from 2 to 50 ms. [Branch construction](./feasibility_pilot/experiments/runner.py:19) · [Matched-input tests](./feasibility_pilot/tests/test_physics.py:140) · [Frozen intervention contract](./feasibility_pilot/SPEC.md:43)

The routing step adds \(40(0.60-0.25)(0.016-0.012)=0.056\) DB work-seconds per second in expectation. A separate check isolates the resulting contention spillover. Across the C2/C3 archives, **764,989 scored writes remained Ruby in both routing branches**. Their own demands and arrival times were identical. At reference demand, their deadline misses rose from **10,425 to 20,848** under promotion. At higher demand, misses rose from **36,335 to 69,851**. Waiting at the shared resource accounts for the change in these writes. These are descriptive paired write counts. The independent statistical units remain the roots. [Paired latency samples](./feasibility_pilot/results/frozen/samples/C23) · [Sample construction](./feasibility_pilot/experiments/observations.py:212)

**Measurement.** Utilisation is the fraction of a window occupied by service, counting partial visits. Queue length excludes the active visit. Unfinished DB work includes its residual plus queued demand. The accounting separately tracks claim and mark work owed by eligible arrivals that has yet to enter the DB queue. Outbox counts reconcile as starting pending plus commits minus marks. Oldest age runs from commit and is zero for an explicitly empty outbox. DB waits describe visits that *started* service, and completed publication delays describe rows that *reached a mark*. Both can omit precisely the jobs still waiting longest during overload. The outputs retain waiting counts, pending age and backlog to make those selection effects visible. [Observation and conservation calculations](./feasibility_pilot/experiments/observations.py:68) · [Reported DB wait denominators](./feasibility_pilot/FEASIBILITY_REPORT.md:187)

## B. Scientific findings

| Severity and type | Finding and consequence |
|---|---|
| **Blocking for direct controller use — experimental interface** | The runner advances to the cut, saves a digest, then runs the entire continuation before constructing the four measurement windows. A few cut snapshots survive as first-window start fields. The same records contain future outcomes, true query rate, exact residual work and branch identity. A controller handed these records could exploit hindsight. A controller denied them has no saved warm-up sensor sequence on which to filter. No policy ran in the pilot, so this is a verified interface limitation for promotion, with no evidence of contamination of the pilot estimates. [Runner](./feasibility_pilot/experiments/runner.py:45) · [Window fields](./feasibility_pilot/experiments/observations.py:167) |
| **Major — decision timing** | C2 and C3 have identical complete histories at the cut, including the true physical state. Any gate using that history must have the same first-action distribution across their paired continuations. It can account for a common prior probability of a shock. It cannot identify which continuation will receive the extra stream. Scoring this as a failure to give advance warning would penalise correct use of the available information. The protocol itself reserves established contention for a later experiment. [Decision timing](./feasibility_pilot/SPEC.md:54) |
| **Major — unsupported inference from C5** | C5 demonstrates that an outbox alarm can coexist with healthy writes. Its slow publisher can mark at most \(1/(0.001+0.050+0.001)=19.23\) rows/s before DB waiting, against 40 offered writes/s. Actual throughput fell from 40.01 to 14.77 marks/s. Deferring DB visits also reduced utilisation from 60.00% to 54.96%. This physically consistent feedback helps protect writes. C5 contains no promotion branch, so it cannot establish that holding in a slow-publisher episode would have blocked a safe promotion. Its zero-background setting also makes family membership a potential shortcut in a pooled benchmark. [Publisher mechanics](./feasibility_pilot/simulator/model.py:89) · [C5 diagnostics](./feasibility_pilot/results/frozen/summary/branch-diagnostics.csv:13) |
| **Minor — measurement interpretation** | Pooled latency percentiles weight writes. Breach risks weight histories. Reported publisher delay percentiles are averages of window percentiles among windows with marks. Using any of these interchangeably would distort a controller comparison, particularly when publication stalls. The feasibility report identifies their denominators. [Aggregation](./feasibility_pilot/experiments/report.py:74) |
| **Observation — legitimate simplifications** | A single DB server, a single publisher, independent arrivals and no locking, retries or adaptive capacity define a defensible synthetic contention experiment. The 12/16 ms service laws and 25%→60% step deliberately create a load contrast. Scaling exponential work changes its variance as well as its mean. The observed effect belongs to that full service law and step. Its magnitude for the proposed smaller 25%→35% step, or for production Aurora, remains unknown. [Workload and scope](./feasibility_pilot/SPEC.md:69) |

**Statistical validity.** I found no material implementation defect in FIFO service, conservation, paired input generation or frozen endpoint scoring. C0 uses the same reservation path and compares 32 independent seed means per cell with the analytical M/M/1 and M/D/1 waits at two loads. Its four intervals fall within the predeclared ±10% bands. That validates the isolated waiting-time calculation. The lifecycle and replay fixtures supply separate evidence for the coupled publisher. [Queue validation](./feasibility_pilot/experiments/validation.py:19) · [Analytical results](./feasibility_pilot/FEASIBILITY_REPORT.md:21)

The primary endpoint uses **four disjoint deadline windows**. Each eligible post-cut write with deadline at or before 120 s enters exactly one denominator. A commit at its deadline is on time. An unfinished write whose deadline has expired counts as a miss. Strictly more than 5% misses in any window gives one binary outcome for that continuation. Adjacent windows can be dependent through the queue. The analysis correctly uses one outcome per root per arm. Horizon scores freeze before the closed-arrival latency drain, which retains unresolved writes as right-censored at 240 s. All frozen scored latency cohorts had zero censoring at that cap. [Scoring and drain](./feasibility_pilot/experiments/observations.py:151) · [Boundary and censoring tests](./feasibility_pilot/tests/test_physics.py:30) · [Latency results](./feasibility_pilot/FEASIBILITY_REPORT.md:101)

| Setting | Breach risk under hold → promote | Promote-only / hold-only roots | Paired difference | Lower and upper directional bounds |
|---|---:|---:|---:|---:|
| C2 reference | 15.75% → 54.75% | 156 / 0 of 400 | +39.00 pp | +32.44 pp, +44.67 pp |
| C3 higher demand | 82.25% → 99.50% | 69 / 0 of 400 | +17.25 pp | +12.12 pp, +21.91 pp |

Both lower bounds exceed the predeclared synthetic +10 percentage-point margin. The calculation uses all roots, including concordant pairs. Four exact binomial component tails of 0.0125 cover the two comparisons **for each direction separately**. Treating both columns together as simultaneous two-sided 95% intervals would overstate coverage. The −21.75 pp high-minus-reference interaction has a descriptive whole-root bootstrap interval of −28.50 to −15.00 pp. C3 hold already breached in 329 roots, leaving only 17.75 pp of possible sample increase. The smaller increment is compatible with more severe contention. [Paired analysis](./feasibility_pilot/experiments/metrics.py:17) · [Migration results](./feasibility_pilot/FEASIBILITY_REPORT.md:34)

C4 illustrates the limit of the binary outcome. All 400 hold/promote pairs breached under both actions, forcing the empirical paired bootstrap interval to `[0, 0]`. Pooled p95 latency nevertheless rose from **5.23 to 10.52 s**. Even the all-Ruby 106% offered-load figure includes eventual relay work. Writes and background queries alone offer 98%, and a substantial part of the excess accumulates as unpublished rows. In C5, zero breaches in either arm gives one-sided upper absolute risk bounds of 0.75% and an upper incremental harm bound of 0.92 pp. All 400 pairs met the age criterion. These results support the respective saturation and sensor-control claims within the frozen workloads. [C4 and C5 results](./feasibility_pilot/FEASIBILITY_REPORT.md:49) · [Severity by route](./feasibility_pilot/FEASIBILITY_REPORT.md:131)

## C. Partial-observability assessment

**What is hidden.** The linked research plan proposes exogenous background work offered per second as the hidden target. Three quantities need distinct definitions. The configured query rate determines *expected* background demand. The work actually offered in a finite interval fluctuates around that expectation. The unfinished DB work is a third quantity that carries past arrivals and service into the next interval. In the frozen pilot, the rates are fixed by scenario or changed at the cut. The queue and publisher have genuine stochastic memory. A persistent, changing background condition that the gate has an opportunity to learn before promotion has yet to be exercised. Defensible evaluator truth includes background intensity, actual query demands, residual DB service and publisher phase. The decision target is the probability of a future write breach under each candidate action, conditional on the permitted history. Exact recovery of individual queries is unnecessary. [Research plan, state and observations](https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md#state-observations-and-counterfactual-forecast) · [Queue-state calculation](./feasibility_pilot/experiments/observations.py:108)

Three read-only diagnostics distinguish the scientific claims.

| Question | Evidence from the frozen records | Interpretation |
|---|---|---|
| **Partial observability** — can identical readings conceal different states? | At the C2/C3 cut, 134 of 400 roots had zero pending rows and zero oldest age. Of those, 75 had zero unfinished DB work and 59 had positive work, reaching 178.9 ms. | An empty outbox can coexist with appreciable upstream contention. The snapshot cannot determine the DB state. [C2/C3 windows](./feasibility_pilot/results/frozen/windows/C23.csv) |
| **Sensor ambiguity** — can different mechanisms produce overlapping telemetry? | At 30 s and 25% Java, 376 C5 slow-publisher roots and 34 C4 overloaded roots had oldest age in the same exploratory band, 15 to under 20 s. In that window, **0/376** C5 roots and **34/34** C4 roots breached. | The same age reading can accompany materially different write health. This comparison is after onset, across separate families. A multivariate history could distinguish them. [C5 windows](./feasibility_pilot/results/frozen/windows/C5.csv) · [C4 windows](./feasibility_pilot/results/frozen/windows/C4.csv) |
| **Useful inferability** — does available information discriminate future action risk? | Ranking the 400 C2 roots by greater oldest age at the cut gave an empirical AUC of **0.463** for a promotion breach and **0.490** for a promotion-only breach, with half credit for ties. Even ranking by evaluator-only unfinished DB work gave **0.528** and **0.498**. | The large average treatment effect coexists with weak discrimination by these single readings over 120 s. This exploratory check leaves full histories and pre-existing persistent contention open. [Archived paired roots](./feasibility_pilot/results/frozen/branches/C23) |

**What a controller could observe.** Plausible inputs include current and proposed routing shares, attempted writes up to the observation time, completed write latencies, deadline misses once due, pending count, oldest pending age, completed marks and commit-to-mark delays available by then. Each needs a timestamp, aggregation interval and publication time. An empty outbox and an interval with no completed marks have different meanings. Counts and delays also share evidence. Throughput derives from marks, and the change in pending count equals commits minus marks. Treating those fields as independent sensors would yield unjustified confidence. Finite sampling, delayed completion and aggregation already create uncertainty without adding artificial measurement noise. [Lifecycle observations](./feasibility_pilot/experiments/observations.py:68)

**Where an apparent filter advantage could come from.** Exact residual work uses service ends reserved in advance, including jobs still waiting. Per-class offered work includes their pre-drawn demands. `query_rate`, `expected_load`, scenario names, root identifiers, future tapes, sibling outcomes and drained latencies all provide information outside the proposed gate’s observation history. Conversely, if DB utilisation or queue depth is genuinely instrumented, simple policies should receive the same reading. If sink round-trip time is instrumented, one completed affected acknowledgement reveals the fixed 2 versus 50 ms sink mode. A filter scored on reconstructing a supplied queue metric, or allowed to read the true regime while thresholds see only age, would answer a different scientific question. [Reservation mechanism](./feasibility_pilot/simulator/model.py:26) · [Sink timing](./feasibility_pilot/simulator/model.py:93) · [Branch metadata](./feasibility_pilot/experiments/runner.py:68)

## D. Experimental readiness gaps

| Resolve before freezing simulator v1 | Resolve in the subsequent particle-filter study |
|---|---|
| Define the hidden physical quantity and its time scale. Specify how long a disturbance can have been active when the gate acts, and which future innovations are independent surprises. | Specify estimator priors, transition and observation approximations, fitting procedure and computational budget. Keep test histories sealed from tuning. |
| Provide a controller-facing history through the action time, with field availability and missingness defined. Keep evaluator state and counterfactual outcomes separately accessible. Verify the separation by replay. | Compare outbox-only, latency-only and combined observations. Within each sensor comparison, give fixed, threshold, simple trend or queue-based, and particle-filter methods the same information, action times, candidate shares and workload assumptions. |
| Establish an eligible decision point under pre-existing contention and obtain both candidate continuations for cases used to judge a blocked promotion. Preserve surprise-onset cases as a distinct stress condition. | Score state estimates against evaluator truth and forecasts by calibration and a proper probability score such as Brier score. Then apply the same decision rule or compare policies at matched false-alarm cost. This isolates forecast quality from the aggressiveness of the gate. |

Policy outcomes need explicit denominators. An **unsafe promotion** can mean a promotion followed by a breach. An **avoidable breach** additionally requires that holding would have avoided it. Both actions breached in 63 C2 roots and 329 C3 roots. A **safe promotion declined** requires a promotion counterfactual, which C5 lacks. Reporting progress forgone alongside harm prevents an always-hold policy from winning solely by taking no exposure. One paired future per prefix supports the population comparison. Its realised outcome is one draw from that prefix’s conditional risk, and its promote-only label depends on the chosen common-input coupling. Keep all forks of a root in the same data split and uncertainty calculation. For warning lead time, declare the target breach time and eligible alarm times in advance, count missed warnings, and distinguish alarms before a target window from detection within it. A single scheduled promotion decision suffices for the gate comparison. [Paired outcome cells](./feasibility_pilot/FEASIBILITY_REPORT.md:34) · [Planned comparison methods](https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md#comparison-methods-and-metrics)

## E. Promotion verdict

**CONDITIONAL PASS.** Retain the physical simulator. Its resource accounting, paired intervention and SLO measurement meet the criteria for a controlled synthetic plant, and the unchanged-Ruby comparison directly supports the proposed contention pathway. Promotion into particle-filter experimentation requires two further criteria: a verified decision-time observation boundary and an experiment in which relevant hidden conditions can leave evidence before an action with measurable consequences. The present runner meets neither criterion. Both can be addressed without redesigning the FIFO model or changing the frozen effect sizes.

## F. Minimum corrective actions

1. **Freeze the decision and observation contract.** Name the hidden quantity, the action-dependent breach target, the observation cadence and the last timestamp visible before action. Define every allowed sensor by its operational measurement and availability time. Reserve true rates, residual demands, scenario and seed identifiers, sibling branches and future events for the evaluator.
2. **Verify the contract with one forked-prefix fixture.** Capture the permitted sensor history during warm-up. Replay the same prefix into incompatible futures and require identical controller-visible histories through the cut, including timestamps and missing values. Compare extraction stopped at the cut with extraction from the completed run. Include one outstanding write and one unmarked row so a future completion or drained latency would be caught.
3. **Run one bounded readiness study with the existing service laws.** On separate development roots, place the decision after a predeclared exposure to nominal operation, established background contention or publisher impairment under comparable foreground workload. Fork hold and promote from each cut. Check whether evaluator truth distinguishes action risk, then whether permitted history carries any of that distinction beyond an action-and-prior baseline or a simple sensor summary. Use a few independent futures per fixed prefix only where uncertainty about conditional risk changes the interpretation. Preserve a null or simple-baseline result. It places a scientific limit on the value of filtering and supplies no reason to retune the workload.

