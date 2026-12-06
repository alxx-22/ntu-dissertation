// equations.js - every formula in the deck, in LaTeX.
//
// make_equations.js typesets each one with KaTeX into assets/eq_<key>.png; build_deck.js places the pictures.
// The LaTeX can be pasted straight into the written report (inside \[ ... \]), or into PowerPoint's equation
// editor (Insert > Equation, then switch the input to LaTeX), if you want an editable version on a slide.
// "alt" is the alternative text a screen reader gives for the picture.
const T = String.raw;

module.exports = {
  // slide 3: degrees
  mean_degree: {
    tex: T`\langle k\rangle=\frac{1}{n}\sum_{v}k_v=\frac{2m}{n}=\frac{2\times 2474}{1964}=2.52`,
    alt: "Mean degree: the sum of all degrees divided by n, which is 2m over n: 2 times 2,474 over 1,964, or 2.52.",
  },
  poisson: {
    tex: T`p_k=\binom{n-1}{k}p^{k}(1-p)^{n-1-k}\;\approx\;e^{-\lambda}\,\frac{\lambda^{k}}{k!},\qquad \lambda=(n-1)\,p=2.52`,
    alt: "In a random graph the chance of degree k is binomial, n minus 1 choose k, times p to the k, times 1 minus p to the n minus 1 minus k, which is close to the Poisson e to the minus lambda, lambda to the k, over k factorial, with lambda = (n − 1)p = 2.52.",
  },
  // slide 4: betweenness
  betweenness: {
    tex: T`b(v)=\frac{1}{\binom{n-1}{2}}\sum_{\substack{s<t\\ s,\,t\,\neq\, v}}\frac{\sigma_{st}(v)}{\sigma_{st}}`,
    alt: "Betweenness of stop v: over all pairs of other stops s and t, the share of their shortest paths that pass through v, averaged over the (n − 1 choose 2) pairs.",
  },
  // slide 5: rank correlation
  spearman: {
    tex: T`\rho=\frac{\sum_{i}(R_i-\bar R)(S_i-\bar S)}{\sqrt{\sum_{i}(R_i-\bar R)^{2}\,\sum_{i}(S_i-\bar S)^{2}}}`,
    alt: "Spearman's rank correlation: the ordinary correlation of the two rankings R and S, where tied stops share the average rank. The sum over stops of (R_i minus its mean) times (S_i minus its mean), over the square root of the product of the two sums of squares.",
  },
  // slide 6: the random-graph models
  er_mean: {
    tex: T`m\ \text{fixed}\;\Rightarrow\;\sum_v k_v=2m\;\Rightarrow\;\langle k\rangle=\frac{2m}{n}\ \text{exactly}`,
    alt: "In G(n, m) the number of links m is fixed, so the degrees always add up to 2m and the mean degree is exactly 2m over n.",
  },
  nu: {
    tex: T`\nu=\frac{\sum_{v}k_v(k_v-1)}{\sum_{v}k_v}=\frac{\langle k^{2}\rangle}{\langle k\rangle}-1=1.89`,
    alt: "nu equals the sum over stops of k times (k − 1), divided by the sum of k: the mean of k squared over the mean of k, minus 1. Here 1.89.",
  },
  loops: {
    tex: T`\begin{aligned}\#\,\text{self-loops}&\approx\operatorname{Poisson}(\nu/2)\\ \#\,\text{double links}&\approx\operatorname{Poisson}(\nu^{2}/4)\end{aligned}`,
    alt: "The number of self-loops is roughly Poisson with mean nu over 2, and the number of double links roughly Poisson with mean nu squared over 4.",
  },
  p_simple: {
    tex: T`P(\text{simple})\approx e^{-\nu/2-\nu^{2}/4}=0.159`,
    alt: "The chance that stub matching gives a simple graph is about e to the minus (nu over 2 plus nu squared over 4), which is 0.159.",
  },
  // slide 7: real against random
  mean_path: {
    tex: T`\ell=\frac{1}{\binom{n}{2}}\sum_{s<t}d(s,t)`,
    alt: "Mean shortest path: the average of the distance d(s, t) over all pairs of stops.",
  },
  path_random: {
    tex: T`\ell_{\text{random}}\approx\frac{\ln n}{\ln\langle k\rangle}=\frac{\ln 1964}{\ln 2.52}\approx 8.2`,
    alt: "In a random graph the mean path is about log n over log of the mean degree: log 1,964 over log 2.52, about 8.2. This is an estimate.",
  },
  clustering: {
    tex: T`C=\frac{1}{n}\sum_{i}\frac{t_i}{\binom{k_i}{2}}`,
    alt: "Clustering: for each stop, the number of triangles t_i through it divided by the number of pairs of its neighbours, k_i choose 2; averaged over the stops.",
  },
  clustering_random: {
    tex: T`C_{\text{random}}\approx p=\frac{\langle k\rangle}{n-1}=0.0013`,
    alt: "In a random graph the clustering is about p, the mean degree over n − 1: 0.0013.",
  },
  // slide 8: communities
  modularity: {
    tex: T`Q=\sum_{c}\left[\frac{l_c}{m}-\left(\frac{d_c}{2m}\right)^{2}\right]`,
    alt: "Modularity Q: the sum over communities c of the share of links inside c, l_c over m, minus the square of c's share of all link ends, d_c over 2m.",
  },
  // backups
  binomial_limit: {
    tex: T`\binom{n-1}{k}\Big(\frac{\lambda}{n-1}\Big)^{k}\Big(1-\frac{\lambda}{n-1}\Big)^{n-1-k}\;\xrightarrow[\;n\to\infty\;]{}\;e^{-\lambda}\,\frac{\lambda^{k}}{k!}`,
    alt: "With p = lambda over (n − 1), the binomial probability tends to the Poisson probability e to the minus lambda, lambda to the k, over k factorial, as n grows.",
  },
  critical_fraction: {
    tex: T`\begin{aligned}f_c&=1-\frac{1}{\kappa-1}=0.47,\\ \kappa&=\frac{\langle k^{2}\rangle}{\langle k\rangle}=2.89\end{aligned}`,
    alt: "The critical fraction f_c is 1 minus 1 over (kappa minus 1), 0.47, where kappa, the mean of k squared over the mean of k, is 2.89.",
  },
  nmi: {
    tex: T`\mathrm{NMI}(X,Y)=\frac{2\,I(X;Y)}{H(X)+H(Y)}`,
    alt: "Normalised mutual information of two splits X and Y: twice their mutual information over the sum of their entropies.",
  },
  er_column: {
    tex: T`\langle k\rangle=\frac{2m}{n}=2.52,\qquad p_k\approx e^{-2.52}\,\frac{2.52^{k}}{k!}`,
    alt: "Mean degree 2m over n, 2.52; the chance of degree k is about the Poisson e to the minus 2.52, times 2.52 to the k, over k factorial.",
  },
  swap_rule: {
    tex: T`\{a,b\},\,\{c,d\}\;\longrightarrow\;\{a,d\},\,\{c,b\}`,
    alt: "An edge swap replaces the links a–b and c–d with a–d and c–b.",
  },
  swap_uniform: {
    tex: T`P(G\to G')=P(G'\to G)`,
    alt: "Each swap is exactly as likely as the swap back, so the chain's long-run distribution is uniform over the simple graphs with these degrees.",
  },
  triangles: {
    tex: T`\begin{aligned}\text{same size: }&\ \mathbb{E}[T]\approx\tbinom{n}{3}p^{3}\approx\tfrac{1}{6}\langle k\rangle^{3}=2.7\\ \text{same degrees: }&\ \mathbb{E}[T]\approx\tfrac{1}{6}\nu^{3}=1.1\end{aligned}`,
    alt: "Expected number of triangles: in G(n, m), about n choose 3 times p cubed, which is about a sixth of the mean degree cubed: 2.7; with the same degrees, about a sixth of nu cubed: 1.1. Both are estimates.",
  },
  excess: {
    tex: T`q_k=\frac{(k+1)\,p_{k+1}}{\langle k\rangle},\qquad \sum_{k}k\,q_k=\frac{\langle k^{2}\rangle-\langle k\rangle}{\langle k\rangle}=\nu`,
    alt: "Excess degree: arriving along a link, the chance the stop has k further links is (k + 1) p_(k+1) over the mean degree; its mean is nu.",
  },
  loops_mean: {
    tex: T`\mathbb{E}[\#\,\text{self-loops}]=\sum_{v}\frac{\binom{k_v}{2}}{2m-1}\approx\frac{\sum_v k_v(k_v-1)}{2\sum_v k_v}=\frac{\nu}{2}`,
    alt: "Expected self-loops: each stop has k choose 2 pairs of its own stubs, each paired with chance 1 over (2m − 1); the sum is about nu over 2.",
  },
};
