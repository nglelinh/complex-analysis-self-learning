---
layout: post
title: "Complex Contour Integrals"
chapter: '04'
order: 1
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The integral of a complex function along a piecewise smooth curve, its independence of the parametrization, the ML estimate, and the most important computation of the chapter: the integral of (z − a)^n over a circle is 2πi when n = −1 and 0 otherwise."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- compute $$\int_\gamma f(z)\,dz$$ from a parametrization of $$\gamma$$;
- prove that the integral does not depend on an orientation-preserving reparametrization and changes sign when the orientation is reversed;
- use the $$ML$$ estimate to bound an integral without computing it;
- remember and use $$\oint_{C(a,r)}(z-a)^n\,dz$$ for every $$n\in\mathbb{Z}$$.

</div>

Chapter 02 studied holomorphic functions through derivatives. This chapter goes the other way and integrates along curves. The outcome is very different from real analysis. For a holomorphic function the integral over a closed curve is usually $$0$$, and when it is not, it measures something geometric: how many times the curve winds around a singular point.

## Definition and computation

Recall from lesson 01-06: a *piecewise smooth curve* is a continuous map $$\gamma:[a,b]\to\mathbb{C}$$ with a partition $$a=t_0<t_1<\dots<t_m=b$$ such that $$\gamma$$ is continuously differentiable on each $$[t_{j-1},t_j]$$. We call it a *path*; if $$\gamma(a)=\gamma(b)$$ the path is *closed*. Its image $$\gamma([a,b])$$ is denoted $$\gamma^*$$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Contour integral).** Let $$\gamma:[a,b]\to\mathbb{C}$$ be a path and $$f$$ continuous on $$\gamma^*$$. The integral of $$f$$ along $$\gamma$$ is

$$
\int_\gamma f(z)\,dz=\int_a^b f(\gamma(t))\,\gamma'(t)\,dt=\sum_{j=1}^m\int_{t_{j-1}}^{t_j}f(\gamma(t))\,\gamma'(t)\,dt .
$$

The integral with respect to arc length is $$\int_\gamma f(z)\,\lvert dz\rvert=\int_a^b f(\gamma(t))\,\lvert\gamma'(t)\rvert\,dt$$, and $$L(\gamma)=\int_\gamma\lvert dz\rvert$$ is the length of $$\gamma$$. For closed paths we also write $$\oint_\gamma$$.
</div>

The right-hand side is the integral of a complex-valued function over a real interval, that is, the integral of the real part plus $$i$$ times the integral of the imaginary part. Writing $$f=u+iv$$ and $$dz=dx+i\,dy$$:

$$
\int_\gamma f\,dz=\int_\gamma(u\,dx-v\,dy)+i\int_\gamma(v\,dx+u\,dy),
$$

so a complex integral is a pair of line integrals of the second kind from multivariable calculus.

<div class="textbook-example" markdown="1">
**Example 1 (a segment).** Let $$\gamma(t)=(1+i)t$$, $$t\in[0,1]$$, be the segment from $$0$$ to $$1+i$$. Then $$\gamma'(t)=1+i$$ and

$$
\int_\gamma z^2\,dz=\int_0^1(1+i)^2t^2(1+i)\,dt=\frac{(1+i)^3}{3}=\frac{-2+2i}{3}.
$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (the integral depends on the path).** Compute $$\int_\gamma\bar z\,dz$$ from $$1$$ to $$-1$$ along two paths.

- The upper semicircle $$\gamma_1(t)=e^{it}$$, $$t\in[0,\pi]$$: $$\bar z\,dz=e^{-it}\cdot ie^{it}\,dt=i\,dt$$, so the integral is $$i\pi$$.
- The segment $$\gamma_2(t)=1-2t$$, $$t\in[0,1]$$: $$\bar z=z$$ is real, $$\int_0^1(1-2t)(-2)\,dt=0$$.

The two paths have the same endpoints but give different values. Lesson 04-02 explains why: $$\bar z$$ has no primitive.
</div>

## Parametrization and orientation

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Reparametrization, reversal).** Let $$\gamma:[a,b]\to\mathbb{C}$$ be a path and $$f$$ continuous on $$\gamma^*$$.

1. If $$\varphi:[c,d]\to[a,b]$$ is continuously differentiable and increasing with $$\varphi(c)=a$$, $$\varphi(d)=b$$, then $$\int_{\gamma\circ\varphi}f\,dz=\int_\gamma f\,dz$$.
2. The reversed path $$\gamma^-(t)=\gamma(a+b-t)$$ gives $$\int_{\gamma^-}f\,dz=-\int_\gamma f\,dz$$.
3. If $$\gamma=\gamma_1+\gamma_2$$ (traverse $$\gamma_1$$, then $$\gamma_2$$), then $$\int_\gamma f\,dz=\int_{\gamma_1}f\,dz+\int_{\gamma_2}f\,dz$$.
</div>

