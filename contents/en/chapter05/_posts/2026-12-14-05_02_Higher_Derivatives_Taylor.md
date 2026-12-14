---
layout: post
title: "Higher Derivatives and Taylor Series"
chapter: '05'
order: 2
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "A holomorphic function is infinitely differentiable, with an integral formula for every derivative; it equals its Taylor series on every disc inside the domain; the radius of convergence is the distance to the nearest singular point; Cauchy's estimates."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- write Cauchy's integral formula for the $$n$$-th derivative and use it to evaluate integrals;
- prove that a holomorphic function on a disc equals the sum of its Taylor series on the whole disc;
- predict the radius of convergence of a Taylor series without computing coefficients;
- use Cauchy's estimates to bound derivatives.

</div>

In Chapter 02 we defined holomorphic functions only by the existence of $$f'$$ at each point, and saw (lesson 02-05) that every power series is holomorphic in its disc of convergence. This lesson proves the converse: every holomorphic function is the sum of a power series around each point. So "holomorphic" and "analytic" describe the same class of functions.

## Derivatives of all orders

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Cauchy's formula for derivatives).** Let $$f$$ be holomorphic on an open set $$\Omega$$. Then $$f$$ has derivatives of all orders on $$\Omega$$, each $$f^{(n)}$$ is holomorphic, and if $$\overline{D}(a,r)\subset\Omega$$ then for every $$z\in D(a,r)$$:

$$
f^{(n)}(z)=\frac{n!}{2\pi i}\oint_{C(a,r)}\frac{f(w)}{(w-z)^{n+1}}\,dw .
$$

</div>

<div class="textbook-proof" markdown="1">
Induction on $$n$$. For $$n=0$$ this is Theorem 1 of lesson 05-01. Assume the formula for $$n$$. By Lemma 3 of lesson 05-01, applied with $$\varphi=\frac{n!}{2\pi i}f$$ on $$C(a,r)$$ and $$m=n+1$$, the right-hand side is holomorphic on $$D(a,r)$$ with derivative

$$
\frac{n!}{2\pi i}(n+1)\oint_{C(a,r)}\frac{f(w)}{(w-z)^{n+2}}\,dw=\frac{(n+1)!}{2\pi i}\oint_{C(a,r)}\frac{f(w)}{(w-z)^{n+2}}\,dw,
$$

which is the formula for $$n+1$$.
</div>

A surprising consequence: assuming only that $$f'$$ exists at each point, we get $$f'$$ continuous, $$f''$$ existing, and so on forever. In real analysis, $$x\lvert x\rvert$$ is differentiable on $$\mathbb{R}$$ but its derivative $$2\lvert x\rvert$$ is not differentiable at $$0$$.

Also: if $$f=u+iv$$ is holomorphic then $$u,v$$ are of class $$C^\infty$$. Lesson 02-04 had to assume $$u,v\in C^2$$ to prove they are harmonic; that assumption is now unnecessary.

<div class="textbook-example" markdown="1">
**Example 1.** Compute $$\displaystyle\oint_{C(0,2)}\frac{e^z}{(z-1)^3}\,dz$$. With $$f(z)=e^z$$, $$n=2$$, $$z=1$$:

$$
\oint_{C(0,2)}\frac{e^z}{(z-1)^3}\,dz=\frac{2\pi i}{2!}f''(1)=\pi i\,e\approx8.5397\,i .
$$

</div>

