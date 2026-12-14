# Feasibility pilot and simulator design

> [$mattpocock-skills:grill-with-docs]([HOME]/.codex/plugins/cache/mattpocock/mattpocock-skills/1.3.2/skills/engineering/grill-with-docs/SKILL.md)&#x20;
>
> \# AIMS5701 — Feasibility Pilot: Spec-Driven Research Grill\
> \
> \## Role and objective\
> \
> You are acting as a critical scientific collaborator and senior software engineer.\
> \
> We are preparing a four-hour falsification pilot for an MSc AI research project:\
> \
> \*\*Particle Filtering for Predicting Deployment Risk Under Hidden Database Contention\*\*\
> \
> You are working in the GitHub repository:\
> \
> \`particle-filter-deployment-gate\`\
> \
> Our immediate objective is to determine whether the proposed simulator provides a scientifically defensible environment for investigating counterfactual deployment-risk prediction.\
> \
> \*\*We are not implementing the particle filter yet.\*\*\
> \
> Before implementation, conduct a focused, adversarial specification grill, resolve the outstanding design decisions with me, and produce an implementation-ready experimental contract.\
> \
> Once that contract is explicitly approved, Codex should be able to implement and execute the pilot with substantial autonomy.\
> \
> \---\
> \
> \## 1. Required context\
> \
> Read the following before asking questions or proposing implementation.\
> \
> \### Authoritative research documents\
> \
> From \`msc-ai-learning\`:\
> \
> 1\. \`lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md\`\
> 2\. \`lesson_logs/aims5701/projects/particle_filter_feasibility_review\.md\`\
> 3\. \`lesson_logs/aims5701/research_brainstorming_2026_11_09.md\` — supporting motivation and history only.\
> \
> Use the latest committed versions.\
> \
> If these documents aren't available locally, use the connected GitHub repository to retrieve them. Report any access limitations rather than silently relying on an outdated summary.\
> \
> \### Engineering conventions\
> \
> Read the repository-root:\
> \
> \`CODE_STYLE.md\`\
> \
> This was adapted from my previous Private Client Graph project.\
> \
> Follow its relevant engineering conventions, but identify any PCG-specific requirements that are inappropriate for a small Python/SimPy research prototype.\
> \
> The scientific specification governs experimental assumptions and validity. \`code_style.md\` governs implementation conventions.\
> \
> Report conflicts explicitly.\
> \
> \### Research context\
> \
> I previously worked on migrating a beneficiary service from Ruby on Rails to Java using the Strangler pattern.\
> \
> We used:\
> \
> \- Istio traffic mirroring for validation-only shadow execution.\
> \- Weighted routing percentages for progressive live cutover.\
> \- A large, non-sharded Aurora beneficiaries database.\
> \- Active Record in Ruby.\
> \- Custom SQL, Hibernate and Jakarta JPQL in Java.\
> \- Shared infrastructure susceptible to expensive, long-running queries.\
> \
> During shadow mode, Java performed validations and logged results but did not execute writes or cause downstream side effects.\
> \
> The proposed experiment concerns the \*\*live weighted-routing phase\*\*.\
> \
> This project is inspired by that professional experience but does not claim to recreate the exact historical architecture or measured production behaviour.\
> \
> \---\
> \
> \## 2. Frozen research premise\
> \
> Our central engineering insight is:\
> \
> \> Implementation-specific database access patterns can produce different resource demands even when two implementations satisfy identical functional contracts.\
> \
> Ruby and Java may execute different SQL queries, transaction patterns or database access strategies.\
> \
> Neither language is inherently assumed to be more performant.\
> \
> Functional contract compatibility does not imply operational equivalence.\
> \
> Our proposed research question is:\
> \
> \> Can a particle filter infer hidden shared-database contention from transactional-outbox telemetry and predict the risk of increasing a rewritten microservice's production traffic share before conventional health monitoring identifies the problem?\
> \
> The particle filter is a candidate technique whose value remains unproven.\
> \
> The experiment must be capable of producing a valid negative result.\
> \
> \---\
> \
> \## 3. Frozen experimental architecture\
> \
> The simulator will represent three workloads competing for a simplified shared database processing resource.\
> \
> \### A. Application workload\
> \
> One external stream of beneficiary requests.\
> \
> Istio-style weighted routing allocates each request to Ruby or Java.\
> \
> Both implementations:\
> \
> \- Satisfy equivalent functional behaviour.\
> \- Generate equivalent downstream events.\
> \- Use a logically shared transactional-outbox pipeline.\
> \- Compete for the same simulated database resources.\
> \
> Their synchronous database resource demands are configurable independently:\
> \
> \- \`d_R\`: Ruby database work per request.\
> \- \`d_J\`: Java database work per request.\
> \
> Different resource demands represent potentially different query or transaction implementations, not inherent language characteristics.\
> \
> \### B. Shared transactional outbox\
> \
> Both implementations create equivalent outbox events.\
> \
> A common publisher processes events originating from either implementation.\
> \
> The event lifecycle must distinguish:\
> \
> 1\. Transaction commit and atomic outbox record creation.\
> 2\. Event claim.\
> 3\. Simulated sink acknowledgement.\
> 4\. Event marked as processed.\
> \
> The publisher incurs equivalent database-processing costs regardless of event origin.\
> \
> \*\*The outbox is our indirect operational sensor, not the cause of the Ruby/Java performance difference.\*\*\
> \
> \### C. Independent background workload\
> \
> Represents expensive queries from large accounts sharing the beneficiaries database.\
> \
> The workload generates long-running database operations that compete with application writes and outbox publishing.\
> \
> This workload is independent of the Ruby/Java routing allocation.\
> \
> Its underlying resource demand is a candidate hidden variable for the subsequent particle-filter experiment.\
> \
> \### D. Shared database\
> \
> Use SimPy to implement a small, understandable shared processing bottleneck.\
> \
> A single FIFO resource may be appropriate for the pilot, provided its assumptions and limitations are documented.\
> \
> Do not claim that it reproduces Aurora's actual CPU scheduler, query optimiser, lock manager or connection-pool behaviour.\
> \
> We are modelling a controlled queueing mechanism representing shared resource contention.\
> \
> \---\
> \
> \## 4. Mathematical causal mechanism\
> \
> Use the corrected expected-work formulation:\
> \
> \\[\
> \rho(r)=b+\lambda[(1-r)D_R+rD_J]\
> \\]\
> \
> Where:\
> \
> \- \\(b\\): expected background database demand.\
> \- \\(\lambda\\): incoming eligible request rate.\
> \- \\(r\\): Java routing share.\
> \- \\(D_R\\): expected total database work per Ruby request.\
> \- \\(D_J\\): expected total database work per Java request.\
> \
> With equivalent outbox publication overhead:\
> \
> \\[\
> D_R=d_R+d_P\
> \\]\
> \
> \\[\
> D_J=d_J+d_P\
> \\]\
> \
> The expected incremental database work from changing the routing percentage is:\
> \
> \\[\
> \Delta\rho=\lambda(r_1-r_0)(d_J-d_R)\
> \\]\
> \
> This equation represents offered workload, not actual queueing delay or breach probability.\
> \
> The simulator must preserve the effects of queue ordering, waiting, service-time distributions and unfinished work.\
> \
> Three workload configurations are relevant:\
> \
> \| Configuration | Relationship | Purpose |\
> \|---|---|---|\
> \| Equal-work placebo | \\(d_J=d_R\\) | Routing should not change physical performance when scheduling is also equivalent |\
> \| Less-efficient rewrite | \\(d_J>d_R\\) | Test whether promotion increases resource pressure and operational risk |\
> \| More-efficient rewrite | \\(d_J\<d_R\\) | Later control demonstrating that promotion can reduce operational risk |\
> \
> The first two are required for the pilot.\
> \
> The third is optional later work and must not expand the initial pilot.\
> \
> \---\
> \
> \## 5. Required feasibility controls\
> \
> The pilot must evaluate five controls.\
> \
> \### C1 — Queueing correctness\
> \
> Validate an isolated SimPy single-server queue against established analytical queueing behaviour.\
> \
> Use appropriate warm-up, repeated seeds and statistical tolerances.\
> \
> \### C2 — Equal-work routing placebo\
> \
> Ruby and Java have equivalent service demands, database visit patterns, event generation and scheduling.\
> \
> Changing routing percentages should not change pooled application write performance beyond stochastic variation.\
> \
> Where common random inputs permit exact pathwise equality, require it.\
> \
> \### C3 — Genuine migration effect\
> \
> Introduce a predeclared difference in synchronous database work between Java and Ruby.\
> \
> Compare holding the current routing percentage with increasing it.\
> \
> Measure whether the change produces a meaningful difference in application write-SLO breach probability.\
> \
> Do not assume a positive result.\
> \
> \### C4 — Background workload interaction\
> \
> Repeat the routing comparison under increased independent background query demand.\
> \
> Determine whether background contention changes the impact of increasing Java's routing percentage.\
> \
> High absolute failure risk alone is not proof of an incremental migration effect.\
> \
> \### C5 — Publisher-only slowdown\
> \
> Slow simulated event publication independently of database contention.\
> \
> Determine whether outbox lag can deteriorate while application writes remain healthy.\
> \
> This control tests whether outbox telemetry is an ambiguous sensor.\
> \
> Do not assume that outbox lag uniquely identifies database contention.\
> \
> \---\
> \
> \## 6. Ground truth and evaluation\
> \
> The simulator knows the full physical state.\
> \
> Later, the particle filter must not have access to that state.\
> \
> The primary application-level outcome is a pooled write-latency SLO breach, measured across eligible requests from both routes.\
> \
> The feasibility review proposes a pilot contract with:\
> \
> \- 30-second measurement windows.\
> \- A 120-second forecast horizon.\
> \- A 250 ms write-latency deadline.\
> \- A breach when more than 5% of eligible writes miss the deadline in a window.\
> \
> These are proposed synthetic thresholds, not historical production SLOs.\
> \
> Review and freeze their suitability before running the pilot.\
> \
> Compare matched counterfactual continuations from equivalent starting conditions:\
> \
> \- Hold the current Java routing percentage.\
> \- Increase the Java routing percentage.\
> \
> Preserve unfinished database operations, queued events and publisher state when branching.\
> \
> Use independent future replications, but pair appropriate stochastic inputs across the two interventions.\
> \
> Report:\
> \
> \- Absolute breach risk at each routing percentage.\
> \- Incremental breach risk attributable to changing the routing allocation.\
> \- Confidence intervals or appropriate uncertainty estimates.\
> \- Background DB work demand.\
> \- Application write latency.\
> \- Outbox pending count, oldest pending age and processing delay.\
> \
> Do not tune parameters or redefine success criteria after inspecting results without explicitly marking the work as exploratory.\
> \
> \---\
> \
> \## 7. Required repository structure\
> \
> \*\*All feasibility-pilot implementation and evidence must be contained within \`/feasibility_pilot/\`.\*\*\
> \
> Suggested structure:\
> \
> \`\`\`text\
> feasibility_pilot/\
> ├── README.md\
> ├── SPEC.md\
> ├── simulator/\
> ├── experiments/\
> ├── tests/\
> ├── configs/\
> ├── results/\
> ├── plots/\
> └── FEASIBILITY_REPORT.md\
> \`\`\`\
> \
> You may refine the internal layout according to \`code_style.md\`.\
> \
> Keep experimental configuration, seeds, outputs and assumptions reproducible.\
> \
> Avoid creating a production application architecture.\
> \
> The eventual main particle-filter project will be separate from the pilot, even if we reuse validated simulator components.\
> \
> \---\
> \
> \## 8. Scope of the specification grill\
> \
> Use \`$grill-me-with-docs\` to challenge and resolve decisions that materially affect scientific validity.\
> \
> Prioritise:\
> \
> 1\. Whether the shared-resource simulation adequately represents the intended contention mechanism.\
> 2\. How Ruby and Java database work distributions should be specified.\
> 3\. Whether the equal-work control is genuinely equivalent.\
> 4\. How background-query arrival rates and durations should be represented.\
> 5\. How the outbox publisher interacts with shared DB resources.\
> 6\. Which state must be preserved at a counterfactual decision point.\
> 7\. Whether the proposed SLO and forecast horizon are suitable.\
> 8\. How to pair randomness and estimate uncertainty.\
> 9\. What evidence constitutes GO, MODIFY or NO-GO.\
> 10\. Whether the experiment can be implemented and validated within the available effort.\
> \
> \### Grill interaction rules\
> \
> \- Ask focused questions sequentially, not a large questionnaire.\
> \- Explain important trade-offs in plain English.\
> \- Recommend a sensible default when the decision is routine.\
> \- Challenge assumptions rather than simply agreeing with me.\
> \- Distinguish required decisions from optional extensions.\
> \- Prefer the smallest scientifically defensible design.\
> \- Stop expanding the specification once all blocking decisions are resolved.\
> \- Do not ask me to make routine Python architecture decisions that Codex can make autonomously.\
> \
> I want to retain ownership of the scientific decisions while delegating routine implementation.\
> \
> \---\
> \
> \## 9. Required grill deliverables\
> \
> After resolving the outstanding questions, create:\
> \
> \*\*\`feasibility_pilot/SPEC.md\`\*\*\
> \
> This should contain:\
> \
> \- Research objective and falsification hypotheses.\
> \- Frozen simulator behaviour.\
> \- Workload and resource assumptions.\
> \- State and event lifecycle.\
> \- Parameter configuration.\
> \- Counterfactual evaluation protocol.\
> \- Five required controls.\
> \- Reproducibility requirements.\
> \- Acceptance criteria.\
> \- Scientific limitations.\
> \
> \*\*\`feasibility_pilot/IMPLEMENTATION_PLAN.md\`\*\*\
> \
> This should contain:\
> \
> \- Small implementation milestones.\
> \- Module responsibilities and interfaces.\
> \- Automated tests and acceptance checks.\
> \- Execution commands.\
> \- Expected generated outputs.\
> \- Implementation risks and stopping conditions.\
> \
> Ensure both documents agree with the authoritative research specification.\
> \
> If scientific decisions require changes to the main research plan, identify those changes explicitly rather than silently overriding the frozen design.\
> \
> \## 10. Implementation autonomy\
> \
> Once I explicitly approve \`SPEC.md\` and \`IMPLEMENTATION_PLAN.md\`, Codex may implement the pilot autonomously.\
> \
> Codex may:\
> \
> \- Choose internal Python architecture.\
> \- Implement and refactor SimPy components.\
> \- Write deterministic tests.\
> \- Fix implementation defects.\
> \- Execute the five controls.\
> \- Produce tables, plots and a feasibility report.\
> \- Commit its work on a feature branch.\
> \
> Codex must not silently change:\
> \
> \- Scientific hypotheses.\
> \- Physical workload assumptions.\
> \- Frozen parameter values.\
> \- Primary SLO definition.\
> \- Counterfactual intervention.\
> \- Acceptance criteria.\
> \- Evaluation methodology.\
> \
> Unexpected or negative findings must be preserved.\
> \
> The pilot must conclude with an evidence-supported:\
> \
> \*\*GO / MODIFY / NO-GO\*\*\
> \
> Do not proceed to particle-filter implementation automatically.\
> \
> \---\
> \
> \## 11. Explicit exclusions\
> \
> Do not build:\
> \
> \- Particle filters or other AI estimators.\
> \- A production CI/CD controller.\
> \- A React dashboard or interactive visualisation.\
> \- Real Aurora/PostgreSQL infrastructure.\
> \- Real Kafka, Istio or Kubernetes deployments.\
> \- A complete microservice application.\
> \- Transformers or behavioural-contract learning.\
> \- An unnecessarily elaborate agent orchestration framework.\
> \
> The purpose is to determine whether the proposed physical and causal experiment is valid.\
> \
> \## 12. Time and scope constraints\
> \
> Today is 25 November 2026.\
> \
> The AIMS5701 final-project deadline is 24 December 2026.\
> \
> AIMS5702 Coding Quiz 2 is on 3 December, and other course projects compete for attention.\
> \
> The initial pilot should require approximately \*\*four hours of focused human involvement\*\*, using coding agents for implementation.\
> \
> Do not allow the grill itself to consume the pilot's entire time budget.\
> \
> Prefer an appropriately bounded experiment to a comprehensive simulation framework.\
> \
> \---\
> \
> \## First action\
> \
> 1\. Read the authoritative research documents.\
> 2\. Read \`code_style.md\`.\
> 3\. Summarise the frozen scientific assumptions and identify any contradictions.\
> 4\. Identify the \*\*single most important unresolved decision\*\* affecting the pilot.\
> 5\. Begin the grill by asking me that question.\
> \
> \*\*Do not implement anything yet. Start with the scientific specification grill.\*\*

<details><summary>1 previous message</summary>

> I’ll use the grilling and domain-modeling skills, then check the research documents and engineering conventions before bringing you the first scientific decision.
</details>

The first decision is whether to retain the **all-Ruby background-overload control**. The committed research plan requires it. Your brief requires the isolated queue check and four of the plan’s five controls, leaving out this one. That difference matters because the deployment decision is whether **holding the rollout would reduce risk**. A system can be unsafe at every routing share.

I verified all three research documents against `msc-ai-learning/main` at commit `1926d104`. The local checkout was behind, so I used the committed GitHub versions. The rollout plan’s 25 November amendment governs the shared-outbox design. The brainstorming document supplies the migration history. [Rollout plan](https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md) · [Feasibility review](https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_feasibility_review.md) · [Brainstorming history](https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/research_brainstorming_2026_11_09.md)

### Frozen scientific assumptions

- **The intervention is live routing.** Every offered pilot request is an eligible write. A route draw sends it to Ruby or Java, and either route atomically commits the business change and one real outbox row. This includes 0% Java. Historical shadow traffic performed validation only.
- **The causal mechanism is shared waiting.** Application transactions, publisher claims and marks, and independent background queries compete for one FIFO database server. A long query can make either route wait. The publisher releases the DB while awaiting sink acknowledgement. This supports a claim about a serial bottleneck. Applying it to Aurora would require separate evidence.
- **Routing changes synchronous work.** Both routes incur the same atomic insert and eventual publication costs. The expected increment in offered DB work is \(\lambda(r_1-r_0)(d_J-d_R)\). Breach risk has to be measured from the resulting queues. In the equal-work placebo, matched inputs and identical scheduling must give identical physical timings even when route labels differ.
- **The outcome is pooled arrival-to-commit latency.** The proposed synthetic endpoint gives each continuation one breach indicator. Across four 30-second windows, any window breaches if **more than 5%** of eligible writes whose 250 ms deadlines fall in it miss those deadlines. Only post-decision arrivals with deadlines inside the 120-second horizon count. A write still waiting at its deadline counts as late. An empty window cannot trigger a breach. The numerical thresholds still need your approval.
- **The comparison starts from the same physical history.** Hold and increase inherit the ordered DB queue, residual service, pending rows and publisher phase. Future inputs are paired by job identity within a comparison, with independent histories for uncertainty. Outbox count, oldest age and commit-to-mark delay are candidate sensor readings. The simulator’s hidden background demand is evaluator-only. A flat routing effect or ambiguous outbox signal is a valid result.

### Conflicts and engineering conventions

The review explicitly withdraws its older Java-only event accounting, dummy Ruby publisher visits and claim that 0% Java yields no outbox information. The amended plan resolves those contradictions. The **control-list discrepancy** is the remaining conflict between the brief and the plan.

The applicable engineering conventions are explicit data contracts, cohesive modules, deterministic replay, tests of public behaviour and a complete diff review. The PCG extraction pipeline, graph construction, alias resolution, provenance scoring and legacy import compatibility belong to the previous project. None supplies an experimental assumption for this pilot. [CODE_STYLE.md](./CODE_STYLE.md)

### First grill question

**Shall we retain the all-Ruby overload comparison as a configuration of the same runner, and count the isolated queue check as a prerequisite to the plan’s five scientific controls?**

I recommend **yes**. The ordinary background-interaction control asks whether higher background demand changes the *incremental* harm of promotion. The overload control asks a different question. If background work already overloads the system at 0% Java, how much protection does holding the current share actually buy? Both branches could breach almost every time even while promotion adds work and lengthens waits. Recording the all-Ruby risk, both branch risks and queue growth makes that outcome interpretable. It costs one additional workload setting and requires no new simulator mechanism.

> Agreed. Retain the all-Ruby background-overload comparison as a configuration of the existing simulator and experiment runner.
>
>
>
> Treat the isolated analytical queue check as a **prerequisite validation**, separate from the five scientific falsification controls in the committed research plan.
>
>
>
> The pilot should therefore include:
>
> 1. Isolated queue correctness validation (prerequisite).
> 2. Equal-work routing placebo.
> 3. Genuine migration effect.
> 4. Background contention interaction.
> 5. Background-only overload, including 0% Java.
> 6. Publisher-only slowdown.
>
> I agree with your reasoning that high absolute breach risk and incremental risk attributable to Java promotion must be distinguished.
>
>
>
> For the background-only overload control, explicitly report absolute breach risk at 0% Java, hold and promote probabilities, their paired difference, and queue growth. Do not presume that the incremental risk must be zero: saturation may conceal additional harm on a binary breach metric.
>
>
>
> Update the pilot specification to resolve the discrepancy with the authoritative research plan.
>
>
>
> Keep this as an additional experimental configuration, not a new simulator subsystem.
>
>
>
> **Decision approved. Continue the specification grill with the next highest-priority unresolved scientific question. Do not begin implementation yet.**

<details><summary>2 previous messages</summary>

> I’ll record the approved control matrix in the pilot specification, then bring you the next decision about what evidence would justify continuing the project.
>
> <details><summary>Created a file, ran a command</summary>
>
> - Ran `git -C [TMP]/aims5701-sources.UIMKL3 show main:lesson_logs/aims5701/projects/particle_filter_feasibility_review.md | rg -n 'precision|percentage points|probability points|paired interval|paired difference|smallest|detectable|bootstrap|nearby step'`
> - Wrote `./feasibility_pilot/SPEC.md` (+22 -0)
>
> </details>
</details>

Recorded the isolated queue validation as a prerequisite and restored all five scientific controls in the [draft pilot specification](./feasibility_pilot/SPEC.md). The overload control uses the existing runner and reports absolute breach risk at 0% Java, hold and promote risks, their paired difference with uncertainty, and queue growth at each share. This resolves the discrepancy without changing the committed research plan.

**Next decision — what increase in breach risk would make promotion consequential enough to justify studying prediction?**

I recommend **10 percentage points** as the smallest practically meaningful increase for this synthetic pilot. Under the proposed 120-second endpoint, a rise from 15% risk under hold to 25% under promotion would mean one additional horizon with a breach per ten promotion decisions on average. That gives us a reason to care about forecasting the decision. It also gives a precise but tiny measured effect, such as a rise from 15% to 16%, an honest interpretation.

The 10-point margin is a proposed research judgment. It applies to the **difference between branch probabilities**. The separate 5% threshold defines how many late writes make a window breach. Once the practical margin is settled, we can use it to choose the uncertainty rule and replication budget before seeing results.

**Shall we freeze 10 percentage points as the smallest consequential promotion effect for the pilot?**

> Agreed. Freeze **+10 percentage points** as the smallest practically consequential increase in the probability of a pooled write-SLO breach over the 120-second horizon.
>
>
>
> A few qualifications:
>
> 1. This is a practical-effect threshold, not a definition of simulator correctness. Smaller measured effects must be reported honestly, not treated as implementation failures.
> 2. Apply the threshold to the paired difference between promote and hold breach probabilities, not the separate 5% late-write threshold defining an SLO breach.
> 3. Do not require this positive effect in the equal-work placebo, background-only overload, or publisher-only slowdown controls.
> 4. For the GO decision, require at least one predeclared migration/contended scenario to demonstrate a consequential effect with an uncertainty rule agreed before execution. Do not use the point estimate alone.
> 5. Preserve negative or inconclusive results. Do not retune workload parameters after viewing outcomes to force the 10-point threshold.
>
> Please record this decision in `feasibility_pilot/SPEC.md` and continue the grill with the next unresolved decision, particularly the uncertainty rule and replication budget.
>
>
>
> Do not begin implementation yet.

<details><summary>2 previous messages</summary>

> I’ll record the approved 10-point threshold and its scope, then propose an uncertainty rule and replication budget for your decision.
>
> <details><summary>Edited a file, ran a command</summary>
>
> - Ran `git -C [TMP]/aims5701-sources.UIMKL3 show main:lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md | rg -n 'precision|replicat|paired uncertainty|histories'`
> - Wrote `./feasibility_pilot/SPEC.md` (+9 -1)
>
> </details>
</details>

Recorded the **+10 percentage-point** threshold and all five qualifications in [SPEC.md](./feasibility_pilot/SPEC.md). It applies to the paired promotion effect within a predeclared C2 or C3 scenario. Simulator correctness, the C3 interaction, and the other controls each have their own interpretation.

### Next decision — how much uncertainty can a GO tolerate?

I recommend requiring the **lower confidence bound to reach +10 points** in at least one of two predeclared comparisons. For example, an estimated increase of +14 points with a lower bound of +6 supports evidence of harm, but leaves its practical importance unresolved. That result would be **inconclusive for GO**.

I propose freezing the following rule and budget together:

| Item | Proposed contract |
|---|---|
| Eligible comparisons | Choose one hold-to-promote routing step before execution. Test that same step at reference background demand (C2) and higher background demand (C3). Either can supply the migration evidence for GO. |
| Replication budget | Use **400 independent root histories**, each contributing one matched hold/promote pair per background setting. This gives 400 pairs per setting and 1,600 scored continuations across C2 and C3. Keep all four outcomes from a root together. |
| Uncertainty rule | Give the two eligible comparisons **simultaneous one-sided 95% lower confidence bounds**. This accounts for having two chances to qualify. A scenario passes when its unrounded lower bound reaches +0.10. |
| Stopping rule | Freeze seeds and sample size before execution, assess GO once, and report both comparisons. If the run budget cannot be completed, report the achieved counts and leave the GO criterion unresolved. |

The bound can be calculated from two counts per setting: pairs where **only promote breached** and pairs where **only hold breached**. Their probability difference is exactly the routing effect. A conservative, reproducible calculation subtracts an exact upper binomial bound for the second probability from an exact lower bound for the first. Using 98.75% one-sided bounds for each of the four component probabilities gives at least 95% simultaneous coverage across both settings, including when an observed count is zero.

The review suggested 30 histories with 50 future pairs per decision point to estimate risk **at individual states**. The proposed 400-history design spends the pilot budget on the **average routing effect across histories**, which is the quantity the GO decision uses. Its trade-off is explicit: an effect close to +10 points can remain inconclusive. [Feasibility review](https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_feasibility_review.md)

**Shall we freeze this 400-history budget and require a simultaneous lower bound of at least +10 points for the migration evidence needed for GO?**

> One additional piece of historical context: the production services involved in my previous work were held to **99.99% availability (four nines)**.
>
> Please incorporate this into the project motivation, but distinguish it carefully from our synthetic latency-based pilot SLO.
>
> The four-nines target explains why operational regressions during progressive rollout mattered, even when functional behaviour appeared correct.
>
> For the initial feasibility pilot, retain the proposed +10-percentage-point practical significance threshold as a synthetic experimental design choice, not a production deployment tolerance.
>
> Do not interpret a 10-point increase in 120-second breach probability as a 10% availability reduction.
>
> Do not expand the pilot into rare-event availability modelling or historical SLA reconstruction.
>
> Please record this distinction in `SPEC.md` and continue the specification grill.

<details><summary>2 previous messages</summary>

> I’ll add the four-nines target to the motivation and clarify what the pilot’s 10-point threshold measures. The replication and uncertainty rule is still open.
>
> <details><summary>Edited a file, explored a file</summary>
>
> <details><summary>Explored a file</summary>
>
> - Read `./feasibility_pilot/SPEC.md`
>
> </details>
>
> - Wrote `./feasibility_pilot/SPEC.md` (+3 -1)
>
> </details>
</details>

Recorded the **99.99% production availability target** as historical motivation. During live rollout, a rewrite could return correct results while increasing database waits for requests on both routes. Four nines explains why that possibility mattered. [SPEC.md](./feasibility_pilot/SPEC.md:7)

The pilot’s **+10 percentage-point threshold** remains a synthetic research choice. A rise from 15% to 25% breach risk means ten additional 120-second horizons per hundred would contain a latency breach, on average. It establishes neither a 10% availability loss nor a production deployment tolerance. Historical SLA reconstruction and rare-event availability modelling remain outside the pilot. [Practical-effect threshold](./feasibility_pilot/SPEC.md:28)

**Shall we freeze 400 independent histories and require the simultaneous one-sided 95% lower confidence bound to reach +10 points in at least one of the two predeclared migration comparisons?** Each history would contribute a matched hold/promote pair at both reference and higher background demand. The simultaneous bounds account for either comparison qualifying. An estimate of +14 points with a lower bound of +6 would leave the evidence for GO inconclusive.

> Approved, with the following clarifications.
>
>
>
> Freeze **400 independent root histories** as the initial pilot replication budget.
>
>
>
> Each history should contribute matched hold/promote comparisons at the two predeclared background demand settings, preserving the dependence structure across comparisons.
>
>
>
> For each comparison, estimate incremental breach risk using paired binary differences.
>
>
>
> Use a **simultaneous one-sided 95% lower confidence procedure** across the two predeclared migration comparisons. A Bonferroni correction with valid one-sided 97.5% lower bounds for each comparison is an acceptable approach.
>
>
>
> Choose and document the paired-data interval construction before running the pilot.
>
>
>
> A migration comparison satisfies the practical-effect evidence criterion only if its simultaneous lower confidence bound reaches **+10 percentage points**.
>
>
>
> Important qualifications:
>
> 1. The 400-history budget is fixed initially. Do not increase it after inspecting results simply to obtain statistical significance.
> 2. An inconclusive interval is not evidence that the simulator is incorrect.
> 3. GO additionally requires the queue validation, conservation invariants, equal-work placebo and other relevant scientific controls to pass.
> 4. If a comparison fails the effect criterion, report its estimate and uncertainty honestly.
> 5. Any subsequent replication increase or parameter exploration must be explicitly labelled as a separate, predeclared follow-up experiment.
>
> Please document the interval construction, independent sampling unit, paired estimand and decision rule in `feasibility_pilot/SPEC.md`.
>
>
>
> Continue the grill with the next unresolved scientific decision. Do not begin implementation yet.

<details><summary>2 previous messages</summary>

> I’ll document the paired interval from its two discordant outcome counts, then move to the rollout step those comparisons will test.
>
> <details><summary>Edited a file, ran a command</summary>
>
> - Ran `git -C [TMP]/aims5701-sources.UIMKL3 show main:lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md | rg -n '35%|60%|nearby|candidate shares'`
> - Wrote `./feasibility_pilot/SPEC.md` (+17 -2)
>
> </details>
</details>

Recorded the **400-history budget**, paired estimand, interval construction and stopping rule in [SPEC.md](./feasibility_pilot/SPEC.md:34). Each root contributes all four outcomes across routing and background settings. The migration criterion is assessed once, and both comparisons are reported.

For each setting, the lower bound subtracts an upper bound on the probability that **only hold breaches** from a lower bound on the probability that **only promote breaches**. I chose one-sided 98.75% Clopper–Pearson bounds for those components. Bonferroni then gives at least 95% simultaneous coverage across the two settings, including when a discordant count is zero. At least one unrounded lower bound must reach **+0.10**, alongside the required validation and control checks, for GO. [Clopper–Pearson documentation](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/binom.test.html)

### Next decision — which routing step should the pilot test?

I recommend **hold at 25% Java versus promote to 60% Java**, with the assigned share fixed for the full 120 seconds in both background settings. The research plan identifies both 25%→35% and 25%→60% as candidate steps for the later forecasting study. With the same per-request demand difference, the 60% step adds **3.5 times as much expected DB work** as the 35% step. That makes it the more informative first test of whether routing can materially change breach risk in this simulator. Queueing still determines the outcome. [Committed research plan](https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_rollout_risk_plan.md)

The trade-off is the scope of the finding. A positive result would establish a consequential effect for the **larger** promotion. The operational risk of the nearby 35% step would remain an open question.

**Shall we freeze 25% hold versus 60% promote as the single routing step eligible for the pilot’s GO decision?**

> [$mattpocock-skills:setup-matt-pocock-skills]([HOME]/.codex/plugins/cache/mattpocock/mattpocock-skills/1.3.2/skills/engineering/setup-matt-pocock-skills/SKILL.md) i realised we haven't set up matt pococks yet lets do this first

<details><summary>1 previous message</summary>

> I’ll use the setup-matt-pocock-skills skill to check the repository and its existing conventions. The scientific grill can resume afterward with the routing step still open.
</details>

I recommend **GitHub Issues** for this repository. I verified that `gh` can reach the project and that Issues is enabled. [Repository issue tracker](https://github.com/alistairkung/particle-filter-deployment-gate/issues)

The `triage` skill is installed. The repository has no existing agent instructions, glossary, decision records, or local issue tracker. Its current layout fits a single project glossary.

The `setup-matt-pocock-skills` workflow asks you to choose the tracker before configuration is written. **Shall we use GitHub Issues?**

> yes

GitHub Issues is selected. The setup skill’s five default labels are `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, and `wontfix`.

