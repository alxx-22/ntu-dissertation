<!-- module: MATH30461 Partial Differential Equations -->
<!-- files
L1 = L1 | 06 Week 9/Lecture 1 Slides.pdf
L2 = L2 | 07 Week 10/Lecture 2 Slides.pdf
L2E = L2 Examples | 07 Week 10/Lecture 2 Examples.pdf
L3 = L3 | 08 Week 11/Lecture 3 Slides.pdf
L4 = L4 | 09 Week 12/Lecture 4 Slides.pdf
L4E = L4 Examples | 09 Week 12/Lecture 4 Examples.pdf
L5 = L5 | 10 Week 13/Lecture 5 Slides.pdf
L6 = L6 | 11 Week 14/Lecture 6 Slides.pdf
M23 = MATLAB Ex 2.3 | 11 Week 14/Matlab Code for Example 2.3.m
M24 = MATLAB Ex 2.4 | 11 Week 14/Matlab Code for Example 2.4.m
L7 = L7 | 12 Week 15/Lecture 7 Slides.pdf
L7E = L7 Examples | 12 Week 15/Lecture 7 Examples.pdf
L8 = L8 | 13 Week 16/Lecture 8 Slides.pdf
L8E = L8 Examples | 13 Week 16/Lecture 8 Examples.pdf
L9 = L9 | 14 Week 17/Lecture 9 Slides.pdf
L9E = L9 Examples | 14 Week 17/Lecture 9 Examples.pdf
L10 = L10 | 15 Week 18/Lecture 10 Slides.pdf
S1 = Sheet 1 | 05 Example Sheets/Example Sheet 1.pdf
S1s = solutions | 05 Example Sheets/Example Sheet 1 Solutions.pdf
S2 = Sheet 2 | 05 Example Sheets/Example Sheet 2.pdf
S2s = solutions | 05 Example Sheets/Example Sheet 2 Solutions.pdf
S3 = Sheet 3 | 05 Example Sheets/Example Sheet 3.pdf
S3s = solutions | 05 Example Sheets/Example Sheet 3 Solutions.pdf
S4 = Sheet 4 | 05 Example Sheets/Example Sheet 4.pdf
S4s = solutions | 05 Example Sheets/Example Sheet 4 Solutions.pdf
S5 = Sheet 5 | 05 Example Sheets/Example Sheet 5.pdf
S5s = solutions | 05 Example Sheets/Example Sheet 5 Solutions.pdf
S6 = Sheet 6 | 05 Example Sheets/Example Sheet 6.pdf
S6s = solutions | 05 Example Sheets/Example Sheet 6 Solutions.pdf
S7 = Sheet 7 | 05 Example Sheets/Example Sheet 7.pdf
S7s = solutions | 05 Example Sheets/Example Sheet 7 Solutions.pdf
S8 = Sheet 8 | 05 Example Sheets/Example Sheet 8.pdf
S8s = solutions | 05 Example Sheets/Example Sheet 8 Solutions.pdf
S9 = Sheet 9 | 05 Example Sheets/Example Sheet 9.pdf
-->
# MATH30461 Partial Differential Equations: example sheet question map

**How to use:** find your sheet and question. **Go to** shows where the method is taught. **Copy this example** shows the worked example closest to the question, usually the best template to follow. Lx = Lecture x slides, and p = PDF page (one slide per page).

| Sheet | Topic | Week | Main lecture |
|---|---|---|---|
| {S1} ({S1s}) | Revision of ODEs | 9 | 2nd-year ODEs; used in {L3 p6-10} |
| {S2} ({S2s}) | Basic PDE solutions | 10 | {L2} |
| {S3} ({S3s}) | Separation of variables | 11 | {L3} |
| {S4} ({S4s}) | Separable solutions + Fourier series | 12 | {L4} (+ {L3}) |
| {S5} ({S5s}) | Laplace's equation | 13 | {L5} (+ {L4}) |
| {S6} ({S6s}) | Heat equation: harder problems | 14 | {L6} |
| {S7} ({S7s}) | Characteristics 1 (quasilinear) | 15–16 | {L7}, {L8} |
| {S8} ({S8s}) | Characteristics 2 (fully nonlinear) | 17 | {L9} |
| {S9} (no solutions yet) | Shocks | 18–19 | {L10}; Lecture 11 not posted yet |

