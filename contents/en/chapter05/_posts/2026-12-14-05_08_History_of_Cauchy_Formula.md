---
layout: post
title: "History: Cauchy in Turin and the Series of Astronomy"
chapter: '05'
order: 8
lang: en
categories:
- chapter05
lesson_type: optional
excerpt: "In 1831 Cauchy, in exile in Turin, wrote down the integral formula and explained why Lagrange's series for Kepler's equation converges only for eccentricity below 0.6627; Liouville, Cauchy and a theorem named after someone else; Gauss and four proofs of the fundamental theorem of algebra."
---

Cauchy's integral formula looks like a purely theoretical result: the values inside a circle can be computed from the values on the circle. But it was born to answer a very practical question of nineteenth-century astronomy: how far does a power series that astronomers used every day converge, and why?

## Opening scene: Turin, autumn 1831

In July 1830 a revolution in Paris put Louis-Philippe on the throne. Augustin-Louis Cauchy, loyal to the old royal line, refused to swear allegiance to the new regime. He left Paris, lost his positions at the École Polytechnique and the Collège de France, went to Fribourg and then to Turin, capital of the Kingdom of Sardinia. King Charles Albert created a chair of mathematical physics for him.

In Turin Cauchy had no familiar students and no Paris Academy for quick publication. But he had time, and a question brought from Paris. On 11 October 1831 he presented to the Turin Academy of Sciences a memoir on celestial mechanics. It contained the formula we studied in lesson 05-01, and a consequence: the power series of a function converges up to the nearest singular point, even a singular point off the real axis. The memoir was only lithographed in a small number of copies, and was reprinted only in 1841 in the volumes *Exercices d'analyse et de physique mathématique*.

## Origin, problem, difficulty

**Where did the topic come from?** From astronomy. To compute the position of a planet on its elliptical orbit, one has to solve Kepler's equation

$$
E-e\sin E=M,
$$

where $$M$$ is the "mean anomaly", increasing uniformly with time, $$e$$ is the eccentricity, and $$E$$ is the unknown angle. Around 1770 Lagrange wrote the solution $$E$$ as a power series in $$e$$. For the nearly circular orbits of the major planets (the Earth's $$e$$ is about $$0.017$$), a few terms are enough.

**What was the problem?** Laplace noticed that Lagrange's series converges only for $$e<0.6627\ldots$$ (the value now called the Laplace limit). For comets with flat orbits, the series is useless. Why that number? On the real axis nothing special happens at $$e=0.6627$$: Kepler's equation still has a unique solution, smooth in $$e$$.

**Where was the difficulty?** The eighteenth century treated power series as infinitely long polynomials, and convergence tests used the coefficients. To find the radius of convergence one needed a general formula for the coefficients, and for Lagrange's series that formula is very complicated. Nobody had a way to read the radius of convergence from the function itself.

## The turning point: singular points off the real axis

Cauchy's idea was to treat $$e$$ as a complex variable. The solution $$E(e)$$ of Kepler's equation is a holomorphic function of $$e$$ until it meets a point where the equation degenerates: there the derivative with respect to $$E$$, $$1-e\cos E$$, vanishes. These points do not lie on the positive real axis below $$1$$, but they lie in the complex plane, and for the worst value of $$M$$ the one nearest the origin has modulus exactly $$0.6627\ldots$$ The integral formula on a circle smaller than that distance gives the Taylor expansion, as in Theorem 2 of lesson 05-02. The radius of convergence is not a property of the coefficients but of the function in the complex plane.

A small example shows the same phenomenon. The function $$\frac1{1+x^2}$$ is smooth on the whole real line, but its Taylor series at $$0$$ stops converging at $$\lvert x\rvert=1$$. On the real axis this looks absurd; in the complex plane it is plain: the two poles $$\pm i$$ lie at distance exactly $$1$$ from the origin.

The same 1831 memoir contains an idea used ever since: if $$\lvert f\rvert\le M$$ on a circle of radius $$r$$, the $$n$$-th Taylor coefficient is at most $$M/r^n$$. Cauchy called this method of comparing a series with a geometric series the *calcul des limites*, and used it to prove that differential equations have power series solutions. This is Cauchy's estimate (Corollary 3 of lesson 05-02).

## Liouville, Cauchy and a name

In December 1844, in Paris, Joseph Liouville presented to the Academy a result on elliptic functions, i.e. meromorphic functions with two periods: such a function, if bounded, is constant. He used it to rebuild the theory of elliptic functions from scratch. Cauchy, back in Paris by then, almost immediately pointed out in the *Comptes rendus* that a more general statement follows from his formulas: every function holomorphic on the whole plane that is bounded is constant.

In 1847 Carl Borchardt attended Liouville's lectures on elliptic functions and took notes. These notes were printed only in 1880, and it was through them that the theorem bearing Liouville's name spread. Today we call the general statement Liouville's theorem, even though the proof every textbook uses (Cauchy's estimate with $$n=1$$, letting $$R\to\infty$$, as in lesson 05-03) is Cauchy's. The history of mathematics has many such cases: the name sticks to the person who made a result known, not necessarily to the person who proved it first.