<div class="textbook-example" markdown="1">
**Example 2.** Compute $$\oint_{C(0,1)}\frac{\sin z}{z^4}\,dz$$. With $$f=\sin$$, $$n=3$$, $$z=0$$: $$f'''(0)=-\cos0=-1$$, so the integral is $$\frac{2\pi i}{3!}\cdot(-1)=-\frac{\pi i}{3}$$.
</div>

## Taylor series

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Taylor expansion).** Let $$f$$ be holomorphic on a disc $$D(a,R)$$ ($$R=\infty$$ allowed). Then for every $$z\in D(a,R)$$:

$$
f(z)=\sum_{n=0}^\infty c_n(z-a)^n,\qquad c_n=\frac{f^{(n)}(a)}{n!}=\frac1{2\pi i}\oint_{C(a,\rho)}\frac{f(w)}{(w-a)^{n+1}}\,dw\quad(0<\rho<R),
$$

and the series converges uniformly on every closed disc $$\overline{D}(a,\rho)$$, $$\rho<R$$.
</div>

*Proof idea.* Expand the factor $$\frac1{w-z}$$ in Cauchy's formula as a geometric series in $$\frac{z-a}{w-a}$$, then integrate term by term.

<div class="textbook-proof" markdown="1">
Fix $$z\in D(a,R)$$ and choose $$\rho$$ with $$\lvert z-a\rvert<\rho<R$$. For $$w\in C(a,\rho)$$ put $$q=\frac{\lvert z-a\rvert}{\rho}<1$$:

$$
\frac1{w-z}=\frac1{(w-a)\big(1-\frac{z-a}{w-a}\big)}=\sum_{n=0}^\infty\frac{(z-a)^n}{(w-a)^{n+1}},
$$

and the $$n$$-th term has modulus $$q^n/\rho$$, so the series converges uniformly in $$w\in C(a,\rho)$$ (Weierstrass M-test, lesson 01-04). Multiply by $$\frac{f(w)}{2\pi i}$$, which is bounded on $$C(a,\rho)$$, and integrate term by term (Corollary 4 of lesson 04-01):

$$
f(z)=\frac1{2\pi i}\oint_{C(a,\rho)}\frac{f(w)}{w-z}\,dw=\sum_{n=0}^\infty\Big(\frac1{2\pi i}\oint_{C(a,\rho)}\frac{f(w)}{(w-a)^{n+1}}\,dw\Big)(z-a)^n .
$$

By Theorem 1 the coefficient in brackets is $$f^{(n)}(a)/n!$$, independent of $$\rho$$. This power series converges at every point of $$D(a,R)$$, so its radius of convergence is $$\ge R$$, and it converges uniformly on smaller closed discs (lesson 02-05).
</div>

<div class="textbook-statement" markdown="1">
**Reading off the radius of convergence.** If $$f$$ is holomorphic on a domain $$\Omega$$ and $$a\in\Omega$$, the Taylor series of $$f$$ at $$a$$ converges to $$f$$ at least on the largest disc centred at $$a$$ contained in $$\Omega$$. For rational functions, or quotients of entire functions, the radius of convergence is exactly the distance from $$a$$ to the nearest singular point (there $$\lvert f\rvert\to\infty$$, so the series cannot converge any further).
</div>

<div class="textbook-example" markdown="1">
**Example 3 (a mystery of real analysis).** The function $$\frac1{1+x^2}$$ is smooth on the whole real line, but its Taylor series at $$0$$, $$1-x^2+x^4-x^6+\dots$$, converges only for $$\lvert x\rvert<1$$. Seen from the complex plane, the reason appears: $$\frac1{1+z^2}$$ has poles at $$\pm i$$, at distance exactly $$1$$ from $$0$$.
</div>

<div class="textbook-example" markdown="1">
**Example 4.** $$\tan z=\frac{\sin z}{\cos z}$$ is holomorphic except at the zeros $$\frac\pi2+k\pi$$ of $$\cos$$. The Taylor series at $$0$$,

$$
\tan z=z+\frac{z^3}{3}+\frac{2z^5}{15}+\frac{17z^7}{315}+\cdots,
$$

has radius of convergence $$\frac\pi2$$, and nobody had to find a general formula for the coefficients. Similarly $$\frac{z}{e^z-1}=1-\frac z2+\frac{z^2}{12}-\frac{z^4}{720}+\cdots$$ (coefficients related to the Bernoulli numbers) has radius $$2\pi$$: at $$z=0$$ the singularity is removable, and the true singular points are $$\pm2\pi i,\pm4\pi i,\dots$$
</div>

**Counterexample: real analysis has no such theorem.** The function $$\phi(x)=e^{-1/x^2}$$ ($$\phi(0)=0$$) is in $$C^\infty(\mathbb{R})$$ and all its derivatives at $$0$$ vanish, so its Taylor series at $$0$$ is the zero series, which differs from $$\phi$$ at every $$x\ne0$$. On the imaginary axis, $$e^{-1/(iy)^2}=e^{1/y^2}\to\infty$$ as $$y\to0$$: the complex function $$e^{-1/z^2}$$ has an essential singularity at $$0$$ (Chapter 06) and is not holomorphic there.

## Cauchy's estimates

<div class="textbook-theorem" markdown="1">
**Corollary 3 (Cauchy's estimates).** If $$f$$ is holomorphic on an open set containing $$\overline{D}(a,r)$$ and $$\lvert f\rvert\le M$$ on $$C(a,r)$$, then

$$
\lvert f^{(n)}(a)\rvert\le\frac{n!\,M}{r^n},\qquad n=0,1,2,\dots
$$

</div>

<div class="textbook-proof" markdown="1">
Theorem 1 with $$z=a$$ and the $$ML$$ inequality: $$\lvert f^{(n)}(a)\rvert\le\frac{n!}{2\pi}\cdot\frac{M}{r^{n+1}}\cdot2\pi r$$.
</div>

The estimate says something strange: knowing only that $$\lvert f\rvert$$ is bounded on a circle, every derivative at the centre is bounded. Equivalently, the Taylor coefficients satisfy $$\lvert c_n\rvert\le M/r^n$$.

<div class="textbook-example" markdown="1">
**Example 5.** For $$f=e^z$$, $$a=0$$: $$M(r)=\max_{C(0,r)}\lvert e^z\rvert=e^r$$, so $$1=\lvert f^{(n)}(0)\rvert\le n!\,e^r/r^n$$ for every $$r$$. The right side is smallest at $$r=n$$, giving $$n!\,e^n/n^n$$: equal to $$e\approx2.718$$ for $$n=1$$, $$\approx5.699$$ for $$n=5$$, $$\approx7.993$$ for $$n=10$$. By Stirling's formula the right side grows like $$\sqrt{2\pi n}$$: the estimate has the right order of magnitude but is not sharp.
</div>

## Interactive

The "Taylor series" tab colours the plane by the error $$\lvert f-S_N\rvert$$ of the partial sum of degree $$N$$, together with the circle of convergence whose radius is the distance to the nearest singular point. The coefficients are computed by a discrete Cauchy integral on a smaller circle.

{% include interactive-frame.html
  title="Taylor series"
  description="Partial sums S_N around a draggable centre a; the small-error region fills the disc of convergence as N grows."
  path="interactives/chapter05/cauchy.html?tab=taylor&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\oint_{C(0,2)}\dfrac{e^{2z}}{(z-1)^4}\,dz$$.
2. Without computing coefficients, find the radius of convergence of the Taylor series at $$0$$ of $$\dfrac{1}{z^2-2z+2}$$.
3. Prove that the Taylor coefficients at $$0$$ of $$\dfrac1{1-z-z^2}$$ are the Fibonacci numbers $$1,1,2,3,5,8,\dots$$ and find the radius of convergence.
4. Let $$f$$ be entire with $$\lvert f(z)\rvert\le e^{\lvert z\rvert}$$. Prove $$\lvert f^{(n)}(0)\rvert\le n!\,(e/n)^n$$.
5. Let $$f$$ be holomorphic on $$\mathbb{D}$$ with $$\lvert f\rvert\le1$$. Prove $$\lvert f'(0)\rvert\le1$$ and find an $$f$$ with equality.
6. What is the radius of the Taylor series of $$\operatorname{Log}(1+z)$$ at $$0$$? And of the Taylor series of $$\operatorname{Log} z$$ at $$a=-1+i$$ (principal branch)?

<details markdown="1">
<summary>Answers and hints</summary>

1. $$f(z)=e^{2z}$$, $$n=3$$: $$f'''(1)=8e^2$$, integral $$\frac{2\pi i}{3!}8e^2=\frac{8\pi i\,e^2}{3}\approx61.9024\,i$$.
2. The roots of the denominator are $$1\pm i$$, at distance $$\sqrt2$$ from $$0$$.
3. From $$(1-z-z^2)\sum c_nz^n=1$$: $$c_0=1$$, $$c_1-c_0=0$$, $$c_n=c_{n-1}+c_{n-2}$$ for $$n\ge2$$. The roots of $$1-z-z^2$$ are $$\frac{-1\pm\sqrt5}{2}$$; the one nearest $$0$$ has modulus $$\frac{\sqrt5-1}{2}\approx0.618$$, which is the radius.
4. Corollary 3 with $$M=e^r$$, then choose $$r=n$$.
5. Corollary 3 on $$C(0,r)$$, $$r<1$$: $$\lvert f'(0)\rvert\le1/r$$; let $$r\to1$$. Equality for $$f(z)=z$$.
6. $$\operatorname{Log}(1+z)$$ is holomorphic on $$\mathbb{C}\setminus(-\infty,-1]$$, the largest disc centred at $$0$$ has radius $$1$$, and $$-1$$ is a branch point: radius $$1$$. For $$\operatorname{Log} z$$ at $$-1+i$$: the distance to the cut $$(-\infty,0]$$ is $$1$$, but the series converges to another branch of $$\log$$ on a larger disc; the radius is exactly the distance to the branch point $$0$$, namely $$\sqrt2$$. On the part of the disc below the cut, the sum of the series differs from $$\operatorname{Log} z$$ by $$2\pi i$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$f^{(n)}(z)=\frac{n!}{2\pi i}\oint\frac{f(w)}{(w-z)^{n+1}}dw$$: holomorphic functions are infinitely differentiable.
- A holomorphic function on $$D(a,R)$$ equals its Taylor series on the whole disc; holomorphic and analytic are the same.
- The radius of convergence is at least the distance from the centre to the boundary of the domain of holomorphy.
- **Cauchy's estimates:** $$\lvert f^{(n)}(a)\rvert\le n!\,M/r^n$$.

</div>
