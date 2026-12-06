# Course plan: from first-year calculus to mathematical biology research

53 lessons in 11 chapters. Chapters 01–05 build the toolkit; chapters 06–11 apply it to
models, ending at research-level drug resistance, spatial PKPD and fractional models.

- **Implementation rules:** `LESSONS_GUIDE.md`. Every lesson file follows it exactly.
- **Detailed plans** (ready to implement, in the format of guide section 11):
  `01-foundations-of-calculus.md` (Lessons 03–05), `02-multivariable-calculus.md`
  (Lessons 06–10). Later chapters get a detailed plan file before they are written.
- **House defaults for every lesson:** motivation from mathematical biology; every
  formal statement in a numbered box with a one- or two-sentence intuition; proofs as
  `Sketch proof` dropdowns; 2–3 exercises at the end with `Show solution` dropdowns; at
  least one `Python:` dropdown where a numerical check or plot helps; a closing remark
  pointing to the next lesson that uses the idea.
- **Sources for scope only.** MA12002 (Chapters 01–04) and MA22035 (Chapters 06–08) set
  the scope and order of those chapters. All explanations, examples and exercises are
  written fresh; nothing is copied from those notes.

## Threads (models that recur, so later lessons can build on earlier examples)

| Thread | Lessons | How it grows |
| --- | --- | --- |
| Logistic growth | 02, 03, 05, 12, 14, 26, 31 | inflection point → linearisation near 0 → partial fractions → separable solution → Bernoulli solution → stability → ecology |
| First-order drug elimination | 12, 13, 19, 41, 44 | $$C' = -kC$$ → constant infusion → two-compartment linear system → PK models → resistance under decaying drug |
| Spherical geometry | 06, 09, 10, 21, 49 | spherical coordinates → volume integrals → Laplacian in spherical coordinates → radial diffusion → drug penetration into a spherical lesion |
| Diffusion | 10, 20–25, 35, 40, 49 | divergence and flux → diffusion/advection/reaction–diffusion PDEs → spatial ecology and epidemics → tissue penetration |
| Competition | 28, 33, 43, 45 | phase plane → Lotka–Volterra competition → sensitive vs resistant cells → adaptive therapy |
| Stability via eigenvalues | 18, 19, 26, 28, 36 | eigenvalues → linear systems → 1D stability → Jacobian → disease-free equilibrium and R0 |

## Chapter strings (copy exactly into front matter)

| Order | `chapter` |
| --- | --- |
| 1 | `"01. Foundations of Calculus"` |
| 2 | `"02. Multivariable Calculus"` |
| 3 | `"03. First-Order ODEs"` |
| 4 | `"04. Linear Equations and Linear Systems"` |
| 5 | `"05. Partial Differential Equations"` |
| 6 | `"06. Nonlinear Dynamics"` |
| 7 | `"07. Population Ecology"` |
| 8 | `"08. Epidemiology"` |
| 9 | `"09. Pharmacology and Drug Resistance"` |
| 10 | `"10. Stochastic, Spatial and Agent-Based Models"` |
| 11 | `"11. Fractional-Order Models"` |

---

## 01. Foundations of Calculus

| N | Title | Slug | Excerpt | Status |
| --- | --- | --- | --- | --- |
| 01 | The Derivative | `derivatives` | Definitions, geometric interpretation, and standard differentiation rules. | written |
| 02 | Higher-Order Derivatives | `higher-order-derivatives` | Second and higher derivatives, notation, and the Leibniz rule. | written |
| 03 | Taylor Series | `taylor-series` | Approximating functions by polynomials, the remainder term, and the standard series. | detailed plan |
| 04 | Integration and the Fundamental Theorem | `integration` | Riemann sums, definite and indefinite integrals, and the Fundamental Theorem of Calculus. | detailed plan |
| 05 | Techniques of Integration | `integration-techniques` | Substitution, integration by parts and partial fractions. | detailed plan |

## 02. Multivariable Calculus

