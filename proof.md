---
kind: result
evidence_artifacts: [artifacts/bounds.py]
review_pdf_sources: [{"url": "https://arxiv.org/pdf/1711.08513.pdf", "page": 18, "sha256": "4291c49860bce2899e6922fee282be85baa862a3bc948eb002751a270b29c6a3"}, {"url": "https://arxiv.org/pdf/1711.08513.pdf", "page": 29, "sha256": "4291c49860bce2899e6922fee282be85baa862a3bc948eb002751a270b29c6a3"}, {"url": "https://arxiv.org/pdf/1711.08513.pdf", "page": 30, "sha256": "4291c49860bce2899e6922fee282be85baa862a3bc948eb002751a270b29c6a3"}, {"url": "https://arxiv.org/pdf/1711.08513.pdf", "page": 32, "sha256": "4291c49860bce2899e6922fee282be85baa862a3bc948eb002751a270b29c6a3"}, {"url": "https://eccc.weizmann.ac.il/report/2023/100/download/", "page": 23}, {"url": "https://eccc.weizmann.ac.il/report/2023/100/download/", "page": 65}, {"url": "https://eccc.weizmann.ac.il/report/2023/100/download/", "page": 66}]
---

# Large-group multicalibration and infinitely-often one-way functions

**Theorem.** Use the resource order of Hirahara–Nanashima (HN) Definition 10.5 and Theorem 10.6(2). The absence of infinitely-often one-way functions is equivalent to the following property. For every polynomial group-circuit bound \(s\) and every fixed polynomial envelope \(R=(\ell,t,t')\) for the example-sampler description length, its running time, and the time to generate its description, there is one sample-only PPT learner for all unknown ensembles within \(R\). Its learning task is HKRR Definition 2.9 for Boolean outcomes and the groups in \(\mathrm{SIZE}[s]\) of mass at least \(\gamma\). For each ensemble, at every sufficiently large \(n\), simultaneously as a guarantee for every choice of the parameters, its success probability is at least \(1-\delta\). Each probability concerns a separate run at those parameters. Section 5 gives the sample and time polynomials. [HN formal model](https://eccc.weizmann.ac.il/report/2023/100/download/#page=66) · [HKRR definition](https://arxiv.org/pdf/1711.08513.pdf#page=18)

## 1. The experiment and the clock

Write \(\mu_a\) for the law of \(X\) and \(\eta_a(x)=\Pr[B=1\mid X=x,a]\), defined arbitrarily off its support. A single hidden \(a\) determines the entire run. Hardwiring \(a\) into the sample program converts \((S,A)\) to HN's generator of random sampler descriptions. Conversely a generated sampler description can itself serve as the advice to an interpreter with its clock. Fixed polynomial simulation overhead can be included in \(R\). If an original resource bound holds only eventually, replace the finitely many exceptional original lengths by dummy laws in the analysis ensemble; the required guarantee is eventual in the original length. The learner sees only independent examples conditional on that advice. Its probability of success includes the advice, training samples and all its random coins.

Use the \(L=1/\lambda\) intervals of HKRR, left-closed and right-open with 1 in the last interval. HKRR's grid prescribes integral \(L\). In the unary parameter convention put \(A=1/\alpha,\ G=1/\gamma,\ D=1/\delta\). For other positive thresholds at most 1, round these three reciprocals up, work at their inverses, and keep the specified bin partition. Decreasing the group floor includes more groups. Decreasing \(\alpha\) also includes more bins. Below \(\alpha,\gamma,\delta\) denote the rounded parameters. For \(H=C\cap\{p\in I\}\), the required inequality is
\[
  |\mathbb E[(p-B)\mathbf1_H]|\le\alpha\mu_a(H)
  \quad\text{whenever}\quad \mu_a(C)\ge\gamma,\quad
  \mu_a(H)\ge\alpha\lambda\mu_a(C).
\]
This is the probability form of the finite-population sum. Every calculation below is an expectation under the run's own marginal, so it also establishes the extension from HKRR's uniform population to arbitrary feature marginals. [HKRR Definitions 2.8–2.9](https://arxiv.org/pdf/1711.08513.pdf#page=18)

The forward proof needs a resource bound for an ensemble **before** selecting its HN learner. Feeding an arbitrary HN learner into HKRR and then simulating the resulting prefix only proves that the prefix has *some* polynomial clock. The degree of that polynomial can depend on the chosen learner. Selecting a new HN learner for the resulting bound changes the prefix. We give the reduction an independently generated reference trajectory. This also yields a shorter implementation using just the first HN learner.

## 2. O1. The masked-sampler lemma, audited

Fix an efficient clocked prefix, its parameters, a reached predictor \(p\), an interval \(I\) with index \(v\), and a sign \(\sigma\in\{-1,1\}\). The analysis advice is \((a,p,v,\sigma)\). The following checks the sampling argument.

1. Generate \(a\) once. Run the *specified* prefix, answering each example request with a fresh seed for \(S(1^n,a;\cdot)\). Use fresh learner coins, including in earlier subcalls. Induction on the steps gives the joint law of \(a\) and the reached state. Sampling \(a\) and \(p\) independently would give the wrong law.
2. For a predetermined slot of a capped computation, use a dummy state on early termination. The same simulation works for an independently drawn slot. Saving the reached circuit, interval and sign and hardwiring them with \(a\) gives a sampler description. Its description length, evaluation time and generation time are bounded whenever the **whole prefix** and its circuits have the prescribed bounds.
3. For a new example take one fresh \((X,B)\). Form \(d=(p(X)-B)\mathbf1_{\{p(X)\in I\}}/2\). Emit \((X,Z)\) with \(Z\in\{-1,1\}\) and \(\Pr[Z=1\mid X,B]=(1+\sigma d)/2\). For \(p=j/K\), \(K\) a power of two, the threshold has denominator \(4K\). A uniform integer in \(\{0,\ldots,4K-1\}\) compared strictly to its numerator is exact, including off the interval where the sign is fair. The signed label is represented by one bit. The \(X\)-marginal is unchanged.
4. Independent example and rounding coins give conditionally i.i.d. examples. For every \(|h|\le1\), \(\mathbb E[h(X)Z]=\mathbb E[h(X)\sigma d]\). For an optional nondyadic version, downward rounding to \(k\) binary places costs at most \(2^{-k}\) per example and \(m2^{-k}\) on \(m\) draws by coupling. All scores used below are dyadic.
5. The sign convention is immaterial because both signs are tested. The printed HKRR construction uses the **current individual score** inside its interval. Replacing it by the bin center would require a further error bound unless the values there coincide. Its outside-bin real label is zero, represented here by a mean-zero bit. There is no rejection or conditional-level-set sampling. [HKRR, construction preceding Claim 4.3](https://arxiv.org/pdf/1711.08513.pdf#page=30)

## 3. O1. Fix the learner that will generate the reference states

Set
\[
 \kappa=\alpha^2\lambda\gamma,\quad
 K=2^{\lceil\log_2(4/\kappa)\rceil},\quad u=1/K,\quad
 Q=2L(1+\lfloor K^2/4\rfloor),\quad Q'=2^{\lceil\log_2 Q\rceil}.
\]
In particular \(4/\kappa\le K<8/\kappa\), and \(2u\le\kappa/2\). Scores are in \(\{0,1/K,\ldots,1\}\).

**One ensemble for all parameter inputs.** Encode \(y=(n,A,L,G,D)\) as a padded example length \(N=8(1+e)\). To form \(e\), place bit \(j\) of \(y_r\) at position \(5j+r\), \(0\le r<5\), with position zero least significant. Inverting the encoding is uniform, \(\max y\le e\), and \(N\le 8+256(1+\max y)^5\). Use dummy examples at invalid lengths. There is room for \(n+\log_2(2K)\) bits since \(K<8(\max y)^4\). Padding costs polynomial time in the specified unary inputs, even if a reciprocal is superpolynomial in \(n\). An eventual guarantee for one fixed ensemble at \(N\) holds for every tuple once \(n\) exceeds its length threshold. This avoids assuming that an adversarial sequence of parameter choices is itself samplable.

**A preliminary HN call.** On each raw example draw \(J\) uniformly in \(\{0,\ldots,2K-1\}\), put \(t_j=\min(j,K)/K\), and create a signed bit with mean \((t_J-B)/2\) given \(J,B\), by the exact rounding in Section 2. The feature is \((X,J)\) padded to \(N\) bits. For every fixed original ensemble this defines one samplable ensemble at \(N\), with polynomial bounds depending only on \(R\) and the transformation. Use HN 10.6(2) for all Boolean functions, with excess \(e_0=1/(64K^2)\) and failure \(\zeta_0=1/(4D)\). Fix the resulting learner \(L_0\) and its clock. Write \(F(x,j)\in\{-1,1\}\) for its output evaluated on this encoding. [HN Theorem 10.6(2)](https://eccc.weizmann.ac.il/report/2023/100/download/#page=66)

Put \(m_j(x)=(t_j-\eta_a(x))/2\). For each \(x,j\), the best possible signed correlation at that input is \(|m_j(x)|\). Since correlation equals one minus twice the binary error, on the HN success event,
\[
 \sum_{j=0}^{2K-1}\mathbb E_{\mu_a}\big[\,|m_j|-F(X,j)m_j\,\big]\le 4K e_0=u/16. \tag{1}
\]
Each summand has a nonnegative integrand. For **every** grid-valued predictor \(p\), interval \(I\) and sign, let \(g(x)=\sigma F(x,Kp(x))\). In the exact masked law of Section 2 the difference between the maximum possible correlation and the correlation of \(g\) is at most \(u/16\): restrict each integrand in (1) to the inputs with score \(j/K\) in \(I\), and sum. This bound is simultaneous even for \(p\) selected after seeing \(F\). The use of HN's comparator class of *all* Boolean functions is essential to this argument.

## 4. O1. The HKRR loop and the failure budget

Use a fixed constant signed circuit if a subroutine ever returns a malformed circuit, so even a failed run has a bounded prefix and a valid score. Start at \(p=1/2\). A scan tries both signs of the mask for each of the \(L\) bins. At a slot, a correlation estimate for a proposed signed hypothesis \(h\) is the mean of \(h(X)Z\) on
\[
                         V=512\,D Q K^2
\]
fresh masked examples from Section 2. Use these rules.

1. Test \(g\) from (1). If its estimated correlation is at least \(u\), accept it.
2. Otherwise call a second strong agnostic learner \(L_1\) on **fresh samples from that slot's actual masked law**, with excess \(e_1=u/8\) and failure \(\zeta_1=1/(4D Q')\). Use the padded feature \(X0^{N-n}\). Validate the returned \(h\) on another fresh block. Accept it if its estimate is at least \(3u/2\).
3. For an accepted direction \(h\) (including \(h=g\)), update to \(\operatorname{clip}_{[0,1]}(p-u\sigma h\mathbf1_{\{p\in I\}})\) and restart the scan. A full scan without an update returns \(p\). Cap all runs at \(Q\) slots, returning the current circuit at the cap. All right-hand-side quantities use the old circuit. A circuit DAG shares its old score between the interval test and the update.

**Choosing \(L_1\) without a circular clock.** Define a reference execution that uses rule 1 and treats its rejection as a slot without an update. Its cap, \(F\), validation blocks, arithmetic, prefix time and state sizes have polynomial bounds in \(N\) fixed after \(L_0\) was chosen. The reference generator never executes \(L_1\). Choose a uniform slot among \(Q'\), simulate this reference prefix with the same underlying advice, and generate the masked sample program at the slot, using a dummy if inactive. Section 2 proves precisely the samplability needed here. Fix bounds on the code, sampling time and generation time for this ensemble. HN 10.6(2) now supplies a single \(L_1\) for the entire bounded class, with these bounds fixed **first**.

For analysis, attach a fresh \(L_1\) call and its validation at every reached reference slot, without feeding their results back. The expected number of its reached calls failing the HN excess guarantee is at most \(Q'\zeta_1=1/(4D)\). Indeed, divide that count by \(Q'\) and take expectation to obtain at most the failure probability of a single call at a uniform padded slot. This sums the *joint* probabilities of reaching a slot and failing there. It requires no HN guarantee conditional on a particular history or secret.

Each validation estimate has conditional variance at most \(1/V\) given the fixed advice, history and trained test hypothesis. The chance of error exceeding \(u/8\) is at most \(64/(Vu^2)=1/(8DQ)\). There are at most \(2Q\) such estimates along the reference run. A union bound for (1), the HN calls and validation therefore gives a good event of probability at least \(1-3/(4D)\ge1-\delta\).

**Transfer to the actual run.** Couple the first learner, the reference blocks and the attached calls with their counterparts at matching actual slots, using separate fresh randomness streams. On the good event, when \(g\) fails rule 1 its true correlation is less than \(9u/8\). By (1) even the best hypothesis has correlation less than \(19u/16\), so the estimate of \(L_1\)'s answer is less than \(21u/16<3u/2\). It causes no update. When rule 1 accepts, both runs perform the same update. Induction identifies the entire reached sequence. Thus the unconditional call bounds established on the reference execution apply to the actual one on this event. This is one way to use literal HN calls at the adaptive masks. For a smaller learner, the reference execution alone already suffices by (1).

**Progress and stopping.** A violating protected group \(C\) in a qualifying bin has
\[
 |\mathbb E[\mathbf1_C d]|>\alpha\mu_a(C\cap\{p\in I\})/2
 \ \ge\ \alpha^2\lambda\gamma/2=\kappa/2.
\]
As \(2\mathbf1_C=(2\mathbf1_C-1)+1\), for one of the two signs some signed comparator (the group or the constant) has masked correlation \(>\kappa/2\ge2u\). This covers HKRR's global-calibration adjustment as well. In that slot, (1) alone gives the reference direction correlation \(>2u-u/16\). Alternatively, if the actual algorithm reaches rule 2, the HN excess bound gives correlation \(>2u-2e_1=7u/4\), hence an estimate \(>13u/8>3u/2\). A full scan with no update therefore certifies all the required inequalities. [HKRR Theorem 4.2 and its search problem](https://arxiv.org/pdf/1711.08513.pdf#page=29)

Every accepted direction has true masked correlation \(c\ge u/2\), by validation. The squared loss \(\Phi(p)=\mathbb E_{\mu_a}(p-\eta_a)^2\) decreases by at least \(4uc-u^2\ge u^2\): the inner product of \(p-\eta_a\) with \(\sigma h\mathbf1_{\{p\in I\}}\) equals \(2c\), the direction has squared norm at most one, and clipping only decreases the loss. Initially \(\Phi\le1/4\). At most \(\lfloor K^2/4\rfloor\) updates and one final scan suffice, which proves the claimed cap \(Q\), including at equality. This argument holds for every qualifying group simultaneously.

## 5. O3. Explicit resource and length accounting

Let \(\ell_i(N)\) be fixed polynomial upper bounds on the hidden sampler description lengths for the two HN ensembles above. For all sufficiently large \(n\), an explicit upper bound on **raw input examples** is
\[
 \begin{split}
 M_{\rm samp}={}&N\ell_0(N)(64K^2)^2\,\lceil\log_2(4D)\rceil\\
 &+Q\left[N\ell_1(N)(8K)^2\,\lceil\log_2(4DQ')\rceil+2V\right].
 \end{split} \tag{2}
\]
Each padded or masked example uses exactly one raw draw. HN give \(O(\ell_i e_i^{-2}\log(1/\zeta_i))\) on each call. Multiplying by \(N\) in (2) absorbs their fixed unspecified constants beyond a single length threshold. The analysis generator's prefix simulations are charged in its resource envelope, never to the learner's raw-example count. One may replace the logarithmic ceilings in (2) by their arguments for a literal polynomial upper bound. There is one preliminary call, and at most \(Q\le34 A^4 L^3 G^2\) masked calls. The reference-only learner drops the entire \(\ell_1\) term and needs only \(QV\) validation examples.

For clarity, here is a coarse clock with the HN-dependent degrees exposed. Let \(U=2^{22}(N+2)\). The integers \(K,Q,Q',V,e_i^{-1},\zeta_i^{-1}\) are bounded by \(U^{20}\), by their formulas. For the fixed original envelope choose \(r\ge2\) so \(U^r\) bounds the first transformed sampler's length and both its clocks. After fixing those bounds choose \(d_0\ge20+r\) so \(T_0=U^{d_0}\) bounds the first HN core execution and its output size on the specified inputs. For example, if its ordinary unary clock is \(c(1+N+e_0^{-1}+\zeta_0^{-1})^d\), any \(d_0\ge 21(d+1)+r\) suffices eventually. The reference program stores \(F\) and a list of at most \(Q\) bin/sign updates, or a DAG with a copy of \(F\) for each update. The reference generator trains \(F\) once and uses at most \(QV\) validation examples. With a fixed conventional polynomial-time circuit interpreter, evaluation and generation thus have known polynomial envelopes before \(L_1\) is chosen. More explicitly, put \(B_0=2+N+T_0+U^r+Q+V+K\). The description, sampling and prefix-generation bounds can all be taken as \(B_0^{20}\) for sufficiently large \(N\) on a multitape machine using sequential circuit scans. A DAG with at most \(Q\) stages has encoding length at most \(B_0^4\), evaluation by rescanning gate values costs at most its squared encoding length times \(B_0\), and the prefix performs at most \(B_0^2\) such validations in addition to the \(T_0\) core steps and their sample simulations. A fixed machine-simulation polynomial can equivalently be composed with these clocks when changing machine models. Upper-bound these expressions over all valid tuples at length \(N\) with the displayed powers of \(U\), taking \(\ell_0=U^r\) and, for instance, \(\ell_1=(8U^{d_0+1})^{20}\).

Only **now** fix \(d_1\ge d_0\) so \(T_1=U^{d_1}\) bounds the second HN core execution and its output on the specified inputs. On a bad actual run its hypotheses may enter the circuit. Each update adds a restricted \(N\)-input circuit of size at most \(T_0+T_1\) and polynomially many bits of wiring and arithmetic. The uniform deployment clock can be taken, eventually, as
\[
      (2+N+K+L+D+Q+V+T_0+T_1)^{20}. \tag{3}
\]
The same DAG evaluation bound covers the \(Q(T_1+2V)\) wrapped example accesses. Increase the multiplicative constant for the finite initial padded lengths. Equations (2)–(3) and the bound on \(N\) are polynomials in the requested inputs with degrees fixed for the resource envelope. HN assert existence of the core clocks under (a); their theorem does not supply a numerical degree for the cryptographic inverter.

In logical order this is \(\forall s,R\ \exists M,P\ \forall(S,A_n)\in R\ \exists n_0\ \forall n\ge n_0\ \forall A,L,G,D\). Here \(A_n\) is the advice distribution and the stand-alone integer \(A\) is the reciprocal tolerance. The bounds and \(M\) are common to the class within \(R\). The two transformed ensembles each have one eventual threshold; their maximum works because \(N\ge n\). In the alternative reading \(\forall s\ \exists M,P\ \forall R\), O2 below still holds. O1 for that stronger reading is unestablished. HN 10.6(2) puts \(R\) first; 10.6(3) takes additional unary resource and depth inputs. Suppressing those inputs cannot justify a single fixed clock for all polynomial envelopes. This distinction is a limit of the proof, not a refutation of that alternative. [HN Definition 10.5 and Theorem 10.6](https://eccc.weizmann.ac.il/report/2023/100/download/#page=66)

## 6. O2. A single PRF attack works at all sufficiently large lengths

Suppose an i.o. OWF exists. HN Theorem 6.8 gives an i.o. PRF in the precise sense of their Definition 6.7. Use its first output bit \(f_k(x)\). A distinguisher for that bit lifts to the vector oracle by projection, and a random vector-valued function projects to a random Boolean function. Generate a uniform key \(k\) once as the advice and provide examples \((X,f_k(X))\) at independent uniform \(n\)-bit \(X\). Fix one polynomial \(R\) containing this ensemble. Fix \(s\) large enough for both level sets of the hardwired keyed bit and the universe, using time-to-circuit simulation of its public evaluator. The run never discloses the key. [HN Definitions 6.6–6.7 and Theorem 6.8](https://eccc.weizmann.ac.il/report/2023/100/download/#page=23)

HKRR Theorem 4.4 uses ordinary multicalibration on large sets and allows \(\tau\le\min(\rho-2\gamma,\rho/4-4\bar\alpha)\). Take
\[
 \rho=1/2,\quad \gamma=1/16,\quad \alpha=\lambda=1/512,\quad
 \delta=1/128,\quad \bar\alpha=1/128,\quad \tau=1/16 .
\]
Removing the subthreshold bins from each group costs at most an \(\alpha\) fraction since there are \(L\) bins. Using the same midpoint of each interval on all groups moves each score by at most \(\lambda/2\). On the retained bins the signed calibration error after rescaling from \([0,1]\) is at most \(2\alpha+\lambda\le\bar\alpha\), and the discarded fraction is at most \(\bar\alpha\). These parameters satisfy the theorem's premise for the signed scale. The theorem is a distribution-specific reduction. To transfer confidence averaged over keys, here is the postprocessing argument on each good predictor. [HKRR Claim 2.10](https://arxiv.org/pdf/1711.08513.pdf#page=18) · [HKRR Theorem 4.4](https://arxiv.org/pdf/1711.08513.pdf#page=32)

Write \(Y=2B-1,\ w=2p-1,\ h=\operatorname{sgn}(w)\) with \(\operatorname{sgn}(0)=1\). On a protected set \(C\), summing over qualifying bins and bounding the other residuals by 2 gives \(|\mathbb E[(Y-w)\mathbf1_C]|\le 4\alpha\mu(C)\). The same bound holds with a binwise constant multiplier of absolute value at most 1. In particular \(h\) is constant on each bin because \(1/2\) is a boundary, and the universe is protected. For any signed comparator \(c\) whose two sides are representable, at most one side has mass less than \(\gamma\). On that side use the bound \(2\gamma\) for its residual integral. Consequently
\[
 \mathbb E[hY]\ \ge\ \mathbb E|w|-4\alpha
 \ \ge\ \mathbb E[cw]-4\alpha
 \ \ge\ \mathbb E[cY]-8\alpha-2\gamma .
\]
This realizes the weak-learning conclusion at the chosen constants even for a highly unbalanced key. In the PRF experiment \(c=2f_k-1\) has correlation 1, so on success \(h\) has correlation greater than \(\tau\).

The adversary runs \(M\) on examples obtained by querying its oracle at fresh uniform inputs. It accepts when \(h\) is correct on one further independent uniform input. Let \(q(n)\le P(n,512,512,16,128)\) bound the number of training samples at these fixed parameters. Counting the worst possible correlation \(-1\) on bad runs, keyed-oracle acceptance is at least
\[
 \tfrac12+\tfrac12[(1-\delta)\tau-\delta]=\tfrac12+111/4096 .
\]
For a random function an unqueried point has an independent fair bit. Its test-point collision probability is at most \(q(n)/2^n\), so random-oracle acceptance is at most \(1/2+q(n)/2^{n+1}\). The gap exceeds \(1/64\) at every sufficiently large \(n\) with at most \(q(n)+1\) queries. Definition 6.7 requires, for this very adversary and the constant polynomial 128, infinitely many lengths with gap below \(1/128\). This is a contradiction. Merely exhibiting some infinite set of successful attack lengths would leave the possibility of a disjoint infinite set of secure lengths. This completes the converse and the equivalence under the stated clock.

The exact-arithmetic check exercises the mask, the simultaneous regret bound, the update inequality, the clock-independent comparison margins and the distinguishing constants. The universal conclusions follow from the proof. [Executable check](artifacts/bounds.py)
