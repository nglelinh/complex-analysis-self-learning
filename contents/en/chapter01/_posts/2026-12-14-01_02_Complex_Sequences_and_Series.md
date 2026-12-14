---
layout: post
title: "Complex Sequences and Series"
chapter: '01'
order: 2
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Complex series, the Cauchy criterion, absolute convergence, the ratio and root tests, Dirichlet's test, rearrangements and the Cauchy product."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- use the Cauchy criterion to prove that a complex series converges;
- apply the comparison, ratio and root tests (in $$\limsup$$ form) and Dirichlet's test;
- explain why absolutely convergent series can be rearranged and multiplied as Cauchy products;
- decide convergence of $$\sum z^n/n$$ at each point of the unit circle.

</div>

Power series $$\sum a_n(z-z_0)^n$$ are the main tool from Chapter 02 on: every holomorphic function has a power series expansion. Before working with series of functions we need a firm grip on series of numbers.

## Complex series

<div class="textbook-definition" markdown="1">
**Definition 1 (Convergent series).** Let $$(a_n)_{n\ge0}$$ be a sequence in $$\mathbb{C}$$. The $$N$$-th partial sum is $$S_N=\sum_{n=0}^{N}a_n$$. The series $$\sum a_n$$ *converges* to $$S$$ if $$S_N\to S$$; we then write $$\sum_{n=0}^\infty a_n=S$$. The series *converges absolutely* if $$\sum\lvert a_n\rvert<\infty$$.
</div>

Since $$S_N\to S$$ if and only if the real and imaginary parts converge, $$\sum a_n$$ converges if and only if both $$\sum\operatorname{Re}a_n$$ and $$\sum\operatorname{Im}a_n$$ converge.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Cauchy criterion for series).** $$\sum a_n$$ converges if and only if for every $$\varepsilon>0$$ there is $$N$$ such that $$\Big\lvert\sum_{n=m+1}^{p}a_n\Big\rvert<\varepsilon$$ for all $$p>m\ge N$$. In particular, if the series converges then $$a_n\to0$$.
</div>

<div class="textbook-proof" markdown="1">
The expression inside the modulus is $$S_p-S_m$$; the condition says that $$(S_N)$$ is a Cauchy sequence. By completeness of $$\mathbb{C}$$ (lesson 01-01), this is equivalent to convergence of $$(S_N)$$. Taking $$p=m+1$$ gives $$\lvert a_{m+1}\rvert<\varepsilon$$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 2 (Absolute convergence implies convergence).** If $$\sum\lvert a_n\rvert<\infty$$, then $$\sum a_n$$ converges and $$\Big\lvert\sum a_n\Big\rvert\le\sum\lvert a_n\rvert$$.
</div>

<div class="textbook-proof" markdown="1">
The triangle inequality gives $$\big\lvert\sum_{m+1}^{p}a_n\big\rvert\le\sum_{m+1}^{p}\lvert a_n\rvert$$; the right-hand side is arbitrarily small for large $$m$$ since $$\sum\lvert a_n\rvert$$ converges. Apply Theorem 1. The final inequality follows by letting $$N\to\infty$$ in $$\lvert S_N\rvert\le\sum_{n\le N}\lvert a_n\rvert$$.
</div>

<div class="textbook-example" markdown="1">
**The geometric series.** For $$z\ne1$$, $$\sum_{n=0}^{N}z^n=\dfrac{1-z^{N+1}}{1-z}$$. If $$\lvert z\rvert<1$$ then $$z^{N+1}\to0$$ and $$\sum_{n\ge0}z^n=\dfrac1{1-z}$$, absolutely convergent. If $$\lvert z\rvert\ge1$$ then $$\lvert z^n\rvert\ge1$$ does not tend to $$0$$ and the series diverges.
</div>

## Tests for absolute convergence