| N | Title | Slug | Excerpt | Status |
| --- | --- | --- | --- | --- |
| 06 | Functions of Several Variables | `functions-of-several-variables` | Surfaces, level curves, and polar, cylindrical and spherical coordinates. | detailed plan |
| 07 | Partial Derivatives and the Chain Rule | `partial-derivatives` | Partial derivatives, mixed partials, the multivariable chain rule and the gradient. | detailed plan |
| 08 | Critical Points and the Hessian | `critical-points` | Finding and classifying maxima, minima and saddle points of functions of two variables. | detailed plan |
| 09 | Multiple Integrals and the Jacobian | `multiple-integrals` | Double and triple integrals, change of variables, and polar and spherical coordinates. | detailed plan |
| 10 | Vector Calculus Essentials | `vector-calculus` | Vector fields, divergence, the Laplacian and the divergence theorem. | detailed plan |

## 03. First-Order ODEs

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 11 | What Is a Differential Equation? | `differential-equations` | Order, linearity, initial value problems, slope fields and uniqueness of solutions. | Terminology; general vs particular solutions; slope fields (Python quiver plot of $$N' = rN(1-N/K)$$); Picard–Lindelöf stated, sketch proof idea; why trajectories cannot cross. |
| 12 | Separable Equations | `separable-equations` | Solving separable ODEs, with exponential growth, logistic growth and drug elimination. | Separation of variables with justification via chain rule; $$C' = -kC$$ and half-life; logistic solution via partial fractions (Lesson 05); implicit vs explicit solutions; lost solutions when dividing by zero. |
| 13 | Linear Equations and Integrating Factors | `integrating-factors` | First-order linear ODEs solved with an integrating factor. | Integrating factor derivation; one-compartment PK with constant infusion, steady state $$C_{ss} = R/(kV)$$; transient vs steady-state parts; Python comparison with `solve_ivp`. |
| 14 | Substitutions and Exact Equations | `substitutions-exact-equations` | Homogeneous and Bernoulli equations, and exact equations with potential functions. | $$y = ux$$ substitution; Bernoulli $$z = y^{1-n}$$, logistic as Bernoulli; exactness test via Clairaut (Theorem from Lesson 07); finding the potential. |
| 15 | Building Models: Book-Keeping and Scaling | `building-models` | Conservation of quantity, units, dimensional analysis and non-dimensionalisation. | Book-keeping principle (in − out + production − destruction); units and dimensional consistency; non-dimensionalising logistic and predator–prey models; counting dimensionless groups; re-dimensionalising for data. |

## 04. Linear Equations and Linear Systems

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 16 | Second-Order Linear ODEs | `second-order-linear-odes` | Constant-coefficient equations, the auxiliary equation and superposition. | Superposition; linear independence (Wronskian as remark); three cases of the auxiliary equation via Euler's formula; behaviour in each case. |
| 17 | Forcing and Resonance | `forcing-and-resonance` | Particular integrals by undetermined coefficients, pure and practical resonance. | CF + PI; sinusoidal, exponential, polynomial forcing; resonance rule ($$x$$-multiplied trial); amplitude–frequency curve; periodic forcing as a model of daily dosing. |
| 18 | Eigenvalues and Eigenvectors | `eigenvalues-eigenvectors` | Matrices as linear maps, the characteristic polynomial, eigenvalues and eigenvectors. | 2×2 matrices, determinant, trace; characteristic polynomial; real, repeated and complex eigenvalues; diagonalisation; Python `numpy.linalg.eig`. |
| 19 | Linear Systems and the Trace–Determinant Plane | `linear-systems` | Solving two-dimensional linear ODE systems and classifying their phase portraits. | $$\mathbf{x}' = A\mathbf{x}$$ solved by eigenvectors; nodes, saddles, foci, centres; trace–determinant plane; two-compartment PK model as worked example; equivalence with a second-order ODE. |

## 05. Partial Differential Equations

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 20 | Conservation Laws and an Introduction to PDEs | `conservation-laws` | Deriving PDEs from conservation, flux and Fick's law. | Book-keeping in a slab, then in a region via the divergence theorem (Lesson 10); flux; Fick's law; classification (order, linear, elliptic/parabolic/hyperbolic in a remark); boundary conditions (Dirichlet, Neumann, Robin) with biological meaning. |
| 21 | The Diffusion Equation | `diffusion-equation` | Separation of variables, Fourier series and steady states for the heat/diffusion equation. | $$u_t = D u_{xx}$$ on an interval; separation of variables; Fourier sine series; decay of modes and the diffusion timescale $$L^2/D$$; steady states, including radial steady states in a sphere (links to Lesson 49). |
| 22 | Diffusion as a Random Walk | `random-walks-diffusion` | The fundamental solution, mean squared displacement, and diffusion as the limit of a random walk. | Gaussian fundamental solution; $$\langle x^2 \rangle = 2Dt$$; derivation of the diffusion equation from a lattice random walk; Python random-walk simulation against the Gaussian. |
| 23 | Advection and Advection–Diffusion | `advection-diffusion` | Transport by flow, the method of characteristics, and the Péclet number. | $$u_t + v u_x = 0$$ via characteristics; advection–diffusion; Péclet number from non-dimensionalisation; blood flow and drug transport as motivation. |
| 24 | Reaction–Diffusion Equations | `reaction-diffusion` | Adding growth and decay to diffusion: Fisher–KPP and travelling waves. | Linear reaction–diffusion (decay + diffusion: penetration length $$\sqrt{D/k}$$); Fisher–KPP; travelling-wave ansatz; minimum wave speed $$2\sqrt{rD}$$ (sketch); how ODE models from Chapters 06–09 become spatial. |
| 25 | Numerical Methods for PDEs | `numerical-pdes` | Finite differences, the method of lines and stability of explicit schemes. | Finite-difference Laplacian (from Taylor series, Lesson 03); explicit Euler scheme and the stability condition $$D\Delta t/\Delta x^2 \le 1/2$$; method of lines with `solve_ivp`; Python Fisher-wave simulation. |

## 06. Nonlinear Dynamics

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 26 | Equilibria and Stability | `equilibria-stability` | Steady states, phase lines and linear stability of one-dimensional ODEs. | Equilibria; phase-line analysis; linearisation via Taylor (Lesson 03); hyperbolic vs non-hyperbolic; logistic and Allee examples. |
| 27 | Bifurcations | `bifurcations` | Saddle-node, transcritical and pitchfork bifurcations, bifurcation diagrams and hysteresis. | Normal forms; bifurcation diagrams; hysteresis loop; cusp in a two-parameter remark; SIS model as transcritical example. |
| 28 | Nonlinear Systems in the Plane | `nonlinear-systems` | Nullclines, the Jacobian and classifying steady states of two-dimensional systems. | Nullclines and direction field; Jacobian; Hartman–Grobman (stated); Routh–Hurwitz for 2×2; Kolmogorov form. |
| 29 | Global Stability and Lyapunov Functions | `lyapunov-functions` | Positive definite functions and Lyapunov's direct method. | Local vs global stability; Lyapunov theorem with sketch proof; the $$x - x^* - x^*\ln(x/x^*)$$ function; worked competition example. |
| 30 | Limit Cycles and the Hopf Bifurcation | `limit-cycles` | Periodic orbits, the Hopf bifurcation, Poincaré–Bendixson and Dulac's criterion. | Limit cycles vs centres; Hopf theorem (super/subcritical); Poincaré–Bendixson; Dulac/Bendixson criteria; structural instability. |

## 07. Population Ecology

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 31 | Single-Species Population Models | `single-species-models` | Malthusian growth, logistic growth and Allee effects. | Per-capita growth; R0 in demography; compensation, depensation, critical depensation. |
| 32 | Harvesting and Hysteresis | `harvesting` | Constant-effort and constant-yield harvesting, maximum sustainable yield and the spruce budworm. | Yield–effort curve; saddle-node collapse; spruce budworm hysteresis and control. |
| 33 | Competition Between Species | `competition` | Lotka–Volterra competition, competitive exclusion and coexistence. | Four cases; phase planes; global stability via Lesson 29; template for Lesson 43. |
| 34 | Predator–Prey Models | `predator-prey` | Functional responses, the Rosenzweig–MacArthur model and the paradox of enrichment. | Holling types I–III; Hopf bifurcation as $$K$$ increases; paradox of enrichment. |
| 35 | Spatial Ecology | `spatial-ecology` | Invasion waves and Turing pattern formation in reaction–diffusion models. | Fisher waves for invading species; Turing instability conditions (sketch); Python pattern simulation. |

## 08. Epidemiology

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 36 | SI and SIS Models | `si-sis-models` | Compartmental models, transmission terms, and the basic reproduction number. | Density vs frequency dependence; R0; threshold theorem; SIS as logistic. |
| 37 | The SIR Model | `sir-model` | Epidemic dynamics, the population threshold and the final size equation. | Phase plane; peak prevalence; final-size relation $$1 - w_\infty = e^{-R_0 w_\infty}$$. |
| 38 | Endemic Disease | `endemic-disease` | SIR with births and deaths, the endemic equilibrium and damped oscillations. | Endemic equilibrium; stable focus; disease-induced mortality. |
| 39 | Vaccination and Herd Immunity | `vaccination` | One-off and newborn vaccination, the effective reproduction number and herd immunity. | $$R_e = (1-p)R_0$$; critical coverage $$1 - 1/R_0$$; next-generation matrix in a remark. |
| 40 | Spatial Epidemics | `spatial-epidemics` | Travelling waves of infection in a reaction–diffusion SIR model. | Spatial SIR; wave speed from linearisation; link to Lesson 24. |

## 09. Pharmacology and Drug Resistance

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 41 | Pharmacokinetic Models | `pharmacokinetics` | One- and two-compartment models, dosing regimens and accumulation. | Bolus, infusion, oral absorption (Bateman function); repeated dosing via superposition; AUC (Lesson 04). |
| 42 | Pharmacodynamics | `pharmacodynamics` | Emax and Hill models, the MIC, and bacteriostatic versus bactericidal action. | Hill function; MIC and mutant selection window; kill-rate models; time-kill curves. |
| 43 | Sensitive and Resistant Populations | `sensitive-resistant-competition` | A competition model of drug-sensitive and drug-resistant cells under treatment. | LV competition with drug-induced death of sensitive cells; steady states vs dose; competitive release. |
| 44 | Drug-Dependent Resistance Formation | `drug-dependent-resistance` | Resistance that arises at a drug-dependent rate, coupled to decaying drug concentration. | Resistance formation function $$\lambda(D)$$; non-autonomous system with $$D(t)$$ from PK; long-time behaviour; numerical exploration. |
| 45 | Adaptive Therapy | `adaptive-therapy` | Treatment schedules that exploit competition to delay resistance. | Maximum tolerated dose vs adaptive on/off schedules; time to progression; Python comparison. |
| 46 | Sensitivity Analysis | `sensitivity-analysis` | Local and global sensitivity of model outputs to parameters. | Local derivatives; Morris screening; LHS + PRCC; Sobol indices; Python with a small model. |

## 10. Stochastic, Spatial and Agent-Based Models

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 47 | Probability for Modellers | `probability-for-modellers` | Random variables, the exponential and Poisson distributions, and generating functions. | Discrete/continuous random variables; exponential waiting times; Poisson process; expectation and variance; probability generating functions. |
| 48 | Stochastic Population Models | `stochastic-population-models` | Birth–death processes, the master equation, the Gillespie algorithm and extinction. | Master equation; mean dynamics recover the ODE; Gillespie SSA in Python; extinction probability $$(d/b)^{n_0}$$ via branching process. |
| 49 | Drug Penetration into Tissue | `drug-penetration` | Spatial pharmacokinetics: diffusion with uptake into a spherical lesion and sub-inhibitory regions. | Steady radial diffusion with linear uptake in a sphere; $$\sinh$$ solution; penetration depth; volume fraction below the MIC (Lesson 09 integrals); time-dependent case numerically. |
| 50 | Agent-Based and Hybrid Models | `agent-based-models` | Individual-based models, their links to ODEs and PDEs, and hybrid PDE–agent models. | Rules on a lattice; mean-field limit; coupling agents to a diffusing drug field; strengths and costs; Python toy model. |

## 11. Fractional-Order Models

| N | Title | Slug | Excerpt | Key content |
| --- | --- | --- | --- | --- |
| 51 | Fractional Calculus | `fractional-calculus` | Fractional integrals, the Riemann–Liouville and Caputo derivatives, and the Mittag-Leffler function. | Cauchy repeated integration → fractional integral; Gamma function; Caputo derivative; Mittag-Leffler as the fractional exponential. |
| 52 | Fractional Differential Equations | `fractional-odes` | Solving and analysing fractional ODEs: stability and numerical schemes. | Fractional relaxation $$D^\alpha C = -kC$$; Matignon's stability condition; Grünwald–Letnikov scheme in Python; memory. |
| 53 | Fractional Models in Biology | `fractional-models-biology` | Fractional pharmacokinetics and anomalous diffusion. | Power-law drug washout; subdiffusion and the fractional diffusion equation; when fractional models are and are not justified. |
