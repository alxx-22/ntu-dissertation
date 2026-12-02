<!-- module: MATH30421 Stochastic Processes -->
<!-- files
N = Notes | 04 Term 1 - Teaching Materials/01 Lecture Notes/Lecture Notes.pdf
L1 = L1 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/1 Stochastic Processes 2026.pptx
L2 = L2 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/2 Stochastic Processes 2026.pptx
L3 = L3 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/3 Stochastic Processes 2026.pptx
L4 = L4 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/4 Stochastic Processes 2026.pptx
L5 = L5 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/5 Stochastic Processes 2026.pptx
L6 = L6 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/6 Stochastic Processes 2026.pptx
L7 = L7 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/7 Stochastic Processes 2026.pptx
L8 = L8 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/8 Stochastic Processes 2026.pptx
L9 = L9 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/9 Stochastic Processes 2026.pptx
L10 = L10 slides | 04 Term 1 - Teaching Materials/01 Lecture Notes/10 Stochastic Processes Lecture.pptx
SP = Probability sheet | 04 Term 1 - Teaching Materials/02 Seminar Sheets/Probability Seminar Sheet.pdf
SM = Random walks & Markov chains sheet | 04 Term 1 - Teaching Materials/02 Seminar Sheets/Random Walks and Markov Chain Seminar Sheet.pdf
SMa = solutions Q1–6 | 04 Term 1 - Teaching Materials/02 Seminar Sheets/Markov Chain Seminar Sheet Solutions1-6.pdf
SMb = solutions Q8–17 | 04 Term 1 - Teaching Materials/02 Seminar Sheets/Markov Chain Seminar Sheet Solutions 8-17.pdf
SR = Renewal sheet | 04 Term 1 - Teaching Materials/02 Seminar Sheets/Renewal Processes Seminar Sheet.pdf
SRs = solutions Q5–13 | 04 Term 1 - Teaching Materials/02 Seminar Sheets/Renewal Processes Solutions - Solution Questions 5-13.pdf
-->
# MATH30421 Stochastic Processes: seminar question map

**How to use:** find your sheet and question. **Notes** links open the typed lecture notes at that page. They use **PDF page numbers, which are 4 more than the number printed on the page.** **Lecture** gives the slide deck for that week. The slides are mostly images, so the notes are the better place to read. Short answers are printed at the end of each sheet, and worked solutions are separate PDFs.

| Sheet | Topic | Lectures | Notes | Solutions |
|---|---|---|---|---|
| {SP} | Probability revision | {L1}, {L2} | Ch 1 {N p5-25} | answers in brackets on the sheet |
| {SM} | Random walks & Markov chains | {L3}–{L6} | Ch 2–3 {N p27-48} | short answers on {SM p4}; worked: {SMa}, {SMb} |
| {SR} | Renewal theory | {L8}–{L10} | Ch 4 {N p49-60} | short answers on {SR p2}; worked: {SRs} |

## Probability sheet (Lectures 1–2)
Question numbers are read from a scanned sheet, so they're identified by their content too.

| Q | What it asks | Method | Notes | Lecture |
|---|---|---|---|---|
| 1 | 10 bulbs, 3 faulty: P(two drawn are both faulty) | Combinations, or conditional probability without replacement | combinations {N p19-20}; conditional {N p13-15} | {L1} |
| 2 | Very large batch, p faulty: P(3 drawn all faulty) | Independent trials, so multiply | independence {N p14}; binomial {N p23-25} | {L2} |
| 3 | Nuts & bolts faulty independently: only nut / only bolt / at least one / neither | Independence + complements | algebra of sets, complement {N p9-12}; independence {N p14} | {L1} |
| 4 | Four machines (drill, lathe, grinder, miller) with utilisations: both idle / all busy / all idle | Independent events | {N p14}, {N p9-12} | {L1} |
| 5 | Sample of 5 pipes from a batch with a defect rate: none, exactly 2, fewer than 2 defective | Binomial distribution | **{N p23-25}**; discrete RVs {N p20-22} | {L2} |
| 6 | Equipment needs A, B and C working: P(fails within a year) | 1 − P(all work), using independence | complement {N p10-11}, {N p14} | {L1} |
| 7 | Assembly of 2x, 1y, 2z components with defect rates: P(none / exactly one defective) | Independence + binomial-style counting | {N p14}, {N p23-25} | {L2} |

## Random walks and Markov chains sheet (Lectures 3–6)

