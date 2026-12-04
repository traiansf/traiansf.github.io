# AMSS 2026/2027 — Instructor implementation roadmap

This is a plan for developing the semester, grounded in the [confirmed redesign direction](redesign-2026-2027.md). Lecture 1 is administrative/motivational; Lecture 2 expands its former technical package. Lectures 3–4 and Lab 2 are released; Lab 1 has been refactored around collaboration and discussion. Courses 5–6 and Lab 3 were authored on 27 October 2026 and released on 29 October and 6 November 2026; Courses 7–8 and Lab 4 were authored on 12 November 2026 and released on 12 November (Course 7) and 19 November 2026 (Course 8 and Lab 4). Their AI sections use genuine Claude Haiku 4.5 captures (27 October and 12 November 2026; two attempts per role, selection rationale archived). Courses 9–10 and Lab 5 were authored on 24 November 2026 and released on 26 November (Course 9) and 3 December 2026 (Course 10 and Lab 5, with its online variant). Weeks 11–13 below remain **proposed outlines, not completed teaching materials**. Earlier drafts are archived for deliberate reuse. Labs 6–7 describe the confirmed project-session formats.

## Rework of 19 November 2026: distinct AI lessons, lab diagram workshops

Decided by the instructor and implemented the same day; see [ai-lessons-and-lab-diagrams.md](ai-lessons-and-lab-diagrams.md) for the lesson assigned to every lecture (2–13) and the diagram type of every lab. The per-week "AI status" lines below Lecture 8 and the lab descriptions are kept as history; the current state is:

- **Lecture 2** (minutes 60–85): *the AI fills gaps you did not notice.* The same design instruction with the librarian's bare request and with R1–R6, three fresh runs each; students list what the AI decided on the library's behalf (due dates, loan limits, penalties, a 48 h window, priority). With the rules most gaps close, but a timestamp and an "immediate loan" still need checking. 43 slides.
- **Lecture 3** (65–90): *invented precision*, with a source-tracing table. The selected run puts Q1's figures next to invented ones („max 1 secundă”, 1.000 operations, a concurrency requirement); students trace each number to a rule or mark it unsupported. Slide 10 still quotes the 10 October captures.
- **Lecture 4** (60–90): *the requested form shapes the model.* „Scrie clasele” versus „descrie conceptele, relațiile și cardinalitățile”, three runs each; students sort elements into domain concept, implementation decision, or implementation of a domain rule.
- **Lecture 5** (75–95): *split delegation diverges.* Fresh sessions each wrote one channel (site in JavaScript, counter in Python) from the same rules, plus sessions applying C1; the captured code was run before class. All agree on S1–S5, the selected pair diverges on „1000,5” and „Plic”. 33 slides.
- **Lecture 6** (80–95): *circular verification.* Contract and tests written from the faulty `atribuie` pseudocode versus from R1–R5; the first pass on the code, the second fail at S3 and S4.
- **Lecture 7** (80–95): *a rendered diagram is not a correct diagram.* A generated Mermaid state diagram renders cleanly but lacks the `atașează(f)` loop (2 of 18 runs; a correct run is shown too); students compare row by row and trace from I0.
- **Lecture 8** (80–95): *guarantees nobody gives*, as a claim audit of an AI-written „Ce vă garantăm la înscriere” paragraph and excerpts from guarantees written for the development team: registru, site, the centre's operator, mesageria or nobody? Rerun on 20 November 2026 with the current enunț: 22 runs over three prompts, in `captures/2026-11-20/`; since the review round of the same day the slides quote the paragraph (`promisiuni-01`) and two points of `garantii-04`. 34 slides.
- All new captures: Claude Code 2.1.328, `claude-haiku-4-5`, fresh context, in each scenario's `captures/2026-11-19/` with every attempt and the selection rationale; prompts in `ai/`. Lectures 6 and 8 were rerun the same day with the current names (`captures/2026-11-19b/`), and Lecture 8 again on 20 November 2026 (`captures/2026-11-20/`, Claude Code 2.1.329). Earlier captures are archived unchanged.
- **Labs 1–4** (and online variants): opening 0–10, the lab's problem 10–50, diagram workshop 50–95, closing 95–100. Lab 1: UML activity diagram in PlantUML (`lab/diagrame/activitate.md`); Lab 2: conceptual class diagram (`clase-conceptuale.md`), pairs kept as taught; Lab 3: class diagram with operations and contract notes (`clase-operatii.md`); Lab 4: state machine diagram (`stari.md`), sequence diagram of `ridică` as the extension (`secventa.md`); Lab 4's final exercise moved to the worksheet as self-study (since 20 November 2026 its questions are asked in plenary at scenario S5). Reference diagrams with justification in each lab's `scenarios/*/reference.md`. The plenary AI phases are removed; their prompts and captures stay archived.
- **Lectures 9–10 and Lab 5** were written this way on 24 November 2026; **Lectures 11–13** will be written with the lessons and the diagram workshop assigned in the decision document.

## Teaching commitments

Lecture students need only blank paper and a pen: do not assume computers, phones, internet, AI access, or separate handouts. Put all required source material, prompts, examples, results, and questions in the main slides, including the prepared examples used as the main teaching material. Keep each exercise's data and task together on screen throughout the work; split dense activities into self-contained steps. Instructor briefs and repositories are preparation sources, not required student reading during class. Lectures contain no live demonstrations: no AI calls, code execution, IDEs or terminals, and no dependency on the instructor’s personal computer or AI/development logins. All tool use happens during preparation, with the relevant inputs and results included on slides. Labs may use computers, working materials and live demonstrations when useful.

Assume master's students who program fluently but have little design experience. Introduce each design concept through a concrete decision before naming it. Students first analyze without AI, then examine prepared AI output in lectures; in labs they may use a chosen AI assistant to investigate a bounded question. A sound generated answer is useful evidence to explain, not a failed demonstration.

The five priorities are problem framing and requirements; domain modeling; contracts and invariants; state and behavior; and responsibility assignment with cohesion and coupling. Abstraction, boundaries, patterns, testing, tradeoffs, and change develop through these foundations. Establish a substantial specification and design before substantial implementation. Small executable models and prototypes may resolve design uncertainty; the project does not require a working application.

Student feedback, 27 October 2026: keep the relevant rules or a sufficient summary on every slide that applies them. In thematic labs, use one instructor-led plenary AI analysis and review, with predictions and discussion, rather than separate AI sessions for each pair. Preserve peer collaboration in other phases.

Use explicit analyst/designer and reviewer roles, handoffs, and evidence for human decisions. Review occurs in a fresh context with the original brief, current artifact version, criteria, and unresolved questions. Sessions may run sequentially using the same tool/model. [Tooling guidance](../tooling/README.md) supplies the common workflow. Representations remain optional and question-driven.

Generate genuine AI captures directly when authoring examples; an invented teaching fixture is not a prerequisite. Repeated runs and selection for the teaching objective are allowed. Retain every attempt, exact inputs, changes and the selection rationale; selected examples do not establish typical model performance.

Prefer genuine AI responses captured during preparation. Keep the exact prompt, supplied context and file versions, complete output, date, tool, reported model and known settings. Show faithful excerpts on slides with short provenance and marked omissions; present instructor analysis and corrections separately. Do not silently edit an AI response or relabel an authored fixture as a real capture. Correct responses are useful material too; do not require a model failure.

