---
layout: post
title: "Review of Real Analysis Used in the Course"
chapter: '00'
order: 5
lang: en
categories:
- chapter00
lesson_type: optional
excerpt: "Suprema and completeness, completeness of the complex plane, uniform convergence, integrals of complex-valued functions with the modulus inequality, and Green's theorem."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- state the completeness axiom of $$\mathbb{R}$$ and deduce that every Cauchy sequence in $$\mathbb{C}$$ converges;
- distinguish pointwise from uniform convergence and prove that a uniform limit of continuous functions is continuous;
- integrate complex-valued functions and prove $$\lvert\int f\rvert\le\int\lvert f\rvert$$;
- state Green's theorem with all its hypotheses and use it to compute areas.

</div>

This lesson collects the real-analysis tools that later chapters use. Readers who know single- and multivariable calculus well can skim it; full treatments are in the calculus course. Results with short proofs are proved here; long ones are stated with their hypotheses made explicit.

## Suprema and completeness

Let $$S\subset\mathbb{R}$$ be non-empty. A number $$M$$ is an upper bound of $$S$$ if $$s\le M$$ for all $$s\in S$$. The *supremum* $$\sup S$$ is the least upper bound; the *infimum* $$\inf S$$ is the greatest lower bound. Unlike a maximum, $$\sup S$$ need not belong to $$S$$: $$\sup\{1-1/n:n\ge1\}=1$$ but $$1$$ is not in the set.

<div class="textbook-statement" markdown="1">
**Completeness axiom of $$\mathbb{R}$$.** Every non-empty subset of $$\mathbb{R}$$ that is bounded above has a supremum in $$\mathbb{R}$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Bounded monotone sequences).** Every non-decreasing real sequence that is bounded above converges, and its limit equals the supremum of the set of its terms.
</div>

<div class="textbook-proof" markdown="1">
Let $$L=\sup\{a_n\}$$ (it exists by the completeness axiom). For $$\varepsilon>0$$, $$L-\varepsilon$$ is not an upper bound, so there is $$N$$ with $$a_N>L-\varepsilon$$. The sequence is non-decreasing, so for $$n\ge N$$: $$L-\varepsilon<a_N\le a_n\le L$$, that is, $$\lvert a_n-L\rvert<\varepsilon$$.
</div>

## $$\mathbb{C}$$ is complete

A sequence $$(z_n)\subset\mathbb{C}$$ is a *Cauchy sequence* if for every $$\varepsilon>0$$ there is $$N$$ with $$\lvert z_m-z_n\rvert<\varepsilon$$ for $$m,n\ge N$$. We use the real-analysis facts that every real Cauchy sequence converges and every bounded real sequence has a convergent subsequence (Bolzano–Weierstrass).

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Completeness and Bolzano–Weierstrass in $$\mathbb{C}$$).**

1. A sequence $$z_n=x_n+iy_n$$ converges to $$z=x+iy$$ if and only if $$x_n\to x$$ and $$y_n\to y$$.
2. Every Cauchy sequence in $$\mathbb{C}$$ converges.
3. Every bounded sequence in $$\mathbb{C}$$ has a convergent subsequence.
</div>

<div class="textbook-proof" markdown="1">
1. By Theorem 2 item 5 of Lesson 1: $$\max(\lvert x_n-x\rvert,\lvert y_n-y\rvert)\le\lvert z_n-z\rvert\le\lvert x_n-x\rvert+\lvert y_n-y\rvert$$. The right side tends to $$0$$ if both coordinates converge; the left side tends to $$0$$ if $$z_n\to z$$.

2. The same inequality shows that $$(x_n)$$ and $$(y_n)$$ are real Cauchy sequences, hence converge to $$x$$ and $$y$$; by item 1, $$z_n\to x+iy$$.

3. If $$\lvert z_n\rvert\le M$$ then $$(x_n)$$ is bounded, so it has a subsequence $$x_{n_k}\to x$$. The sequence $$(y_{n_k})$$ is also bounded, so it has a subsequence $$y_{n_{k_j}}\to y$$, while $$x_{n_{k_j}}\to x$$. By item 1, $$z_{n_{k_j}}\to x+iy$$.
</div>