## Gauss and four proofs

The fundamental theorem of algebra has a much longer history. D'Alembert in 1746, then Euler and Lagrange, all gave proofs, but they all assumed the roots "exist somewhere" and then proved they have the form $$a+bi$$. In 1799, in his doctoral thesis at Helmstedt, the 22-year-old Carl Friedrich Gauss pointed out this gap and gave a geometric proof: he considered the two curves $$\operatorname{Re} p=0$$ and $$\operatorname{Im} p=0$$ and argued that they must intersect. The proof used a property of algebraic curves that Gauss took as obvious; only in 1920 did Alexander Ostrowski close that gap.

Gauss returned to the theorem three more times: two proofs in 1815 and 1816, and a fourth in 1849, for the fiftieth anniversary of his thesis, this time for polynomials with complex coefficients. In 1806 Jean-Robert Argand, a Paris bookkeeper outside the academic world, gave a very short proof: if $$\lvert p(z_0)\rvert>0$$, there is always a direction from $$z_0$$ in which $$\lvert p\rvert$$ decreases, so the smallest value of $$\lvert p\rvert$$ must be $$0$$. This is the minimum modulus principle of lesson 05-06. Argand's gap (why $$\lvert p\rvert$$ attains a smallest value) was closed when Weierstrass clarified compactness some decades later. The proof via Liouville in lesson 05-03 takes a few lines, because all the work is already inside the integral formula.

## Discussion prompts

1. Why does the Taylor series of $$\frac1{1+x^2}$$ at $$0$$ not converge at $$x=2$$, even though the function is perfectly ordinary there?
2. Cauchy wrote the integral formula while in exile, far from the mathematical centres of Europe. How do you think that affected the way the formula became known?
3. Argand's proof and the proof via Liouville both use "values on the boundary" to say something about values inside. How are they alike, and how do they differ?

## Suggested answers

1. The radius of convergence is the distance from $$0$$ to the nearest singular point in the complex plane, namely $$\pm i$$, which is $$1$$. A power series converges on discs, so if it converged at $$x=2$$ it would converge on the whole disc of radius $$2$$, which contains $$\pm i$$, where the function is undefined.
2. The 1831 lithograph had very few copies, and many mathematicians learned of the result only through Cauchy's papers after 1840 and through Puiseux, Briot and Bouquet in Paris in the 1850s. A result needs both the idea and a channel of publication to change how others do mathematics.
3. Both use the fact that $$\lvert p\rvert$$ is large on a big circle. Argand looks for the minimum point and shows it cannot be nonzero (a local argument, needing compactness). The proof via Liouville uses the integral formula to bound the derivative of $$1/p$$ on the whole plane (a global argument).

## Summary of the mathematics

<div class="content-box summary-box textbook-block" markdown="1">

- **Idea:** the values of a holomorphic function on a circle determine its values, derivatives and Taylor series inside.
- **Problem it solved:** explaining the radius of convergence of Lagrange's series for Kepler's equation ($$e<0.6627$$) by complex singular points.
- **Example in the story:** $$\frac1{1+x^2}$$ has a Taylor series of radius $$1$$ because of the two poles $$\pm i$$.
- **Consequences:** Cauchy's estimates, Liouville's theorem (Cauchy 1844), and a short proof of the fundamental theorem of algebra, which Gauss had proved in four ways.

</div>