Every proposed demo needs an authored brief with confirmed rules and exclusions, initial states, scenario branches, a reference rationale, and a clearly labeled prepared alternative. Capture a real AI run only with its actual provenance. Never depend on the assistant making a particular mistake. Any model execution must retain the actual command/input and result; distinguish a proposed check from an executed one.

The approved ten-point assessment allocation is five points for the shared team design dossier, three for an individual multiple-choice exam, one for attendance, and one automatic point. A sole instructor teaches approximately 100 students in three lab groups. There is no scheduled checkpoint; teams may request feedback throughout the semester. Classroom exercises are formative. The final team interview clarifies unclear dossier points and finalizes its score, without a separate score or per-student oral exam.

The multiple-choice exam assesses reasoning about supplied problems, requirements, models, and changes. It does not directly demonstrate that each student can construct a complete design independently: individual design construction remains part of formative unaided exercises, while construction is assessed through the shared team dossier. Plan scenario-based choices that require interpreting evidence and consequences. Exam timing and item count remain proposals; no question bank is authored in this roadmap. The resit, also used for grade improvement (restanță / mărire), is a separate route: nine points for a multiple-choice exam plus one automatic point, without dossier or attendance marks carried over.

## Lectures

All lecture demos below are prepared slide walkthroughs, not live tool use. AI proposals, reviews, code runs and rechecks are produced before class; students predict, compare and explain the displayed results.

Durations below are instructor planning notes. Each full lecture in Weeks 3–13 totals **100 minutes**, including discussion and a short exit exercise. Keep these timings off student slides. New domains below are proposals except the authored Weeks 2–6 and Labs 1–3.

**Teaching feedback, 10 October 2026:** Lecture 2 elicited good participation, examples, and comments, but almost all of its 45 slides (including the cover) were covered too quickly. The instructor requested approximately **30 slides for Lecture 3**, including the cover and transitions. Budget by activity rather than assuming two minutes per slide; reduce conceptual scope and protect discussion time instead of making slides denser. Later lectures should be calibrated from delivery feedback. **24 November 2026:** Lecture 8 reached slide 25 of 34 in 100 minutes; from Lecture 9 on, aim at about 25 slides including cover and transitions.

### Week 1 — Administration and motivation

**Question:** Why study analysis and design, and how will we work and be assessed?

**Outcomes:** understand schedule, grading, attendance, project responsibilities, repository requirements, feedback access, and tool choice; explain why understanding a problem and checking evidence matter even with AI assistance.

**Sequence, 70–80 minutes:** welcome and goals 10; organization and assessment 20; project and tools 20; motivation and student experiences 20; preparation for the next meeting 10. Keep the Teams QR code, URL, and code, and the course-page QR code on the schedule slide. Consultations are online, arranged through an individual Teams message. The slides announce Lab 1 as a concrete problem, without naming its domain, and say that the deliverable must be final about one week before the Lab 7 interview. No technical library demo in this session. Use [Lecture 1](../curs/01-organizare.md) and its [guide](../curs/01-organizare-demo.md).

### Week 2 — Understanding before delegating

**Question:** What must we understand before asking another person or agent to develop a solution?

**Observable outcomes:** distinguish a title from a physical copy; formulate an initial design before delegating; explain acceptance and rejection through before/after states; evaluate review findings using source evidence.

**Sequence, 100 minutes:** initial analysis and questions 15; clarifications and scope 10; model, responsibilities, contracts, and states 20; scenario validation 15; delegation and review 25; change and synthesis 10; exit exercise 5. The former Lecture 1 technical content is moved here and expanded with paired design and independent scenario exercises.

**Prepared package:** [Lecture 2](../curs/02-intelegere.md) contains the complete classroom material, including R1–R6, S1–S6, paper exercises, delegation prompts, and the prepared design/review demonstration. The [demo guide](../curs/02-intelegere-demo.md), [library brief](../curs/scenarios/02-biblioteca/brief.md), [reference design](../curs/scenarios/02-biblioteca/reference-design.md), and [genuine AI captures](../curs/scenarios/02-biblioteca/captures/2026-10-07/README.md) support instructor preparation. Students first propose their own model on blank paper (individually, then in pairs), before the worked model and the delegation example. Discuss correct as well as flawed output. These are introductory encounters with concepts taught in depth later.

The library request now has an operational outcome: requests for unavailable titles are ordered by registration; a returned copy is reserved for the oldest still-waiting request. Collection by that member creates the loan and fulfills the request. S6 distinguishes allocation order from collection order. Expiry, cancellation, and notifications remain outside this introductory scope.

### Week 3 — Problem framing and requirements

**Question:** What problem and observable outcomes are we agreeing to solve?

**Observable outcomes:** separate stakeholder facts from assumptions; define a bounded scope and a measurable quality constraint; write acceptance examples that expose an unresolved policy.

**Sequence, 100 minutes:** opening and unaided problem analysis 15; agreed scope, sources, and duplicate-report policy 20; observable requirements, acceptance examples, and quality criterion 30; three captured AI prompt/response stages and human review 25; transfer exercise and closing 10. Timing checkpoints: 0, 15, 35, 65, 90, and 100. Exercise durations include discussion; the demo has seven minutes for the transition and prompts, three five-minute comparisons, and three minutes for questions.

**Released 15 October 2026:** [Lecture 3](../curs/03-cerinte.md), [instructor guide](../curs/03-cerinte-demo.md), [consolidated brief](../curs/scenarios/03-sesizari/brief.md), and [reference reasoning](../curs/scenarios/03-sesizari/reference.md). The deck has 30 content/transition slides plus its generated cover. Campus maintenance reporting covers creation, consultation, and administrative status updates. R1–R4 define required data, access, separate duplicate reports, and allowed status changes; Q1 defines an agreed timing threshold. All classroom data and tasks appear together on the relevant slides. The exit exercise transfers the method to booking consultation slots.

**Review and provenance:** at the instructor's request, the demo and error examples now use [six genuine Claude Haiku 4.5 captures](../curs/scenarios/03-sesizari/captures/2026-10-10/README.md): two initial proposals, two clarified analyses, and two fresh-context reviews. Students distinguish unconfirmed additions from agreed requirements, restore Q1's omitted network and measurement endpoints, and assess a review that correctly confirms the numeric threshold but misses those omissions. Prompts and faithful excerpts are on slides; all attempts, complete inputs/outputs, metadata, and selection rationale are archived. Scenario facts and timing lots remain teaching data, not actual campus facts or executed performance measurements. The repeated worked-case table and separate change/handoff slides were replaced to preserve 30 slides. The draft is not added to `RELEASED`.

### Week 4 — Domain modeling

**Question:** Which identities, relationships, and rules explain the problem independently of an implementation?

**Observable outcomes:** distinguish identity from descriptive attributes; state a relationship constraint with examples; explain why a conceptual distinction need not imply a class or table.

**Released 21 October 2026:** [Lecture 4](../curs/04-domeniu.md), [instructor guide](../curs/04-domeniu-demo.md), [brief](../curs/scenarios/04-fotografii/brief.md), and [reference reasoning](../curs/scenarios/04-fotografii/reference.md). The photographic archive distinguishes photographs, immutable versions, the original, and the source of an edit. Equal captions do not identify photographs; editing an earlier version permits branches. Deletion, storage and duplicate-import policy remain outside scope.

