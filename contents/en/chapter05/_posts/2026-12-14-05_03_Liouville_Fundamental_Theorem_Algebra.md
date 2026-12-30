---
layout: post
title: "Liouville's Theorem and the Fundamental Theorem of Algebra"
chapter: '05'
order: 3
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "A bounded entire function is constant; an entire function growing no faster than a polynomial is a polynomial; every polynomial of degree n ≥ 1 has exactly n complex roots counted with multiplicity; bounding the roots by the coefficients."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- prove Liouville's theorem from Cauchy's estimates and use it to show an entire function is constant;
- prove the fundamental theorem of algebra and factor a polynomial into linear factors;
- recognise that an entire function is a polynomial from its growth;
- bound the moduli of the roots of a polynomial by its coefficients.

</div>

The function $$\sin x$$ is bounded on $$\mathbb{R}$$, infinitely differentiable, and not constant. In the complex plane this cannot happen: a function holomorphic on all of $$\mathbb{C}$$ that is bounded is constant. Indeed $$\sin(iy)=i\sinh y$$ has modulus $$\sinh y$$, for example $$\sinh3\approx10.018$$, growing like $$e^{y}/2$$. A function holomorphic on all of $$\mathbb{C}$$ is called *entire*.

## Liouville's theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Liouville).** Every bounded entire function is constant.
</div>

<div class="textbook-proof" markdown="1">
Suppose $$\lvert f\rvert\le M$$ on $$\mathbb{C}$$. For every $$a\in\mathbb{C}$$ and every $$R>0$$, Cauchy's estimate (Corollary 3 of lesson 05-02) with $$n=1$$ gives $$\lvert f'(a)\rvert\le M/R$$. Letting $$R\to\infty$$: $$f'(a)=0$$. So $$f'\equiv0$$ on the domain $$\mathbb{C}$$, and $$f$$ is constant (Corollary 2 of lesson 04-02).
</div>

The same argument with higher derivatives gives a stronger conclusion.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Extended Liouville).** If $$f$$ is entire and there are constants $$A,B\ge0$$, $$k\in\mathbb{N}$$ with $$\lvert f(z)\rvert\le A+B\lvert z\rvert^k$$ for all $$z$$, then $$f$$ is a polynomial of degree at most $$k$$.
</div>

<div class="textbook-proof" markdown="1">
For $$n>k$$, Cauchy's estimate on $$C(0,R)$$ gives $$\lvert f^{(n)}(0)\rvert\le n!\,\frac{A+BR^k}{R^n}\to0$$ as $$R\to\infty$$. So every Taylor coefficient $$c_n$$ with $$n>k$$ vanishes, and by Theorem 2 of lesson 05-02 (with $$R=\infty$$), $$f(z)=\sum_{n=0}^kc_nz^n$$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** If $$f$$ is entire and $$\operatorname{Re} f\le M$$ then $$f$$ is constant. Consider $$g=e^{f}$$: $$\lvert g\rvert=e^{\operatorname{Re} f}\le e^M$$, so $$g$$ is constant by Theorem 1. Then $$g'=f'e^f=0$$, and $$e^f\ne0$$, so $$f'\equiv0$$.
</div>

**Counterexample: holomorphy on all of $$\mathbb{C}$$ is needed.** $$f(z)=\frac1{1+z^2}$$ is holomorphic except at $$\pm i$$ and tends to $$0$$ at infinity, but is not constant. $$e^{-z^2}$$ is entire and bounded on the real axis, but $$\lvert e^{-(iy)^2}\rvert=e^{y^2}$$ is unbounded on the imaginary axis. The function $$e^z$$ is entire, never $$0$$, and unbounded: Liouville says nothing about it.

## The fundamental theorem of algebra

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Fundamental theorem of algebra).** Every polynomial $$p(z)=a_nz^n+\dots+a_1z+a_0$$ with $$n\ge1$$, $$a_n\ne0$$ and complex coefficients has at least one root in $$\mathbb{C}$$. Consequently