<div class="textbook-proof" markdown="1">
(1) On each smooth piece substitute $$t=\varphi(s)$$, $$dt=\varphi'(s)\,ds$$: $$\int_c^d f(\gamma(\varphi(s)))\gamma'(\varphi(s))\varphi'(s)\,ds=\int_a^b f(\gamma(t))\gamma'(t)\,dt$$. (2) With $$t=a+b-s$$, $$(\gamma^-)'(s)=-\gamma'(a+b-s)$$; the substitution produces the minus sign. (3) An integral over $$[a,b]$$ is additive over subintervals.
</div>

So the integral depends only on the image and the direction of travel, not on the speed. Convention: the circle $$C(a,r)$$ is always parametrized as $$a+re^{it}$$, $$t\in[0,2\pi]$$, that is, traversed once counterclockwise.

## Integrating powers over a circle

<div class="textbook-theorem" markdown="1">
**Theorem 2.** For $$a\in\mathbb{C}$$, $$r>0$$ and $$n\in\mathbb{Z}$$:

$$
\oint_{C(a,r)}(z-a)^n\,dz=\begin{cases}2\pi i, & n=-1,\\ 0, & n\ne-1.\end{cases}
$$

</div>

<div class="textbook-proof" markdown="1">
With $$z=a+re^{it}$$, $$dz=ire^{it}\,dt$$, so

$$
\oint_{C(a,r)}(z-a)^n\,dz=\int_0^{2\pi}r^ne^{int}\,ire^{it}\,dt=ir^{n+1}\int_0^{2\pi}e^{i(n+1)t}\,dt .
$$

If $$n=-1$$ the last integral is $$2\pi$$ and the result is $$2\pi i$$. If $$n\ne-1$$, $$\int_0^{2\pi}e^{i(n+1)t}\,dt=\Big[\dfrac{e^{i(n+1)t}}{i(n+1)}\Big]_0^{2\pi}=0$$.
</div>

The result does not depend on the radius $$r$$. This is the computation used most often in the whole course: Chapters 05 and 06 reduce every integral of a holomorphic function around a point to a series in powers $$(z-a)^n$$, and only the term $$n=-1$$ survives.

<div class="textbook-example" markdown="1">
**Example 3.** $$\displaystyle\oint_{C(0,2)}\Big(z^2+\frac3z+\frac1{z^2}\Big)dz=0+3\cdot2\pi i+0=6\pi i$$. For $$\bar z$$ on $$C(0,R)$$: $$\bar z=R^2/z$$ on the circle, so $$\oint_{C(0,R)}\bar z\,dz=R^2\cdot2\pi i$$. For $$R=2$$ this is $$8\pi i\approx25.133i$$.
</div>

## The ML estimate

<div class="textbook-theorem" markdown="1">
**Theorem 3 (ML estimate).** If $$f$$ is continuous on $$\gamma^*$$ then

$$
\Big\lvert\int_\gamma f(z)\,dz\Big\rvert\le\int_\gamma\lvert f(z)\rvert\,\lvert dz\rvert\le M\,L(\gamma),\qquad M=\max_{z\in\gamma^*}\lvert f(z)\rvert .
$$

</div>

*Proof idea.* The triangle inequality for complex-valued integrals is not as immediate as for real ones. We rotate the number $$\int_\gamma f\,dz$$ onto the positive real axis and then work only with real parts.

<div class="textbook-proof" markdown="1">
Let $$I=\int_\gamma f\,dz$$. If $$I=0$$ there is nothing to prove. Otherwise choose $$\theta$$ with $$e^{-i\theta}I=\lvert I\rvert$$. Then