## Uniform convergence

<div class="textbook-definition" markdown="1">
**Definition 1 (Pointwise and uniform convergence).** Let $$f_n,f:E\to\mathbb{C}$$. The sequence $$f_n$$ *converges pointwise* to $$f$$ on $$E$$ if $$f_n(x)\to f(x)$$ for each $$x\in E$$. It *converges uniformly* if for every $$\varepsilon>0$$ there is $$N$$ (independent of $$x$$) with $$\lvert f_n(x)-f(x)\rvert<\varepsilon$$ for all $$x\in E$$ and $$n\ge N$$; equivalently $$\sup_{x\in E}\lvert f_n(x)-f(x)\rvert\to0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Uniform limits of continuous functions).** If $$f_n:E\to\mathbb{C}$$ are continuous and $$f_n\to f$$ uniformly on $$E$$, then $$f$$ is continuous.
</div>

<div class="textbook-proof" markdown="1">
**Idea.** The $$\varepsilon/3$$ technique: $$f$$ and $$f_n$$ are uniformly close, and $$f_n$$ is continuous at the point in question.

Take $$x_0\in E$$ and $$\varepsilon>0$$. Choose $$n$$ with $$\sup_E\lvert f_n-f\rvert<\varepsilon/3$$, then choose $$\delta>0$$ with $$\lvert f_n(x)-f_n(x_0)\rvert<\varepsilon/3$$ whenever $$\lvert x-x_0\rvert<\delta$$. Then

$$
\lvert f(x)-f(x_0)\rvert\le\lvert f(x)-f_n(x)\rvert+\lvert f_n(x)-f_n(x_0)\rvert+\lvert f_n(x_0)-f(x_0)\rvert<\varepsilon.
$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**A counterexample to the hypothesis "uniform".** The sequence $$f_n(x)=x^n$$ on $$[0,1]$$ converges pointwise to the function $$f$$ with $$f(x)=0$$ for $$x<1$$ and $$f(1)=1$$, which is not continuous, although every $$f_n$$ is. The convergence is not uniform because $$\sup_{[0,1)}\lvert x^n-0\rvert=1$$ for every $$n$$.
</div>

**Weierstrass M-test** (proved in Chapter 01): if $$\lvert f_n(x)\rvert\le M_n$$ on $$E$$ and $$\sum M_n<\infty$$ then $$\sum f_n$$ converges uniformly on $$E$$. This is the most common way to show that a power series converges uniformly.

## Integrals of complex-valued functions

<div class="textbook-definition" markdown="1">
**Definition 2 (Integral of a complex-valued function).** Let $$f=u+iv:[a,b]\to\mathbb{C}$$ with $$u,v$$ Riemann integrable. We put

$$
\int_a^bf(t)\,dt=\int_a^bu(t)\,dt+i\int_a^bv(t)\,dt.
$$

</div>

The integral is linear over *complex* coefficients: $$\int cf=c\int f$$ for $$c\in\mathbb{C}$$ (expand $$c=\alpha+i\beta$$ and use real linearity). If $$F:[a,b]\to\mathbb{C}$$ is continuously differentiable (that is, its real and imaginary parts are) with $$F'=f$$, the fundamental theorem of calculus applied to each part gives

$$
\int_a^bF'(t)\,dt=F(b)-F(a).
$$

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Modulus estimate for integrals).** If $$f:[a,b]\to\mathbb{C}$$ is continuous then

$$
\Big\lvert\int_a^bf(t)\,dt\Big\rvert\le\int_a^b\lvert f(t)\rvert\,dt.
$$

</div>

<div class="textbook-proof" markdown="1">
**Idea.** Rotate the integral onto the positive real axis, then compare the real part with the modulus.

Put $$I=\int_a^bf\,dt$$. If $$I=0$$ there is nothing to prove. Otherwise write $$I=\lvert I\rvert e^{i\alpha}$$. By complex linearity,

