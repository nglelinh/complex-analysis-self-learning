---
layout: post
title: "Morera's Theorem and Uniform Limits"
chapter: '05'
order: 4
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "A continuous function whose integral over every triangle is 0 is holomorphic; a locally uniform limit of holomorphic functions is holomorphic and the derivatives converge too (Weierstrass); functions defined by series and by integrals depending on a parameter."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- prove and use Morera's theorem to check that a function is holomorphic without computing a derivative;
- prove that a locally uniform limit of holomorphic functions is holomorphic, and that derivatives converge as well;
- prove that functions given by series (such as the zeta function) or by integrals depending on a parameter are holomorphic.

</div>

So far, to know that a function is holomorphic we had to compute its derivative. But many important functions are given by limits, series or integrals, and their derivatives cannot be computed directly. Morera's theorem is the converse of Goursat's theorem: it lets us check holomorphy with integrals, and integrals pass easily through uniform limits.

## Morera's theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Morera).** Let $$f$$ be continuous on an open set $$\Omega$$. If $$\oint_{\partial T}f(z)\,dz=0$$ for every triangle $$T\subset\Omega$$, then $$f$$ is holomorphic on $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Holomorphy is a local property, so it suffices to consider $$f$$ on a disc $$D=D(c,r)\subset\Omega$$. Put $$F(z)=\int_{[c,z]}f(w)\,dw$$ for $$z\in D$$. As in the proof of Theorem 1 of lesson 04-04 (which uses only the vanishing of triangle integrals and the continuity of $$f$$), $$F$$ is holomorphic on $$D$$ with $$F'=f$$. By Theorem 1 of lesson 05-02, the derivative of a holomorphic function is holomorphic. So $$f=F'$$ is holomorphic on $$D$$.
</div>

Combined with Goursat: a continuous function on $$\Omega$$ is holomorphic if and only if its integral over every triangle in $$\Omega$$ is $$0$$. Continuity is needed: the function $$f(z)=1/z^2$$ on $$\mathbb{C}\setminus\{0\}$$, with $$f(0)=0$$ added, has integral $$0$$ over every triangle whose boundary avoids the origin (because $$-1/z$$ is a primitive on $$\mathbb{C}\setminus\{0\}$$), but it is not continuous at $$0$$, so not holomorphic there.

<div class="textbook-example" markdown="1">
**Example 1 (continuous, holomorphic off a line).** Let $$f$$ be continuous on $$\Omega$$ and holomorphic on $$\Omega\setminus L$$, where $$L$$ is a line. Then $$f$$ is holomorphic on $$\Omega$$. Reason: for a triangle $$T$$ meeting $$L$$, cut $$T$$ into triangles and quadrilaterals with one side on $$L$$; push that side off $$L$$ by a distance $$\varepsilon$$; the integral over the pushed piece is $$0$$ by Goursat, and as $$\varepsilon\to0$$ the integrals converge by uniform continuity of $$f$$ on $$T$$. Morera finishes. This result is the main step of the Schwarz reflection principle (lesson 11-04).
</div>

## Uniform limits of holomorphic functions

<div class="textbook-definition" markdown="1">
**Definition 1 (Locally uniform convergence).** A sequence $$f_n$$ *converges locally uniformly* to $$f$$ in $$\Omega$$ if $$f_n\to f$$ uniformly on every compact set $$K\subset\Omega$$. Equivalently: every point of $$\Omega$$ has a closed disc in $$\Omega$$ on which the convergence is uniform.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Weierstrass).** Let $$f_n$$ be holomorphic on $$\Omega$$ with $$f_n\to f$$ locally uniformly in $$\Omega$$. Then $$f$$ is holomorphic on $$\Omega$$, and for every $$k\ge1$$, $$f_n^{(k)}\to f^{(k)}$$ locally uniformly in $$\Omega$$.
</div>

*Proof idea.* Triangle integrals pass through uniform limits, so $$f$$ satisfies Morera. For derivatives, Cauchy's formula expresses $$f_n^{(k)}$$ through the values of $$f_n$$ on a circle, so uniform convergence of $$f_n$$ on the circle gives uniform convergence of $$f_n^{(k)}$$ inside.

<div class="textbook-proof" markdown="1">
$$f$$ is continuous, being a uniform limit of continuous functions on each closed disc (lesson 01-04). For a triangle $$T\subset\Omega$$, $$\partial T$$ is compact, so $$\oint_{\partial T}f=\lim_n\oint_{\partial T}f_n=0$$ (Corollary 4 of lesson 04-01 and Goursat). By Theorem 1, $$f$$ is holomorphic.