## Sheet 1: Revision of ODEs (Week 9)
These are second-year methods. The PDE lectures *use* them from Lecture 3 onwards rather than teaching them.

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1 | y′ = λy; how does it behave as λ changes sign? | First-order separable / exponential growth-decay | Used in {L3 p7} (T′ = λDT) | {L3 p7} |
| 2 | Homogeneous 2nd-order constant-coefficient ODEs | Auxiliary equation: distinct, complex, repeated roots | Revision; same cases appear in {L3 p8-10} | — |
| 3 | Inhomogeneous versions of Q2 | Complementary function + particular integral | CF + PI used in a PDE in {L2 p16-19} | {L2E p6-9} (Ex 1.5) |
| 4 | y″ = λy for λ = k² > 0, λ = 0, λ = −k² < 0 | The three separation-constant cases | **{L3 p8-10}**, the key cases for the whole of Semester 1 | {L3 p8-10} |
| 5 | Q3(a) with y(0)=1, y′(0)=0 | Apply initial conditions to the general solution | Revision | — |
| 6 | Q3(b) with y(0) = y(π/2) = 0 | Boundary-value problem: BCs fix the constants | Same idea as applying spatial BCs in {L3 p9-12} | {L3 p11-12} |

## Sheet 2: Basic PDE solutions (Week 10, Lecture 2)
Lecture 2 groups the methods into four "scenarios": verify ({L2 p7}), ansatz ({L2 p9}), direct integration ({L2 p12}), substitution ({L2 p15}).

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1 | u_xx = 0 with u(0,t)=t², u(1,t)=1 | Direct integration; the "constants" are functions of t | {L2 p12-14} | {L2E p4-5} (Ex 1.3–1.4) |
| 2 | When is e^{at} sin(bx) a solution of u_t = k u_xx? | Verify by substitution (Scenario 1) | {L2 p7-8} | {L2E p1} (Ex 1.1) |
| 3 | u_y + u = e^{xy} | Treat as an ODE in y (integrating factor); the constant becomes f(x) | {L2 p12}, {L2 p15-19} | {L2E p6-9} (Ex 1.5) |
| 4 | u_xt + 3u_x = 1 (hint v = u_x) | Substitution, then an ODE in t | **{L2 p15-19}**: Ex 1.5 is the same structure (u_tx + u_t = e^{2x}, v = u_t) | {L2E p6-9} |
| 5 | u_xy = 0 with u(0,y), u(x,0) given | Direct integration twice, then fit the conditions | {L2 p12-14} | {L2E p5} (Ex 1.4) |
| 6 | u_yy = 2y sin x with two boundary conditions | Direct integration in y, then fit the BCs | {L2 p14} | {L2E p5} (Ex 1.4) |
| 7 | u_y = cosh(x) y u | Separable ODE in y with x as a parameter | {L2 p12-13} | {L2E p4} (Ex 1.3) |
| 8 | Show ½[f(x−ct) + g(x+ct)] solves the wave equation | Verify via the chain rule, with z₁ = x−ct, z₂ = x+ct | {L2 p7-8}; wave equation introduced {L1 p12} | {L2E p1} |