$$
p(z)=a_n(z-z_1)(z-z_2)\cdots(z-z_n)
$$

with $$z_1,\dots,z_n\in\mathbb{C}$$ (possibly repeated): $$p$$ has exactly $$n$$ roots counted with multiplicity.
</div>

*Proof idea.* If $$p$$ had no root, $$1/p$$ would be entire. For large $$\lvert z\rvert$$, $$\lvert p(z)\rvert$$ is about $$\lvert a_n\rvert\lvert z\rvert^n$$, so $$1/p$$ is bounded, and Liouville says it is constant.

<div class="textbook-proof" markdown="1">
For $$z\ne0$$, $$\frac{p(z)}{z^n}=a_n+\frac{a_{n-1}}z+\dots+\frac{a_0}{z^n}\to a_n$$ as $$\lvert z\rvert\to\infty$$. There is $$R$$ such that $$\lvert p(z)\rvert\ge\frac{\lvert a_n\rvert}2\lvert z\rvert^n\ge\frac{\lvert a_n\rvert}2R^n$$ for $$\lvert z\rvert\ge R$$.

Suppose $$p$$ has no root. Then $$g=1/p$$ is entire. On $$\lvert z\rvert\ge R$$: $$\lvert g\rvert\le\frac2{\lvert a_n\rvert R^n}$$. On the closed disc $$\overline{D}(0,R)$$, $$g$$ is continuous and hence bounded. So $$g$$ is bounded on $$\mathbb{C}$$ and constant by Theorem 1. Then $$p$$ is constant, contradicting $$n\ge1$$.

Factorisation: if $$p(z_1)=0$$, polynomial division by $$z-z_1$$ gives $$p(z)=(z-z_1)q(z)$$ with $$q$$ of degree $$n-1$$ and leading coefficient $$a_n$$. Induct on $$n$$.
</div>

For polynomials with real coefficients: if $$p(z_1)=0$$ then $$p(\bar z_1)=\overline{p(z_1)}=0$$, so non-real roots come in conjugate pairs, and $$p$$ factors into real linear and quadratic factors. A real polynomial of odd degree always has a real root.

<div class="textbook-example" markdown="1">
**Example 2.** $$z^4+4=0$$ when $$z^4=4e^{i\pi}$$, i.e. $$z=\sqrt2\,e^{i(\pi/4+k\pi/2)}$$, $$k=0,1,2,3$$, giving the four roots $$\pm1\pm i$$. Pairing conjugates:

$$
z^4+4=(z^2-2z+2)(z^2+2z+2).
$$

</div>

{% include reel.html src="liouville-fta-obsidian3d.mp4" caption="3D visual proof of Liouville's Theorem & the Fundamental Theorem of Algebra (34 s): inverting √|p(z)| to 1/√|p(z)| — if p had no roots, overlapping mean-value discs would force f = 1/p completely flat under M, a contradiction." %}

## Where the roots are

The proof above also gives quantitative information.