Let $$\overline{D}(a,2r)\subset\Omega$$. For $$z\in\overline{D}(a,r)$$ and $$w\in C(a,2r)$$: $$\lvert w-z\rvert\ge r$$. Theorem 1 of lesson 05-02 gives

$$
\big\lvert f_n^{(k)}(z)-f^{(k)}(z)\big\rvert=\Big\lvert\frac{k!}{2\pi i}\oint_{C(a,2r)}\frac{f_n(w)-f(w)}{(w-z)^{k+1}}\,dw\Big\rvert\le\frac{k!\,2r}{r^{k+1}}\max_{C(a,2r)}\lvert f_n-f\rvert\longrightarrow0
$$

uniformly in $$z\in\overline{D}(a,r)$$. Every compact set is covered by finitely many such discs $$D(a,r)$$.
</div>

**Counterexample 1: real analysis has no such theorem.** By the Weierstrass approximation theorem there are polynomials converging uniformly to $$\lvert x\rvert$$ on $$[-1,1]$$, but the limit is not differentiable at $$0$$. Over $$\mathbb{C}$$ this is impossible: no sequence of polynomials converges uniformly to $$\bar z$$ on $$\overline{\mathbb{D}}$$, since the limit would have to be holomorphic on $$\mathbb{D}$$.

**Counterexample 2: "locally" is needed.** $$f_n(z)=z^n/n$$ converges uniformly to $$0$$ on all of $$\mathbb{D}$$, but $$f_n'(z)=z^{n-1}$$ does not converge uniformly on $$\mathbb{D}$$ (since $$\sup_{\mathbb{D}}\lvert z^{n-1}\rvert=1$$). On each closed disc $$\overline{D}(0,\rho)$$, $$\rho<1$$, we do have $$\lvert f_n'\rvert\le\rho^{n-1}\to0$$, exactly as Theorem 2 says.

## Functions given by series and by integrals

<div class="textbook-theorem" markdown="1">
**Corollary 3.** If $$f_n$$ are holomorphic on $$\Omega$$ and $$\sum f_n$$ converges locally uniformly, then the sum $$F=\sum f_n$$ is holomorphic and $$F^{(k)}=\sum f_n^{(k)}$$ (term-by-term differentiation).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (the zeta function).** For $$\operatorname{Re} s\ge\sigma>1$$: $$\lvert n^{-s}\rvert=n^{-\operatorname{Re} s}\le n^{-\sigma}$$ and $$\sum n^{-\sigma}<\infty$$. By the M-test, $$\zeta(s)=\sum_{n\ge1}n^{-s}$$ converges uniformly on each half-plane $$\operatorname{Re} s\ge\sigma$$, so it is holomorphic on $$\operatorname{Re} s>1$$, with

$$
\zeta'(s)=-\sum_{n=2}^\infty\frac{\ln n}{n^s} .
$$

Numerically: $$\zeta(2)=\frac{\pi^2}{6}\approx1.644934$$ and $$\zeta'(2)\approx-0.937548$$. Chapter 13 continues $$\zeta$$ to the whole plane except $$s=1$$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 4 (Integrals depending on a parameter).** Let $$\varphi(z,t)$$ be continuous on $$\Omega\times[\alpha,\beta]$$ and holomorphic in $$z$$ for each $$t$$. Then $$F(z)=\int_\alpha^\beta\varphi(z,t)\,dt$$ is holomorphic on $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
$$F$$ is continuous (uniform continuity on $$\overline{D}\times[\alpha,\beta]$$ for each closed disc $$\overline{D}\subset\Omega$$). For a triangle $$T$$ in a closed disc $$\overline{D}\subset\Omega$$, exchange the order of integration (continuous integrand on a compact set): $$\oint_{\partial T}F\,dz=\int_\alpha^\beta\Big(\oint_{\partial T}\varphi(z,t)\,dz\Big)dt=0$$ by Goursat. Morera finishes. Applying this on discs, $$F$$ is holomorphic on $$\Omega$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $$F(z)=\int_0^1e^{zt}\,dt$$ is entire by Corollary 4. Directly: $$F(z)=\frac{e^z-1}{z}$$ for $$z\ne0$$ and $$F(0)=1$$. This proves that the singularity of $$\frac{e^z-1}z$$ at $$0$$ is removable, and $$F'(0)=\int_0^1t\,dt=\frac12$$, matching the expansion $$\frac{e^z-1}{z}=1+\frac z2+\frac{z^2}6+\cdots$$.
</div>