**Do you want to keep the default triage labels?** I recommend **yes**.

> yes

<details><summary>1 previous message</summary>

> I’ll read the setup templates and check which labels already exist, then show you the proposed repository configuration.
</details>

GitHub already has `wontfix`. The setup will add the four missing labels: `needs-triage`, `needs-info`, `ready-for-agent`, and `ready-for-human`.

The repository has neither `AGENTS.md` nor `CLAUDE.md`. The `setup-matt-pocock-skills` skill asks you to choose the root file and review the configuration before writing. I recommend **`AGENTS.md`** for this Codex project.

### Proposed root instructions

```markdown
## Agent skills

### Issue tracker

Track engineering work in GitHub Issues. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the five default triage labels. See `docs/agents/triage-labels.md`.

### Domain docs

Use one project glossary and one directory for architecture decisions. See `docs/agents/domain.md`.
```

### Proposed supporting files

**`docs/agents/issue-tracker.md`**

> Track engineering work in GitHub Issues for `alistairkung/particle-filter-deployment-gate`. Use `gh` from this checkout and verify the target repository before creating an issue. Use GitHub sub-issues for parent–child work and issue dependencies for blockers. PRs as a request surface: no.
>
> For pilot work, link tickets to the relevant section of `feasibility_pilot/SPEC.md`. Keep the experimental contract, implementation plan and evidence under `feasibility_pilot/`.