## Sheet 3: Separation of variables 1 (Week 11, Lecture 3)

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1 | Heat equation with Dirichlet BCs u(0,t)=u(L,t)=0 | Full separation of variables derivation | **{L3 p5-12}** (setup p5–6, T(t) p7, λ cases p8–10, BCs + superposition p11–12) | the lecture itself |
| 2 | Same, with Neumann BCs u_x = 0 at both ends | Reuse the Q1 general solution and apply the new BCs | {L3 p8-10}; Neumann defined {L1 p11} | {L3 p11-12} |
| 3 | Three separable solutions of the wave equation; which are physical? | Separate with T″ = λc²T; consider each λ case | {L3 p5-10}; wave equation {L1 p12} | {L3 p8-10} |
| 4 | u_xx + y u_y = 0: three solutions; why can't you choose? | Separate X(x)Y(y); no BCs means λ isn't fixed | {L3 p5-10}, {L3 p11} (BCs select λ) | {L3 p8-10} |
| 5 | Vibrating beam u_xxxx + u_tt = 0: general profile; what else is needed? | Separation with a 4th-order X equation; BCs/ICs needed | {L3 p5-10}; conditions terminology {L1 p11} | {L3 p8-10} |

## Sheet 4: Separable solutions and Fourier series (Week 12, Lecture 4)

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1(a) | Heat eq, Dirichlet, u(x,0) = 10 sin(3πx) | Trig IC: match coefficients directly, no series needed | {L4 p4} | — |
| 1(b) | Heat eq, Dirichlet, u(x,0) = 2x(x−1) | Fourier **sine** series (odd extension) | {L4 p5-9}, {L4 p10} (which extension?) | **{L4E p1-6}** (Ex 2.1, same setup) |
| 1(c) | Heat eq, Neumann, u(x,0) = 1 − cos 2πx | Cosine terms (Neumann); trig IC matches directly | {L4 p8}, {L4 p10}; Neumann solution = Sheet 3 Q2 | — |
| 1(d) | Mixed u_x(0)=0, u(1)=0, u(x,0)=cos(πx/2) | New BCs give new eigenvalues (half-integer modes); IC matches one mode | {L3 p8-12}, {L4 p4}, {L4 p11} (warning) | — |
| 2 | Wave eq, Neumann BCs, polynomial u(x,0), u_t(x,0)=0 | Separation, then Fourier **cosine** series (even extension); apply the u_t condition first | {L3 p5-10}, {L4 p8}, {L4 p10} | {L4E p1-6} (method) |

## Sheet 5: Laplace's equation (Week 13, Lecture 5)

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1 | Laplace on a rectangle, two non-zero sine BCs | Split into sub-problems (superposition); trig BCs match directly | {L5 p4-6}, general solution {L5 p8} | {L5 p7-12} (Ex 2.2, Problem 1) |
| 2(a) | Fourier sine series of y(y−b) on [−b, b] | Odd extension: compute b_n | {L4 p5-9}; same calculation for h(y)=y in {L5 p15-16} | {L5 p15-16} |
| 2(b) | Same for x(x−a) | Swap b → a in 2(a) | {L4 p9} | — |
| 2(c) | Three sub-problems u₁, u₂, u₃, then add them | Superposition; each piece as in Ex 2.2 | {L5 p4-6}, Problem 3 {L5 p13-18}, Problem 4 + reconstruct {L5 p19-20} | {L5 p13-20} |

## Sheet 6: Heat equation, harder problems (Week 14, Lecture 6)

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1(a) | Physical meaning of u(0,t)=10, u(1,t)=0, u(x,0)=0 | Rod with ends held at fixed temperatures | {L6 p3-5} | — |
| 1(b) | Solve it | u = v(x) + w(x,t): steady state v, then w by separation + Fourier | **{L6 p6-10}** | **{L6 p9-10}** (Ex 2.3, almost identical); {M23} |
| 2(a) | Time-dependent BC: derive the w-problem | v linear in x, matching the BCs; w gets a source term | {L6 p11-14} | {L6 p15-16} (Ex 2.4) |
| 2(b) | Fourier sine series of xt | Sine series in x (t is a parameter) | {L6 p16}, {L4 p9} | {L6 p16} |
| 2(c) | ODE for B_n(t) | Substitute the series and cancel sin(nπx) | {L6 p16-17} | {L6 p17} |
| 2(d) | Initial condition for B_n | Expand w(x,0) as a sine series (use Q1) | {L6 p19} | {L6 p19} |
| 2(e) | Solve for B_n and reconstruct u | Linear first-order ODE (integrating factor); u = v + w | {L6 p18}, {L6 p20-21} | {L6 p15-21} (Ex 2.4); {M24} |