| Q | What it asks | Method | Notes | Lecture |
|---|---|---|---|---|
| 1 | Symmetric random walk: P(at −1 after 3 steps), P(at 0 after 4) | Count paths: binomial | random walk {N p27-29} | {L3} |
| 2 | E(S(n)), Var(S(n)) with steps ±1 (prob p, 1 − p) | Sum of i.i.d. steps: nE(X), nVar(X) | **{N p28-29}**; E/Var of RVs {N p21-23} | {L3} |
| 3 | Steps −1, 0, +1 with probs p, q, …: E, Var, P(S(2) = 0) | Same as Q2 with a 3-valued step | {N p28-29} | {L3} |
| 4 | Walk from a = 2 with P(up) = 0.7: path probabilities, mean and variance of S(3) | Path sketches + binomial | {N p28-29} | {L3} |
| 5 | Symmetric walk: P(S(n) = a) = P(S(n) = −a) | Reflection: path ↔ mirrored path | {N p28-29} | {L3} |
| 6 | First passage times T_a: P(T₁ = 1), P(T₂ = 2), … | Enumerate paths that first hit a at step n | not in the typed notes; random walk lecture {L3} | {L3} |
| 7 | Prove S(n) = X₁ + … + X_n is a Markov chain | Markov property from independence | definition {N p31-33} | {L4} |
| 8 | P and initial distribution given: P(X₀ = …), P(X₁ = …), joint probabilities | Multiply initial probability by transition probabilities | **{N p34}** (3.2 joint probabilities) | {L4} |
| 9 | P(X₂ = 1, X₃ = 1 \| X₁ = 0) etc. | Chain rule with Markov property | {N p34-35} | {L4} |
| 10 | Binary channel with error probability a: no error to stage 2; correct at stage 2 | Two-state chain; 2-step probabilities | {N p31-33} (examples), {N p35-37} | {L4}, {L5} |
| 11 | Compute P²; P(X₃ = 1 \| X₁ = 0), P(X₃ = 1 \| X₀ = 0) | Chapman–Kolmogorov: n-step matrix = Pⁿ | **{N p35-37}** | {L5} |
| 12 | π₂(0), π₃(0) from an initial distribution | Absolute probabilities π(n) = π(0)Pⁿ | **{N p38}** (3.3.1) | {L5} |
| 13 | Joint probability; P² and the distribution of X(2) | Combine Q8 and Q12 | {N p34}, {N p38} | {L5} |
| 14 | Binary channel: P(X₅ = 0 \| X₀ = 0) | 5-step probability (powers of the 2×2 matrix) | {N p35-37} | {L5} |
| 15 | Z_n = (X_{n−1}, X_n) is a Markov chain; its 4×4 transition matrix | Check the Markov property on pairs | definition {N p31-33} | {L4} |
| 16 | Two-state chain: prove the formula for Pⁿ by induction | Induction with Chapman–Kolmogorov | {N p35-37} | {L5} |
| 17 | Classes of given chains; recurrent or transient? | Communicating classes; closed/finite classes are recurrent | **{N p42-46}** (3.4) | {L6} |
| 18 | Communication is an equivalence relation | Reflexive / symmetric / transitive | {N p42-43} | {L6} |
| 19 | If j is reachable from i, it's reachable in ≤ M steps | Remove repeated states from the path | {N p42-43} | {L6} |
| 20 | i recurrent and not communicating with j ⇒ p_ij = 0 (closed classes) | Contradiction argument | {N p44-46} | {L6} |

Gambler's ruin ({N p39-41}, {L7}) and the random-walk application of classification ({N p47-48}) are taught but have no questions on this sheet.

## Renewal theory sheet (Lectures 8–10)

| Q | What it asks | Method | Notes | Lecture |
|---|---|---|---|---|
| 1 | Which of N(t) < k ⇔ S_k > t, etc. are true? | Link between counts and arrival times | **{N p50}** (4.2) | {L8} |
| 2 | Exponential interarrivals: distribution of S_n; P(N(t) = n) | S_n is gamma; P(N(t) = n) = F_n(t) − F_{n+1}(t), giving Poisson | {N p50}, Poisson process {N p52} | {L8} |
| 3 | Poisson-distributed interarrivals: S_n, P(N(t) = n) | As Q2 (S_n is Poisson(nμ)) | {N p50} | {L8} |
| 4 | Sum of two independent renewal processes: still a renewal process? | Check the i.i.d. interarrival definition | definition {N p49-50} | {L8} |
| 5 | Given m(t) linear: P(N(5) = 0) | Linear m(t) means a Poisson process | {N p52} | {L9} |
| 6 | Given m(t): P(at most 2 renewals by t = 8) | As Q5 | {N p52} | {L9} |
| 7 | Solve the renewal equation for uniform[0, 10] lifetimes | m(t) = F(t) + ∫ m(t − x) f(x) dx, then differentiate | **{N p52-54}** (worked uniform case) | {L9} |
| 8 | Debbie's jobs: rate of new jobs | Elementary renewal theorem: rate = 1 / mean cycle | **{N p54-56}** | {L10} |
| 9 | Lifetime density 2x on (0, 1): asymptotic renewal rate | 1/μ | {N p54-56} | {L10} |
| 10 | Component lifetimes: replacements per year for 4860 components | Rate × time × number | {N p54-56} | {L10} |
| 11 | CLT: mean, SD and probabilities for N(100) | N(t) ≈ Normal(t/μ, tσ²/μ³) | {N p60} | {L10} |
| 12 | Optimal age-replacement time (K = 1, c = 4) | Minimise long-run cost per unit time | **{N p57-60}** (4.5.1) | {L10} |
| 13 | Exponential lifetimes: replace on failure only | Memoryless, so the cost rate has no interior minimum | {N p57-60} | {L10} |

## Notes page guide (PDF pages)
- **Ch 1 Probability:** events, sample space {N p6-7} · sets & Venn diagrams {N p8-12} · conditional probability, independence {N p13-14} · law of total probability {N p15-16} · counting {N p17-20} · random variables, E and Var {N p20-22} · discrete distributions (Bernoulli, binomial, …) {N p22-25}
- **Ch 2 Stochastic processes:** definition {N p27} · random walk, mean and variance {N p28-29}
- **Ch 3 Markov chains:** definition & examples {N p31-33} · joint probabilities {N p34} · Chapman–Kolmogorov {N p35-37} · absolute probabilities {N p38} · gambler's ruin {N p39-41} · classification of states {N p42-46} · random-walk application {N p47-48}
- **Ch 4 Renewal processes:** introduction {N p49-50} · distribution of N(t) {N p50} · expected number m(t) {N p50-52} · Poisson process {N p52} · renewal equation {N p52-54} · elementary renewal theorem {N p54-56} · applications, age replacement, CLT {N p56-60}
- **Lecture decks by week:** probability {L1}, {L2} · random walks {L3} · Markov chains intro {L4} · Chapman–Kolmogorov {L5} · classification {L6} · gambler's ruin {L7} · renewal processes {L8} · expected renewals {L9} · elementary renewal theorem {L10}