**`docs/agents/triage-labels.md`**

| Label | Meaning |
|---|---|
| `needs-triage` | Awaiting maintainer assessment |
| `needs-info` | Awaiting information from the reporter |
| `ready-for-agent` | Specified sufficiently for autonomous implementation |
| `ready-for-human` | Requires human implementation |
| `wontfix` | Maintainer has declined the work |

**`docs/agents/domain.md`**

> Read the root `GLOSSARY.md` and relevant decisions under `docs/adr/` when they exist. Use the glossary’s terms in issues, hypotheses and tests. Flag conflicts with recorded decisions. Create domain documents as terms and decisions are settled. For the feasibility pilot, consult `feasibility_pilot/SPEC.md` for scientific assumptions and `CODE_STYLE.md` for engineering conventions.

**Shall I create `AGENTS.md` with this configuration, or would you prefer `CLAUDE.md` or edits to the draft?**

> yes

<details><summary>2 previous messages</summary>

> I’ll write the approved `AGENTS.md` and three supporting files, create the four missing GitHub labels, and verify the local and remote configuration. I’ll use the writing-for-agents skill for the repository instructions.
>
> <details><summary>Created 4 files, ran a command</summary>
>
> - Ran `gh repo view --json nameWithOwner,hasIssuesEnabled; gh label list --limit 100 --json name`
> - Wrote `./AGENTS.md` (+13 -0)
> - Wrote `./docs/agents/domain.md` (+5 -0)
> - Wrote `./docs/agents/issue-tracker.md` (+7 -0)
> - Wrote `./docs/agents/triage-labels.md` (+9 -0)
>
> </details>
</details>

Matt Pocock’s skills are configured for this repository. `to-tickets` and `triage` use GitHub Issues, and `grill-with-docs` uses the single-project glossary and architecture decision conventions. The four configuration files are local and uncommitted. You can edit the supporting files directly. [AGENTS.md](./AGENTS.md) · [Configuration directory](./docs/agents)