## Sheet 7: Characteristics 1, quasilinear (Weeks 15–16, Lectures 7–8)
Method summary: A u_x + B u_y = C gives dx/ds = A, dy/ds = B, du/ds = C ({L7 p11-12}). Solve these, apply the data at s = 0, then eliminate s and τ.

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1 | u_x + 3x u_y = u, u = e^y on x = 0; sketch the projections | Characteristic equations; projections are parabolas | {L7 p9-12} | **{L8 p7}** (Ex 3.5: u_x + 2x u_y = u, near-identical); {L8E p1} |
| 2 | u_x + u_y = x − y, u(x,0) = f(x); check by substitution | Straight-line projections; data on y = 0 | {L7 p11-12} | {L8 p10-12} (Ex 3.7); {L8E p4-6} |
| 3 | u_x + u_y = u², u(0,y) = e^{−y²}; where does u → ∞? | du/ds = u² (separable), so blow-up | {L7 p11-12}, domain of definition {L7 p16} | {L7 p14-15} (Ex 3.4), {L8 p7} |
| 4 | y u_x − x u_y = 0: show rotational invariance | Projections are circles; u is constant along them | {L7 p11-12} | {L8 p8-9} (Ex 3.6: x u_x + y u_y = 0, u constant on rays) |
| 5 | 2D transport ρ_t + c(ρ_x + ρ_y) = 0; physical meaning | More independent variables; a profile translating at speed c | {L8 p13-14}; transport meaning {L7 p5-7} | {L8 p14} (Ex 3.8); {L8E p7} |

## Sheet 8: Characteristics 2, fully nonlinear (Week 17, Lecture 9)
Method summary: for F(x, y, u, p, q) = 0, use **Charpit's equations** ({L9 p8}) with initial conditions for x, y, u, p, q on s = 0 ({L9 p9}).

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1 | u_x + u_y² = 0, u(0,y) = ay: Charpit, sketch, eliminate s, τ | Charpit's five ODEs; p, q constant, so straight lines | {L9 p4-9} (derivation p5–7, equations p8, ICs p9) | {L9 p10-12} (Ex 3.9); {L9E p1-3} |
| 2 | u_x² + u_y − u = 0, u = 3x on y = 0 | Charpit; find p, q at s = 0 from the data and the PDE | {L9 p8-9} | {L9 p13-16} (Ex 3.10 Eikonal); {L9E p4-7} |
| 3 | u_x u_y = u, u(0,y) = y²/2 | Charpit; projections are lines with gradient ½, u grows exponentially | {L9 p8-9} | **{L9 p10-12}** (Ex 3.9: u_x u_y = 1, same structure) |