Recall: for a real sequence $$(t_n)$$, $$\limsup t_n=\lim_{N\to\infty}\sup_{n\ge N}t_n\in[-\infty,\infty]$$.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Root and ratio tests).** Given $$\sum a_n$$, put $$\alpha=\limsup\lvert a_n\rvert^{1/n}$$.

1. If $$\alpha<1$$ the series converges absolutely; if $$\alpha>1$$ it diverges.
2. If $$a_n\ne0$$ and $$\limsup\dfrac{\lvert a_{n+1}\rvert}{\lvert a_n\rvert}<1$$ the series converges absolutely; if $$\dfrac{\lvert a_{n+1}\rvert}{\lvert a_n\rvert}\ge1$$ for all large $$n$$ it diverges.
</div>

<div class="textbook-proof" markdown="1">
(1) If $$\alpha<q<1$$ then $$\lvert a_n\rvert^{1/n}<q$$ for all $$n\ge N$$, that is $$\lvert a_n\rvert<q^n$$; compare with the geometric series. If $$\alpha>1$$ then $$\lvert a_n\rvert>1$$ for infinitely many $$n$$, so $$a_n\not\to0$$.

(2) If $$\lvert a_{n+1}\rvert\le q\lvert a_n\rvert$$ for $$n\ge N$$ with $$q<1$$, then $$\lvert a_n\rvert\le\lvert a_N\rvert q^{n-N}$$; compare with the geometric series. If $$\lvert a_{n+1}\rvert\ge\lvert a_n\rvert$$ from some index $$N$$ on, then $$\lvert a_n\rvert\ge\lvert a_N\rvert>0$$, so $$a_n\not\to0$$.
</div>

When $$\alpha=1$$ the root test is inconclusive: $$\sum1/n$$ diverges and $$\sum1/n^2$$ converges, both with $$\alpha=1$$. The root test is stronger than the ratio test: always $$\limsup\lvert a_n\rvert^{1/n}\le\limsup\lvert a_{n+1}/a_n\rvert$$ (exercise 5). The $$\limsup$$ form of the root test gives the Cauchy–Hadamard formula for the radius of convergence in Chapter 02.

## Non-absolute convergence: Dirichlet's test

<div class="textbook-lemma" markdown="1">
**Lemma 4 (Abel summation).** With $$B_n=\sum_{k=0}^{n}b_k$$ (and $$B_{-1}=0$$),

$$
\sum_{n=m}^{p}a_nb_n=a_pB_p-a_mB_{m-1}-\sum_{n=m}^{p-1}(a_{n+1}-a_n)B_n .
$$

</div>