I created the four missing triage labels and verified that all five are present on GitHub, including the existing `wontfix`. [GitHub labels](https://github.com/alistairkung/particle-filter-deployment-gate/labels)

**Back to the pilot grill: shall we freeze 25% Java under hold versus 60% under promotion for the full 120-second horizon at both background settings?** I recommend that step for the feasibility pilot. A consequential effect would support a claim about the larger promotion. The nearby 25%→35% step would remain an open question for the later forecasting study.

> Approved. Freeze **25% Java (hold) versus 60% Java (promote)** as the single routing intervention eligible for the pilot's GO decision.
>
> Apply the intervention immediately after the matched decision point and maintain the assigned share for the full 120-second evaluation horizon.
>
> A few qualifications:
>
> 1. This is an experimental intervention chosen to establish whether the simulator exhibits a consequential routing-dependent effect. It is not a recommended production rollout increment.
> 2. Both hold and promote branches must inherit identical physical state at the decision point, including queued operations, residual work, outstanding writes and publisher state.
> 3. Preserve matched future inputs and independent root histories, as already specified.
> 4. Apply the same routing comparison under both predeclared background-demand settings.
> 5. Report absolute breach risk and paired incremental risk, with the frozen simultaneous confidence bounds.
> 6. Preserve 25% → 35% as a later forecasting experiment. Do not expand the initial pilot to test it.
> 7. Do not adjust the routing step after seeing the pilot results to obtain a favourable GO decision.

<details><summary>2 previous messages</summary>

> I’ll record the approved routing step and its timing in the pilot spec, then bring you the decision about when higher background demand begins.
>
> <details><summary>Edited a file, explored a list</summary>
>
> <details><summary>Explored a list</summary>
>
> - Listed files
>
> </details>
>
> - Wrote `./feasibility_pilot/SPEC.md` (+10 -2)
>
> </details>
</details>

Recorded **25% Java hold versus 60% Java promote** as the sole routing step eligible for GO. The assigned share applies to new arrivals immediately after the decision point and stays fixed for 120 seconds. Outstanding writes retain their routes, and each matched pair inherits the same DB queue, residual work, outbox records and publisher state. Both background settings use the frozen risk-reporting rule. The 25%→35% step is reserved for the later forecasting study. [Approved routing intervention](<./feasibility_pilot/SPEC.md:26>)

### Next decision — when should higher background demand begin?

I recommend **warming up each root once at reference background demand and 25% Java**, then branching that state four ways. Two continuations keep reference background demand. Two switch to higher demand for newly arriving background queries. Each setting gets one hold and one promote continuation. A query already running at the cut keeps its remaining service time in all four.

This makes the C3 question precise: **does an increase in independent background demand change the cost of promotion over the next 120 seconds, given the same starting backlog?** Warming up separately at high demand would answer a different, also useful question about promotion into *established* contention, where a backlog may already have accumulated. The common starting state gives the cleaner first causal test. Its limit is that pre-decision telemetry contains no evidence of the coming demand increase, so C3 alone cannot establish early warning.

**Shall we freeze a common reference-demand history for C2 and C3, with higher background demand beginning at the decision point in C3?**

> Approved. Freeze a **common reference-demand warm-up history at 25% Java** for the C2/C3 migration comparisons.
>
>
>
> At the decision point, fork each independent root history into four continuations:
>
> 1. Reference background demand + 25% Java hold.
> 2. Reference background demand + 60% Java promote.
> 3. Higher background demand + 25% Java hold.
> 4. Higher background demand + 60% Java promote.
>
> Apply higher background demand only to newly arriving background queries after the decision point. Existing queries retain their remaining work.
>
>
>
> Preserve the identical physical state across all four branches and use matched future stochastic inputs, consistent with the frozen evaluation protocol.
>
>
>
> This defines C3 as the interaction between routing promotion and a post-decision increase in background workload.
>
>
>
> Please explicitly record the limitation that this experiment tests an unexpected demand increase, not promotion into an already-established high-contention regime.
>
>
>
> For the later particle-filter experiments, retain a separate established-contention scenario in which elevated background demand exists before the decision point and can potentially influence pre-decision outbox observations.
>
>
>
> Do not add that scenario to the initial pilot unless required by an existing frozen control.
>
>
>
> Keep the background-only overload control separate, as already specified.

<details><summary>2 previous messages</summary>

> I’ll record the four continuations and the limit on what C3 can show, then bring you the next decision about the background queries themselves.
>
> <details><summary>Edited a file, ran a command</summary>
>
> - Ran `git -C [TMP]/aims5701-sources.UIMKL3 show main:lesson_logs/aims5701/projects/particle_filter_feasibility_review.md | rg -n 'Poisson|duration|background quer' | cut -c1-1300`
> - Wrote `./feasibility_pilot/SPEC.md` (+14 -3)
>
> </details>
</details>

Recorded the **common reference-demand warm-up at 25% Java** and the four C2/C3 continuations. All four inherit the same queue, residual work, outstanding writes and publisher state. C3 measures how an unexpected increase in background demand changes the effect of promotion. Its pre-decision telemetry is identical to C2’s, so it cannot establish advance warning of that increase. The established-contention scenario is reserved for later forecasting, and C4 remains the separate all-Ruby overload control. [Pilot specification](./feasibility_pilot/SPEC.md:26)

### Next decision — what physically changes when background demand rises?

I recommend **increasing the arrival rate of background queries while keeping their service-time distribution fixed**. Use a Poisson arrival stream and independent exponential DB service times with the same mean in C2 and C3, as proposed in the feasibility review. In C3, retain every reference query at the same arrival time with the same work, then add an independent stream of extra queries after the cut. Both C3 routing branches receive exactly those same extra queries. [Feasibility review](https://github.com/alistairkung/msc-ai-learning/blob/1926d104a81388387f9314308fa3e4f0cab886d3/lesson_logs/aims5701/projects/particle_filter_feasibility_review.md)

The distinction matters for a FIFO server. One long query can block every write behind it for its full remaining service time. Several shorter queries with the same total work can leave gaps for writes. Changing frequency alone gives C3 a precise interpretation: **does promotion become more harmful when the same kind of expensive query arrives more often?** Numerical rates and mean service time can then be chosen together with the foreground workload, since all three determine DB headroom.

**Shall we freeze this rate-only increase, with Poisson background arrivals and a common exponential query service-time distribution across C2 and C3?**

> Approved. Freeze a **rate-only increase in background query arrivals** for C3.
>
>
>
> Use:
>
> - Poisson arrivals for independent background queries.
> - Independent exponentially distributed database service times with the same mean under reference and higher background demand.
> - A reference query stream shared across all four C2/C3 continuations.
> - An additional independent query-arrival stream beginning at the decision point for both higher-demand continuations.
> - Identical service demands for matched query identities across routing branches.
>
> This makes C3 a test of how increasing the frequency of otherwise equivalent background queries changes the operational consequences of promoting Java traffic.
>
>
>
> Please preserve these safeguards:
>
> 1. Do not change individual query service-time distributions between C2 and C3.
> 2. Preserve existing queued and in-service background queries at the decision point.
> 3. Keep the additional query stream identical between the high-demand hold and promote branches.
> 4. Document that Poisson arrivals and exponential service times are simplifying assumptions, not calibrated production workload distributions.
> 5. Keep the isolated analytical queue validation separate from the scientific controls.
>
> Record this decision in `feasibility_pilot/SPEC.md`.
>
>
>
> The next grill question should address the **numerical workload parameters and resulting DB utilisation**, including reference versus higher background demand, Ruby/Java synchronous service costs and publisher work.
>
>
>
> We should freeze those parameters before running the pilot, rather than tuning them retrospectively to obtain a positive result.

<details><summary>1 previous message</summary>

> I’ll record the approved background-query model, then calculate the offered DB load for a candidate parameter set. I’ll use work accounting only, so the breach outcomes remain unseen.
</details>

Recorded the **rate-only background intervention**. Every matched reference query has the same arrival time and service demand in all four branches. The two C3 branches receive the same additional independent Poisson stream after the decision point. Queued and in-service work carries through the cut. The spec identifies the arrival and service distributions as synthetic assumptions and keeps the analytical queue check separate. [Pilot specification](./feasibility_pilot/SPEC.md:39)

### Next decision — numerical workload and DB headroom

I recommend the following **synthetic parameter set**. I selected it by accounting for offered work before running any simulation. Both migration comparisons leave average DB headroom, while C4 deliberately exceeds capacity even at 0% Java.

| Component | Proposed value |
|---|---|
| Shared DB | One non-preemptive FIFO server providing 1 DB work-second per elapsed second |
| Application arrivals | Poisson, **40 eligible writes/s**, independent of background arrivals |
| Ruby synchronous work | One DB visit. Exponential business work with **11 ms mean**, plus **1 ms** for the atomic outbox insert. Total mean **12 ms** |
| Java synchronous work | Same visit and insert. Business work has **15 ms mean** in the migration condition, giving **16 ms** total. The placebo uses Ruby’s **exact service draw** |
| Publisher | **1 ms** DB work to claim and **1 ms** to mark each event. A nominal **2 ms** sink acknowledgement occurs with the DB released |
| Background queries | Exponential DB work with **40 ms mean** per query. Reference **3.5 queries/s**. C3 adds **2 queries/s** for a total of **5.5/s**. The separate C4 overload uses **12.5/s** |

With those values, the background demand is the query rate times 0.040 DB seconds. The total offered load includes the synchronous transaction and both publisher visits for every eligible write.

| Setting | Background demand | Total at 0% Java | Total at 25% hold | Total at 60% promote |
|---|---:|---:|---:|---:|
| C2 reference | 14% | — | 74.0% | 79.6% |
| C3 higher | 22% | — | 82.0% | 87.6% |
| C4 overload | 50% | 106.0% | 110.0% | 115.6% |

Promotion adds **5.6 percentage points of offered DB load** in each setting: \(40 \times (0.60-0.25) \times (0.016-0.012)=0.056\). This gives C3 a specific scientific question: does the *same extra work* produce a larger breach-risk increment when the DB has less headroom?

The table expresses work owed by arriving requests as a percentage of capacity. We would measure actual utilisation separately as the fraction of horizon time the server is busy. For example, C4’s 106% means that an all-Ruby workload offers 1.06 seconds of work per second to a server that can perform at most one. In C2 and C3, queue ordering and service-time variability still determine whether either comparison reaches the **+10-point breach-risk criterion**.

**Shall we freeze this numerical workload for the pilot, including the separate C4 overload rate, and retain it whatever breach probabilities the runs produce?**

> Approved. Freeze the proposed numerical workload parameters for the feasibility pilot, including the separate C4 overload arrival rate.
>
>
>
> The offered-work calculations are consistent with our expected-load formulation, and the C2/C3 settings provide a useful comparison of the same 5.6-percentage-point increase in DB demand under different background conditions.
>
>
>
> Please record the exact parameters in `feasibility_pilot/SPEC.md`, including the service-time distributions, outbox DB visits, sink acknowledgement delay and background arrival rates.
>
>
>
> One additional diagnostic requirement:
>
>
>
> The binary 120-second SLO breach outcome may saturate when FIFO waiting becomes severe. Alongside the frozen primary endpoint, report:
>
> - Per-branch application write-latency distributions and useful tail percentiles.
> - Per-branch write deadline-miss fractions.
> - Database waiting times and queue growth.
> - Offered demand versus observed utilisation.
> - Absolute breach probabilities and paired incremental breach risk.
>
> These diagnostics must not replace the frozen primary outcome or change the +10-percentage-point GO criterion.
>
>
>
> Retain all parameter values regardless of the observed breach probabilities. Do not tune the workload, deadline or horizon to manufacture a favourable result.
>
>
>
> If the pilot is inconclusive because the binary endpoint saturates, report that explicitly. Any revised parameters should belong to a separately identified exploratory follow-up, not the frozen pilot.

<details><summary>1 previous message</summary>

> I’ll record the workload and saturation diagnostics in the spec, then bring you the remaining decision about which writes count at window and horizon boundaries.
</details>

Recorded the approved workload in [SPEC.md](./feasibility_pilot/SPEC.md:49), including the service distributions, atomic insert, publisher claim and mark costs, off-DB acknowledgement delay, and separate C4 overload rate. The 25%→60% promotion raises offered DB load from **74.0% to 79.6%** in C2 and **82.0% to 87.6%** in C3.

For each branch, the report will show the write-latency distribution with **p50, p95 and p99**, deadline-miss counts and fractions, DB wait times and queue growth, offered work and observed utilisation, and absolute and paired breach risks. If both branches breach almost always, the report will identify saturation and show how much waiting worsened. The frozen binary endpoint and **+10-point GO criterion** still govern the decision. [Diagnostic requirements](./feasibility_pilot/SPEC.md:70)

**Next decision — how should a write that finishes after 120 seconds appear in the latency distribution?** Consider a write arriving at 119.70 s. Its deadline is 119.95 s. If it commits at 120.40 s, the primary endpoint already knows it missed, but a latency summary built only from completions before the cutoff would omit its **700 ms** latency. Under overload, that would preferentially hide the longest waits.

I recommend freezing the breach score, queue state and utilisation at 120 s, then following the scored write cohort until every member commits **solely to complete its latency distribution**. A commit exactly at its deadline is on time. A deadline exactly at 30, 60, 90 or 120 s belongs to the window ending there. A write arriving at 119.90 s has its deadline beyond the horizon and falls outside this scored cohort.

**Shall we use this deadline-based cohort for both the primary score and the latency diagnostics, with post-horizon follow-up solely to recover its complete latency tails?**

> Approved. Use the **deadline-based scored cohort** for both the primary SLO endpoint and application latency diagnostics.
>
>
>
> A write belongs to the scored cohort if:
>
> - It arrives after the decision point.
> - It is eligible for scoring.
> - Its 250 ms deadline falls within the 120-second horizon, including the endpoint.
>
> A commit exactly at the deadline is on time.
>
>
>
> Assign deadlines at 30, 60, 90 and 120 seconds to the window ending at that boundary.
>
>
>
> At 120 seconds, freeze:
>
> 1. The primary SLO breach outcome.
> 2. Window denominators and deadline-miss counts.
> 3. DB utilisation and queue state.
> 4. Outbox telemetry and other horizon-limited measurements.
>
> Then allow scored writes that remain outstanding to complete solely for diagnostic latency reporting.
>
>
>
> To keep this diagnostic follow-up well defined:
>
> - Do not admit new external application or background-query arrivals after the horizon.
> - Preserve already-admitted queued and in-service work, including outstanding publisher operations.
> - Do not use post-horizon outcomes to modify the frozen SLO breach score.
> - Set a deterministic maximum follow-up duration as a safety limit. If any scored writes remain unfinished at that limit, report their count and treat their completion latencies as censored rather than silently omitting them.
> - Make clear that post-horizon latency diagnostics use a drained continuation, not an uninterrupted production workload.
>
> Record this policy in `feasibility_pilot/SPEC.md` and add boundary tests covering deadlines at the evaluation-window edges and writes completing after the horizon.
>
>
>
> Continue the grill only for remaining implementation-blocking scientific decisions. Do not begin implementation yet.

<details><summary>1 previous message</summary>

> I’ll record the scoring and drain rules, including a concrete follow-up cap and boundary cases for the future test suite. Then I’ll bring you the remaining publisher-slowdown decision.
</details>

Recorded the deadline-based cohort and the 120-second measurement freeze. I set the diagnostic drain cap to **120 additional simulated seconds**, ending at 240 seconds after the decision. During the drain, admitted work continues and external arrivals stop. Any scored writes still unfinished at the cap remain in the denominator and are reported as right-censored. [Scoring and drain policy](./feasibility_pilot/SPEC.md:70)

The spec now includes deterministic acceptance cases for all four window edges, commits exactly at deadline, post-horizon completions, and censoring at the drain cap. One case requires a write arriving at 119.700 s and committing at 120.400 s to produce **one frozen miss and a 700 ms diagnostic latency**. These are written test cases for implementation after approval. [Boundary tests](./feasibility_pilot/SPEC.md:82)

**Remaining scientific decision — how should C5 isolate a slow publisher?** I recommend a dedicated quiet-background configuration. Warm up at **25% Java, 40 writes/s, zero background queries and 2 ms acknowledgement**. From the same state, keep one branch nominal and set the other to **50 ms** for acknowledgements that begin after the cut. An acknowledgement already in flight keeps its remaining time. Match the application inputs and preserve the 1 ms DB claim and mark costs.

This gives the single slow worker a ceiling of about **19.2 events/s** even with zero DB waiting, against 40 offered writes/s. It creates a specific reason for outbox lag to grow. Whether writes stay healthy remains an observation: compare both branches’ breach risks, deadline misses and DB waits alongside pending count and oldest age. If writes also deteriorate, report that C5 failed to isolate the ambiguity.

**Shall we freeze this C5 comparison at 2 ms versus 50 ms acknowledgement, with zero background queries in both branches?**

> Approved. Freeze C5 as the dedicated publisher-only slowdown experiment.
>
>
>
> Use:
>
> - 25% Java routing throughout.
> - 40 eligible application writes/s.
> - Zero background-query arrivals.
> - A single shared outbox publisher.
> - Nominal acknowledgement delay of 2 ms.
> - Slow acknowledgement delay of 50 ms.
> - Unchanged 1 ms database claim and 1 ms database mark costs.
>
> Warm up both continuations from the same physical state under nominal acknowledgement timing. At the decision point, increase acknowledgement delay only for newly initiated acknowledgements in the slow branch. Already-running acknowledgements retain their remaining duration.
>
>
>
> Preserve matched application arrivals, routing draws and database service demands across both branches.
>
>
>
> Additional requirements:
>
> 1. Explicitly test that the publisher releases the shared DB resource while awaiting sink acknowledgement.
> 2. Measure outbox pending count, oldest pending age, processing delay and publisher throughput in both branches.
> 3. Compare application write-latency distributions, deadline-miss fractions, DB waiting and breach risks.
> 4. Account for the possibility that the slower publisher performs fewer DB claim/mark operations within the horizon. Do not artificially force equal completed relay work across branches.
> 5. The intended result is deterioration in outbox telemetry without material application-write deterioration. This is an empirical condition, not an assumed outcome.
> 6. If application writes deteriorate materially, report that the control did not successfully isolate publisher-specific sensor ambiguity. Do not retune the acknowledgement delay after inspecting results.
>
> Record this configuration in `feasibility_pilot/SPEC.md`.

<details><summary>1 previous message</summary>

> I’ll record the C5 configuration and its DB-release test, then bring you the remaining decision about what counts as material write deterioration.
</details>

Recorded C5 in [SPEC.md](./feasibility_pilot/SPEC.md:70). Both branches inherit one nominal warm-up state at 25% Java, 40 eligible writes/s and zero background queries. Only acknowledgements newly initiated in the slow branch take 50 ms. An acknowledgement already underway keeps its remaining time.

The required DB-release test has a concrete observable result: a short application write must be able to acquire the DB and **commit while the publisher is still awaiting acknowledgement**. The report will compare outbox age, count, processing delay and throughput alongside write latency, deadline misses, DB waits and breach risks. It will also report actual claim and mark counts, so any reduction in relay work within the horizon remains visible. [C5 tests and measurements](./feasibility_pilot/SPEC.md:74)

**Remaining decision — what evidence is sufficient to call writes healthy in C5?** A small measured difference alone is insufficient. Both branches could be unhealthy, or the interval could still allow substantial harm.

I recommend this synthetic rule for the **write-health part** of C5, using 400 matched nominal/slow pairs:

- **Absolute health:** the one-sided 95% upper confidence bound on horizon breach probability must be **below 5% in each branch**.
- **Incremental harm:** the one-sided 95% upper confidence bound on the paired **slow-minus-nominal** risk difference must be **below +2 percentage points**.

The first limit concerns the percentage of *horizons* that breach. The existing 5% SLO threshold concerns the percentage of *writes within a window* that miss their deadline. If uncertainty prevents either C5 limit from clearing, the isolation result is inconclusive. If the data establish material write deterioration, isolation failed. Outbox deterioration must still be demonstrated separately.

**Shall we freeze these two write-health limits for C5?**

> Approved. Freeze the proposed C5 write-health criteria:
>
> 1. **Absolute health:** One-sided 95% upper confidence bound on horizon breach probability below 5% in both nominal and slow-publisher branches.
> 2. **Incremental harm:** One-sided 95% upper confidence bound on the paired slow-minus-nominal breach-risk difference below +2 percentage points.
>
> Use 400 independent matched nominal/slow histories.
>
>
>
> Please specify the exact paired confidence-bound construction before implementation. Preserve the matched-pair structure and use a statistically valid one-sided upper bound.
>
>
>
> A few qualifications:
>
> - These are synthetic experimental criteria, not historical production SLOs.
> - If an upper confidence bound fails to clear a threshold because of statistical uncertainty, report the C5 result as inconclusive rather than automatically declaring the simulator invalid.
> - If the results establish material write deterioration, C5 has failed to isolate publisher-specific sensor ambiguity.
> - Demonstrating healthy writes is necessary but not sufficient: outbox telemetry must also deteriorate meaningfully.
> - Report the actual outbox backlog, pending age, commit-to-mark delay, throughput and DB claim/mark activity.
> - Do not modify the 2 ms / 50 ms acknowledgement delays, workload parameters or thresholds after observing results.
>
> Please record the criteria in `feasibility_pilot/SPEC.md`.
>
>
>
> Also incorporate the historical architecture clarification: the original migration programme had heterogeneous publisher implementations, including Ruby-based publishers and services rewritten alongside event-driven redesigns. The shared logical publisher in this pilot is a deliberate experimental control, not a reconstruction of one historical deployment.

<details><summary>1 previous message</summary>

> I’ll record the C5 confidence bounds and the historical publisher clarification, then bring you a proposed threshold for meaningful outbox deterioration.
</details>

Recorded the C5 write-health criteria for **400 independent matched nominal/slow pairs**. Each branch must have a one-sided 95% Clopper–Pearson upper bound on breach risk **below 5%**. For incremental harm, the spec subtracts the 97.5% lower bound on the probability that *only nominal breaches* from the 97.5% upper bound on the probability that *only slow breaches*. This gives a conservative one-sided 95% upper bound on the paired difference, which must be **below +2 percentage points**. [C5 write-health specification](./feasibility_pilot/SPEC.md:80)

An upper bound that fails to clear its margin leaves health inconclusive unless there is evidence of a violation. I specified the corresponding paired **lower** bound to make that distinction operational: if it reaches +2 points, the slowdown establishes material write deterioration and C5 has failed to isolate publisher-specific ambiguity. All outbox and DB activity measurements are reported in either case.

I also recorded that the historical programme used heterogeneous publishers, including Ruby-based publishers, and that some rewrites coincided with event-driven redesigns. The pilot’s shared logical publisher holds publication costs common across routes for the experiment. [Historical context](./feasibility_pilot/SPEC.md:9)

**Remaining C5 decision — what outbox deterioration is large enough to count?** I recommend using **oldest pending age at 120 seconds**. It captures a stalled publisher even when few events finish and commit-to-mark delay describes only the rows that got through.

My proposed rule is that the slow branch’s oldest pending row must be **at least 5 seconds older** than nominal in a majority of matched histories, with the one-sided 95% exact lower bound on that fraction **above 50%**. For this comparison only, an empty outbox contributes zero seconds of outstanding age and retains an explicit empty flag in the telemetry. Five seconds is a proposed synthetic margin. Backlog, throughput, processing delay and claim/mark activity would explain the result without giving C5 multiple chances to pass.

**Shall we freeze that paired oldest-age rule as the outbox criterion for C5?**

> Approved. Freeze **oldest pending age at the 120-second horizon** as the primary C5 outbox deterioration criterion.
>
>
>
> Use the paired rule:
>
> - For each matched history, calculate slow-publisher oldest pending age minus nominal-publisher oldest pending age.
> - Count a success when the difference is at least +5 seconds.
> - Require the one-sided 95% exact Clopper–Pearson lower confidence bound on the success fraction to exceed 50%.
>
> A few clarifications:
>
> 1. Pending events include all committed but not yet marked-processed outbox records, including claimed and in-flight events awaiting acknowledgement.
> 2. An empty outbox contributes zero seconds of outstanding age, with its empty status explicitly recorded.
> 3. The +5-second margin is a synthetic experimental threshold, not a production monitoring threshold.
> 4. Preserve the previously frozen C5 write-health criteria. C5 establishes publisher-specific sensor ambiguity only if both application write health and meaningful outbox deterioration are demonstrated.
> 5. Continue reporting backlog, throughput, completed processing delays and DB claim/mark activity as diagnostics. Do not introduce additional alternative criteria for passing C5.
>
> Please record this in `feasibility_pilot/SPEC.md`.

<details><summary>1 previous message</summary>

> I’ll record the paired oldest-age rule, verify its exact cutoff for 400 histories, and keep the other outbox measurements diagnostic.
</details>

Recorded **oldest pending age at 120 seconds** as C5’s sole outbox deterioration criterion. Every committed row remains pending until its DB mark completes, including rows awaiting acknowledgement or marking. An empty outbox records age zero and an explicit empty flag. [C5 specification](./feasibility_pilot/SPEC.md:91)

I verified the exact cutoff: **217 of 400 matched histories** must show a slow-minus-nominal age increase of **at least 5 seconds** for the one-sided 95% Clopper–Pearson lower bound to exceed 50%. At 216 successes the criterion fails. C5 also requires all frozen write-health checks to pass. Backlog, throughput, completed processing delays and DB activity remain diagnostics.

**Next decision — when should a valid negative migration result lead to NO-GO?** I recommend distinguishing two outcomes before running the pilot:

- **NO-GO for forecasting this routing step under the frozen workload** if validation passes and *both* C2 and C3 have simultaneous one-sided 95% **upper** bounds below +10 points. That would rule out the target effect in both eligible comparisons at the chosen confidence level, even if promotion lengthens waits.
- **MODIFY / inconclusive** if neither comparison qualifies for GO but at least one still admits a +10-point effect. Report whether binary saturation, sampling uncertainty or a control failure limits the conclusion. Any follow-up gets its own predeclared contract.

The upper bounds would use the same paired discordant counts and Bonferroni allocation as the frozen lower bounds, with the directions reversed. **Shall we freeze that distinction between NO-GO and inconclusive?**

> Approved. Freeze the proposed distinction between GO, NO-GO and MODIFY / inconclusive.
>
>
>
> Use the existing paired-discordance framework and predeclared Bonferroni allocation to calculate simultaneous one-sided upper bounds for C2 and C3, alongside the previously frozen simultaneous lower bounds.
>
>
>
> Decision rules:
>
> - **GO:** At least one eligible C2/C3 comparison has a simultaneous lower confidence bound reaching +10 percentage points, subject to the required validation and control checks.
> - **NO-GO:** Validation and required controls pass, and both C2/C3 simultaneous upper confidence bounds are strictly below +10 percentage points.
> - **MODIFY / inconclusive:** Neither GO nor NO-GO is established, or a control limitation prevents a defensible scientific conclusion.
>
> Please distinguish implementation or validation failure from a valid negative experimental result.
>
>
>
> NO-GO applies to the **frozen workload, routing intervention and binary endpoint**, not to the general possibility of using particle filtering for deployment-risk prediction.
>
>
>
> Continue reporting latency distributions, queue waiting, deadline-miss rates and absolute breach probabilities even when the binary incremental-risk result is negative.
>
>
>
> Do not change workload parameters, the +10-point threshold or the replication budget in response to the findings.
>
>
>
> Record this in `feasibility_pilot/SPEC.md`, then conclude the grill and finalise `SPEC.md` and `IMPLEMENTATION_PLAN.md` for approval.

<details><summary>2 previous messages</summary>

> I’ll record the verdict rules, then check the spec and implementation plan against the committed research documents. I’ll make the remaining execution defaults explicit for your approval and stop before implementation.
>
> The verdict rules are in the spec, including the strict NO-GO boundary and how to report an invalid run. I’m finishing the implementation plan with reproducible commands, output tables and acceptance checks for each control.
</details>

The specification grill is complete. Both documents are ready for approval.

- [SPEC.md](./feasibility_pilot/SPEC.md) defines the simulator, five controls, scored cohort, uncertainty calculations and verdict rules.
- [IMPLEMENTATION_PLAN.md](./feasibility_pilot/IMPLEMENTATION_PLAN.md) defines the milestones, module interfaces, commands, acceptance tests, outputs and stopping conditions.

The final decision uses the unrounded paired bounds across C2 and C3:

| Verdict | Rule |
|---|---|
| **GO** | Validation and required controls pass, and at least one simultaneous lower bound reaches **+10 percentage points**. |
| **NO-GO** | Validation and required controls pass, and both simultaneous upper bounds are **strictly below +10 points**. |
| **MODIFY / inconclusive** | Neither rule is established, or a control limitation, validation failure or incomplete run prevents interpretation. |

NO-GO applies specifically to the frozen workload, 25%→60% intervention and binary endpoint. Every verdict retains the latency distributions, queue waits, deadline-miss rates, absolute risks and paired increments. The report records implementation failures separately from valid experimental findings. [Verdict and stopping conditions](./feasibility_pilot/SPEC.md:180)

**Execution defaults included for your approval** are a 60-second finite warm-up, 16 exact-placebo roots, 400 C4 roots with an all-Ruby baseline warmed at 0% Java, and four analytical queue checks using 32 seeds per setting and a ±10% equivalence tolerance. Descriptive intervals use 10,000 whole-root bootstrap resamples. The seed manifest starts from `57012026`.

I verified the load arithmetic, analytical queue reference values, C5’s 217-of-400 cutoff and document links. This was a document-only review. **Implementation and pilot execution await your explicit approval of both documents.**

> I've reviewed `feasibility_pilot/SPEC.md` and `feasibility_pilot/IMPLEMENTATION_PLAN.md`.
> **Both documents are approved for implementation. The scientific grill is complete.**

<details><summary>2 previous messages</summary>

> I’ll implement and run the approved pilot. I’ll verify the queue, replay and scoring checks before interpreting any migration results, and I’ll preserve the frozen inputs for every verdict.
>
> <details><summary>Created 7 files, explored 3 files, ran 5 commands</summary>
>
> <details><summary>Explored 3 files</summary>
>
> - Read `./feasibility_pilot/SPEC.md`
> - Read `./feasibility_pilot/IMPLEMENTATION_PLAN.md`
> - Read `./CODE_STYLE.md`
>
> </details>
>
> - Ran `pwd; git status --short --branch; rg --files --hidden -g '!.git'`
>
> - Ran `which -a python3 uv; python3 --version; python3 -m pip list --format=freeze | rg -i 'simpy|numpy|scipy|pytest|matplotlib'; sysctl -n hw.ncpu; df -h .`
>
> - Ran `cat dependency-install.log; python3 -c 'import os;print(os.cpu_count())'; cat ../AGENTS.md`
>
> - Ran `mkdir -p configs experiments simulator tests && python3 -m venv .venv && .venv/bin/python -m pip install --disable-pip-version-check simpy numpy scipy matplotlib pytest > dependency-install.log 2>&1`
>
> - Wrote `./feasibility_pilot/.gitignore` (+7 -0)
>
> - Wrote `./feasibility_pilot/configs/pilot.toml` (+38 -0)
>
> - Wrote `./feasibility_pilot/experiments/config.py` (+61 -0)
>
> - Wrote `./feasibility_pilot/simulator/inputs.py` (+47 -0)
>
> - Wrote `./feasibility_pilot/simulator/model.py` (+122 -0)
>
> - Ran `tail -n 4 dependency-install.log; .venv/bin/python -m pip freeze > requirements.lock; cat requirements.lock`
>
> - Wrote `./feasibility_pilot/experiments/observations.py` (+119 -0)
>
> - Wrote `./feasibility_pilot/experiments/runner.py` (+57 -0)
>
> </details>
</details>

> [$implement-spec]([HOME]/.agents/skills/implement-spec/SKILL.md)&#x20;
>
>
>
> Proceed autonomously with the feasibility pilot, following the approved documents and repository-root `CODE_STYLE.md`.
>
> One reporting clarification: preserve the distinction between C2/C3 migration-mechanism evidence and C5 publisher-specific sensor-ambiguity evidence. Keep the frozen overall verdict rule unchanged, but report each scientific finding independently so that failure of one control does not obscure valid results from another.
>
> Implementation instructions:
>
> 1. Keep all implementation, dependencies, tests, configurations and generated evidence under `feasibility_pilot/`.
> 2. Follow the approved implementation milestones.
> 3. Implement and verify C0 and C1 before interpreting scientific results.
> 4. Execute the frozen experiments using the approved configuration, seed layout and replication budgets.
> 5. Do not retune parameters, redefine thresholds or increase the replication budget to obtain a favourable result.
> 6. Fix genuine implementation defects and preserve evidence of failed checks.
> 7. Generate the reproducible results, plots, manifest and `FEASIBILITY_REPORT.md`.
> 8. Independently reconstruct the statistical conclusions from the saved results.
> 9. Run the full automated test suite, perform a complete diff review and document any deviations from the specification.
> 10. Present the final GO / NO-GO / MODIFY assessment with supporting evidence.
>
> You have autonomy over routine engineering decisions and implementation details.
>
> Do not implement the particle filter, a production rollout gate or an interactive dashboard.
>
> Do not reopen the scientific grill unless implementation reveals a genuinely blocking contradiction.
>
> **Begin implementation now and complete the feasibility pilot within the approved scope.**

<details><summary>27 previous messages</summary>

> I’ll use the implement-spec skill to continue from the existing simulator, verify C0 and C1, and run the frozen experiments. The report will give C2/C3 and C5 separate findings before applying the overall verdict rule.
>
> <details><summary>Ran 5 commands</summary>
>
> <details><summary>Explored 2 files</summary>
>
> - Read `[HOME]/.agents/skills/code-review/SKILL.md`
> - Read `[HOME]/.agents/skills/tdd/SKILL.md`
>
> </details>
>
> - Ran `cat [HOME]/.agents/skills/implement-spec/SKILL.md; cat docs/agents/issue-tracker.md; git status --short --branch`
>
> - Ran `rg -n '^#' feasibility_pilot/SPEC.md feasibility_pilot/IMPLEMENTATION_PLAN.md; ls -A feasibility_pilot; git worktree list`
>
> - Ran `gh issue list --state all --limit 100 --json number,title,labels,state; rg --files --hidden feasibility_pilot -g '!.venv' -g '!__pycache__'`
>
> - Ran `git switch -c codex/feasibility-pilot && git add -- feasibility_pilot && git commit -m 'Capture approved pilot contract and initial simulator'`
>
> - Ran `git worktree add -b codex/pilot-validation [TMP]/pilot-validation-5701 codex/feasibility-pilot && git worktree add -b codex/pilot-analysis [TMP]/pilot-analysis-5701 codex/feasibility-pilot && git worktree add -b codex/pilot-report [TMP]/pilot-report-5701 codex/feasibility-pilot`
>
> </details>
>
> GitHub has no tickets for this pilot, so I’m using the approved milestones as the work breakdown. I’ll use the TDD skill for the specified acceptance checks and the code-review skill for the final standards and scientific review.
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `.venv/bin/python - <<'PY'
> from experiments.runner import run_root
> from experiments.config import read_config
> from dataclasses import replace
> from time import perf_counter
> c=replace(read_config("configs/pilot.toml"),seed=99005701)
> t=perf_counter()
> b,s=run_root(c,"C23",0)
> print("Development root seconds",perf_counter()-t, "branches", len(b), "uncompressed sample bytes",sum(a.nbytes for pack in s.values() for a in pack))
> PY`
> - Ran `cat feasibility_pilot/experiments/runner.py feasibility_pilot/experiments/observations.py; cat feasibility_pilot/simulator/inputs.py`
>
> </details>
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran `which ruff black; ls /opt/homebrew/bin | rg 'ruff|black'; cat feasibility_pilot/requirements.lock; git rev-parse HEAD`
> - Ran `cat > experiments/observations.py <<'PY'
> """Freeze horizon records before following outstanding writes for latency diagnostics."""
> from dataclasses import dataclass
>
> import numpy as np
>
> from experiments.config import MS, SECOND
> from simulator.model import KINDS, WRITE, CLAIM, MARK
>
> MISSING = -(10**18)
>
>
> def score_window(arrival, eligible, c):
>     deadline = arrival + c.deadline_ms * MS
>     if not eligible or arrival <= 0 or deadline > c.horizon * SECOND:
>         return None
>     return (deadline - 1) // (c.window * SECOND)
>
>
> def breaches(misses, denominator, fraction):
>     return misses > fraction * denominator
>
>
> def latency_quantiles(latency, censored, probabilities=(0.5, 0.95, 0.99)):
>     """Return a lower bound where a right-censored observation leaves a rank unresolved."""
>     if not len(latency):
>         return [None] * len(probabilities)
>     lower = np.quantile(latency, probabilities, method="inverted_cdf")
>     upper = np.quantile(np.where(censored, np.inf, latency), probabilities, method="inverted_cdf")
>     return [float(a) if a == b else {"lower": float(a)} for a, b in zip(lower, upper)]
>
>
> @dataclass
> class Lifecycle:
>     arrivals: np.ndarray
>     commits: np.ndarray
>     marks: np.ndarray
>
>     @classmethod
>     def from_model(cls, model):
>         rows = []
>         for write in model.writes.values():
>             previous = write.arrival
>             incomplete = False
>             for stamp in (write.commit, write.claim, write.ack, write.mark):
>                 if stamp is None:
>                     incomplete = True
>                 elif incomplete or stamp < previous:
>                     raise AssertionError("Invalid commit/claim/acknowledgement/mark order")
>                 else:
>                     previous = stamp
>             rows.append((write.arrival, MISSING if write.commit is None else write.commit,
>                          MISSING if write.mark is None else write.mark))
>         return cls(*np.asarray(rows, dtype=np.int64).reshape(-1, 3).T)
>
>     def pending(self, tick):
>         pending = (self.commits != MISSING) & (self.commits <= tick) & (
>             (self.marks == MISSING) | (self.marks > tick))
>         count = int(pending.sum())
>         age = (tick - int(self.commits[pending].min())) / SECOND if count else 0.
>         return count, age
>
>     def window(self, left, right):
>         commits = int(((self.commits > left) & (self.commits <= right)).sum())
>         processed = (self.marks > left) & (self.marks <= right)
>         marks = int(processed.sum())
>         initial, initial_age = self.pending(left)
>         final, final_age = self.pending(right)
>         assert final == initial + commits - marks
>         delays = (self.marks[processed] - self.commits[processed]) / SECOND
>         return dict(commits=commits, marks=marks, pending=final, pending_start=initial,
>                     empty=final == 0, age_s=final_age, age_start_s=initial_age,
>                     throughput=marks * SECOND / (right-left),
>                     delay_p50_s=float(np.median(delays)) if marks else None,
>                     delay_p95_s=float(np.quantile(delays, .95)) if marks else None)
>
>
> @dataclass
> class Visits:
>     kinds: np.ndarray
>     identities: np.ndarray
>     queued: np.ndarray
>     starts: np.ndarray
>     ends: np.ndarray
>
>     def queue(self, tick):
>         outstanding = (self.queued <= tick) & (self.ends > tick)
>         waiting = outstanding & (self.starts > tick)
>         residual_ns = (self.ends[outstanding] - np.maximum(self.starts[outstanding], tick)).sum()
>         return int(waiting.sum()), float(residual_ns / SECOND)
>
>     def deferred_publication(self, tick, c):
>         # Each admitted write owes two visits. Subtract work as each visit joins the DB queue.
>         offered = self.kinds[self.queued <= tick]
>         writes = np.count_nonzero(offered == WRITE)
>         claims_due = writes - np.count_nonzero(offered == CLAIM)
>         marks_due = writes - np.count_nonzero(offered == MARK)
>         return (claims_due * c.claim_ms + marks_due * c.mark_ms) / 1000
>
>     def window(self, left, right):
>         data = {}
>         for kind, name in enumerate(KINDS):
>             selected = self.kinds == kind
>             began = selected & (self.starts > left) & (self.starts <= right)
>             admitted = selected & (self.queued > left) & (self.queued <= right)
>             completed = selected & (self.ends > left) & (self.ends <= right)
>             overlap = np.minimum(self.ends[selected], right) - np.maximum(self.starts[selected], left)
>             waits = (self.starts[began] - self.queued[began]) / MS
>             data[name] = dict(visits=int(admitted.sum()), completed=int(completed.sum()),
>                               busy_s=float(np.maximum(0, overlap).sum() / SECOND),
>                               offered_s=float((self.ends[admitted] - self.starts[admitted]).sum()/SECOND),
>                               waits=len(waits), wait_sum_ms=float(waits.sum()),
>                               wait_p95_ms=float(np.quantile(waits,.95)) if len(waits) else None,
>                               still_waiting=int((selected & (self.queued <= right) & (self.starts > right)).sum()))
>         return data
>
>
> def horizon_records(model, cohort):
>     c = model.c
>     events = Lifecycle.from_model(model)
>     visits = Visits(*np.asarray(model.db.visits, dtype=np.int64).reshape(-1, 5).T)
>     assert np.all(visits.starts >= visits.queued) and np.all(visits.ends[:-1] <= visits.starts[1:])
>     denominators = [0] * (c.horizon // c.window)
>     misses = denominators.copy()
>     for identity, window in cohort:
>         write = model.writes[identity]
>         denominators[window] += 1
>         misses[window] += write.commit is None or write.commit > write.arrival + c.deadline_ms * MS
>
>     records = []
>     for i, (denominator, late) in enumerate(zip(denominators, misses)):
>         left = i * c.window * SECOND
>         right = left + c.window * SECOND
>         outbox = events.window(left, right)
>         db = visits.window(left, right)
>         initial_queue, initial_work = visits.queue(left)
>         queue, work = visits.queue(right)
>         busy = sum(item["busy_s"] for item in db.values())
>         offered = sum(item["offered_s"] for item in db.values())
>         relay_owed = db["write"]["visits"] * (c.claim_ms + c.mark_ms) / 1000
>         cohort_work = db["write"]["offered_s"] + db["query"]["offered_s"] + relay_owed
>         initial_deferred = visits.deferred_publication(left, c)
>         deferred = visits.deferred_publication(right, c)
>         assert abs(initial_work + offered - busy - work) < 1e-8
>         assert abs(initial_work + initial_deferred + cohort_work - busy - work - deferred) < 1e-8
>         assert busy <= c.window + 1e-10 and outbox["marks"] == db["mark"]["completed"]
>         records.append(dict(window=i+1, eligible=denominator, misses=late,
>                             breach=breaches(late,denominator,c.miss_fraction), **outbox,
>                             queue_start=initial_queue, queue=queue, work_start_s=initial_work, work_s=work,
>                             realised_cohort_work_s=cohort_work, relay_owed_s=relay_owed,
>                             deferred_start_s=initial_deferred,deferred_s=deferred,utilisation=busy/c.window,db=db))
>     assert records[-1]["pending"] == len(model.pending)
>     return records
>
>
> def finish_latencies(model, cohort):
>     c = model.c
>     cap = (c.horizon + c.drain) * SECOND
>     unfinished = {i for i, _ in cohort if model.writes[i].commit is None}
>     if unfinished:
>         latest = max(end for k,i,_,_,end in model.db.visits if k == WRITE and i in unfinished)
>         model.advance(min(cap,latest))
>     rows = [model.writes[i] for i,_ in cohort]
>     elapsed = np.array([(w.commit if w.commit is not None else cap)-w.arrival for w in rows], dtype=np.int64)
>     java = np.array([w.java for w in rows],dtype=bool)
>     censored = np.array([w.commit is None for w in rows],dtype=bool)
>     return elapsed,java,censored
> PY`
> - Ran `cat > experiments/storage.py <<'PY'
> """Root is the atomic unit for resume, checksums and statistical pairing."""
> import hashlib
> import json
> import os
> from pathlib import Path
> import tempfile
>
> import numpy as np
> from experiments.runner import arms, run_root
>
>
> def digest(path):
>     with Path(path).open("rb") as stream:
>         return hashlib.file_digest(stream, "sha256").hexdigest()
>
>
> def save_json(path, value):
>     path = Path(path)
>     path.parent.mkdir(parents=True, exist_ok=True)
>     with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w") as stream:
>         json.dump(value, stream, sort_keys=True, allow_nan=False, separators=(",", ":"))
>         stream.write("\n")
>         tmp = stream.name
>     os.replace(tmp, path)
>
>
> def load_json(path):
>     return json.loads(Path(path).read_text())
>
>
> def budgets(c):
>     return {"C23": c.migration_roots, "C4": c.overload_roots, "C5": c.publisher_roots}
>
>
> def root_paths(out, family, root):
>     return (out / "branches" / family / f"{root:04d}.json",
>             out / "samples" / family / f"{root:04d}.npz")
>
>
> def read_root(out, c, family, root, signature):
>     branch_path, sample_path = root_paths(out, family, root)
>     record = load_json(branch_path)
>     if (record["family"], record["root"], record["signature"]) != (family, root, signature):
>         raise ValueError(f"Root provenance mismatch at {branch_path}")
>     if set(record["branches"]) != {a.name for a in arms(c, family)}:
>         raise ValueError(f"Incomplete branch vector at {branch_path}")
>     if digest(sample_path) != record["sample_digest"]:
>         raise ValueError(f"Sample digest mismatch at {sample_path}")
>     return record["branches"]
>
>
> def compute_root(task):
>     c, out, family, root, signature = task
>     branch_path, sample_path = root_paths(out, family, root)
>     if branch_path.exists():
>         read_root(out, c, family, root, signature)
>         return family, root
>     branches, samples = run_root(c, family, root)
>     arrays = {}
>     for arm, (elapsed, java, censored) in samples.items():
>         arrays.update({arm+"_ns": elapsed, arm+"_java": java, arm+"_censored": censored})
>     sample_path.parent.mkdir(parents=True, exist_ok=True)
>     with tempfile.NamedTemporaryFile(dir=sample_path.parent, delete=False) as stream:
>         np.savez_compressed(stream, **arrays)
>         tmp = stream.name
>     os.replace(tmp, sample_path)
>     save_json(branch_path, dict(family=family, root=root, signature=signature,
>                                 sample_digest=digest(sample_path), branches=branches))
>     return family, root
> PY
> cat > experiments/__main__.py <<'PY'
> """Commands to validate, execute and report the fixed experiment."""
> import argparse
> from concurrent.futures import ProcessPoolExecutor
> from contextlib import contextmanager
> from dataclasses import asdict
> import fcntl
> import hashlib
> import importlib.metadata
> import json
> import os
> from pathlib import Path
> import platform
> import shutil
> import subprocess
> import sys
> import time
>
> from experiments.config import read_config
> from experiments.storage import budgets, compute_root, digest, load_json, read_root, save_json
>
> BASE = Path(__file__).resolve().parents[1]
>
>
> def identity(config_path):
>     physics = ["SPEC.md", "requirements.lock", "experiments/config.py", "experiments/storage.py",
>                "experiments/observations.py", "experiments/runner.py", "experiments/validation.py"]
>     physics += sorted(str(p.relative_to(BASE)) for p in (BASE/"simulator").glob("*.py"))
>     files = {f: digest(BASE/f) for f in physics}
>     files["config"] = digest(config_path)
>     signature = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
>     return signature, files
>
>
> def source_files():
>     sources = [p for directory in ("experiments","simulator","tests") for p in (BASE/directory).glob("*.py")]
>     return {str(p.relative_to(BASE)): digest(p) for p in sorted(sources)}
>
>
> def git(*args):
>     return subprocess.check_output(["git", *args], cwd=BASE, text=True).strip()
>
>
> def new_manifest(config_path, c, signature, files):
>     return dict(signature=signature, input_digests=files, source_files=source_files(),
>                 config=asdict(c), config_filename=config_path.name, python=sys.version,
>                 platform=platform.platform(), git_revision=git("rev-parse", "HEAD"),
>                 git_status=git("status", "--short", "--untracked-files=normal"),
>                 dependencies={d.metadata["Name"]:d.version for d in importlib.metadata.distributions()},
>                 time_representation="integer nanoseconds; nearest nanosecond, positive Poisson gaps",
>                 ordering="external admissions, then DB/sink completions; stable insertion order at equal priority",
>                 seeds=dict(master=c.seed, generator="PCG64", entropy="SHA256 of slash-joined master/family/root/phase/source, big endian",
>                            scientific_root_ids={f:[0,n-1] for f,n in budgets(c).items()},
>                            application_sources=["application","routing","business"],
>                            background_sources=["reference-arrivals","reference-work","extra-arrivals","extra-work"]),
>                 expected=budgets(c), completed={}, timings_s={}, status="new")
>
>
> @contextmanager
> def exclusive_output(out):
>     out.mkdir(parents=True, exist_ok=True)
>     with (out/"run.lock").open("a") as lock:
>         fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
>         yield
>
>
> def incomplete_report(path, out, reason):
>     path.parent.mkdir(parents=True, exist_ok=True)
>     path.write_text("# Feasibility pilot\n\n**MODIFY / inconclusive.** "
>                     "The frozen evidence is incomplete or invalid.\n\n"
>                     + reason + "\n\nEvidence directory: " + str(out) + "\n")
>
>
> def execute_scientific(c, out, signature, workers, manifest):
>     from experiments.storage import root_paths
>     validation = load_json(out/"validation/result.json")
>     if not validation["passed"] or validation["signature"] != signature:
>         raise ValueError("Scientific run requires successful matching validation")
>     tasks = [(c,out,f,i,signature) for f,count in budgets(c).items() for i in range(count)]
>     counts = {f:0 for f in budgets(c)}
>     try:
>         with ProcessPoolExecutor(workers) as pool:
>             for family, root in pool.map(compute_root, tasks, chunksize=2):
>                 counts[family] += 1
>                 if counts[family] % 100 == 0:
>                     print(f"{family}: {counts[family]} complete", flush=True)
>     finally:
>         manifest["completed"] = {f:sum(root_paths(out,f,i)[0].exists() for i in range(n))
>                                  for f,n in budgets(c).items()}
>
>
> def write_window_tables(out, roots):
>     import csv
>     directory = out/"windows"
>     directory.mkdir(exist_ok=True)
>     for family,records in roots.items():
>         with (directory/(family+".csv")).open("w",newline="") as stream:
>             writer = None
>             for i, branches in enumerate(records):
>                 for arm, branch in branches.items():
>                     for window in branch["windows"]:
>                         row = dict(root=i,arm=arm)
>                         row.update({k:v for k,v in window.items() if k!="db"})
>                         for k, data in window["db"].items():
>                             row.update({k+"_"+key:value for key,value in data.items()})
>                         if writer is None:
>                             writer = csv.DictWriter(stream, fieldnames=list(row))
>                             writer.writeheader()
>                         writer.writerow(row)
>
>
> def render(c, out, signature, args, manifest):
>     from experiments.audit import audit
>     from experiments.metrics import summarize
>     from experiments.report import generate
>     validation = load_json(out/"validation/result.json")
>     if validation["signature"] != signature or not validation["passed"]:
>         incomplete_report(args.output, out, "The analytical or physical prerequisite did not pass.")
>         return False
>     roots = {f:[read_root(out,c,f,i,signature) for i in range(n)] for f,n in budgets(c).items()}
>     write_window_tables(out, roots)
>     summary = summarize(c, roots, validation["passed"])
>     save_json(out/"summary/verdict.json", summary)
>     reconstruction = audit(c,out,summary,validation["passed"])
>     save_json(out/"summary/independent-audit.json", reconstruction)
>     generate(c,out,args.plots,args.output,validation,roots,summary)
>     manifest["analysis_source_files"] = source_files()
>     return True
>
>
> def main():
>     parser = argparse.ArgumentParser(description=__doc__)
>     commands = parser.add_subparsers(dest="command", required=True)
>     for name in ("validate","run"):
>         sub = commands.add_parser(name)
>         sub.add_argument("--config", type=Path, required=True)
>         sub.add_argument("--out",type=Path,required=True)
>         sub.add_argument("--workers",type=int,default=min(8,os.cpu_count() or 1))
>     report = commands.add_parser("report")
>     report.add_argument("--from",dest="out",type=Path,required=True)
>     report.add_argument("--plots",type=Path,required=True)
>     report.add_argument("--output",type=Path,required=True)
>     args = parser.parse_args()
>     out = args.out
>     if not __debug__:
>         parser.error("Validation requires enabled invariant checks")
>     config_path = out/"pilot.toml" if args.command=="report" else args.config
>     c = read_config(config_path)
>     signature, files = identity(config_path)
>     with exclusive_output(out):
>         path = out/"manifest.json"
>         manifest = load_json(path) if path.exists() else new_manifest(config_path,c,signature,files)
>         if manifest["signature"] != signature:
>             raise ValueError("Source or config changed; preserve this attempt and use a fresh output directory")
>         if args.command != "report":
>             shutil.copyfile(config_path,out/"pilot.toml")
>         if args.command == "run" and not (out/"validation/result.json").exists():
>             raise ValueError("Run the validation command first")
>         start = time.monotonic()
>         manifest["status"] = args.command + " in progress"
>         save_json(path,manifest)
>         try:
>             if args.command=="validate":
>                 from experiments.validation import validate
>                 validation = validate(c,out,args.workers)
>                 validation["signature"] = signature
>                 save_json(out/"validation/result.json",validation)
>                 ok = validation["passed"]
>             elif args.command=="run":
>                 execute_scientific(c,out,signature,args.workers,manifest)
>                 ok = True
>             else:
>                 ok = render(c,out,signature,args,manifest)
>             manifest["status"] = args.command + (" complete" if ok else " failed")
>         except Exception as exc:
>             manifest["status"] = args.command+" failed"
>             message = f"{type(exc).__name__}: {exc}"
>             save_json(out/"failures"/f"{time.time_ns()}.json",dict(stage=args.command,error=message))
>             if args.command=="report":
>                 incomplete_report(args.output,out,message)
>             raise
>         finally:
>             manifest["timings_s"][args.command] = time.monotonic()-start
>             save_json(path,manifest)
>         if not ok:
>             raise SystemExit(1)
>
>
> if __name__=="__main__":
>     main()
> PY`
>
> </details>
>
> <details><summary>Explored a file, ran 3 commands</summary>
>
> - Ran `git status --short; cat [TMP]/pilot-analysis-5701/feasibility_pilot/experiments/metrics.py | tail -n 120; ls -l [TMP]/pilot-validation-5701/feasibility_pilot/experiments/; date -u`
>
> <details><summary>Explored a file</summary>
>
> - Read `[TMP]/pilot-validation-5701/feasibility_pilot/experiments/validation.py`
>
> </details>
>
> - Ran `cat > tests/test_storage.py <<'PY'
> from dataclasses import replace
> from pathlib import Path
>
> import numpy as np
> import pytest
>
> from experiments.config import read_config
> from experiments.storage import compute_root, read_root, root_paths
>
>
> def test_resume_preserves_pair_and_rejects_wrong_signature_or_samples(tmp_path):
>     c = replace(read_config("configs/pilot.toml"), seed=123, warmup=1, window=1, horizon=2)
>     task = (c, tmp_path, "C5", 0, "test-signature")
>     compute_root(task)
>     branches = read_root(tmp_path, c, "C5", 0, "test-signature")
>     assert set(branches) == {"nominal", "slow"}
>     assert branches["nominal"]["cut"] == branches["slow"]["cut"]
>     path, samples = root_paths(tmp_path,"C5",0)
>     before = path.stat().st_mtime_ns
>     compute_root(task)
>     assert path.stat().st_mtime_ns == before
>     with np.load(samples) as arrays:
>         assert len(arrays["nominal_ns"]) == branches["nominal"]["scored"]
>     with pytest.raises(ValueError, match="provenance"):
>         read_root(tmp_path,c,"C5",0,"other")
>     samples.write_bytes(b"incomplete")
>     with pytest.raises(ValueError, match="digest"):
>         compute_root(task)
> PY
> ruff format experiments/{storage,config,runner,observations,__main__}.py tests/test_storage.py
> .venv/bin/python -m pytest -q tests/test_storage.py`
>
> - Ran `git add -- feasibility_pilot/experiments feasibility_pilot/tests/test_storage.py && git commit -m 'Execute, record and resume paired root histories reproducibly'`
>
> </details>
>
> <details><summary>Ran 3 commands</summary>
>
> - Ran `git merge --no-edit e68c77c && git merge --no-edit d9f4595`
> - Ran `.venv/bin/python -m pytest -q tests && .venv/bin/python -m experiments validate --config configs/pilot.toml --out results/frozen`
> - Ran `tail -n 110 feasibility_pilot/experiments/validation.py; cat feasibility_pilot/experiments/runner.py; git status --short --branch`
>
> </details>
>
> All four analytical queue checks passed. The 16 placebo histories also matched exactly across 0%, 25%, 60% and 100% Java, including physical traces and SLO scores. The frozen C2–C5 run is now underway.
>
> <details><summary>Edited a file, explored a file, 3 lists, ran 3 commands</summary>
>
> <details><summary>Explored 2 files, 3 lists</summary>
>
> - Listed files in `frozen`
> - Listed files in `frozen`
> - Read `./CODE_STYLE.md`
> - Read `[HOME]/.agents/skills/code-review/SKILL.md`
> - Listed files in `experiments`
>
> </details>
>
> - Ran `rg -n 'def ' experiments/*.py simulator/*.py; rg --files results/frozen/branches | wc -l; ls -lh results/frozen/validation; git check-ignore .venv .pytest_cache .mpl-cache`
>
> - Ran `cat > experiments/integrity.py <<'PY'
> """Verify the frozen scenario assignments and accounting against saved observations."""
> import math
>
> import numpy as np
>
> from experiments.config import MS
> from experiments.runner import arms
> from experiments.storage import root_paths
>
>
> def verify_scientific_controls(c, out, roots):
>     checked = {}
>     for family, histories in roots.items():
>         count = 0
>         expected_arms = arms(c, family)
>         for root_id, branches in enumerate(histories):
>             _, path = root_paths(out, family, root_id)
>             with np.load(path) as samples:
>                 assert_matched_history(c, family, expected_arms, branches, samples)
>             count += 1
>         checked[family] = count
>     if c.load_fraction(0, c.overload) <= 1:
>         raise ValueError("C4 all-Ruby workload must exceed DB capacity")
>     return {"passed": True, "checked_roots": checked, "checks": [
>         "Configuration-specific work accounting and preserved prefix digests",
>         "Matched deadline cohorts, routing assignments and application demand",
>         "Query work equality within each setting; C3 adds the shared extra stream",
>         "Saved diagnostic latencies reproduce frozen horizon miss totals",
>         "C4 all-Ruby offered overload and complete branch vectors",
>     ]}
>
>
> def _same_values(left, right, message):
>     if not np.array_equal(left, right):
>         raise ValueError(message)
>
>
> def assert_matched_history(c, family, expected_arms, branches, samples):
>     prefixes = {}
>     cohort_sizes = None
>     input_work = {}
>     query_work = {}
>     routing = {}
>     for arm in expected_arms:
>         branch = branches[arm.name]
>         windows = branch["windows"]
>         actual = [w["eligible"] for w in windows]
>         if cohort_sizes is None:
>             cohort_sizes = actual
>         _same_values(actual, cohort_sizes, "Different eligible arrival cohorts")
>         if prefixes.setdefault(arm.prefix_share, branch["cut"]) != branch["cut"]:
>             raise ValueError("Branch prefix mismatch")
>         query_rate = (0 if family == "C5" else c.reference) + arm.extra
>         if (branch["share"] != arm.share or branch["query_rate"] != query_rate or
>                 not math.isclose(branch["expected_load"], c.load_fraction(arm.share, query_rate))):
>             raise ValueError("Routing or offered demand disagrees with frozen configuration")
>         demand = [w["db"]["write"]["offered_s"] for w in windows]
>         _same_values(demand, input_work.setdefault(arm.share, demand), "Matched writes changed DB demand")
>         queries = [w["db"]["query"]["offered_s"] for w in windows]
>         _same_values(queries, query_work.setdefault(query_rate, queries), "Unmatched query work")
>         elapsed = samples[arm.name + "_ns"]
>         flags = samples[arm.name + "_censored"]
>         java = samples[arm.name + "_java"]
>         _same_values(java, routing.setdefault(arm.share, java), "Unmatched route flags")
>         if len(elapsed) != sum(actual) or len(java) != len(elapsed) or len(flags) != len(elapsed):
>             raise ValueError("Incomplete stored latency cohort")
>         if (int(np.count_nonzero(flags)) != branch["censored"]
>                 or int(np.count_nonzero((elapsed > c.deadline_ms * MS) | flags)) != sum(w["misses"] for w in windows)):
>             raise ValueError("Latency diagnostics disagree with frozen misses")
>     if c.hold in routing and c.promote in routing and np.any(routing[c.hold] & ~routing[c.promote]):
>         raise ValueError("Promotion lost requests already routed to Java")
>     if family == "C23" and np.any(np.array(query_work[c.reference+c.extra]) < query_work[c.reference]):
>         raise ValueError("Higher-demand arm lost reference background work")
> PY
> sed -n '163,196p' experiments/__main__.py`
>
> - Ran `.venv/bin/python - <<'PY'
> import json
> from pathlib import Path
> v=json.loads(Path('results/frozen/validation/result.json').read_text())
> print("Passed",v["passed"],"placebo histories",len(v["placebo"]))
> print([(x["distribution"],x["rate"],x["mean_ms"],x["interval_ms"]) for x in v["queue"]])
> PY
> .venv/bin/python -m experiments run --config configs/pilot.toml --out results/frozen`
>
> - Wrote `./feasibility_pilot/experiments/__main__.py` (+6 -2)
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `rg --files results/frozen/branches | wc -l; cat results/frozen/manifest.json | .venv/bin/python -c 'import json,sys;m=json.load(sys.stdin); print(m["status"],m["timings_s"])'; git log -4 --oneline; cat ../.gitignore 2>/dev/null || true`
> - Ran `.venv/bin/python - <<'PY'
> from pathlib import Path
> from experiments.config import read_config
> from experiments.storage import load_json,budgets
> from experiments.metrics import summarize
> from experiments.integrity import verify_scientific_controls
> c=read_config("configs/pilot.toml")
> out=Path("results/frozen")
> roots={f:[load_json(out/"branches"/f/f"{i:04d}.json")["branches"] for i in range(n)] for f,n in budgets(c).items()}
> integrity=verify_scientific_controls(c,out,roots)
> s=summarize(c,roots,integrity["passed"])
> for k in ("migration","interaction","overload","publisher","risks","verdict"):
>  print(k,s[k])
> PY`
>
> </details>
>
> The 400 paired migration histories show a larger breach-risk increase at reference demand (+39.0 percentage points) than at higher demand (+17.25 points), where hold already breached in 82.25% of histories. In C5, all 400 pairs exceeded the outbox-age margin and neither branch recorded a write breach. I’m checking those findings against the saved records and a clean reproduction.
>
> <details><summary>Ran 4 commands</summary>
>
> - Ran `tail -n 85 [TMP]/pilot-report-5701/feasibility_pilot/experiments/report.py; rg -n 'bootstrap|audit\(' feasibility_pilot/experiments/audit.py; git status --short --branch | head -25`
> - Ran `cat > experiments/compare.py <<'PY'
> """Compare deterministic evidence from two independent executions of the same contract."""
> import argparse
> from collections import Counter
> import hashlib
> from pathlib import Path
>
> from experiments.storage import digest, load_json, save_json
>
>
> def inventory(root):
>     paths = []
>     for name in ("branches", "samples", "windows", "validation", "summary"):
>         paths.extend(p for p in (root/name).rglob("*") if p.is_file())
>     return {p.relative_to(root) for p in paths if p.name != "clean-reproduction.json"}
>
>
> def compare(original, reproduced):
>     first = load_json(original/"manifest.json")
>     second = load_json(reproduced/"manifest.json")
>     if original.resolve() == reproduced.resolve() or first["signature"] != second["signature"]:
>         raise ValueError("Expected distinct execution directories with identical frozen inputs")
>     if first["status"] != "report complete" or second["status"] != "report complete":
>         raise ValueError("Both runs must be complete")
>     expected = inventory(original)
>     observed = inventory(reproduced)
>     if expected != observed:
>         raise ValueError(f"Output inventories differ: {sorted(expected.symmetric_difference(observed))[:5]}")
>     ledger = hashlib.sha256()
>     for path in sorted(expected):
>         a = digest(original/path)
>         if a != digest(reproduced/path):
>             raise ValueError(f"Deterministic outputs differ: {path}")
>         ledger.update(f"{path} {a}\n".encode())
>     return {"passed":True, "signature":first["signature"], "files_compared":len(expected),
>             "by_area":dict(Counter(path.parts[0] for path in expected)),
>             "inventory_sha256":ledger.hexdigest(), "reproduction_elapsed_s":second["timings_s"],
>             "completed_roots":second["completed"]}
>
>
> if __name__ == "__main__":
>     parser = argparse.ArgumentParser(description=__doc__)
>     parser.add_argument("original", type=Path)
>     parser.add_argument("reproduced", type=Path)
>     args = parser.parse_args()
>     result = compare(args.original,args.reproduced)
>     save_json(args.original/"summary/clean-reproduction.json",result)
>     print("Verified",result["files_compared"],"deterministic outputs")
> PY
> ruff format experiments/compare.py experiments/integrity.py
> .venv/bin/python - <<'PY'
> from experiments.config import read_config
> from experiments.metrics import summarize
> from experiments.audit import audit
> from experiments.storage import budgets,load_json
> from pathlib import Path
> c=read_config("configs/pilot.toml"); p=Path("results/frozen")
> rows={f:[load_json(p/"branches"/f/f"{i:04d}.json")["branches"] for i in range(n)] for f,n in budgets(c).items()}
> print(audit(c,p,summarize(c,rows,True),True))
> PY`
> - Ran `.venv/bin/python -m experiments validate --config configs/pilot.toml --out results/reproduction && .venv/bin/python -m experiments run --config configs/pilot.toml --out results/reproduction`
> - Ran ````cat > README.md <<'EOF'
> # AIMS5701 feasibility pilot
>
> The [report](FEASIBILITY_REPORT.md) gives the frozen verdict, the C2/C3 migration finding and the independent C5 publisher finding. The approved [specification](SPEC.md) and [implementation plan](IMPLEMENTATION_PLAN.md) define the contract. All times in the simulator are integer nanoseconds. Reported work and delays use the units in their column headings.
>
> ## Reproduce the experiment
>
> Use CPython 3.14.0 (tested on macOS arm64). From the repository root:
>
> ```sh
> cd feasibility_pilot
> python3 -m venv .venv
> .venv/bin/python -m pip install -r requirements.lock
> .venv/bin/python -m pytest -q tests
> .venv/bin/python -m experiments validate --config configs/pilot.toml --out results/reproduction
> .venv/bin/python -m experiments run --config configs/pilot.toml --out results/reproduction
> .venv/bin/python -m experiments report --from results/reproduction --plots results/reproduction/plots --output results/reproduction/FEASIBILITY_REPORT.md
> .venv/bin/python -m experiments audit --help
> ```
>
> For an independent numerical reconstruction use `.venv/bin/python -m experiments.audit --from results/frozen`. For an exact comparison of a complete second execution use `.venv/bin/python -m experiments.compare results/frozen results/reproduction`. The second run replays the original seeds. It adds no statistical replications. The default worker count is at most eight. Supply `--workers 1` to either simulation command for serial execution.
>
> ## Evidence and retry behaviour
>
> - [Manifest](results/frozen/manifest.json) and [input snapshot](results/frozen/pilot.toml) identify the frozen settings, source, seed and runtime. Scientific families have independent streams. The C0 seed labels are master/C0/distribution/arrival-rate/root/arrival-or-service. Bootstrap labels are master/bootstrap/family. All stream names are hashed using SHA-256, as documented in the manifest.
> - [Queue validation](results/frozen/validation/queue.json), [placebo results](results/frozen/validation/placebo.json) and [replay and DB-release fixtures](results/frozen/validation/checks.json) precede the scientific run. Structural invariants and the [workload checks](results/frozen/validation/workload-integrity.json) cover the frozen branch data.
> - Under `results/frozen/branches/`, each JSON file holds one independent root with all its branches and windows. The matching NPZ contains raw scored write latencies in nanoseconds, Java flags and censor flags in request order. `windows/` contains flat per-window exports. [Summary tables](results/frozen/summary/) and [plots](plots/) can be regenerated from these records.
> - Each worker publishes samples before the corresponding branch record, which acts as the root completion marker. Retry with the same inputs to reuse valid roots. A changed source signature requires a fresh output directory. An interrupted or failed stage is visible in the manifest. Preserve the original directory when diagnosing invalid results.
> - The generated report records one scientific verdict. Model calibration, production deployment tolerances and particle-filter performance are outside this experiment.
>
> ## Engineering choices and deviations
>
> The simulation uses SimPy's event scheduler and a capacity-one FIFO DB. At enqueue time the DB reserves the interval beginning at the later of arrival or the preceding reservation's end. This is exact for the specified non-preemptive queue without cancellations. Commit, claim, acknowledgement and mark effects occur only at their simulated event times. Reserving a future interval gives the evaluator a way to inspect residual work. The publisher holds no DB reservation while waiting on the sink.
>
> Poisson interarrivals and exponential service draws are rounded to the nearest nanosecond. A zero interarrival or background service draw is clamped to one tick. All boundary checks use integer arithmetic. At a shared tick admissions have priority over completions, with stable insertion order for ties. Acknowledgement duration is chosen when it starts. The horizon snapshot includes all events at its boundary.
>
> There were no GitHub tickets to close. The implementation used the approved milestones on one integration branch. The science budgets, workload, SLO, routing intervention and thresholds are those in the approved documents. The single logical publisher is a deliberate experimental control.
> EOF
> python3 - <<'PY'
> from pathlib import Path
> p=Path('README.md'); text=p.read_text(); p.write_text(text.replace('.venv/bin/python -m experiments audit --help\n',''))
> PY
> rg --files results/reproduction/branches | wc -l; git status --short --branch | head -22````
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `cat [TMP]/pilot-report-5701/feasibility_pilot/experiments/figures.py | head -32; .venv/bin/python -m experiments.audit --help; git diff --check main...HEAD | head -15; cat tests/test_validation.py`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git status --short --branch; git log -3 --oneline; du -sh feasibility_pilot/results/*; git check-ignore -v feasibility_pilot/results/frozen/run.lock || true; cat feasibility_pilot/experiments/config.py`
>
> </details>
>
> <details><summary>Ran a command</summary>
>
> - Ran `git add -- feasibility_pilot/README.md feasibility_pilot/experiments/__main__.py feasibility_pilot/experiments/compare.py feasibility_pilot/experiments/integrity.py && git commit -m 'Audit workload pairing and support deterministic clean reproduction'`
>
> </details>
>
> <details><summary>Explored 5 files, ran 4 commands</summary>
>
> - Ran `.venv/bin/python -m pytest -q tests && .venv/bin/python -m experiments report --from results/frozen --plots plots --output FEASIBILITY_REPORT.md && .venv/bin/python -m experiments report --from results/reproduction --plots results/reproduction/plots --output results/reproduction/FEASIBILITY_REPORT.md && .venv/bin/python -m experiments.compare results/frozen results/reproduction`
>
> <details><summary>Explored 5 files</summary>
>
> - Read `./FEASIBILITY_REPORT.md`
> - Read `./results/frozen/summary/clean-reproduction.json`
> - Read `./results/frozen/summary/branch-diagnostics.csv`
> - Read `./results/frozen/validation/workload-integrity.json`
> - Read `./experiments/audit.py`
>
> </details>
>
> - Ran `du -sh results/frozen plots; ls -lh plots; git status -sb; git diff --stat 944053c...HEAD; rg -n 'xlim|plot\(' experiments/figures.py`
>
> - Ran `git rev-parse --short 944053c; cat feasibility_pilot/experiments/figures.py | sed -n '32,190p'; cat feasibility_pilot/experiments/report.py | sed -n '275,380p'`
>
> - Ran `.venv/bin/python -m experiments.audit --from results/frozen > results/reproduction/standalone-audit.json
> .venv/bin/python - <<'PY'
> from pathlib import Path
> from PIL import Image
> import re,json,hashlib
> p=Path('FEASIBILITY_REPORT.md')
> print('Local report links:', all(Path(ref).exists() for ref in re.findall(r'\[[^\]]+\]\(([^)]+)\)',p.read_text())))
> for f in sorted(Path('plots').glob('*.png')):
>  with Image.open(f) as im:
>   print(f.name,im.size,hashlib.sha256(f.read_bytes()).digest()==hashlib.sha256((Path('results/reproduction/plots')/f.name).read_bytes()).digest())
> print('Standalone audit:',json.loads(Path('results/reproduction/standalone-audit.json').read_text())['verified'])
> PY`
>
> </details>
>
> Viewed an image
>
> <details><summary>Ran a command</summary>
>
> - Ran `rg -n 'def _findings_section|Overall verdict|C2/C3 migration mechanism|def _diagnostic_sections' feasibility_pilot/experiments/report.py; cat feasibility_pilot/experiments/report.py | sed -n '225,285p'; du -sh feasibility_pilot/results/*; git log --oneline 944053c..HEAD | head -35; git ls-files --others --exclude-standard | head -30`
>
> </details>
>
> The independent reconstruction agrees with the provisional GO, and the clean rerun matched the saved scientific outputs. Review found gaps in failed-report handling, reproduction checks and the synthetic ineligible-write fixture. I’m correcting those paths and will rerun the same seeds. All writes in the frozen workload are eligible.
>
> <details><summary>Ran a command</summary>
>
> - Ran `mkdir -p results/review results/development
> .venv/bin/python - <<'PY'
> from pathlib import Path
> from tempfile import TemporaryDirectory
> from experiments.compare import compare
> from experiments.storage import save_json
> from experiments.config import read_config,MS
> from experiments.observations import horizon_records
> from simulator.model import Model
> import json,subprocess
> issues={}
> with TemporaryDirectory(dir="results/development") as t:
>     dirs=[Path(t)/f for f in ("a","b")]
>     for p in dirs:
>         save_json(p/"manifest.json",dict(status="report complete",signature="fixture",completed={},timings_s={}))
>     issues["missing_matching_inventories"]=compare(*dirs)
> c=read_config("configs/pilot.toml")
> model=Model(c,0)
> model.schedule([(MS,"write",0,MS,False)])
> model.advance(MS)
> model.writes[0].eligible=False
> model.advance(c.horizon*1_000_000_000)
> try:
>     horizon_records(model,[])
> except AssertionError:
>     issues["ineligible_admitted_write"]="AssertionError during horizon accounting on isolated review fixture"
> issues["rerender_after_failed_audit"]="Review found verdict JSON published before independent audit; Markdown-only failure fallback could leave prior verdict"
> issues["relative_readme_link"]=str((Path("results/reproduction")/"README.md").is_file())
> save_json(Path("results/review/pre-fix-checks.json"),{"source":subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip(),
> "frozen_controls_failed":False,"review_fixtures":issues,"initial_verdict":json.loads(Path("results/frozen/summary/verdict.json").read_text())["verdict"]})
> PY
> cat results/review/pre-fix-checks.json`
>
> </details>
>
> <details><summary>Edited 2 files, explored 4 files, 2 searches, a list, ran 23 commands</summary>
>
> - Ran `git merge --no-edit f0f0871`
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./experiments/storage.py`
> - Read `./experiments/observations.py`
>
> </details>
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('experiments/storage.py'); s=p.read_text()
> i=s.index('    arrays = {}'); j=s.index('    save_json(\n',i)
> save=s[i:j]
> s=s[:i]+'    sample_digest = save_samples(sample_path, samples)\n'+s[j:]
> s=s.replace('sample_digest=digest(sample_path)','sample_digest=sample_digest')
> s=s.replace('def compute_root(task):', 'def save_samples(sample_path, samples):\n'+save+'    return digest(sample_path)\n\n\ndef compute_root(task):')
> p.write_text(s)
> p=Path('experiments/validation.py'); s=p.read_text()
> s=s.replace('from experiments.runner import arms, run_root','from experiments.runner import arms, run_root\nfrom experiments.storage import save_samples')
> i=s.index('        path.parent.mkdir'); j=s.index('\n    except',i)
> p.write_text(s[:i]+'        sample_digest = save_samples(path, samples)\n        row = dict(root_id=root, passed=passed, arms=branches, sample_digest=sample_digest)'+s[j:])
> PY
> ruff format simulator/inputs.py simulator/model.py experiments/validation.py experiments/storage.py experiments/observations.py tests/test_validation.py
> .venv/bin/python -m pytest -q tests`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('.gitignore')
> p.write_text(p.read_text()+'run.lock\n')
> import shutil
> folder=Path('results/development')
> for name in ['frozen','reproduction']:
>     target=folder/('before-review-'+name)
>     if target.exists(): raise FileExistsError(target)
>     Path('results',name).rename(target)
> shutil.copyfile(folder/'before-review-frozen/summary/verdict.json','results/review/pre-fix-verdict.json')
> PY
> git diff --check; git diff --stat`
>
> - Ran `git add -- feasibility_pilot/.gitignore feasibility_pilot/experiments/storage.py feasibility_pilot/experiments/validation.py feasibility_pilot/simulator feasibility_pilot/tests/test_validation.py && git commit -m 'Share atomic latency persistence and record placebo sample digests'`
>
> - Ran `ls -l plots; git status -sb; cat experiments/compare.py; cat tests/test_metrics.py | tail -80; rg -n 'def test' tests/test_physics.py`
>
> - Ran `sed -n '1,174p' experiments/audit.py; rg -n 'load\(|_table|control_findings|latency_quantiles|pending' experiments/report.py | head -35; cat .gitignore; git worktree list`
>
> - Ran `git diff --check 944053c...HEAD | head; git status --short --untracked-files=normal; ls -l results/frozen/validation; rg --files results/frozen/branches | wc -l; ls -a [TMP]/pilot-validation-5701/feasibility_pilot/tests`
>
> - Ran `cat >> README.md <<'EOF'
>
> ## Implementation review
>
> The complete pilot change was reviewed against the approved scientific specification and the repository's engineering conventions. Review reproduced a missing end-to-end case for admitting an ineligible write, two verification paths that could accept incomplete evidence, and a broken reproduction-report link. The [pre-fix evidence](results/review/pre-fix-checks.json) and [first saved verdict](results/review/pre-fix-verdict.json) identify the original run. A short application write with no eligible event can still occupy the DB. Its business commit now contributes no outbox row or relay debt. All frozen workload writes are eligible.
>
> The corrected paths have dedicated regression tests. The post-review run and its clean reproduction use the same config, root IDs, fork inputs and sampling budgets. The [clean comparison receipt](results/frozen/summary/clean-reproduction.json) records deterministic file comparisons. Scientific settings and decision rules were unchanged throughout the review.
>
> The physical model and the independent reconstruction intentionally calculate some of the same quantities separately. For example, the report uses beta quantiles while the audit directly inverts binomial tails. Keeping those implementations separate makes accidental agreement from a shared statistical helper less likely.
> EOF
> rg --files results/frozen/branches | wc -l`
>
> - Ran `cat tests/test_physics.py | tail -25; cat simulator/model.py | tail -27; cat experiments/metrics.py | sed -n '80,125p'; git status -sb`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path('README.md'); p.write_text(p.read_text().replace('A short application write with no eligible event can still occupy the DB.','An ineligible write still occupies the DB and can delay eligible traffic.'))
> PY`
>
> - Ran `git -C [TMP]/pilot-validation-5701 status --short; rg --files [TMP]/pilot-validation-5701/feasibility_pilot/tests | rg '(audit|complete|publish)'; ls -lh feasibility_pilot/results/frozen/branches/C5 2>/dev/null | tail -1; .venv/bin/python --version`
>
> <details><summary>Explored a file, a search, a list</summary>
>
> - Searched for `^\| C4 (25% Java|60% Java) \| pooled` in `FEASIBILITY_REPORT.md`
> - Read `./experiments/compare.py`
> - Listed files in `branches`
>
> </details>
>
> - Ran `.venv/bin/python - <<'PY'
> from pathlib import Path
> import hashlib,json
> old=Path("results/development/before-review-frozen")
> new=Path("results/frozen")
> same=0
> for path in sorted(old.glob("branches/*/*.json")):
>     rel=path.relative_to(old)
>     b=json.loads((new/rel).read_text()); a=json.loads(path.read_text())
>     assert a["branches"]==b["branches"] and a["sample_digest"]==b["sample_digest"], rel
>     same+=1
> assert same == 1200
> q=lambda p:json.loads((p/"validation/queue.json").read_text())
> assert q(old)==q(new)
> p=lambda folder:json.loads((folder/"validation/placebo.json").read_text())
> for a,b in zip(p(old),p(new),strict=True):
>     assert a["arms"]==b["arms"] and a["passed"]==b["passed"]
> from experiments.storage import save_json
> save_json(Path("results/review/frozen-comparison.json"),{"matched_scientific_root_records_and_sample_digests":same,
> "matched_placebo_root_records":len(p(old)),"matched_analytical_cells_including_all_seed_means":len(q(old)),
> "initial_signature":json.loads((old/"manifest.json").read_text())["signature"],
> "final_signature":json.loads((new/"manifest.json").read_text())["signature"],
> "method":"All branch/window values and saved latency sample digests compared before versus after correcting the ineligible-write fixture; same root IDs."})
> print("Physics and scores identical across all before/after root records.")
> PY`
>
> - Ran `rg -n 'def control_findings|NO-GO|MODIFY|unestablished' experiments/report.py | head -15; sed -n '12,65p' experiments/report.py; git -C [TMP]/pilot-validation-5701 diff --stat`
>
> <details><summary>Explored a file, a search</summary>
>
> - Searched for `control_findings|findings_section|saturat|nominal|markdown` in `test_report.py`
> - Read `./experiments/report.py`
>
> </details>
>
> - Ran `.venv/bin/python -m experiments validate --config configs/pilot.toml --out results/frozen && .venv/bin/python -m experiments run --config configs/pilot.toml --out results/frozen && .venv/bin/python -m experiments validate --config configs/pilot.toml --out results/reproduction && .venv/bin/python -m experiments run --config configs/pilot.toml --out results/reproduction`
>
> - Wrote `./feasibility_pilot/experiments/report.py` (+9 -1)
>
> - Ran `git status -sb; git rev-parse codex/pilot-validation; git diff --check; rg --files feasibility_pilot/results/reproduction/branches | wc -l; cat [TMP]/pilot-validation-5701/feasibility_pilot/tests/test_completeness.py | tail -55`
>
> - Ran `git add -- feasibility_pilot/README.md feasibility_pilot/experiments/report.py && git commit -m 'Explain workload mechanism, saturation and review deviations'`
>
> - Ran `rg -n 'DictWriter|csv.writer' feasibility_pilot/experiments; git -C [TMP]/pilot-validation-5701 status --short; git log -1 --oneline codex/pilot-validation; du -sh feasibility_pilot/results/frozen/branches`
>
> - Wrote `./feasibility_pilot/experiments/__main__.py` (+1 -1)
> - Wrote `./feasibility_pilot/experiments/report.py` (+1 -1)
>
> - Ran `git add -- feasibility_pilot/experiments/__main__.py feasibility_pilot/experiments/report.py && git commit -m 'Use stable LF endings for evidence tables'`
>
> - Ran `git -C [TMP]/pilot-validation-5701 diff --stat; git -C [TMP]/pilot-validation-5701 log -2 --oneline; cat [TMP]/pilot-validation-5701/feasibility_pilot/experiments/__main__.py | sed -n '155,260p'`
>
> - Ran `python3 - <<'PY'
> from pathlib import Path
> p=Path("FEASIBILITY_REPORT.md")
> dst=Path("results/development/before-review-frozen/FEASIBILITY_REPORT.md")
> if p.exists() and not dst.exists(): p.rename(dst)
> PY
> ls -lh results/frozen/manifest.json; git rev-parse HEAD; df -h .`
>
> - Ran `git check-ignore feasibility_pilot/results/development/before-review-frozen/manifest.json feasibility_pilot/results/reproduction/manifest.json feasibility_pilot/.venv/bin/python; rg --files feasibility_pilot/plots | wc -l`
>
> - Ran `git -C [TMP]/pilot-validation-5701 log -2 --oneline; git -C [TMP]/pilot-validation-5701 status --porcelain`
>
> - Ran `git -C [TMP]/pilot-analysis-5701 status --porcelain; git -C [TMP]/pilot-report-5701 status --porcelain`
>
> </details>
>
> <details><summary>Ran 2 commands</summary>
>
> - Ran `git status -sb; git -C [TMP]/pilot-validation-5701 diff --check 93f2ed5..HEAD; sed -n '330,405p' [TMP]/pilot-validation-5701/feasibility_pilot/experiments/audit.py; rg -n 'QLayout|def expected_inventory|def compare|metadata' [TMP]/pilot-validation-5701/feasibility_pilot/experiments/compare.py`
> - Ran `git rev-parse --short HEAD; git status --short; ls feasibility_pilot/results/frozen/summary 2>/dev/null || true; cat [TMP]/pilot-validation-5701/feasibility_pilot/experiments/compare.py | sed -n '15,140p'`
>
> </details>
>
> <details><summary>Explored 2 files, ran a command</summary>
>
> - Ran `.venv/bin/python -m pytest -q tests && .venv/bin/python -m experiments report --from results/frozen --plots plots --output FEASIBILITY_REPORT.md && .venv/bin/python -m experiments report --from results/reproduction --plots results/reproduction/plots --output results/reproduction/FEASIBILITY_REPORT.md && .venv/bin/python -m experiments.compare results/frozen results/reproduction && .venv/bin/python -m experiments.audit --from results/frozen > results/reproduction/standalone-audit.json`
>
> <details><summary>Explored 2 files</summary>
>
> - Read `./experiments/__main__.py`
> - Read `./tests/test_completeness.py`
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
> <details><summary>Explored 3 lists, ran a command</summary>
>
> <details><summary>Explored 3 lists</summary>
>
> - Listed files in `tests`
> - Listed files in `review`
> - Listed files in `summary`
>
> </details>
>
> - Ran `git status -sb && sed -n '130,330p' feasibility_pilot/experiments/__main__.py`
>
> </details>
>
> The independent audit confirmed GO, and the clean rerun matched all 2,430 scientific outputs. Review found one more retry defect after a mistyped config path. I’ll fix it and check that failed report attempts cannot leave a stale GO visible.
>
> <details><summary>Edited 3 files, explored a file, 2 searches, ran 17 commands</summary>
>
> - Ran `cat feasibility_pilot/tests/test_completeness.py && head -110 feasibility_pilot/experiments/__main__.py`
>
> - Ran `cat feasibility_pilot/.gitignore && head -120 feasibility_pilot/FEASIBILITY_REPORT.md && git worktree list`
>
> - Wrote `./feasibility_pilot/experiments/__main__.py` (+42 -7)
>
> - Wrote `./feasibility_pilot/experiments/__main__.py` (+11 -8)
>
> - Wrote `./feasibility_pilot/tests/test_completeness.py` (+61 -0)
>
> - Ran `tail -40 feasibility_pilot/FEASIBILITY_REPORT.md && ls -la feasibility_pilot/results/frozen && git diff --check && du -sh feasibility_pilot/results/frozen`
>
> - Ran `.venv/bin/python -m pytest -q tests`
>
> - Ran `cat feasibility_pilot/README.md && cat feasibility_pilot/results/review/pre-fix-checks.json && git log --oneline -6`
>
> - Wrote `./feasibility_pilot/README.md` (+1 -1)
>
> - Ran `git add -- feasibility_pilot/README.md feasibility_pilot/tests/test_completeness.py feasibility_pilot/experiments/__main__.py && git diff --cached --check && git commit -qm 'Preserve failed attempts and invalidate superseded report conclusions on retry'`
>
> <details><summary>Explored a file</summary>
>
> - Read `[HOME]/.agents/skills/implement-spec/SKILL.md`
>
> </details>
>
> - Ran `git -C [TMP]/pilot-validation-5701 status --porcelain && git merge-base --is-ancestor codex/pilot-validation HEAD`
>
> - Ran `git -C [TMP]/pilot-analysis-5701 status --porcelain && git merge-base --is-ancestor codex/pilot-analysis HEAD`
>
> - Ran `git -C [TMP]/pilot-report-5701 status --porcelain && git merge-base --is-ancestor codex/pilot-report HEAD`
>
> - Ran `git worktree remove [TMP]/pilot-analysis-5701 && git worktree remove [TMP]/pilot-report-5701 && git worktree remove [TMP]/pilot-validation-5701`
>
> - Ran `.venv/bin/python -m experiments report --from results/frozen --plots plots --output FEASIBILITY_REPORT.md && .venv/bin/python -m experiments report --from results/reproduction --plots results/reproduction/plots --output results/reproduction/FEASIBILITY_REPORT.md && .venv/bin/python -m experiments.compare results/frozen results/reproduction && .venv/bin/python -m experiments.audit --from results/frozen > results/reproduction/standalone-audit.json`
>
> - Ran `git log --oneline --reverse | head -12 && cat feasibility_pilot/results/review/frozen-comparison.json && cat feasibility_pilot/configs/pilot.toml`
>
> <details><summary>Explored a file, a search</summary>
>
> - Read `./feasibility_pilot/experiments/compare.py`
> - Searched for `deviat|limitation|project` in `IMPLEMENTATION_PLAN.md`
>
> </details>
>
> - Ran `du -ah feasibility_pilot/results/frozen | sort -hr | head -15 && git worktree list && git diff 944053c --check && cat feasibility_pilot/results/frozen/summary/independent-audit.json | cut -c1-450`
>
> - Ran `.venv/bin/python - <<'PY'
> from pathlib import Path
> import hashlib, json, re
> from experiments.__main__ import source_files
> def sha(path):
>     return hashlib.sha256(path.read_bytes()).hexdigest()
> record = {}
> for name, report_path in (("frozen",Path("FEASIBILITY_REPORT.md")), ("reproduction",Path("results/reproduction/FEASIBILITY_REPORT.md"))):
>     manifest = json.loads(Path(f"results/{name}/manifest.json").read_text())
>     assert manifest["analysis_source_files"] == source_files()
>     assert manifest["published_report"]["sha256"] == sha(report_path)
>     links = re.findall(r'\]\(([^)]+)\)',report_path.read_text())
>     assert all((report_path.parent / link).exists() for link in links)
>     record[name] = {p.name:sha(p) for p in (report_path.parent / "plots").glob("*.png")}
> assert len(record["frozen"]) == 9 and record["frozen"] == record["reproduction"]
> audit = json.loads(Path("results/reproduction/standalone-audit.json").read_text())
> assert audit["verified"] and audit["reconstructed"]["verdict"] == "GO"
> print("Both report links, manifest source hashes, report hashes, nine plot hashes and standalone GO verified.")
> PY`
>
> - Ran `ls -a feasibility_pilot/results && ls -la feasibility_pilot/results/frozen/history && ls -a feasibility_pilot/results/development && ls -la feasibility_pilot/results/review && git status -sb`
>
> - Ran `mv feasibility_pilot/results/frozen/history feasibility_pilot/results/development/before-retry-fix-publication && git add -- feasibility_pilot/FEASIBILITY_REPORT.md feasibility_pilot/plots feasibility_pilot/results/frozen feasibility_pilot/results/review && git diff --cached --check && git diff --cached --stat | tail -4 && git commit -qm 'Record frozen pilot evidence, reproduction and independently verified GO verdict'`
>
> <details><summary>Explored a search</summary>
>
> - Searched for `C4 (25% Java|60% Java) \| pooled|C5 (Nominal|Slow).*75.7` in `FEASIBILITY_REPORT.md`
>
> </details>
>
> - Ran `git status -sb && git log -1 --oneline && git diff 944053c..HEAD --check`
>
> </details>
</details>

**GO for the frozen feasibility pilot.** Promoting Java traffic from 25% to 60% increased the probability of a pooled write-latency breach over 120 seconds. Both predeclared comparisons cleared the **+10 percentage-point** practical-effect threshold using their simultaneous one-sided 95% lower bounds.

| Background demand | Hold risk | Promote risk | Paired increase | Lower bound |
|---|---:|---:|---:|---:|
| C2 reference | 15.75% | 54.75% | +39.00 pp | +32.44 pp |
| C3 increased at the decision point | 82.25% | 99.50% | +17.25 pp | +12.12 pp |

**C4 showed where the binary endpoint loses sensitivity.** Under background overload, all 400 histories breached at each Java share, including 0%. The paired breach-risk difference was zero, while promotion increased pooled p95 write latency from 5.23 to 10.52 seconds.

**C5 independently demonstrated publisher-specific sensor ambiguity.** Slower acknowledgement increased oldest pending age by at least five seconds in 400/400 matched histories. The exact lower bound on that fraction was 99.25%. Neither branch recorded a write breach, and the upper bound on incremental write harm was +0.92 pp, below the +2 pp limit.

All four analytical queue checks passed. The equal-work placebo produced identical physical traces across four routing shares in all 16 histories. All **47 automated tests passed**. An independent reconstruction recovered GO, and a clean execution reproduced **2,430 scientific outputs** and all nine plots. Review fixes preserved every scientific root result.

This supports using the simulator to investigate forecasting under the frozen workload. Particle-filter accuracy and warning lead time remain open research questions.

Committed locally on `codex/feasibility-pilot` at `bb20ebe`. [Feasibility report](./feasibility_pilot/FEASIBILITY_REPORT.md) · [Independent audit](./feasibility_pilot/results/frozen/summary/independent-audit.json) · [Reproduction instructions](./feasibility_pilot/README.md)

> make a PR please

<details><summary>1 previous message</summary>

> I’ll use the PR skill to check the branch and remote, then open a pull request with the pilot findings and verification evidence.
</details>

Opened [PR #1 — Implement and validate the deployment-risk feasibility pilot](https://github.com/alistairkung/particle-filter-deployment-gate/pull/1). It targets `main` and is ready for review. All 47 tests passed locally.

