# Dissertation plan: Nottingham's transport as a complex network

*Drafted 23 Nov 2026. It's based on the MATH30324 project brief ("Final-year Project Information 2026-27"), the 2025/26 project options list and your course materials. Every data link below was checked on 23 Nov 2026.*

---

## 1. The recommendation in one paragraph

Study **Nottingham's public transport network** as a complex network: the Nottingham City Transport (NCT) bus network, with the NET tram as a second layer. Ask three things: **what its structure is, which stops and corridors it depends on, and how resilient it is to failures and closures.** The data are open (NCT publishes its GTFS timetables with no login). Nottingham is a genuine gap: the main GB study of transport networks (de Regt et al. 2019) covered London, Manchester, the West Midlands and Bristol, but not Nottingham. The maths (walks, matrix functions, spectra, random graphs, percolation) connects directly to Linear Systems, Stochastic Processes and PDEs, which helps because **mathematical content is 60 of the 70 dissertation marks.** If you'd rather work with real passenger-flow data, the London rail option (C) is the strongest alternative.

---

## 2. What the NTU brief fixes

| Item | Detail |
|---|---|
| Oral presentation | **Week 20: 7–11 Dec 2026.** 10 min + 5 min questions. Cover the topic, research questions, aims, the investigations so far, results and future work. Marked by two staff, one of them your supervisor. |
| Poster | A1 portrait (PowerPoint or LaTeX template on NOW). Submit by **14:30 Fri 5 Mar 2027**; Degree Showcase Wed 10 Mar. |
| Dissertation | **14:30 Wed 14 Apr 2027.** Worth 70% of the module: **60% for mathematical content, 10% for report quality.** |
| Portfolio | 14:30 Tue 20 Apr 2027. |
| Length and shape | No formal limit, but "a good report will typically be around **40–50 pages** long (excluding appendices)". Structure: introductory chapter, then **about 3 chapters of mathematical work**, then a **short conclusions chapter (typically 3–6 pages)**, references, appendices and a one-page abstract. LaTeX template on NOW (already saved under `MATH30324…/03 Assessment/03 Assessment 3 Dissertation/01 LaTeX Template`). |
| Before you start | Ethical approval form (NOW → Ethical Approval) and the NTU plagiarism assessment (≥ 80%). The Dropboxes stay locked until you pass it. |

### Suggested page budget
This adjusts your split to the brief. The brief expects conclusions of 3–6 pages, so the extra pages from your proposed 10-page conclusion are better spent on maths and results.

| Chapter | Pages | Notes |
|---|---|---|
| Abstract | 1 | |
| 1. Introduction | 3–4 | Motivation (Nottingham, why networks), research questions, chapter map |
| 2. Literature review | 8–10 | See §7 |
| 3. Mathematical background | 10–12 | See §8. This is where most marks are |
| 4. Data and methods | 5–7 | Data pipeline, network representations, algorithms, null models |
| 5. Results and discussion | 15–18 | See §9 |
| 6. Conclusions | 4–6 | See §10 |
| References + appendices | — | Code, extra tables, sensitivity checks |
| **Total** | **~50–55** | + appendices |

---

## 3. What your two links actually contain

- **networkrepository.com/bn.php** is the *Brain Networks* collection (connectomes, cat/fly/human), with no transport data. That matches 2025/26 project option **JC4 "Complex brain networks" (Dr Jonathan Crofts)**. If that's your project, agree the switch to transport with him; there's a suggested pitch in §12. Network Repository's road collection does have `road-great-britain-osm`, but it's the whole GB road graph from OpenStreetMap (about 8M nodes) with no names, so it's impractical to cut out Nottingham. `road-euroroad` (about 1.2K nodes) is the European E-road network.
- **SNAP** only has road networks for California, Pennsylvania and Texas, and nothing UK-based. Its most useful sets for you are the Amazon co-purchasing networks (Option D).

---

## 4. Data sources (all checked 23 Nov 2026)