**Sequence, 100 minutes:** opening and equal captions 15; identity and first edit 20; relationships, cardinalities and branching 25; captured AI analysis/review and representation comparison 30; transfer and closing 10. Timing checkpoints: 0, 15, 35, 60, 90 and 100. The deck has 30 slides including its cover, with activity-based pacing and all classroom data on slides.

**AI comparison:** [five archived Haiku 4.5 runs](../curs/scenarios/04-fotografii/captures/2026-10-10/README.md). The selected analyst correctly separates identities but overgeneralizes the version structure to any DAG. The selected fresh-context reviewer identifies branches; students check this with the one-source rule. Two earlier reviews with an instruction-encoding problem are retained, not projected; the final input also supplies the analyst's exact task. Object references and linked records illustrate the same corrected model without prescribing classes or tables. This draft is not added to `RELEASED`.

### Week 5 — Responsibility assignment, cohesion, and coupling

**Authored 27 October 2026, released 29 October 2026:** [lecture](../curs/05-responsabilitati.md), [guide](../curs/05-responsabilitati-demo.md), [brief](../curs/scenarios/05-colete/brief.md), [reference](../curs/scenarios/05-colete/reference.md). 32 slides including the cover (opening restructured on 28 October 2026 to the lecture pattern: transition, quotation, case question, concept slide; GPT-6-Astra review round the same day added the evaluator-prompt slide and replaced the threshold and change exercises).

**Question:** Where should a rule be enforced, and what does that decision make other parts depend on?

**Outcomes:** assign behavior to a responsible part; explain cohesion and coupling through concrete dependencies; compare two allocations under a change. Parcel quotations compare copied rules with a common operation, including direct calls and exact boundaries. C1 changes the envelope limit from 1000 to 1500 g while keeping the price threshold at 1000 g; an envelope of 1200 g costs 18 lei after the change. A single function and an operation with two internal functions are both defensible.

**100 minutes:** opening, case question, unaided allocation and the responsibility concept 15; responsibilities and dependencies 15; compare designs 25; change analysis 20; delegation and review 20; transfer 5. Checkpoints: 0, 15, 30, 55, 75, 95, 100. Every rule-based exercise repeats usable rule summaries on its slide.

**AI status:** [two attempted captures](../curs/scenarios/05-colete/captures/2026-10-27/README.md) timed out without responses and are retained; two further analyses with the current brief (without C1) and two fresh-context reviews (given C1 as a later change) succeeded the same day. The slides use analyst 03 and reviewer 01, with faithful excerpts and our decision kept separate; the copied-rules variant remains a labeled constructed example. No live tools in the lecture.

### Week 6 — Contracts and invariants

**Authored on 27 October 2026, released on 6 November 2026:** [lecture](../curs/06-contracte.md), [guide](../curs/06-contracte-demo.md), [brief](../curs/scenarios/06-dulapuri/brief.md), [reference](../curs/scenarios/06-dulapuri/reference.md). 32 slides including the cover (opening restructured on 28 October 2026 to the lecture pattern; GPT-6-Astra review round the same day added the evaluator-prompt slide and a second traced counterexample). Claude Fable review round on 2 November 2026: keyword convention, one word per concept, the decision on the AI review on its own slide (32 slides).

**Question:** What must an operation guarantee, including when it cannot succeed?

**Outcomes:** distinguish preconditions, success conditions, postconditions and invariants; specify rejection and unchanged state; derive independent examples. Museum locker assignment uses known identifiers and serial operations. Occupancy is a success condition, not a precondition of the public operation, since rejection is promised. A constructed faulty operation loses the visitor’s old locker on rejection while preserving uniqueness; its trace is explicitly manual. Release and repeated release preserve the same final state but return different results.

**100 minutes:** opening, case question, initial prediction and the contract concept 15; contract vocabulary and classification 15; assignment/release contracts 25; counterexample, repair and invariant preservation 25; delegation and review 15; transfer 5. Checkpoints: 0, 15, 30, 55, 80, 95, 100. Relevant rules remain on every comparison slide.

**AI status:** [genuine captures](../curs/scenarios/06-dulapuri/captures/2026-10-27/README.md) of 27 October 2026 from the [prepared prompts](../curs/scenarios/06-dulapuri/ai/README.md); the slides use analyst 01 (frame property filed also under invariants) and reviewer 02 („complet corectă”). The traced pseudocode remains a labeled constructed example. No live generation or code execution is required.

### Week 7 — State and behavior