$$
\lvert I\rvert=\operatorname{Re}\big(e^{-i\theta}I\big)=\int_a^b\operatorname{Re}\big(e^{-i\theta}f(\gamma(t))\gamma'(t)\big)\,dt\le\int_a^b\lvert f(\gamma(t))\rvert\,\lvert\gamma'(t)\rvert\,dt .
$$

The right-hand side is $$\int_\gamma\lvert f\rvert\,\lvert dz\rvert\le M\int_a^b\lvert\gamma'(t)\rvert\,dt=ML(\gamma)$$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (a large arc that vanishes).** Let $$C_R^+$$ be the upper semicircle $$Re^{it}$$, $$t\in[0,\pi]$$, with $$R>1$$. On $$C_R^+$$, $$\lvert z^2+1\rvert\ge\lvert z\rvert^2-1=R^2-1$$, and $$L(C_R^+)=\pi R$$. Hence

$$
\Big\lvert\int_{C_R^+}\frac{dz}{z^2+1}\Big\rvert\le\frac{\pi R}{R^2-1}\xrightarrow[R\to\infty]{}0 .
$$

For $$R=10$$ the bound is $$0.3173$$, while the actual value (computed numerically) has modulus $$0.1993$$. Chapter 07 uses exactly this argument to compute $$\int_{-\infty}^{\infty}\frac{dx}{1+x^2}=\pi$$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 4 (Exchanging limit and integral).** If $$f_n\to f$$ uniformly on $$\gamma^*$$ and the $$f_n$$ are continuous, then $$\int_\gamma f_n\,dz\to\int_\gamma f\,dz$$. In particular a series converging uniformly on $$\gamma^*$$ can be integrated term by term.
</div>

<div class="textbook-proof" markdown="1">
$$f$$ is continuous (lesson 01-04) and $$\big\lvert\int_\gamma(f_n-f)\,dz\big\rvert\le L(\gamma)\max_{\gamma^*}\lvert f_n-f\rvert\to0$$.
</div>

A counterexample showing that uniform convergence is needed appears in the exercises. Corollary 4 lets us integrate a power series term by term over a circle inside its disc of convergence (lesson 02-05).

## Interactive

The "Contour integral" tab draws a family of paths joining two points, with a slider that bends the path. Choose $$f$$ and watch how the value of the integral and the $$ML$$ bound change as the path bends.

{% include interactive-frame.html
  title="A contour integral depends on the path"
  description="Bend the path from A to B; compare the integrals of z², eᶻ, z̄, 1/z and the ML bound."
  path="interactives/chapter04/contour.html?tab=integral&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\oint_{C(0,1)}\bar z\,dz$$ and $$\oint_{C(0,1)}\lvert z\rvert\,dz$$.
2. Compute $$\int_\gamma\operatorname{Re} z\,dz$$ where $$\gamma$$ is the segment from $$0$$ to $$1+i$$, and then along the polygonal path $$0\to1\to1+i$$.
3. Compute $$\oint_{C(1,3)}\Big(\dfrac{2}{z-1}-\dfrac{5}{(z-1)^3}+(z-1)^4\Big)dz$$.
4. Use the $$ML$$ estimate to show $$\Big\lvert\oint_{C(0,2)}\dfrac{e^z}{z^2+1}\,dz\Big\rvert\le\dfrac{4\pi e^2}{3}$$.
5. Show that $$\Big\lvert\int_{C_R^+}\dfrac{e^{iz}}{z^2+4}\,dz\Big\rvert\to0$$ as $$R\to\infty$$ (notation of Example 4).
6. Let $$f_n(z)=nz^{n-1}$$ on the segment $$[0,1]$$. Compute $$\int_{[0,1]}f_n\,dz$$ and the pointwise limit of $$f_n$$ on $$[0,1)$$. Why is there no contradiction with Corollary 4?

<details markdown="1">
<summary>Answers and hints</summary>

1. On $$C(0,1)$$, $$\bar z=1/z$$, so the first integral is $$2\pi i$$. For the second: $$\lvert z\rvert=1$$ and $$\oint dz=0$$.
2. Segment: $$\int_0^1t(1+i)\,dt=\tfrac{1+i}2$$. Polygonal path: $$\int_0^1x\,dx+\int_0^1 1\cdot i\,dt=\tfrac12+i$$. The results differ.
3. By Theorem 2 with $$a=1$$: $$2\cdot2\pi i=4\pi i$$.
4. On $$C(0,2)$$: $$\lvert e^z\rvert=e^{\operatorname{Re} z}\le e^2$$, $$\lvert z^2+1\rvert\ge4-1=3$$, $$L=4\pi$$. The actual value has modulus about $$5.287$$, much smaller than the bound $$30.95$$.
5. On $$C_R^+$$, $$\lvert e^{iz}\rvert=e^{-\operatorname{Im} z}\le1$$ and $$\lvert z^2+4\rvert\ge R^2-4$$; the bound $$\pi R/(R^2-4)\to0$$.
6. $$\int_0^1nt^{n-1}\,dt=1$$ for every $$n$$, while $$f_n(t)\to0$$ for each $$t\in[0,1)$$. The convergence is not uniform (indeed $$f_n(1)=n\to\infty$$), so Corollary 4 does not apply.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$\int_\gamma f\,dz=\int_a^bf(\gamma(t))\gamma'(t)\,dt$$; independent of orientation-preserving reparametrization, changes sign under reversal.
- $$\oint_{C(a,r)}(z-a)^n\,dz=2\pi i$$ if $$n=-1$$ and $$0$$ if $$n\ne-1$$.
- The $$ML$$ estimate: $$\lvert\int_\gamma f\,dz\rvert\le\max_{\gamma^*}\lvert f\rvert\cdot L(\gamma)$$; used to show that integrals over large arcs tend to $$0$$.
- In general the integral depends on the path ($$\bar z$$, $$\operatorname{Re} z$$).

</div>

The next lesson finds when the integral depends only on the endpoints: the function must have a primitive.