<div class="textbook-theorem" markdown="1">
**Proposition 4 (Cauchy's bound for roots).** Every root of $$p(z)=a_nz^n+\dots+a_0$$ ($$a_n\ne0$$) satisfies

$$
\lvert z\rvert\le1+\max_{0\le k<n}\frac{\lvert a_k\rvert}{\lvert a_n\rvert}.
$$

</div>

<div class="textbook-proof" markdown="1">
Let $$m=\max_{k<n}\lvert a_k/a_n\rvert$$ and suppose $$\lvert z\rvert>1+m$$, so $$\lvert z\rvert>1$$. Then

$$
\Big\lvert\frac{p(z)}{a_nz^n}\Big\rvert\ge1-m\Big(\frac1{\lvert z\rvert}+\dots+\frac1{\lvert z\rvert^n}\Big)>1-\frac{m}{\lvert z\rvert-1}>0,
$$

so $$p(z)\ne0$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** For $$p(z)=z^3-2z+2$$ the bound gives $$\lvert z\rvert\le3$$. Numerically: one real root $$z_1\approx-1.7693$$ and a conjugate pair $$z_{2,3}\approx0.8846\pm0.5897i$$ (modulus $$\approx1.0632$$). Check: the three roots sum to $$0$$ (the coefficient of $$z^2$$) and their product is $$-2$$.
</div>

The fundamental theorem of algebra only says that roots exist; it does not say how to find them. Chapter 08 counts the roots inside a disc with the argument principle, and lesson 04-09 already gave a way to find roots with contour integrals.

## Interactive

The "Cauchy estimate" tab compares $$\lvert f^{(n)}(a)\rvert$$ with the bound $$n!\,M(R)/R^n$$ as the radius $$R$$ changes. For a nonconstant entire function such as $$e^z$$ or $$\sin z$$, $$M(R)$$ grows quickly, so the bound for $$n=1$$ does not tend to $$0$$ as $$R\to\infty$$; if $$f$$ is bounded by $$M$$, the bound $$M/R$$ tends to $$0$$, and that is exactly the proof of Theorem 1.

{% include interactive-frame.html
  title="Cauchy estimate"
  description="Drag the radius R; compare |f⁽ⁿ⁾(a)| with n!·M(R)/Rⁿ and find the R giving the best bound."
  path="interactives/chapter05/cauchy.html?tab=estimate&lang=en"
  height="660px"
%}

## Exercises

1. Let $$f$$ be entire with $$\lvert f(z)\rvert\ge1$$ for all $$z$$. Prove $$f$$ is constant.
2. Let $$f$$ be entire with $$\lvert f(z)\rvert\le A+B\lvert z\rvert^{3/2}$$. Prove $$f$$ is a polynomial of degree at most $$1$$.
3. Let $$f$$ be entire with $$f(z+1)=f(z)$$ and $$f(z+i)=f(z)$$ for all $$z$$. Prove $$f$$ is constant.
4. Let $$f$$ be entire with image $$f(\mathbb{C})$$ disjoint from a disc $$D(w_0,\varepsilon)$$. Prove $$f$$ is constant.
5. Factor $$z^4+1$$ into two quadratics with real coefficients.
6. Using Proposition 4, prove that every root of $$z^5+z+1$$ lies in $$\overline{D}(0,2)$$. Check that $$z^2+z+1$$ is a factor.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$1/f$$ is entire and $$\lvert1/f\rvert\le1$$.
2. Theorem 2 via Cauchy's estimate: for $$n\ge2$$, $$\lvert f^{(n)}(0)\rvert\le n!\,(A+BR^{3/2})/R^n\to0$$.
3. $$f$$ is determined by its values on the closed square $$[0,1]\times[0,1]$$, which is compact, so $$f$$ is bounded.
4. $$g=\frac1{f-w_0}$$ is entire and $$\lvert g\rvert\le1/\varepsilon$$, so $$g$$ is constant, hence so is $$f$$.
5. The roots are $$e^{\pm i\pi/4}$$, $$e^{\pm3i\pi/4}$$; pairing: $$z^4+1=(z^2-\sqrt2z+1)(z^2+\sqrt2z+1)$$.
6. $$m=1$$, so $$\lvert z\rvert\le2$$. Polynomial division: $$z^5+z+1=(z^2+z+1)(z^3-z^2+1)$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Liouville:** a bounded entire function is constant; an entire function with $$\lvert f\rvert\le A+B\lvert z\rvert^k$$ is a polynomial of degree $$\le k$$.
- **Fundamental theorem of algebra:** a polynomial of degree $$n\ge1$$ has exactly $$n$$ complex roots counted with multiplicity.
- The roots of $$p$$ lie in the disc of radius $$1+\max_k\lvert a_k/a_n\rvert$$.
- Over $$\mathbb{R}$$ there is no analogue: $$\sin x$$ is bounded but $$\sin z$$ is not.

</div>