**Authored 12 November 2026, released 12 November 2026; described as authored, see the rework notes above for later changes:** [lecture](../curs/07-stare.md), [guide](../curs/07-stare-demo.md), [brief](../curs/scenarios/07-manuscrise/brief.md), [reference](../curs/scenarios/07-manuscrise/reference.md). 36 slides including the cover, with the lecture opening pattern (transition, quotation, open question from the students' experience, case question, concept slide) and individual work followed by whole-class discussion. The domain is an editorial register of manuscripts (Ciornă, Trimis, În evaluare, Acceptat, Respins, Retras); the design artifact is the transition table (current state, event, condition, next state, effect); a Mermaid state diagram is shown as a second representation of the same table. The authored faulty table P omits the file condition on `trimite` and the `înregistrează raport` row, so a manuscript without a file reaches review and Acceptat becomes unreachable; the slides separate a prohibited transition, an intended terminal state and an unreachable goal, and define deadlock as the extreme case for Course 9. Checkpoints: 0, 15, 35, 60, 80, 95, 100.

**AI status:** [genuine captures](../curs/scenarios/07-manuscrise/captures/2026-11-12/README.md) of 12 November 2026 from the [prepared prompts](../curs/scenarios/07-manuscrise/ai/README.md); the slides use analyst 01 (correct table and scenarios, but answers „NU” to the reachability of Acceptat, reading „accesibil” as one step, against its own S1 trace) and reviewer 01 („corectă și completă”, confirming both S1 and „NU” without confronting them). Vocabulary: an event without a permitted transition is „refuzat”; the exam sample's case D was aligned the same day.

**Question:** Which events are legal in each state, and what persists when the state changes?

**Observable outcomes:** distinguish state from an event and its guard; construct a lifecycle with success and exceptional paths; explain an invalid transition using a trace.

**Sequence, 100 minutes:** order the events shown on a slide, on blank paper, unaided 10; states, guards, effects, and history 20; lifecycle demo 25; exceptional-path workshop 25; fresh review of reachability 15; exit trace 5.

**Proposed demo:** editorial submission with draft, submitted, under-review, accepted, rejected, and withdrawn states. Supply the allowed events and withdrawal boundary explicitly; exclude resubmission and publication scheduling. Students decide which supplied events change state before AI proposes a transition table. Check withdrawal from each permitted state, an attempted decision after withdrawal, and reachability of acceptance from a fresh draft.

**Good output / fallback:** use a correct model to explain why two event orders differ. Prepare an authored missing guard plus a trace; require students to distinguish a prohibited transition from an intentionally terminal state.

### Week 8 — Interactions, workflows, and boundaries

**Authored 12 November 2026, released 19 November 2026; described as authored, see the rework notes above for later changes:** [lecture](../curs/08-interactiuni.md), [guide](../curs/08-interactiuni-demo.md), [brief](../curs/scenarios/08-inscrieri/brief.md), [reference](../curs/scenarios/08-inscrieri/reference.md). 33 slides including the cover, same opening pattern and individual-then-plenary exercises. Workshop registrations at a cultural centre: a seat register (ours) and an external confirmation sender known only through `trimite(mesaj) → trimis | esec` and the explicit assumption that it answers; request identifiers distinguish a retry from a new request; the policy that a failed confirmation does not cancel an accepted registration fixes the step order (record, then send). The design artifact is the interaction table (who calls whom, what is sent or returned, what the register records). Authored flows F (send first, record only on `trimis`) and G (no request identifiers, registers twice on retry) are traced; three recovery alternatives after `esec` are compared by assumptions and costs, with our decision (one sender call per registration or eligible retry, plus a separate operator-triggered resend operation) kept separate. The landing-page title now says „granițe” (boundary), since „limită” is reserved for value limits. Checkpoints: 0, 15, 35, 60, 80, 95, 100.

**AI status:** [genuine captures](../curs/scenarios/08-inscrieri/captures/2026-11-12/README.md) of 12 November 2026 from the [prepared prompts](../curs/scenarios/08-inscrieri/ai/README.md); the slides use analyst 01 (correct step order and scenarios, plus an unconfirmed refusal for a reused identifier with different content and the misused term „atomicitate”, now explicitly distinguished from idempotence in the human decision) and reviewer 02 (confirms the order, flags the addition as „plauzibilă dar non-specificată” and leaves the decision to humans). A good proposal and a good review; no failure is required.

**Question:** Who coordinates an operation that crosses a boundary, fails halfway, or is retried?

**Observable outcomes:** identify an external boundary and its assumptions; assign responsibility for coordination and repeated requests; explain failure behavior without claiming unsupported guarantees.

**Sequence, 100 minutes:** predict a failed interaction 10; interfaces, coordination, and repeated operations 20; workflow demo 25; compare recovery alternatives 25; fresh review against scenarios 15; exit boundary statement 5.

**Proposed demo:** event registration with a local seat register and an external confirmation sender. Provide capacity rules, request identifiers, and the policy that a failed notification does not cancel an accepted registration. Humans predict the result of retrying the same registration request after notification failure. AI proposes an interaction table and responsibilities; check one seat consumed, stable acceptance, and a recorded notification outcome. External delivery guarantees and concurrent registration are excluded.

**Good output / fallback:** compare immediate retry with a recorded pending notification, naming assumptions and costs. Prepare an authored flow that registers twice on retry and a local state trace; no external service is needed for the lesson.

**Review of Courses 7–8 and Lab 4, 12 November 2026:** aligned complete state versus lifecycle stage with Course 6; separated state invariants from properties of transitions; clarified independent scenario starts, reachability and retained data. Lab 4 now identifies only Anulată as terminal: Ridicată permits a retry and notification updates. The original AI input contained that contradiction and remains archived unchanged; current briefs and guidance for new runs contain the correction. Notification status records the sender response rather than delivery, recovery choices are explicit, and the diploma transfer exercise requires an external deduplication contract. Classroom and online lab variants retain the same scenarios and timing. A Claude Fable review-fix round on the same day, for consistency with the released decks, renamed Lab 4's reservations and holders (A, B; T1, T2, as in Lab 3) so they no longer collide with the rule and scenario labels R1–R8 and S1–S7 (the archived AI input keeps the old names), restored full phrases in Lecture 7's transition table, named „fluxul de lucru” on Lecture 8's concept slide and kept „graniță” as the bare rule keyword.

### Week 9 — Model validation and analysis

**Authored 24 November 2026, released 26 November 2026:** [lecture](../curs/09-validare.md), [guide](../curs/09-validare-demo.md), [brief](../curs/scenarios/09-microscop/brief.md), [reference](../curs/scenarios/09-microscop/reference.md), [explorer](../curs/scenarios/09-microscop/model/explorare.py) with [recorded output](../curs/scenarios/09-microscop/model/rezultate.txt). 21 slides including the cover (26 as authored, with a reprise of Lecture 8's undelivered promises audit; the review-fix round of 26 November 2026 merged two exercises, and the instructor then removed the reprise without replacing it, which leaves a 14-minute reserve). Two jobs X, Y need a microscope M and a camera C; V0 (different orders) has a reachable deadlock (M, C) among 13 states, V1 (common order, 12 states) and V2 (both at once, 8) have none, V3 (release) has none but a cycle, so P1–P3 do not give progress (P4). Two formal-modeling slides as planned („Modelul, privit formal”, „Trei afirmații, trei justificări”; the second defines verificare and validare). Checkpoints: 0, 8, 25, 64, 81, end at 86 of 100. The transfer (two groups, two museum rooms) has its own recorded model, `model/muzeu.py`. **27 November 2026, the instructor's comments** (`curs/comentarii/09-validare.md`): 24 slides, three of them self-study and marked on the slide (formal-modeling tools; the model written for a tool, with AI agents that run code; the transfer), left out of the plan; new in-class slide „Dincolo de modelul explorat: anulări și date” (the claims-slide questions with the seat registry's rules, data and guards); the AI decision reads „cine verifică verificatorul?”. Checkpoints 0, 8, 25, 68, end at 86 of 100.

**AI status:** [genuine captures](../curs/scenarios/09-microscop/captures/2026-11-24/README.md) of 24 November 2026, six runs of one prompt without tools (three jobs, three devices); run 02 reports a deadlock through an impossible sequence and its own code, run by us, refutes the report; run 06 writes „Testez exploratorul” without running anything. The code was run before class (42 states, 62 transitions, no deadlock). The outline below is the plan it was written from.

**Question:** What can a model check establish, and what counterexample would overturn our claim?

**Observable outcomes:** state a checkable property and the model's bounds; interpret an invariant failure or deadlock trace; revise the model and explain the limits of the new result.

**Sequence, 100 minutes:** predict a short execution 10; scenarios, properties, and reachable states 20; executable-model demo 25; repair and recheck 25; two formal-modeling slides and review of claims 15; exit limitation 5.

**Proposed demo:** two jobs require two shared tools; each can acquire an available tool, begin work only with both, then finish and release them. Author a tiny finite-state explorer in a familiar language with two jobs, two tools, explicit transitions, and no hidden environment actions. Students predict what happens when jobs acquire different first tools before AI reviews the model. Check exclusive ownership, whether both-completed is reachable, and whether a reachable nonterminal state has no enabled action. Explain why reachable completion alone does not establish progress on every execution.

**Good output / fallback:** for a correct design, inspect the reachable states and explain what larger job counts or omitted failures could change. Prepare a runnable opposite-order acquisition variant, its actual counterexample, and a repaired variant. Before class, rerun the ordered-acquisition repair against the same safety and deadlock checks; include the commands, model versions and captured before/after results on slides. During class, walk the supplied state/transition table and discuss the bounds of the recorded checks; do not rerun the explorer live.

**Formal introduction, exactly two planned slides:** (1) states, transitions, assumptions, and properties as an explicit model; (2) selected scenarios versus exhaustive exploration of this finite model versus a claim about a real system. Distinguish a completed terminal state from deadlock. No dedicated formal-methods tool is required.

### Week 10 — Abstraction and design for change

**Authored 24 November 2026, released 3 December 2026:** [lecture](../curs/10-abstractizare.md), [guide](../curs/10-abstractizare-demo.md), [brief](../curs/scenarios/10-raport/brief.md), [reference](../curs/scenarios/10-raport/reference.md), [code](../curs/scenarios/10-raport/model/export.py) with [recorded output](../curs/scenarios/10-raport/model/rezultate.txt). 24 slides including the cover. Report export with hidden fields: V1 conditional (authored redaction inconsistency in the CSV header), V2 separate operations, V3 Formator interface; changes C1 (new format), C2 (partial hiding), C3 (total); what crosses the interface (V3 versus V3′); decision V2 with the fact that would change it. Checkpoints as authored: 0, 16, 42, 70, 93, 100 (changed on 2 December, below).

**Review-fix round of 2 December 2026** (three independent reads, then a re-check; reports in the local `notes/review-2026-12-02/`): the plan ended at minute 91 of 100; on 3 December 2026, at the instructor's request, „Cine depinde de cine?” (with the caller drawn) is discussed in class (3 minutes) and only the library transfer, at the end, stays a self-study slide, so the plan ends at minute 94 (checkpoints 0, 16, 44, 72, 94; 6 minutes of reserve). V1's slide asks for the repair that keeps the condition (the problem is the copied rule, not the condition); the nine-cell table „o dată / la fiecare format” became a defect to find, a colleague's `markdown(v)` formatter that sorts the records (R5 violated, R2 cannot be), and asks for the contract of `formatează(v)`; the cost table says that C3 costs the same in V2 and V3 until others write realizations; „Un nume și o alegere” asks which of three pieces of news changes the decision; a confirmed variation is necessary but not sufficient (who extends the list decides). AI segment: the class predicts the assistant's reaction to message 2, whose answer is shown in full; message 3 asks which answer names the risk for R2.

**Example changed on 2 December 2026** (instructor's decision: seasonal examples close to students' interests): the report is the Advent of Code report of a student programming club (participant, limbaj, stele, telefon hidden); rules, variants, changes and exercises are the same; news item (b) is JSON for the faculty site, (c) partner clubs.

**Review-fix round of 4 December 2026, after the release** (six independent reads and a cross-family re-check; reports in the local `notes/review-2026-12-04/`): „variație” is defined apart from „schimbare”, and the deciding question is who extends the list of realizations; „Cine depinde de cine?” asks which arrows a new format adds in V2 and in V3; C2 shows the last three characters of the value; the cost table names the representation of the total it analyses and ends with the question for which change one would pay the interface's cost; the three pieces of news no longer say who writes the formats, so students must ask; message 3 shows R5 and asks whether the repeated hiding violates it or is a risk. 24 slides; checkpoints unchanged (0, 16, 44, 72, end at 94).

**AI status:** [genuine conversations](../curs/scenarios/10-raport/captures/2026-12-02/README.md) of 2 December 2026 on the new example (the series of 24 November is archived), six four-message conversations with the same scripted pushback; slides show conversation 02 and, at message 3, conversation 05. The outline below is the plan it was written from.

**Question:** Which variation justifies an abstraction, and what does that abstraction cost?

**Observable outcomes:** separate a stable rule from a variable policy; compare a local change with a reusable design; explain when a named pattern helps and when a simpler function suffices.

**Sequence, 100 minutes:** select a change strategy unaided 10; variation, abstraction, and pattern costs 20; compare solutions 25; second-change exercise 25; fresh review of tradeoffs 15; exit justification 5.

**Proposed demo:** exporting a small activity report, initially plain text, with a new CSV export and a rule that redacted fields must stay absent in every format. Students locate which decisions vary before AI proposes a conditional, separate functions, and an interchangeable formatter design. Check two sample reports, escaping under the supplied CSV convention, and shared redaction. Third-party plugins and streaming are excluded.

**Good output / fallback:** introduce a third format and trace actual edits through each correct design; do not assume the most extensible design wins. Prepare three authored alternatives with explicit costs and one redaction inconsistency. Introduce a relevant pattern name after the variation is understood; require no pattern quota.

### Week 11 — Evolving an existing system

**Question:** Does a new requirement fit the current model, or must we change an earlier design decision?

**Observable outcomes:** reconstruct a small existing design from evidence; identify affected rules and representations; justify a patch or structural revision with preserved-behavior checks.

**Sequence, 100 minutes:** read a small existing system unaided 10; reconstruction and change-impact analysis 20; patch-versus-revision demo 25; propose a staged change plan 25; fresh review of preserved behavior 15; exit decision 5.

**Proposed demo:** equipment inspection records in a supplied tiny repository. Existing behavior stores a last inspection result; the new requirement retains repeated inspections while still showing the latest completed result. Students trace a two-inspection example before AI proposes a design revision. Compare adding more status fields with introducing inspection history; check latest-result selection, an unfinished inspection, and compatibility with a single existing result. Historical data unavailable in the source must not be fabricated.

**Good output / fallback:** ask a correct revision to justify migration assumptions and the smallest safe scope. Prepare an authored local patch that overwrites history and a reference change plan. Show a prepared before/after diff and captured verification results after the design review; do not edit or execute the patch live. Student application implementation is not required.

### Week 12 — Consistency and oversight across delegated work

**Question:** How do we inspect consequential details without losing the overall design?

**Observable outcomes:** trace a requirement through design and checks; detect a consequential omission in a summary; resolve a review finding using source evidence and record the human decision.

**Sequence, 100 minutes:** inspect a summary unaided 10; traceability and review criteria 20; delegated-work audit demo 25; targeted detail investigation 25; fresh review and finding dispositions 15; exit evidence request 5.

**Proposed demo:** volunteer rota changes, with a supplied rule that every staffed shift needs a qualified supervisor. Provide the specification, responsibility table, swap-operation pseudocode, acceptance examples, and a short summary. Students decide which claim most needs checking before AI traces it. Check a swap that preserves headcount but removes the qualified person; inspect whether the original rule, operation outcome, and examples agree. Broader staffing optimization is excluded.

**Good output / fallback:** for a consistent package, ask how a newly allowed supervisor qualification changes the trace. Prepare an authored summary that drops “qualified,” an independently checkable mismatch, and an unsupported reviewer objection. The reviewer gets original sources as well as the summary; students may reject its conclusion.

### Week 13 — Design synthesis and explanation

**Question:** Can I independently explain a design and adapt it to an unfamiliar change?

**Observable outcomes:** frame a new problem and surface a consequential uncertainty; propose a coherent design with contracts and behavior; defend an alternative and reason about a change without AI.

**Sequence, 100 minutes:** unaided small design 15; compare problem interpretations 15; structured design discussion 20; change scenario and paired explanations 25; bounded AI investigation and fresh review 20; exit reflection 5.

**Proposed demo:** a board-game tournament roster. Supply team membership rules and match eligibility fixed when a match starts. The change permits substitute players for future matches while preserving past lineups. Humans first propose concepts, a change operation, and an invariant before AI investigates one stated uncertainty. Check substitution before/after a match starts, preserved historical eligibility, and rejection of a player on both sides of the same match. Match strategy and scoring are excluded.

**Good output / fallback:** compare two coherent designs by tracing the change through both; ask students to explain the chosen tradeoff unaided. Prepare an authored compact dossier and two change cards. This is formative practice in constructing and explaining a design; connect it to the exam's narrower task of reasoning about supplied designs and alternatives.

### Week 14 — Exam and course reflection

**Week 14, proposed 100-minute lecture allocation:** exam instructions 10; scenario-based individual multiple-choice assessment 60; reflection on design reasoning and course learning 30. Confirm the exam duration, number of questions, and institutional scheduling before publication; these timings are a working plan, not a settled exam specification. No question bank is included here.

Dossier interviews take place in Lab 7 in each group. The instructor pre-reads each dossier and asks the team about unclear points to finalize its score on the five published criteria. No prepared presentation or slides are required. The multiple-choice exam provides the individually graded component; the team dossier assesses construction of a coherent design. Students do not repeat a presentation in the lecture.

## Labs

Schedule seven thematic labs after their associated lectures, planning 100 teaching minutes within each two-hour slot. Schedule each lab after both lectures in its pair: Lab 1 after Courses 1–2, Lab 2 after 3–4, and so on. Prerequisites must already have been taught; introductory exposure in Course 2 does not replace later in-depth teaching. Labs 1–5 each practice an important course topic using distinct supplied problems. Use pairs for bounded exercises, rotating analyst and reviewer responsibilities; retain short initial reasoning and final explanations for learning feedback, not as new graded submissions. Only Labs 6–7 are dedicated to projects. The team dossier score is shared; the multiple-choice exam score is individual. Teams may request feedback at any time; no checkpoint is scheduled. No exercise requires a prescribed number of defects or an application implementation.

Each project has a public GitHub or GitLab repository, created and linked when announced on Teams, tracking progress and member contributions throughout the semester. AI may assist development and commits; the team verifies and owns the published work. Commit counts are not grading criteria.

**Collaboration decision, 10 October 2026:** thematic labs emphasize explaining, comparing and discussing together, with fewer slides. Labs 1 and 2 have 14 and 16 slides including the cover (on 23 October 2026 Lab 2 gained an opening before its first transition: what we model today with links to the materials, the quotation, and a generic recap of Lecture 4's „Ce transmitem mai departe” slide) and a 100-minute activity plan. Sketches and notes are optional conversation aids; no exercise dossier, transcript, individual written defense or upload is required. AI tools are optional: use prepared genuine captures or peer review when unavailable. Carry this direction into later thematic labs; the confirmed project requirements for Labs 6–7 remain separate.

**Individual work, 6 November 2026:** students increasingly work individually and rarely work in pairs even when asked. From Lab 3 on, thematic labs use individual work followed by plenary explanation (a volunteer explains, a colleague checks), without required pair work or role rotation. Labs 1–2 keep their pair format as already taught.

**Online decision, 12 October 2026:** the group that meets on Teams uses an online variant of every lab, `lab/NN-cuvant-online.md`, built once the classroom version is stable and released with it (same landing-page line, a „Varianta online” section in the instructor guide). Same slides, cases, captures and timings; pair work becomes chat answers sent at a signal, speaking relays and named colleagues, since the meeting has no breakout groups. Labs 6–7 adapt only the Teams logistics. See [Lab 1 online](../lab/01-specificare-online.md).

### Lab 0 — Optional preparation and orientation

Use the [self-study guide](../lab/00-pregatire.md) and [instructor guide](../lab/00-pregatire-instructor.md). This optional 90-minute meeting can take place immediately after Course 1; all groups can follow the same material independently. Lab 1 follows Courses 1–2 and may take place in Week 3. Announce group dates on Teams.

### Lab 1, after Courses 1–2 — Understanding, specification, and review

Use the dorm laundry-machine [student lab](../lab/01-specificare.md), [instructor guide](../lab/01-specificare-instructor.md), [scenario](../lab/scenarios/01-specificare/scenario.md), [worksheet](../lab/scenarios/01-specificare/worksheet.md), and [prepared fixture](../lab/scenarios/01-specificare/prepared-fixture.md). These contain the revised 14-slide, discussion-led plan: 0–10 opening, 10–30 shared explanation, 30–50 peer challenge, 50–75 AI or peer comparison, 75–100 change and discussion. The optional worksheet no longer requires submissions; the fallback uses genuine captures. Foundations: Courses 1–2, especially source facts, scope, acceptance examples, role handoffs, and human review decisions.

### Lab 2, after Courses 3–4 — Requirements and domain modeling

**Foundations:** Courses 3–4, with introductory practice from Courses 1–2. Do not assume Course 5 responsibility-assignment theory.
**Released 21 October 2026, with the online variant [Lab 2 (online)](../lab/02-modelare-online.md):** [Lab 2](../lab/02-modelare.md), [instructor guide](../lab/02-modelare-instructor.md), [scenario](../lab/scenarios/02-modelare/scenario.md), [optional discussion aid](../lab/scenarios/02-modelare/worksheet.md), and [prepared captures](../lab/scenarios/02-modelare/prepared-fixture.md). A community repair workshop distinguishes a physical device, its visits, reported problems and responsible volunteers; inventory and payment are excluded.
**Outcomes:** distinguish identity and repeated descriptions; explain relationship cardinalities; preserve visit history; compare a requirement with a representation choice.
**100 minutes:** opening 10; paired modeling with role rotation 25; exchange between pairs 20; AI or peer comparison and review 25; a change to at most two volunteers and closing discussion 20. Fourteen slides including the cover.
**Discussion:** explain J1 and J2 for A17, retain past volunteers/problems, handle J3 without a volunteer, and examine the AI's optional composite identifier. No artifact or upload is required. Three real Haiku 4.5 attempts are preserved; the selected review uses corrected input. This draft is not added to `RELEASED`.

### Lab 3, after Courses 5–6 — Responsibilities, contracts, and invariants

**Authored on 27 October 2026, released with Lecture 6 on 6 November 2026:** [in-person deck](../lab/03-contracte.md), [Teams deck](../lab/03-contracte-online.md), [instructor guide](../lab/03-contracte-instructor.md), [brief](../lab/scenarios/03-contracte/scenario.md), [reference](../lab/scenarios/03-contracte/reference.md), [optional discussion aid](../lab/scenarios/03-contracte/worksheet.md). Both decks have 16 slides including the cover. No lifecycle-theory prerequisite, implementation, submission or separate grade.

**Domain:** warehouse quantity reservations with serial operations, fixed initial stock, full pickup and cancellation before pickup. Students distinguish physical stock F, active reservations R and availability D=F−R; rejection preserves the complete register and identifiers remain in history.

**100 minutes:** opening/recap 10; responsibilities 20; contracts and invariants 25; one instructor-led AI analysis/review and human decision 25; individual work, plenary explanation and closing 20. Checkpoints: 0, 10, 30, 55, 80, 100.

**Student feedback applied:** rule summaries stay on the slides that use them. The AI segment is a single plenary analysis and fresh-context review operated by the instructor; students predict and discuss, without parallel AI sessions. [Prepared prompts](../lab/scenarios/03-contracte/ai/README.md) support live use or later genuine captures. Without a live run, the slides and the [prepared fixture](../lab/scenarios/03-contracte/prepared-fixture.md) use genuine Claude Haiku 4.5 captures of 27 October 2026. The Teams variant preserves content and timings, using chat predictions and speaking relays.

### Lab 4, after Courses 7–8 — State, behavior, and interactions

**Authored 12 November 2026, released 19 November 2026; described as authored, see the rework notes above for later changes:** [in-person deck](../lab/04-comportament.md), [Teams deck](../lab/04-comportament-online.md), [instructor guide](../lab/04-comportament-instructor.md), [brief](../lab/scenarios/04-comportament/scenario.md), [reference](../lab/scenarios/04-comportament/reference.md), [optional discussion aid](../lab/scenarios/04-comportament/worksheet.md), [prepared fixture](../lab/scenarios/04-comportament/prepared-fixture.md). Both decks have 17 slides including the cover. Equipment collection at a staffed desk: reservations with states Rezervată, Ridicată, Anulată; `ridică(c, r, s)` with a request identifier and the holder condition; an external notification sender whose failure does not undo an accepted collection; retries recognised by the identifier. Individual work followed by plenary explanation (a volunteer explains, a colleague checks); one instructor-led AI analysis and fresh-context review with [genuine Claude Haiku 4.5 captures](../lab/scenarios/04-comportament/captures/2026-11-12/README.md) of 12 November 2026 (analyst 01 computes S2, S4, S7 correctly but places the retry row in Rezervată and refuses every `ridică` in Ridicată, contradicting its own S4; reviewer 02 calls the retry row vague without confronting it with S4). **100 minutes:** opening 10; predictions and transition table 20; interaction and retries 25; AI analysis, review and decision 20; manual traces of the final exercise 15; closing 10. Checkpoints: 0, 10, 30, 55, 75, 100.

**Foundations:** Courses 7–8. Do not require the finite-state explorer or formal-model analysis taught in Course 9.
**Proposed domain/input:** equipment collection from a staffed desk with a local reservation register and an external notification sender. Supply states, permitted collection/cancellation events, request identifiers, and a policy that notification failure does not undo accepted collection; exclude concurrent requests and physical-device control.
**Outcomes:** describe legal transitions and guards; trace a normal interaction, a rejection, and a retried request after notification failure; assign coordination and preserve agreed state.
**100 minutes:** predict event sequences 10; state model 20; interactions and boundary assumptions 25; bounded AI comparison 20; separate review and manual scenario traces 15; explanation 10.
**Possible discussion supports (not required submissions):** transition table or equivalent, interaction trace, rejection/retry examples, responsibilities, review decisions, and limits. No new executable-model theory is needed.

### Lab 5, after Courses 9–10 — Validation and abstraction

**Authored 24 November 2026, released 3 December 2026 with the online variant:** [in-person deck](../lab/05-validare.md), [Teams deck](../lab/05-validare-online.md), [instructor guide](../lab/05-validare-instructor.md), [brief](../lab/scenarios/05-validare/scenario.md), [reference](../lab/scenarios/05-validare/reference.md), [optional discussion aid](../lab/scenarios/05-validare/worksheet.md), [explorer](../lab/scenarios/05-validare/model/explorare.py), [diagram specification](../lab/diagrame/clase-interfata.md). Both decks have 17 slides. The domain changed: queue tickets at a secretary's office, so that the lab does not repeat Lecture 10's report export. The rule „Doi la rând” respects the waiting limit A3 with two waiting places and violates it with three; putting the limit in the register makes A3 hold for every choosing rule and every N, with a short argument; the workshop draws the class diagram with the interface „Regulă de alegere”. Checkpoints: 0, 10, 34, 50, 70, 80, 87, 95, 100. The outline below is superseded where it differs.

**Review-fix round of 2 December 2026:** A2 is „chemare permisă” and events are „permis” (as in Lecture 9); the recap names validation; „Ce trece prin interfață?” first asks why an interface and not a condition in the registry (R5), and C2 appears first on the diagram; the changes table asks which existing realizations must be re-read; the explorer has the rule `un_prioritar` with recorded runs; notes, guide and reference say that the explored model lacks the event `fixează regula(r)` (with it, „Doi la rând” violates A3 even with N = 2) and that „Doi la rând” does not fit `alege(numere și feluri)` as a third realization.

**Example changed on 2 December 2026** (same decision as for Lecture 10): the queue is the login queue of a game server on launch day; bilet → tichet, `cheamă()` → `admite()`, ghișeu → server, automat de bilete → serviciul de conectare, secretara → operatorul, C1 „programați” → „rezervați” (pre-orders); A2 is „admitere permisă”. Rules, scenarios S1–S3, numbers and the explorer's results are unchanged; the diagram prompt was rebuilt and run five times again (`captures/2026-12-02/`).

**Review-fix round of 4 December 2026, after the release** (reports in the local `notes/review-2026-12-04/`): the opening question is A3 itself; the exploration slide states the explored model's state and asks why 33 states are enough; the scenarios run with N = 3; the reference contracts follow Lab 3's note form and `alege` leaves the list unchanged; the specification defines „componenta comună”, treats „interfaces show only operations” as a workshop convention and no longer takes samples from the lab's answer; the enunț and the specification changed in wording, so the diagram prompt was rebuilt and run five times again (`captures/2026-12-04/`). 17 slides in each deck; checkpoints unchanged. At the instructor's request, the same day, the second half became individual work only (13 slides instead of 17): the task and the checks, after which each student discusses the diagram with the instructor and may leave (online: comments by private message, one diagram discussed in plenary near the end); no closing slide, and the reference diagram is not shown (it stays in `reference.md`).

**Foundations:** Courses 9–10. Do not require Course 11 reconstruction or migration of an existing system.
**Proposed domain/input:** export of an activity report in text and CSV, with a shared rule that redacted fields remain absent. Supply fields, redaction policy, format rules, representative records, and a possible third format; exclude streaming and external plugins.
**Outcomes:** formulate validation properties and bounds, use scenarios or a small model to check them, compare a conditional with separate functions or a formatter abstraction, and justify costs under the stated variation.
**100 minutes:** predict checks unaided 10; properties and bounds 20; inspect and run supplied checks or explicit manual traces 25; compare abstractions under a third format 20; fresh review 15; explanation and limits 10.
**Possible discussion supports (not required submissions):** properties, actual check results or explicitly manual traces, compared designs, a justified choice, review decisions, and limits. Do not claim exhaustive validation from selected examples. No application implementation or new graded submission is required.

### Lab 6, after Courses 11–12 — Open project lab

**Input:** each project's public repository, current dossier and evidence, and questions selected by students. **Purpose:** finishing the project, questions to the instructor, and discussion between teams. Students choose activities according to their project's needs; there is no required rehearsal, presentation, or review rotation.
**100 minutes:** opening and questions 5; open work and discussions 85; save progress and next steps 10. These intervals organize room time, not mandatory deliverables. The instructor circulates and answers requests; unresolved questions may continue on Teams.
**Evidence:** progress, decisions, and revisions recorded in the public repository with identifiable contributions. This session adds no separately graded submission.

### Lab 7, after Courses 13–14 — Project interview („Interviu de susținere a proiectului”)

**Input:** team dossiers and supporting evidence, pre-read by the instructor, with questions about unclear points. The deliverable (the public repository) must be final about one week before the interview; announce the exact deadline and interview slots on Teams. **Purpose:** the team answers clarification questions and the instructor finalizes its five-point dossier score on the published criteria. **Foundations:** the complete course.
**100-minute allocation:** group introduction 5; scheduled team reviews and feedback 88; wrap-up 7. At eight minutes per team, 7–11 teams use 56–88 minutes; any unallocated review time supports common feedback and questions. The remaining time in the two-hour slot provides transition buffer.
**Interview format:** start directly with instructor questions about unclear dossier points; let the team answer and navigate supporting evidence, then give closing feedback. No prepared presentation or slides are required. Pre-reading keeps this feasible for a sole instructor. Check actual enrolment and team count before publishing slots; eleven interviews leave little in-session slack.
**Evidence:** shared design version, validation and review evidence, and concise assessor notes tied to the dossier rubric. The interview has no separate score. Team scores do not depend on hearing every member orally, and no live regeneration of AI artifacts is required. The separate individual multiple-choice exam is not administered again during this discussion.

## Source reuse and development order

These are reuse targets, not a claim that the old decks already teach the new sessions. The old decks live in `archive/` since 5 October 2026; write each new deck from scratch under the file name listed in the next section (the landing page already uses it) and update navigation deliberately when the new session structure is ready. Remove inherited UML, named-pattern, defect-count, fixed-model, and application/TDD mandates from each reused source. Verify the revised requirements rather than importing earlier rubric text.

| Existing sources | Reuse in the proposed semester | Required adaptation |
|---|---|---|
| [Requirements](../archive/curs/02-requirements.md) and its demo/fallback | Week 3 | Keep scope, elicitation, and vague-quality examples; replace the repeated bike-sharing domain and unsupported generalizations. |
| [Testable specifications](../archive/curs/03-testable-specs.md) and its demo/fallback | Weeks 3 and 6 | Keep independent acceptance examples and boundary cases; remove mandatory implementation/TDD reflection. |
| [Class diagrams](../archive/curs/04-class-diagrams.md) and its demo/fallback | Weeks 4–5 | Extract identity, relationships, and responsibilities; teach concepts before optional notation. |
| [Other structural views](../archive/curs/05-other-structural.md) and its demo/fallback | Weeks 5 and 8 | Reuse decomposition costs and dependencies; replace the diagram catalogue with decisions and scenarios. |
| [Behavioral I](../archive/curs/06-behavioral-i.md) and [Behavioral II](../archive/curs/07-behavioral-ii.md), with demos/fallbacks | Weeks 7–9 | Reuse interactions, guards, exceptional paths, and reachability; author concrete lifecycle rules and finite-model bounds. |
| [Patterns I](../archive/curs/08-patterns-i.md) and [Patterns II](../archive/curs/09-patterns-ii.md), with demos/fallbacks | Weeks 10–11 | Reuse variation, indirection costs, and unjustified abstraction; assess the decision rather than a pattern label. |
| [Traceability](../archive/curs/10-traceability.md) and [Evaluation](../archive/curs/11-evaluation.md), with demos/fallbacks | Weeks 9 and 12 | Reuse consistency and review criteria; add executable-model evidence and source-grounded review of summaries. |
| [Presentation skills](../archive/curs/12-presentation-skills.md), [Final](../archive/curs/14-final.md) | Weeks 13–14 | Reuse rationale and unfamiliar questions for learning; replace mandatory individual oral defenses with feasible team reviews and an individual scenario-based multiple-choice exam. |
| [Lab 2](../archive/lab/Lab02.md), [Lab 3](../archive/lab/Lab03.md), [Lab 4](../archive/lab/Lab04.md), with instructor guides | Labs 2–4 | Reuse comparisons and prepared examples; replace notation-based defect hunts with explicit source rules and evidence. |
| [Lab 5](../lab/05-validare.md), [Lab 6](../lab/06-proiect.md), [Lab 7](../lab/07-interviu.md), with instructor guides | Labs 5–7 | Lab 5 practices validation and abstraction on a supplied problem; Lab 6 is an open session for finishing the project and discussion; Lab 7 is the clarification interview finalizing the five-point dossier score. |

Develop the next package in teaching order: review the authored Courses 9–10 and Lab 5, then develop Courses 11–12. For each session, finish the source brief and reference reasoning first, then the demo and labeled fallback, student exercise, deck with notes, and delivery checks. Keep unfinished sessions unpublished under the existing `RELEASED` mechanism; this roadmap does not change release state.

## Current course order and source identifiers

The identifiers of pending decks are the ones the landing page already links (`data-release` keys), kept for link continuity; their numerical prefixes do not determine their new teaching week, and the archived draft of the same name is only reuse material. `13-workshop.md` is retired from the lecture plan and archived. Its useful project questions may be used on request in the open Lab 6, without a mandatory clinic or rehearsal.

| Course | Source | Topic |
|---|---|---|
| 1 | `01-organizare.md` | Administration and motivation |
| 2 | `02-intelegere.md` | Understanding before delegating |
| 3 | `03-cerinte.md` | Problem framing and requirements |
| 4 | `04-domeniu.md` | Domain modeling |
| 5 | `05-responsabilitati.md` | Responsibilities, cohesion, coupling |
| 6 | `06-contracte.md` | Contracts and invariants |
| 7 | `07-stare.md` | State and behavior |
| 8 | `08-interactiuni.md` | Interactions, workflows, boundaries |
| 9 | `09-validare.md` | Model validation and analysis |
| 10 | `10-abstractizare.md` | Abstraction and design for change |
| 11 | `11-evolutie.md` | Evolving an existing system |
| 12 | `12-coerenta.md` | Consistency and oversight |
| 13 | `13-sinteza.md` | Design synthesis and explanation |
| 14 | `14-examen.md` | Multiple-choice exam and reflection |

Lab 6 follows Courses 11–12 and uses their ideas when useful for open project work. Lab 7 follows Courses 13–14 and finalizes the dossier score. The exact examination timetable remains subject to announcement. Do not change `RELEASED` merely to reflect the new schedule.

## Initial and final questionnaires

Use the [Form Builder import package](../questionnaires/README.md). Collect the initial questionnaire from all groups in the opening weeks, summarize experience, diagnostic responses and priorities before Lab 1, and adjust unreleased material. Reserve 10–12 minutes within the final course reflection for the final questionnaire. Compare common items at cohort level and record improvements for the next edition; questionnaires are voluntary and ungraded.

**Baseline, 12 October 2026** (19 responses of roughly 100: 16 by 4 October, after Lecture 1 and Lab 0, and three more on 7–9 October, after Lecture 2; aggregate only, summarized with `questionnaires/sumar.py`; re-run it if responses arrive before the form closes). Students rate themselves lowest on domain concepts and rules (K2: 5 of 18 at the "independent" level or above), conditions and guarantees of an operation (K4: 9 of 19) and states (K5: 9 of 18), and highest on clarifying requirements and dividing responsibilities (K1, K3: 14 of 19 and 14 of 18). The three short scenarios D1–D3 reached the ceiling (17, 17 and 18 of 19), so they show recognition rather than progress. Most respondents use AI almost daily (12 of 19) and verify its output by reading it against what they asked for, asking another agent, cross-checking examples or running tests. Requested topics run opposite to the weakest areas: delegating and verifying AI work 12, understanding an existing system 9, responsibilities and architecture 8, validating models 8, domain modeling 4, states 4, contracts and invariants 2. In their own words, students want to delegate with confidence and keep control of agents, understand a client's problem before solving it, and structure a larger application into decoupled, testable parts. Preferred modes are worked examples (14), counterexamples (12), comparing solutions (11) and project feedback (11); pair discussion was chosen by 2. Time for the project is the most anticipated difficulty (8), ahead of the analysis and design concepts (6); 7 anticipate none. One respondent asks that working master's students not be disadvantaged by attendance counting, with sessions after 16:00 or at weekends (see `docs/open-questions.md`). Consequences for unreleased material: motivate domain modeling and contracts through verifiable delegation; give Weeks 4 and 6 more worked examples and counterexamples; tie responsibilities to testability and coupling when Week 5 is written; keep individual work before pair work in exercises; remind students in lectures that project feedback can be requested at any time; do not present results on slides while the form is open.