$$
\lvert I\rvert=e^{-i\alpha}I=\int_a^be^{-i\alpha}f(t)\,dt.
$$

The left side is real, so it equals the real part of the right side: $$\lvert I\rvert=\int_a^b\operatorname{Re}\big(e^{-i\alpha}f(t)\big)\,dt\le\int_a^b\big\lvert e^{-i\alpha}f(t)\big\rvert\,dt=\int_a^b\lvert f(t)\rvert\,dt$$.
</div>

This is the ML inequality of Chapter 04: if $$\lvert f\rvert\le M$$ on a curve of length $$L$$ then the integral has modulus $$\le ML$$.

## Green's theorem

<div class="textbook-theorem" markdown="1">
**Theorem 5 (Green; not proved in this lesson).** Let $$\Omega\subset\mathbb{R}^2$$ be a bounded region whose boundary $$\partial\Omega$$ is a simple closed piecewise smooth curve, positively oriented (the region lies on the left when traversing the boundary). If $$P,Q$$ are $$C^1$$ functions on an open set containing $$\overline\Omega$$ then

$$
\oint_{\partial\Omega}P\,dx+Q\,dy=\iint_\Omega\Big(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Big)\,dx\,dy.
$$

</div>

A proof of Green's theorem is in the calculus course (line and multiple integrals). A convenient consequence is the area formula: choose $$P=-y/2$$, $$Q=x/2$$; then $$Q_x-P_y=1$$ and

$$
\operatorname{Area}(\Omega)=\frac12\oint_{\partial\Omega}(x\,dy-y\,dx)=\frac1{2i}\oint_{\partial\Omega}\bar z\,dz,
$$

because $$\bar z\,dz=(x-iy)(dx+i\,dy)=(x\,dx+y\,dy)+i(x\,dy-y\,dx)$$ and $$\oint(x\,dx+y\,dy)=\oint d\big(\tfrac{x^2+y^2}2\big)=0$$ on a closed curve.

<div class="content-box warning-box textbook-block" markdown="1">
**A counterexample: $$C^1$$ on the whole region is necessary.** Take $$P=\dfrac{-y}{x^2+y^2}$$, $$Q=\dfrac{x}{x^2+y^2}$$, which are $$C^1$$ on $$\mathbb{R}^2\setminus\{0\}$$ with $$Q_x-P_y=0$$ there. Yet on the unit circle $$x=\cos t$$, $$y=\sin t$$: $$P\,dx+Q\,dy=(\sin^2t+\cos^2t)\,dt$$, so $$\oint P\,dx+Q\,dy=2\pi\ne0=\iint0$$. Green's theorem does not apply because $$P,Q$$ are undefined at the origin, a point inside the disc. This very phenomenon gives rise to the notion of residue in Chapter 07.
</div>

## Worked examples

<div class="textbook-example" markdown="1">
**Integrals of complex exponentials.** For $$n\in\mathbb{Z}\setminus\{0\}$$ the function $$F(t)=\dfrac{e^{int}}{in}$$ has $$F'(t)=e^{int}$$, so

$$
\int_0^{2\pi}e^{int}\,dt=\frac{e^{2\pi in}-1}{in}=0,\qquad\text{while}\qquad\int_0^{2\pi}e^{i0t}\,dt=2\pi.
$$

This is the orthogonality of the system $$\{e^{int}\}$$, the basis of Fourier series.
</div>

<div class="textbook-example" markdown="1">
**A modulus estimate.** For $$f(t)=e^{it^2}$$ on $$[0,1]$$ we have $$\lvert f\rvert=1$$, so $$\big\lvert\int_0^1e^{it^2}dt\big\rvert\le1$$. Numerically the integral equals $$0.9045\dots+0.3103\dots\,i$$ (a Fresnel integral), whose modulus is $$\approx0.9563<1$$.
</div>