<div class="textbook-proof" markdown="1">
Substitute $$b_n=B_n-B_{n-1}$$: $$\sum_{n=m}^{p}a_n(B_n-B_{n-1})=\sum_{n=m}^{p}a_nB_n-\sum_{n=m-1}^{p-1}a_{n+1}B_n$$, then collect the terms with the same $$B_n$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 5 (Dirichlet's test).** Let $$(a_n)$$ be a real sequence decreasing to $$0$$ and $$(b_n)$$ a complex sequence with bounded partial sums: $$\lvert B_n\rvert\le M$$ for all $$n$$. Then $$\sum a_nb_n$$ converges.
</div>

<div class="textbook-proof" markdown="1">
By Lemma 4 and $$a_n-a_{n+1}\ge0$$:

$$
\Big\lvert\sum_{n=m}^{p}a_nb_n\Big\rvert\le Ma_p+Ma_m+M\sum_{n=m}^{p-1}(a_n-a_{n+1})=Ma_p+Ma_m+M(a_m-a_p)=2Ma_m .
$$

The right-hand side is below $$\varepsilon$$ for large $$m$$; apply Theorem 1.
</div>

<div class="textbook-example" markdown="1">
**The series $$\sum_{n\ge1}z^n/n$$.** For $$\lvert z\rvert<1$$ it converges absolutely (compare with $$\sum\lvert z\rvert^n$$); for $$\lvert z\rvert>1$$ the terms do not tend to $$0$$. On the circle $$\lvert z\rvert=1$$:

- at $$z=1$$ it is the harmonic series, divergent;
- at $$z\ne1$$, $$\lvert z\rvert=1$$: take $$a_n=1/n$$, $$b_n=z^n$$. The partial sums satisfy $$\big\lvert\sum_{k=1}^{n}z^k\big\rvert=\Big\lvert\dfrac{z(1-z^n)}{1-z}\Big\rvert\le\dfrac{2}{\lvert1-z\rvert}$$, so the series converges by Theorem 5, but not absolutely.

In Chapter 03 we shall see that the sum is $$-\operatorname{Log}(1-z)$$. For instance $$\sum_{n\ge1}i^n/n=-\operatorname{Log}(1-i)=-\tfrac12\ln2+i\tfrac{\pi}{4}\approx-0.34657+0.78540\,i$$; splitting into real and imaginary parts gives the two familiar formulas $$\sum_{k\ge1}\tfrac{(-1)^k}{2k}=-\tfrac12\ln2$$ and $$1-\tfrac13+\tfrac15-\cdots=\tfrac\pi4$$.
</div>

## Rearranging and multiplying series

<div class="textbook-theorem" markdown="1">
**Theorem 6 (Rearrangement).** If $$\sum a_n$$ converges absolutely to $$S$$, then for every bijection $$\sigma:\mathbb{N}\to\mathbb{N}$$ the series $$\sum a_{\sigma(n)}$$ also converges absolutely to $$S$$.
</div>

<div class="textbook-proof" markdown="1">
Given $$\varepsilon>0$$, choose $$N$$ with $$\sum_{n>N}\lvert a_n\rvert<\varepsilon$$. Choose $$M$$ so large that $$\{0,\dots,N\}\subset\{\sigma(0),\dots,\sigma(M)\}$$. For $$p\ge M$$, the difference $$\sum_{n\le p}a_{\sigma(n)}-\sum_{n\le N}a_n$$ consists only of terms $$a_k$$ with $$k>N$$, each index at most once, so it has modulus less than $$\varepsilon$$. Since $$\big\lvert\sum_{n\le N}a_n-S\big\rvert\le\varepsilon$$, we get $$\big\lvert\sum_{n\le p}a_{\sigma(n)}-S\big\rvert<2\varepsilon$$. Absolute convergence: the partial sums of $$\sum\lvert a_{\sigma(n)}\rvert$$ are bounded by $$\sum\lvert a_n\rvert$$.
</div>

The absolute hypothesis is needed: by Riemann's theorem, a conditionally convergent real series can be rearranged to have any sum. For complex series, the set of sums obtainable by rearrangement is a point, a line or the whole plane (the Lévy–Steinitz theorem, not proved in this course).

<div class="textbook-theorem" markdown="1">
**Theorem 7 (Cauchy product).** If $$\sum a_n=A$$ and $$\sum b_n=B$$ both converge absolutely, then the series $$\sum c_n$$ with $$c_n=\sum_{k=0}^{n}a_kb_{n-k}$$ converges absolutely to $$AB$$.
</div>

<div class="textbook-proof" markdown="1">
The family $$\{a_kb_l\}_{k,l\ge0}$$ satisfies $$\sum_{k,l\le N}\lvert a_kb_l\rvert\le\big(\sum\lvert a_k\rvert\big)\big(\sum\lvert b_l\rvert\big)$$, so every arrangement of this family into a sequence gives an absolutely convergent series, and by Theorem 6 all have the same sum. Arranged by squares $$\{k,l\le N\}$$, the partial sums are $$A_NB_N\to AB$$. Arranged by diagonals $$k+l=n$$, we get $$\sum c_n$$. Hence $$\sum c_n=AB$$, and $$\sum\lvert c_n\rvert\le\sum_{k,l}\lvert a_kb_l\rvert<\infty$$.
</div>

<div class="textbook-example" markdown="1">
**Cauchy product of two geometric series.** For $$\lvert z\rvert<1$$: $$c_n=\sum_{k=0}^{n}z^kz^{n-k}=(n+1)z^n$$, so $$\sum_{n\ge0}(n+1)z^n=\dfrac{1}{(1-z)^2}$$. Check at $$z=\tfrac12$$: $$\sum(n+1)2^{-n}=4=1/(1/2)^2$$.
</div>

## Interactive

The tab "Sequences and series" draws the polyline through the partial sums $$S_0,S_1,S_2,\dots$$ of $$\sum z^n/n$$ or $$\sum z^n$$; drag $$z$$ onto the unit circle to see the partial sums spiral around the limit.

{% include interactive-frame.html
  title="Partial sums of a complex series"
  description="Drag z; the polyline joins the partial sums, the gold dot is the exact sum when the series converges."
  path="interactives/chapter01/topology_sphere.html?tab=series&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\sum_{n\ge0}\Big(\dfrac{1+i}{2}\Big)^n$$.
2. Decide convergence of $$\sum_{n\ge1}\dfrac{i^n}{\sqrt n}$$ and $$\sum_{n\ge1}\dfrac{(3+4i)^n}{6^n}$$.
3. For which $$z$$ does $$\sum_{n\ge1}\dfrac{z^n}{n^2}$$ converge? Converge absolutely?
4. Prove that $$\sum_{n\ge0}\dfrac{z^n}{n!}$$ converges absolutely for every $$z$$, and use Theorem 7 to deduce $$E(z)E(w)=E(z+w)$$ for $$E(z)=\sum z^n/n!$$.
5. Prove $$\limsup\lvert a_n\rvert^{1/n}\le\limsup\lvert a_{n+1}/a_n\rvert$$ when all $$a_n\ne0$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\big\lvert\tfrac{1+i}2\big\rvert=\tfrac{\sqrt2}2<1$$, and the sum is $$\dfrac{1}{1-\frac{1+i}{2}}=\dfrac{2}{1-i}=1+i$$.
2. First series: $$1/\sqrt n$$ decreases to $$0$$ and the partial sums of $$i^n$$ are bounded (they equal $$i$$, $$i-1$$, $$-1$$ or $$0$$), so it converges by Dirichlet's test; not absolutely. Second: $$\lvert(3+4i)/6\rvert=5/6<1$$, a geometric series converging absolutely to $$\dfrac{(3+4i)/6}{1-(3+4i)/6}=\dfrac{3+4i}{3-4i}=\dfrac{-7+24i}{25}$$.
3. $$\lvert z\rvert\le1$$: absolutely convergent since $$\sum1/n^2<\infty$$. $$\lvert z\rvert>1$$: the terms do not tend to $$0$$ (because $$\lvert z\rvert^n/n^2\to\infty$$).
4. The ratio is $$\lvert z\rvert/(n+1)\to0$$. Cauchy product: $$c_n=\sum_k\frac{z^kw^{n-k}}{k!(n-k)!}=\frac{(z+w)^n}{n!}$$ by the binomial theorem.
5. If $$\beta=\limsup\lvert a_{n+1}/a_n\rvert<q$$, then $$\lvert a_n\rvert\le Cq^n$$ for $$n\ge N$$ ($$C=\lvert a_N\rvert q^{-N}$$), so $$\lvert a_n\rvert^{1/n}\le C^{1/n}q\to q$$. Let $$q\downarrow\beta$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A complex series converges if and only if its partial sums form a Cauchy sequence; absolute convergence implies convergence.
- The root test uses $$\alpha=\limsup\lvert a_n\rvert^{1/n}$$: absolute convergence if $$\alpha<1$$, divergence if $$\alpha>1$$.
- Dirichlet's test handles non-absolute convergence, for example $$\sum z^n/n$$ on $$\lvert z\rvert=1$$, $$z\ne1$$.
- Absolutely convergent series can be rearranged and multiplied as Cauchy products without changing the sum.

</div>

The next lesson moves from sequences of numbers to complex functions and continuity.