## Interactive

The "Taylor series" tab of lesson 05-02 also illustrates Theorem 2: the partial sums $$S_N$$ are polynomials converging uniformly on every closed disc smaller than the disc of convergence, and the small-error region fills that disc but never crosses the circle of convergence.

{% include interactive-frame.html
  title="Taylor series"
  description="The partial sums S_N converge uniformly on closed discs inside the disc of convergence."
  path="interactives/chapter05/cauchy.html?tab=taylor&lang=en"
  height="660px"
%}

## Exercises

1. Let $$f$$ be continuous on $$\mathbb{C}$$ and holomorphic on $$\mathbb{C}\setminus\mathbb{R}$$. Prove $$f$$ is entire.
2. Is there a sequence of polynomials $$p_n$$ converging uniformly to $$1/z$$ on the circle $$C(0,1)$$?
3. Prove that $$F(z)=\sum_{n\ge1}\dfrac{z^n}{n^2}$$ converges uniformly on $$\overline{\mathbb{D}}$$ and is holomorphic on $$\mathbb{D}$$, but $$F'$$ is unbounded on $$\mathbb{D}$$.
4. Prove that $$G(z)=\sum_{n\in\mathbb{Z}}\dfrac{1}{(z-n)^2}$$ is holomorphic on $$\mathbb{C}\setminus\mathbb{Z}$$. Given $$G(z)=\dfrac{\pi^2}{\sin^2\pi z}$$ (lesson 13-03), compute $$\sum_{n\in\mathbb{Z}}\frac{1}{(2n-1)^2}$$.
5. Prove that $$\Gamma(z)=\int_0^\infty t^{z-1}e^{-t}\,dt$$ is holomorphic on $$\operatorname{Re} z>0$$. (Hint: $$\Gamma=\lim_n\int_{1/n}^nt^{z-1}e^{-t}dt$$, uniformly on strips $$a\le\operatorname{Re} z\le b$$ with $$0<a<b$$.)
6. Let $$f_n(z)=\big(1+\frac zn\big)^n$$. Given that $$f_n\to e^z$$ locally uniformly, deduce $$\big(1+\frac zn\big)^{n-1}\to e^z$$ locally uniformly.

<details markdown="1">
<summary>Answers and hints</summary>

1. Example 1 with $$L=\mathbb{R}$$.
2. No. If there were, $$\oint_{C(0,1)}p_n\,dz=0$$ would converge to $$\oint_{C(0,1)}\frac{dz}z=2\pi i$$.
3. $$\lvert z^n/n^2\rvert\le1/n^2$$ on $$\overline{\mathbb{D}}$$. On $$\mathbb{D}$$: $$F'(z)=\sum_{n\ge1}\frac{z^{n-1}}n=-\frac{\operatorname{Log}(1-z)}{z}$$, and $$F'(x)\to+\infty$$ as $$x\to1^-$$.
4. On a closed disc $$\overline{D}(a,r)$$ containing no integer, for large $$\lvert n\rvert$$ we have $$\lvert z-n\rvert\ge\lvert n\rvert/2$$, so the series is dominated by $$\sum4/n^2$$. At $$z=\frac12$$: $$\sum_n\frac1{(\frac12-n)^2}=4\sum_n\frac1{(2n-1)^2}=\pi^2$$, so the sum is $$\frac{\pi^2}4$$ (sum over all $$n\in\mathbb{Z}$$; the sum over $$n\ge1$$ is $$\frac{\pi^2}8$$).
5. Each $$\int_{1/n}^n$$ is entire by Corollary 4. For $$a\le\operatorname{Re} z\le b$$: $$\lvert t^{z-1}e^{-t}\rvert\le t^{a-1}e^{-t}$$ for $$t\le1$$ and $$\le t^{b-1}e^{-t}$$ for $$t\ge1$$, both integrable, so the tails tend to $$0$$ uniformly. Apply Theorem 2.
6. $$f_n'(z)=\big(1+\frac zn\big)^{n-1}$$, and Theorem 2 gives $$f_n'\to(e^z)'=e^z$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Morera:** a continuous function with zero integral over every triangle is holomorphic.
- **Weierstrass:** a locally uniform limit of holomorphic functions is holomorphic; all derivatives converge too.
- Locally uniformly convergent series of holomorphic functions can be differentiated term by term; parameter integrals of holomorphic functions are holomorphic.
- Over $$\mathbb{R}$$, a uniform limit of polynomials need not be differentiable; over $$\mathbb{C}$$ it must be holomorphic.

</div>