| Source | What's in it | Access | Use |
|---|---|---|---|
| **NCT GTFS** ([direct link](https://data.discoverpassenger.com/operator/nctx/dataset/current/download/gtfs), listed on MobilityDatabase as mdb-1946) | 96 NCT bus routes, all stops with coordinates, every trip and stop time. 3.6 MB ZIP, last updated Sep 2026 | **Open, no login** | Core of Option A |
| **Bus Open Data Service (BODS)** ([downloads](https://data.bus-data.dft.gov.uk/downloads/)) | Timetables for every bus operator in England (trentbarton, CT4N, Arriva…) in GTFS/TransXChange; also live bus locations (SIRI-VM / GTFS-RT) | Free account. **You create it and sign in yourself** | Adds the other operators; live data for future work |
| **NET tram** | 2 lines, about 32 km. No GTFS feed found, only timetable PDFs | Build by hand from the stop list + PDFs, or from OpenStreetMap | Second layer (bus + tram multiplex) |
| **DfT road traffic statistics: Nottingham** ([E06000018](https://roadtraffic.dft.gov.uk/local-authorities/E06000018)) | **199 count points**, annual average daily flow (AADF) 1993–2025 by vehicle type, including *buses & coaches* and cycles; lat/long; CSV | Open, no login | Option B; validation in Option A |
| **OpenStreetMap via OSMnx** (Python) | Nottingham drivable/walkable street graph with road class, lanes and speeds | Open (ODbL) | Option B |
| **TfL open data** ([crowding.data.tfl.gov.uk](https://crowding.data.tfl.gov.uk/)) | **NUMBAT 2016–2025**: workbooks by day type (Mon, Tue–Thu, Fri, Sat, Sun) and an *OD Data* folder (see `Intro_to_NUMBAT.pdf`); Annual Station Counts; Network Demand; RODS | Open, no login | Option C (real passenger flows) |
| **London multiplex** (De Domenico et al. 2014; [Netzschleuder](https://networks.skewed.de/net/london_transport)) | 369 stations, 441 edges, 3 layers (Tube, Overground, DLR), 2013. Edge weight = number of lines serving that link | Open | Option C |
| **GB multilayer temporal network** (Gallotti & Barthelemy 2015; [Dryad](https://datadryad.org/resource/doi:10.5061/dryad.pc8m3)) | All GB public transport for one week in Oct 2010: about 270K nodes, 6 layers, about 320 MB | Open | Cross-city comparison (data are old) |
| **UBDC BODS GTFS archive** ([record](https://researchdata.gla.ac.uk/2210/)) | Snapshots of all GB GTFS 2021–2023, twice weekly from Feb 2023 | Through UBDC; the files aren't on the Glasgow page itself | Network change over time (optional) |

---

## 5. Four project designs

### A. Nottingham bus + tram network: structure, centrality and resilience ⭐ recommended
- **Question:** what kind of network is Nottingham's public transport, which stops and corridors does it hinge on, and how much damage do failures or closures do?
- **Data:** NCT GTFS (open), plus the NET tram layer; optionally other operators via BODS. Data are ready on day 1.
- **Why it's good:** local, novel (Nottingham isn't in de Regt et al. 2019), quick to start for the December talk, and full of maths. It mirrors Dr Crofts' JC4 brief (comparing topologies, multiplex networks) with a different application.
- **Risk:** no public passenger-count data for NCT. You analyse the *supply* (timetabled network, weighted by frequency), not observed demand. Be upfront about this, and partly validate it with DfT bus counts (§9, A10).

### B. Nottingham roads: does network structure predict traffic, and how fragile are the Trent crossings?
- **Question:** do betweenness and other centralities of Nottingham's street network predict the traffic measured at DfT count points? How much does the network rely on its few road crossings of the River Trent (e.g. Trent Bridge, Clifton Bridge, Lady Bay Bridge)?
- **Data:** OSMnx road graph + DfT AADF (199 count points, 1993–2025).
- **Maths:** shortest paths and betweenness; regression and rank correlation; **max-flow min-cut** (Ford–Fulkerson, LP duality, Menger's theorem) for river-crossing capacity; percolation.
- **Why it's good:** genuinely about "traffic" and tests a clear hypothesis against real measurements. The literature is split (Gao et al. 2013 found raw betweenness predicts flow poorly). Can be a chapter of A or a project on its own.

### C. London rail before and after the Elizabeth line, with real passenger flows
- **Question:** did the Elizabeth line (opened May 2022) make London's rail network more efficient and more robust? Does topological betweenness predict the link loads passengers actually create?
- **Data:** London multiplex topology (2013) updated with the Elizabeth line; **NUMBAT link loads and OD data 2016–2025** (open). Compare 2019 with 2023/24.
- **Maths:** all of A, plus gravity and radiation models for OD flows (Simini et al. 2012) and flow-weighted centrality.
- **Why it's good:** real flows allow proper validation. **Risk:** London is heavily studied (Chopra et al. 2016; De Domenico et al. 2014; Roth et al. 2011), so your originality has to come from the Elizabeth line before/after angle.

### D. Wildcard linked to your HPE work: "attach" networks and link prediction
- **Question:** in a customer–product purchase network, which products "attach" to which, and how well can network link-prediction methods predict the next purchase? This is the mathematics behind your Attach Wizard.
- **Data (public, since HPE data is confidential and off-limits):** **UCI Online Retail II** (a UK online retailer's transactions, Dec 2009 – Dec 2011, which form a customer–product bipartite network) or **SNAP Amazon co-purchasing** (four snapshots, Mar–Jun 2003, ideal for predicting edges forward in time).
- **Maths:** bipartite projections; similarity indices (common neighbours, Adamic–Adar, resource allocation); **Katz index via the resolvent (I − αA)⁻¹** and **communicability e^A** (both straight out of Linear Systems); spectral methods; evaluation by AUC and precision@k on a time-split.
- **Why:** a strong story for technology-consulting interviews. **Downsides:** not about traffic or Nottingham, and the brain-network brief maps less naturally onto it. Only pick it if it genuinely excites you more than transport.

> **Also good for your job hunt:** Option A or B shows geospatial data engineering, network analytics and what-if scenario modelling. That's exactly the "infrastructure resilience" story that consulting, NATS-style analytics and energy and network firms (Centrica, Rystad) like to hear.

---

## 6. Research questions for Option A

1. **Structure.** Is the Nottingham bus/tram network small-world? How do its degree distribution, clustering, path lengths, efficiency and assortativity compare with null models (Erdős–Rényi, configuration model, random geometric graphs) and with other cities in the literature?
2. **Centrality.** Which stops and links are most central under different definitions (degree/strength, closeness, betweenness, eigenvector/Katz, communicability)? Do the measures agree, and how does weighting by service frequency or travel time change the picture? How strongly is the network centred on the city centre?
3. **Communities.** Does the network split into communities that match how NCT brands its routes (colour-coded corridors; check `route_color` in `routes.txt`) or the city's geography (wards)?
4. **Resilience.** How quickly does the network fragment under random failures and targeted attacks? Does percolation theory for the configuration model predict the simulated breakdown, and where and why does it fail? What do realistic closures do, such as the city centre, a river crossing or the tram?
5. **Layers and time** *(stretch)*. How much redundancy does the tram add to the bus network? How does the network, and its fragility, change between the weekday peak, evenings and Sundays?

---

## 7. Literature review (8–10 pages): structure and reading list

Suggested sections, with what to cite in each. Full references are in §13.

1. **Complex networks: the ideas** (~1.5 pp): small worlds (Watts & Strogatz 1998), scale-free networks (Barabási & Albert 1999), the big reviews (Albert & Barabási 2002; Newman 2003), textbooks (Newman 2018; Barabási 2016; Estrada 2011).
2. **Spatial and street networks** (~1.5 pp): Barthelemy 2011 (the key review); primal vs dual street graphs (Porta, Crucitti & Latora 2006; Crucitti, Latora & Porta 2006); planar street patterns (Cardillo et al. 2006); London's street network (Masucci et al. 2009); OSMnx (Boeing 2017); betweenness invariants across 97 cities (Kirkley et al. 2018).
3. **Public transport as networks** (~2.5 pp): the Boston subway as a small world (Latora & Marchiori 2002); Indian railways (Sen et al. 2003); 22 Polish cities (Sienkiewicz & Hołyst 2005); L-space vs P-space representations (Kurant & Thiran 2006; von Ferber et al. 2009); metro complexity and robustness (Derrible & Kennedy 2010, 2011); world subway structure (Roth et al. 2012); **GB networks (de Regt et al. 2019), which don't include Nottingham**; datasets (Gallotti & Barthelemy 2015; Kujala et al. 2018).
4. **Centrality and real flows** (~1.5 pp): betweenness (Freeman 1977; Brandes 2001); space syntax and "natural movement" (Hillier et al. 1993); a minority of streets carry most traffic (Jiang 2009); **betweenness is a poor predictor on its own (Gao et al. 2013)**; Oyster-card flows (Roth et al. 2011); London flows and resilience (Chopra et al. 2016).
5. **Robustness and resilience** (~2 pp): error and attack tolerance (Albert, Jeong & Barabási 2000); percolation theory (Callaway et al. 2000; Cohen et al. 2000, 2001); attack strategies (Holme et al. 2002); cascades (Motter & Lai 2002; Crucitti, Latora & Marchiori 2004); robustness index R (Schneider et al. 2011); transport-specific reviews (Mattsson & Jenelius 2015; Cats & Jenelius 2014); traffic percolation (Li et al. 2015).
6. **Multilayer transport** (~1 p): frameworks (Kivelä et al. 2014; Boccaletti et al. 2014); the London multiplex (De Domenico et al. 2014).
7. **Gap and positioning** (~0.5 p): no published network analysis of Nottingham; you combine frequency weighting, bus + tram layers, theory-vs-simulation robustness and a test of communities against how the operator organises its routes.

*Reading order to start with:* Barthelemy 2011 §1–4 → von Ferber et al. 2009 → de Regt et al. 2019 → Chopra et al. 2016 → Albert, Jeong & Barabási 2000.

---

## 8. Mathematical background (10–12 pages): a menu

**Backbone idea:** organise the chapter around *walks, diffusion and spectra on graphs*. That lets you reuse your third-year modules:

- **Linear Systems:** matrix exponentials and powers drive Katz centrality and communicability.
- **Stochastic Processes:** Markov chains and stationary distributions drive random walks and PageRank.
- **PDEs:** the heat equation and eigenfunction expansions have a graph version, u′ = −Lu.

Pick about 6 sections, and include 3–4 short proofs; proofs are where maths marks come from.

1. **Graphs and matrices.** Adjacency, weighted and directed graphs, degree and strength. The L-space, P-space and C-space representations of a transport network. The supra-adjacency matrix for multilayer networks.
2. **Walks and matrix functions.** *Prove* that (A^k)_ij counts walks of length k. **Katz centrality:** Σ αᵏAᵏ = (I − αA)⁻¹ − I, which converges iff α < 1/ρ(A) (*prove* using the spectral radius). **Communicability:** G = e^A = Σ Aᵏ/k!; for symmetric A, G_pq = Σⱼ φⱼ(p)φⱼ(q)e^{λⱼ}. Subgraph centrality G_pp. The weighted version exp(D^{-1/2} W D^{-1/2}) (Crofts & Higham 2009) suits frequency-weighted transport networks.
3. **Centrality.** Degree, closeness and harmonic centrality, betweenness (with Brandes' O(nm) algorithm). Eigenvector centrality via **Perron–Frobenius** (state it; prove positivity for irreducible A). **PageRank** as the stationary distribution of a regular Markov chain, which ties back to your Markov chain sheets, plus power-iteration convergence.
4. **Shortest paths and efficiency.** Dijkstra's algorithm (*prove* correctness). Global and local efficiency (Latora & Marchiori 2001), which still works on disconnected graphs, so it suits failure studies.
5. **Random graphs as null models.** Erdős–Rényi: Poisson degrees, clustering p, giant component at ⟨k⟩ = 1. The configuration model and the **Molloy–Reed criterion** ⟨k²⟩ − 2⟨k⟩ > 0 via generating functions (Newman, Strogatz & Watts 2001). Degree-preserving rewiring (Maslov & Sneppen 2002). Small-worldness σ = (C/C_r)/(L/L_r) (Humphries & Gurney 2008). Random geometric graphs as a spatial null.
6. **Percolation and robustness.** Random removal destroys the giant component at f_c = 1 − 1/(κ − 1), κ = ⟨k²⟩/⟨k⟩ (Cohen et al. 2000). *Derive* this, and check that ER gives f_c = 1 − 1/⟨k⟩. Targeted attacks (Cohen et al. 2001). Robustness index R (Schneider et al. 2011).
7. **Spectral graph theory and diffusion.** Laplacian L = D − A: *prove* xᵀLx = Σ_{(i,j)}(xᵢ − xⱼ)² ≥ 0 and that the multiplicity of eigenvalue 0 equals the number of components. Fiedler value λ₂ (algebraic connectivity) as a robustness measure; state Cheeger's inequality. Effective graph resistance. Heat flow u(t) = e^{−tL}u(0) = Σ e^{−μᵢt}(vᵢᵀu₀)vᵢ is the exact analogue of your PDE Fourier-series solutions.
8. **Communities.** Modularity Q = (1/2m)Σᵢⱼ(Aᵢⱼ − kᵢkⱼ/2m)δ(cᵢ,cⱼ), derived from the configuration null model. Spectral (leading-eigenvector) method (Newman 2006). Louvain and Leiden. The resolution limit (Fortunato & Barthelemy 2007). Comparing partitions with NMI and ARI.
9. **Statistics you'll use.** Power-law vs exponential vs lognormal fits by maximum likelihood, KS distance and likelihood-ratio tests (Clauset, Shalizi & Newman 2009). Spearman and Kendall rank correlation. Bootstrap and permutation tests.

*If you choose Option B, swap 7 or 8 for* **max-flow min-cut** (Ford & Fulkerson 1956; LP duality; Menger's theorem).

---

## 9. Methods and analyses (data, methods and results: ~20 pages)

**Pipeline:** GTFS (`stops`, `routes`, `trips`, `stop_times`) → merge stops on opposite sides of the road (use NaPTAN stop areas or a radius; **check sensitivity at 0, 50, 100 and 200 m**) → build:
- **L-space:** stops linked if consecutive on a route. Weights: trips per hour in the AM peak, or scheduled minutes.
- **P-space:** stops linked if any route serves both.
- **C-space:** routes linked if they share a stop.
- **Tram layer**, plus interlayer transfer links.

Python stack: `networkx`/`igraph`, `gtfs-kit` or `partridge`, `geopandas`, `osmnx`, `scipy`, `powerlaw`, `leidenalg`.

**Analysis menu:** do the core five (★), then add optional ones as time allows.

| # | Analysis | What you produce | Test / comparison |
|---|---|---|---|
| ★ A1 | **Build and describe** the L, P and C networks | Map of the network; table of N, E, ⟨k⟩, density, diameter, L, C, global efficiency, assortativity | — |
| ★ A2 | **Structure vs null models** | Same table for ER, configuration (rewired) and random geometric ensembles; small-worldness σ | z-scores over 500–1,000 null samples; place Nottingham against published cities (von Ferber et al. 2009; de Regt et al. 2019) |
| ★ A3 | **Degree/strength distributions** (L vs P space) | Log-log and lin-log plots | MLE fits; likelihood-ratio test power law vs exponential vs lognormal (Clauset et al.) |
| ★ A4 | **Centrality** | Maps coloured by each centrality; top-10 stops; rank-correlation heatmap; betweenness vs distance from Old Market Square | Spearman/Kendall; Gini coefficient of betweenness; weighted vs unweighted; communicability vs shortest-path betweenness (which "hidden" hubs appear?) |
| ★ A6 | **Robustness to attacks** | Curves of giant-component size S and efficiency E vs fraction removed: random (≥ 500 runs), degree, betweenness (static and recalculated), communicability | Robustness index R; **compare the random-failure curve with the configuration-model prediction f_c from your own degree sequence** and explain the gap (spatial constraints, low degrees) |
| A5 | **Communities** | Community map (Leiden + spectral/Fiedler bisection); resolution sweep | NMI/ARI against NCT route colours and against wards |
| A7 | **Closure scenarios** | Bar charts of efficiency and connectivity loss | City-centre closure (stops within 200/400/800 m of Old Market Square); buses across the Trent removed; tram layer removed (how much load moves onto buses: change in betweenness) |
| A8 | **Spectral robustness** | λ₂ and effective resistance tracked during removal | Which spectral measure best tracks the simulated efficiency loss? |
| A9 | **Time of day / week** | Small multiples of AM peak, inter-peak, evening and Sunday networks | Is the Sunday-evening network markedly more fragile? |
| A10 | **Validation with traffic counts** | Scheduled buses per road link vs DfT *buses & coaches* AADF at nearby count points | Spearman correlation: a sanity check of using GTFS as a stand-in for real bus traffic |
| A11 | **Network design** *(stretch)* | Greedy edge addition maximising efficiency or λ₂ | Which single new link would most improve resilience? |

Five core analyses plus two or three optional ones comfortably fills 15–18 pages of results with figures.

---

## 10. Ideas for the conclusions (4–6 pages)

- **Answer each research question in one sentence with a number**, for example "removing the 2% highest-betweenness stops halves global efficiency, whereas random failures need about X%".
- **What it means for Nottingham:** the stops and corridors that the network hinges on; how dependent it is on the city centre; how much redundancy the tram adds; its weakest times (e.g. Sunday evenings); the role of the river crossings.
- **Method lessons:** L-space vs P-space can change the conclusions; weighting matters; theory (configuration-model percolation) vs reality (spatial networks), and why they differ; which centrality is most informative.
- **Limitations:** timetables ≠ ridership (no NCT passenger-count data); one operator unless you add BODS; choice of stop-merging radius; a static snapshot; no capacity, so no congestion cascades.
- **Future work:** BODS live bus locations to weight links by real delays and reliability; passenger flows (smartcard data, if NCT would share it); capacity-based cascade models (Motter & Lai 2002); time-respecting paths in temporal networks; a full multimodal model with rail and roads (Option B); optimal design of new links.

---

## 11. Timeline (today is Mon 23 Nov 2026)

| When | Goal |
|---|---|
| **by Fri 27 Nov** | Agree the topic with your supervisor; complete the ethics form if you haven't; set up Python; download the NCT GTFS; build the L-space graph |
| **by Fri 4 Dec** | First results for the talk: network map coloured by betweenness, stats table vs ER null, degree distribution, random-vs-targeted attack curve. Draft slides |
| **7–11 Dec** | **Oral presentation** (title → motivation → research questions → data and method → first results → plan) |
| Dec–early Jan | Read for and draft the literature review; draft maths sections 1–5 |
| January | A2–A4 properly (null models, P-space, weighting); add the tram layer; finish the maths background |
| February | A6–A7 robustness and scenarios (+ A5/A9 if on track) |
| **by Fri 5 Mar** | **Poster** (showcase Wed 10 Mar) |
| March | Write the data/methods and results chapters; run the TurnItIn test about two weeks before submission (around 31 Mar) |
| Early April | Conclusions, abstract, polishing, appendix code |
| **Wed 14 Apr, 14:30** | **Submit the dissertation** (portfolio Tue 20 Apr) |

---

## 12. Practicalities

- **Software:** Python isn't installed on your laptop yet. Use Jupyter notebooks in a Git repository, and put the key code in an appendix. MATLAB works too, but Python is far stronger for GTFS and geospatial work, and better for your CV.
- **Ethics:** open, aggregated data with no human participants, so it's minimal risk. Still submit the form, since it's required.
- **Licences and attribution:** DfT and BODS data are under the Open Government Licence v3.0. OpenStreetMap is ODbL ("© OpenStreetMap contributors"). TfL data come under TfL's transport data terms ("Powered by TfL Open Data"). Check NCT's open-data terms on its feed page. Cite the paper behind any research dataset (Dryad, Netzschleuder).
- **Pitch to your supervisor** (if you're on JC4 "Complex brain networks" with Dr Crofts): *"Same toolkit, different system. I'd still compare network topologies (across cities and transport modes instead of species), use multiplex models (bus and tram layers instead of anatomical and functional), and I'd like to apply communicability measures, including the weighted version from your 2009 paper with Higham, to transport."* Ask whether he's happy with the change, whether there are methods he'd like to see, and agree meeting times.

---

## 13. References

Entries marked ✔ were checked online on 23 Nov 2026. The rest are standard references written from memory, so **pull exact BibTeX from Google Scholar or the DOI before citing.**

**Foundations and textbooks**
- Watts, D.J. & Strogatz, S.H. (1998) Collective dynamics of 'small-world' networks. *Nature* 393, 440–442.
- Barabási, A.-L. & Albert, R. (1999) Emergence of scaling in random networks. *Science* 286, 509–512.
- Albert, R. & Barabási, A.-L. (2002) Statistical mechanics of complex networks. *Rev. Mod. Phys.* 74, 47–97.
- Newman, M.E.J. (2003) The structure and function of complex networks. *SIAM Review* 45, 167–256.
- Newman, M.E.J. (2018) *Networks*, 2nd edn. Oxford University Press.
- Barabási, A.-L. (2016) *Network Science*. Cambridge University Press (free online).
- Estrada, E. (2011) *The Structure of Complex Networks*. Oxford University Press.

**Spatial and street networks**
- Barthelemy, M. (2011) Spatial networks. *Physics Reports* 499, 1–101.
- Porta, S., Crucitti, P. & Latora, V. (2006) The network analysis of urban streets: a primal approach. *Environment and Planning B* 33, 705–725.
- Crucitti, P., Latora, V. & Porta, S. (2006) Centrality measures in spatial networks of urban streets. *Phys. Rev. E* 73, 036125.
- Cardillo, A., Scellato, S., Latora, V. & Porta, S. (2006) Structural properties of planar graphs of urban street patterns. *Phys. Rev. E* 73, 066107.
- Masucci, A.P., Smith, D., Crooks, A. & Batty, M. (2009) Random planar graphs and the London street network. *Eur. Phys. J. B* 71, 259–271.
- Boeing, G. (2017) OSMnx: new methods for acquiring, constructing, analyzing, and visualizing complex street networks. *Computers, Environment and Urban Systems* 65, 126–139.
- ✔ Kirkley, A., Barbosa, H., Barthelemy, M. & Ghoshal, G. (2018) From the betweenness centrality in street networks to structural invariants in random planar graphs. *Nature Communications* 9, 2501. doi:10.1038/s41467-018-04978-z

**Public transport networks**
- Latora, V. & Marchiori, M. (2001) Efficient behavior of small-world networks. *Phys. Rev. Lett.* 87, 198701.
- Latora, V. & Marchiori, M. (2002) Is the Boston subway a small-world network? *Physica A* 314, 109–113.
- Sen, P. et al. (2003) Small-world properties of the Indian railway network. *Phys. Rev. E* 67, 036106.
- Sienkiewicz, J. & Hołyst, J.A. (2005) Statistical analysis of 22 public transport networks in Poland. *Phys. Rev. E* 72, 046127.
- Kurant, M. & Thiran, P. (2006) Extraction and analysis of traffic and topologies of transportation networks. *Phys. Rev. E* 74, 036114.
- von Ferber, C., Holovatch, T., Holovatch, Yu. & Palchykov, V. (2009) Public transport networks: empirical analysis and modeling. *Eur. Phys. J. B* 68, 261–275.
- Derrible, S. & Kennedy, C. (2010) The complexity and robustness of metro networks. *Physica A* 389, 3678–3691.
- Derrible, S. & Kennedy, C. (2011) Applications of graph theory and network science to transit network design. *Transport Reviews* 31, 495–519.
- Roth, C., Kang, S.M., Batty, M. & Barthelemy, M. (2012) A long-time limit for world subway networks. *J. R. Soc. Interface* 9, 2540–2550.
- ✔ de Regt, R., von Ferber, C., Holovatch, Yu. & Lebovka, M. (2019) Public transportation in Great Britain viewed as a complex network. *Transportmetrica A* 15, 722–748. doi:10.1080/23249935.2018.1529837
- ✔ Gallotti, R. & Barthelemy, M. (2015) The multilayer temporal network of public transport in Great Britain. *Scientific Data* 2, 140056. doi:10.1038/sdata.2014.56
- Kujala, R. et al. (2018) A collection of public transport network data sets for 25 cities. *Scientific Data* 5, 180089.

**Centrality and flows**
- Freeman, L.C. (1977) A set of measures of centrality based on betweenness. *Sociometry* 40, 35–41.
- Brandes, U. (2001) A faster algorithm for betweenness centrality. *J. Math. Sociology* 25, 163–177.
- Hillier, B., Penn, A., Hanson, J., Grajewski, T. & Xu, J. (1993) Natural movement. *Environment and Planning B* 20, 29–66.
- Jiang, B. (2009) Street hierarchies: a minority of streets account for a majority of traffic flow. *Int. J. Geographical Information Science* 23, 1033–1048.
- ✔ Gao, S., Wang, Y., Gao, Y. & Liu, Y. (2013) Understanding urban traffic-flow characteristics: a rethinking of betweenness centrality. *Environment and Planning B* 40, 135–153. doi:10.1068/b38141
- Roth, C., Kang, S.M., Batty, M. & Barthelemy, M. (2011) Structure of urban movements: polycentric activity and entangled hierarchical flows. *PLoS ONE* 6, e15923.
- ✔ Chopra, S.S., Dillon, T., Bilec, M.M. & Khanna, V. (2016) A network-based framework for assessing infrastructure resilience: a case study of the London metro system. *J. R. Soc. Interface* 13, 20160113. doi:10.1098/rsif.2016.0113
- Simini, F., González, M.C., Maritan, A. & Barabási, A.-L. (2012) A universal model for mobility and migration patterns. *Nature* 484, 96–100.

**Robustness and resilience**
- Albert, R., Jeong, H. & Barabási, A.-L. (2000) Error and attack tolerance of complex networks. *Nature* 406, 378–382.
- Callaway, D.S., Newman, M.E.J., Strogatz, S.H. & Watts, D.J. (2000) Network robustness and fragility: percolation on random graphs. *Phys. Rev. Lett.* 85, 5468–5471.
- Cohen, R., Erez, K., ben-Avraham, D. & Havlin, S. (2000) Resilience of the Internet to random breakdowns. *Phys. Rev. Lett.* 85, 4626–4628.
- Cohen, R., Erez, K., ben-Avraham, D. & Havlin, S. (2001) Breakdown of the Internet under intentional attack. *Phys. Rev. Lett.* 86, 3682–3685.
- Holme, P., Kim, B.J., Yoon, C.N. & Han, S.K. (2002) Attack vulnerability of complex networks. *Phys. Rev. E* 65, 056109.
- Motter, A.E. & Lai, Y.-C. (2002) Cascade-based attacks on complex networks. *Phys. Rev. E* 66, 065102.
- Crucitti, P., Latora, V. & Marchiori, M. (2004) Model for cascading failures in complex networks. *Phys. Rev. E* 69, 045104.
- Schneider, C.M., Moreira, A.A., Andrade, J.S., Havlin, S. & Herrmann, H.J. (2011) Mitigation of malicious attacks on networks. *PNAS* 108, 3838–3841.
- Mattsson, L.-G. & Jenelius, E. (2015) Vulnerability and resilience of transport systems: a discussion of recent research. *Transportation Research Part A* 81, 16–34.
- Cats, O. & Jenelius, E. (2014) Dynamic vulnerability analysis of public transport networks: mitigation effects of real-time information. *Networks and Spatial Economics* 14, 435–463.
- Li, D. et al. (2015) Percolation transition in dynamical traffic network with evolving critical bottlenecks. *PNAS* 112, 669–672.

**Multilayer networks**
- Kivelä, M. et al. (2014) Multilayer networks. *J. Complex Networks* 2, 203–271.
- Boccaletti, S. et al. (2014) The structure and dynamics of multilayer networks. *Physics Reports* 544, 1–122.
- De Domenico, M., Solé-Ribalta, A., Gómez, S. & Arenas, A. (2014) Navigability of interconnected networks under random failures. *PNAS* 111, 8351–8356.

**Maths for chapter 3**
- Erdős, P. & Rényi, A. (1959) On random graphs I. *Publ. Math. Debrecen* 6, 290–297.
- Molloy, M. & Reed, B. (1995) A critical point for random graphs with a given degree sequence. *Random Structures & Algorithms* 6, 161–180.
- Newman, M.E.J., Strogatz, S.H. & Watts, D.J. (2001) Random graphs with arbitrary degree distributions and their applications. *Phys. Rev. E* 64, 026118.
- Maslov, S. & Sneppen, K. (2002) Specificity and stability in topology of protein networks. *Science* 296, 910–913.
- Humphries, M.D. & Gurney, K. (2008) Network 'small-world-ness': a quantitative method for determining canonical network equivalence. *PLoS ONE* 3, e0002051.
- Katz, L. (1953) A new status index derived from sociometric analysis. *Psychometrika* 18, 39–43.
- Estrada, E. & Hatano, N. (2008) Communicability in complex networks. *Phys. Rev. E* 77, 036111.
- Estrada, E. & Higham, D.J. (2010) Network properties revealed through matrix functions. *SIAM Review* 52, 696–714.
- Estrada, E., Higham, D.J. & Hatano, N. (2009) Communicability betweenness in complex networks. *Physica A* 388, 764–774.
- ✔ Crofts, J.J. & Higham, D.J. (2009) A weighted communicability measure applied to complex brain networks. *J. R. Soc. Interface* 6, 411–414. doi:10.1098/rsif.2008.0484
- Fiedler, M. (1973) Algebraic connectivity of graphs. *Czech. Math. J.* 23, 298–305.
- Newman, M.E.J. (2002) Assortative mixing in networks. *Phys. Rev. Lett.* 89, 208701.
- Newman, M.E.J. (2006) Modularity and community structure in networks. *PNAS* 103, 8577–8582.
- Fortunato, S. & Barthelemy, M. (2007) Resolution limit in community detection. *PNAS* 104, 36–41.
- Blondel, V.D., Guillaume, J.-L., Lambiotte, R. & Lefebvre, E. (2008) Fast unfolding of communities in large networks. *J. Stat. Mech.* P10008.
- Traag, V.A., Waltman, L. & van Eck, N.J. (2019) From Louvain to Leiden: guaranteeing well-connected communities. *Scientific Reports* 9, 5233.
- Clauset, A., Shalizi, C.R. & Newman, M.E.J. (2009) Power-law distributions in empirical data. *SIAM Review* 51, 661–703.
- Ford, L.R. & Fulkerson, D.R. (1956) Maximal flow through a network. *Canadian J. Math.* 8, 399–404. *(Option B)*

**Option D (link prediction / "attach")**
- Liben-Nowell, D. & Kleinberg, J. (2007) The link-prediction problem for social networks. *JASIST* 58, 1019–1031.
- Lü, L. & Zhou, T. (2011) Link prediction in complex networks: a survey. *Physica A* 390, 1150–1170.
- Adamic, L.A. & Adar, E. (2003) Friends and neighbors on the Web. *Social Networks* 25, 211–230.
- Zhou, T., Lü, L. & Zhang, Y.-C. (2009) Predicting missing links via local information. *Eur. Phys. J. B* 71, 623–630.
- Zhou, T., Ren, J., Medo, M. & Zhang, Y.-C. (2007) Bipartite network projection and personal recommendation. *Phys. Rev. E* 76, 046115.
- Leskovec, J., Adamic, L.A. & Huberman, B.A. (2007) The dynamics of viral marketing. *ACM Trans. Web* 1(1), 5. *(source of the SNAP Amazon data)*