<div class="textbook-example" markdown="1">
**Area of an ellipse and an astroid.** For the ellipse $$x=a\cos t$$, $$y=b\sin t$$, $$t\in[0,2\pi]$$:

$$
A=\frac12\int_0^{2\pi}\big(a\cos t\cdot b\cos t+b\sin t\cdot a\sin t\big)\,dt=\frac{ab}2\int_0^{2\pi}dt=\pi ab.
$$

For the astroid $$x=\cos^3t$$, $$y=\sin^3t$$: $$x\,y'-y\,x'=3\cos^2t\sin^2t$$, so $$A=\frac32\int_0^{2\pi}\sin^2t\cos^2t\,dt=\frac32\cdot\frac\pi4=\frac{3\pi}8$$.
</div>

## Exercises

1. Find $$\sup$$ and $$\inf$$ of $$\{1-1/n:n\ge1\}$$ and say whether they belong to the set.
2. Compute $$\int_0^{2\pi}e^{int}\,dt$$ for $$n\in\mathbb{Z}$$ and deduce $$\int_0^{2\pi}\cos^2t\,dt$$.
3. Prove that $$f_n(x)=\dfrac{x}{1+nx^2}$$ converges uniformly to $$0$$ on $$\mathbb{R}$$.
4. Prove that $$\Big\lvert\displaystyle\int_0^1e^{it^2}dt\Big\rvert\le1$$ and give a function $$f$$ for which equality $$\lvert\int f\rvert=\int\lvert f\rvert$$ holds.
5. Use Green's area formula to compute the area of the disc of radius $$R$$, and check it with $$\frac1{2i}\oint\bar z\,dz$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\sup=1$$, not in the set (because $$1-1/n<1$$ for all $$n$$, and for $$\varepsilon>0$$ choosing $$n>1/\varepsilon$$ gives $$1-1/n>1-\varepsilon$$). $$\inf=0$$ belongs to the set (take $$n=1$$).
2. $$\int_0^{2\pi}e^{int}dt=2\pi$$ if $$n=0$$ and $$0$$ if $$n\ne0$$. Since $$\cos^2t=\tfrac12+\tfrac14(e^{2it}+e^{-2it})$$, the integral equals $$\tfrac12\cdot2\pi+0=\pi$$.
3. The function $$g(x)=x/(1+nx^2)$$ is odd and attains its maximum on $$[0,\infty)$$ at $$x=1/\sqrt n$$ with value $$\tfrac1{2\sqrt n}$$. So $$\sup_{\mathbb{R}}\lvert f_n\rvert=\tfrac1{2\sqrt n}\to0$$: the convergence is uniform.
4. Since $$\lvert e^{it^2}\rvert=1$$, by Theorem 4 the modulus is at most $$\int_0^11\,dt=1$$. Equality holds for every function of constant phase: $$f(t)=c\,g(t)$$ with $$g\ge0$$ and $$c$$ a complex constant, for example $$f(t)=e^{i\pi/3}$$.
5. With $$x=R\cos t$$, $$y=R\sin t$$: $$A=\tfrac12\int_0^{2\pi}(R^2\cos^2t+R^2\sin^2t)\,dt=\pi R^2$$. With $$z=Re^{it}$$: $$\bar z\,dz=Re^{-it}\cdot iRe^{it}\,dt=iR^2\,dt$$, so $$\frac1{2i}\oint\bar z\,dz=\frac1{2i}\cdot2\pi iR^2=\pi R^2$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$\mathbb{R}$$ is complete (every set bounded above has a $$\sup$$); hence $$\mathbb{C}$$ is complete and every bounded sequence in $$\mathbb{C}$$ has a convergent subsequence.
- A uniform limit of continuous functions is continuous; pointwise convergence is not enough ($$x^n$$ on $$[0,1]$$).
- $$\lvert\int f\rvert\le\int\lvert f\rvert$$ for complex-valued functions; Green's theorem needs $$P,Q$$ of class $$C^1$$ on the whole region and its boundary.

</div>

We now have enough tools to move on to Chapter 01: the topology of the complex plane.