## Sheet 9: Shocks (Weeks 18–19, Lecture 10 + Lecture 11)
Method summary: for Burgers' equation u_t + u u_x = 0, u = f(x − ut) implicitly. Shocks first occur at t* = −1/f′(τ) minimised over τ ({L10 p12}), at x* = f(τ*)t* + τ* ({L10 p13}). **Rankine–Hugoniot / discontinuous solutions are in Lecture 11, which isn't on NOW yet** ({L10 p19} says it's next).

| Q | What it asks | Method | Go to | Copy this example |
|---|---|---|---|---|
| 1(a) | Burgers with u(x,0) = sin x: implicit solution | Characteristics are straight lines, u = f(x − ut) | {L10 p2-8}, {L10 p14} | {L10 p16-18} (Ex 3.11) |
| 1(b) | First shock time and location; sketch projections | Minimise t* = −1/f′(τ); then x* | {L10 p9-13} | {L10 p16-18} |
| 1(c) | Sketch how the profile evolves | Steepening of the decreasing parts | {L10 p5}, {L10 p14-15} | — |
| 2 | Why no shocks for u(x,0) = x³? | f increasing everywhere, so no positive t* | {L10 p12} | — |
| 3 | Piecewise-linear data: how many breaks, which first? | t* for each decreasing segment; the smallest t* breaks first | {L10 p10-13} | {L10 p16-18} (linear data) |
| 4(a) | Shock times/locations for f₁ and f₂ | As Q3 | {L10 p10-13} | {L10 p16-18} |
| 4(b)–(c) | Discontinuous solutions (Rankine–Hugoniot); when do shocks collide? | Shock speed = average of the states either side | **Lecture 11** (not posted yet) | — |
| 5(a)–(b) | Characteristics, breaking time, implicit u before breaking | As Q1 | {L10 p6-14} | {L10 p16-18} |
| 5(c) | u after breaking via Rankine–Hugoniot | Discontinuous solution | **Lecture 11** (not posted yet) | — |

## Lecture page guide
- **L1 Introduction:** admin and assessment {L1 p2-7} · what is a PDE {L1 p9-10} · boundary/initial conditions, Dirichlet/Neumann {L1 p11} · common PDEs (heat, wave, Laplace) {L1 p12-16} · order, linearity, homogeneity {L1 p17-19} · elliptic/parabolic/hyperbolic classification {L1 p20-23}
- **L2 Basic methods:** recap {L2 p3-5} · verify {L2 p7-8} · ansatz {L2 p9-11} · direct integration {L2 p12-14} · substitution {L2 p15-19} · key points {L2 p20}
- **L3 Separation of variables:** linear PDEs {L3 p4} · heat equation setup {L3 p5-6} · T(t) {L3 p7} · three λ cases {L3 p8-10} · Dirichlet BCs, modes and superposition {L3 p11-12}
- **L4 Fourier series:** why needed / trig ICs {L4 p3-4} · Fourier series {L4 p5} · half-range extensions: even {L4 p8}, odd {L4 p9} · which to use {L4 p10} · warning {L4 p11} · Ex 2.1 {L4 p12-17}
- **L5 Laplace's equation:** equation {L5 p3} · splitting into sub-problems {L5 p4-6} · Ex 2.2 setup {L5 p7} · general solution {L5 p8} · Problem 1 {L5 p9-12} · Problem 3 (sine series of y) {L5 p13-18} · Problem 4 + final answer {L5 p19-20}
- **L6 Heat equation, harder:** non-zero BCs {L6 p3-5} · u = v + w {L6 p6-8} · Ex 2.3 {L6 p9-10} · time-dependent BCs {L6 p11-14} · Ex 2.4 {L6 p15-21}
- **L7 Characteristics intro:** Ex 3.1 {L7 p3-4} · transport equation (Ex 3.2) {L7 p5-7} · projections {L7 p9-10} · quasilinear characteristic equations {L7 p11-12} · Ex 3.3 {L7 p13} · Ex 3.4 {L7 p14-15} · domain of definition {L7 p16}
- **L8 Quasilinear:** recap {L8 p3-6} · Ex 3.5 {L8 p7} · Ex 3.6 {L8 p8-9} · Ex 3.7 (Cauchy data on a line) {L8 p10-12} · more variables, Ex 3.8 {L8 p13-14}
- **L9 Fully nonlinear:** derivation {L9 p4-7} · Charpit's equations {L9 p8} · initial conditions {L9 p9} · Ex 3.9 {L9 p10-12} · Ex 3.10 Eikonal {L9 p13-16}
- **L10 Burgers and shocks:** Burgers vs transport {L10 p2-4} · steepening {L10 p5} · projections {L10 p6-8} · shocks {L10 p9-11} · shock time {L10 p12} · shock location {L10 p13} · slope at breaking {L10 p14-15} · Ex 3.11 {L10 p16-18} (p17 handwritten)
