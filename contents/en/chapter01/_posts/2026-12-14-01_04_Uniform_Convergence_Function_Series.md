---
layout: post
title: "Uniform Convergence and Series of Functions"
chapter: '01'
order: 4
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Pointwise and uniform convergence, the uniform Cauchy criterion, uniform limits of continuous functions, the Weierstrass M-test and uniform convergence on compact sets."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- distinguish pointwise convergence, uniform convergence and uniform convergence on compact sets;
- prove that a uniform limit of continuous functions is continuous, and interchange limits with integrals over an interval;
- use the Weierstrass M-test to prove that a series of functions converges uniformly;
- prove that $$\sum_{n\ge1}n^{-z}$$ converges uniformly on every half-plane $$\operatorname{Re}z\ge\sigma_0>1$$.

</div>

The power series $$\sum z^n$$ converges at every point of $$\mathbb{D}$$ but not "at the same speed" on the whole disc: near the boundary you need very many terms. Weierstrass's theorem in Chapter 05 says that a limit of holomorphic functions is holomorphic, but only when the convergence is good enough. This lesson makes "good enough" precise.

## Pointwise and uniform convergence

<div class="textbook-definition" markdown="1">
**Definition 1 (Pointwise and uniform convergence).** Let $$f_n,f:S\to\mathbb{C}$$.

- $$f_n\to f$$ *pointwise* on $$S$$ if $$f_n(z)\to f(z)$$ for every $$z\in S$$.
- $$f_n\to f$$ *uniformly* on $$S$$ if $$\lVert f_n-f\rVert_S:=\sup_{z\in S}\lvert f_n(z)-f(z)\rvert\to0$$; that is, for every $$\varepsilon>0$$ there is $$N$$ (independent of $$z$$) with $$\lvert f_n(z)-f(z)\rvert<\varepsilon$$ for all $$n\ge N$$ and all $$z\in S$$.
- On an open set $$\Omega$$, $$f_n\to f$$ *uniformly on compact sets* if $$f_n\to f$$ uniformly on every compact $$K\subset\Omega$$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 ($$z^n$$ on the unit disc).** $$f_n(z)=z^n\to0$$ pointwise on $$\mathbb{D}$$. Not uniformly: $$\sup_{\mathbb{D}}\lvert z^n\rvert=1$$ for all $$n$$. But on $$\overline{D}(0,r)$$, $$r<1$$: $$\sup\lvert z^n\rvert=r^n\to0$$. Every compact $$K\subset\mathbb{D}$$ lies in some $$\overline{D}(0,r)$$ with $$r<1$$ (the function $$\lvert z\rvert$$ attains its max on $$K$$ at a point of $$\mathbb{D}$$), so $$z^n\to0$$ uniformly on compact subsets of $$\mathbb{D}$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Uniform Cauchy criterion).** A sequence $$(f_n)$$ converges uniformly on $$S$$ to some function if and only if for every $$\varepsilon>0$$ there is $$N$$ with $$\lVert f_n-f_m\rVert_S<\varepsilon$$ for all $$m,n\ge N$$.
</div>

<div class="textbook-proof" markdown="1">
Forward: $$\lVert f_n-f_m\rVert_S\le\lVert f_n-f\rVert_S+\lVert f-f_m\rVert_S$$. Backward: for each $$z$$, $$(f_n(z))$$ is Cauchy, so it has a limit, call it $$f(z)$$. Letting $$m\to\infty$$ in $$\lvert f_n(z)-f_m(z)\rvert<\varepsilon$$ gives $$\lvert f_n(z)-f(z)\rvert\le\varepsilon$$ for all $$z\in S$$, $$n\ge N$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Uniform limits of continuous functions).** If every $$f_n$$ is continuous on $$S$$ and $$f_n\to f$$ uniformly on $$S$$, then $$f$$ is continuous on $$S$$. If $$\Omega$$ is open and $$f_n\to f$$ uniformly on compact subsets of $$\Omega$$, then $$f$$ is continuous on $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
**Proof idea.** The "three $$\varepsilon/3$$" estimate: go from $$f(z)$$ to $$f_N(z)$$, then to $$f_N(z_0)$$, then to $$f(z_0)$$.

Let $$z_0\in S$$ and $$\varepsilon>0$$. Choose $$N$$ with $$\lVert f_N-f\rVert_S<\varepsilon/3$$, then $$\delta$$ with $$\lvert f_N(z)-f_N(z_0)\rvert<\varepsilon/3$$ whenever $$\lvert z-z_0\rvert<\delta$$, $$z\in S$$. Then

$$
\lvert f(z)-f(z_0)\rvert\le\lvert f(z)-f_N(z)\rvert+\lvert f_N(z)-f_N(z_0)\rvert+\lvert f_N(z_0)-f(z_0)\rvert<\varepsilon .
$$

Second part: each $$z_0\in\Omega$$ has a closed disc $$\overline{D}(z_0,r)\subset\Omega$$, which is compact; apply the first part on that disc (continuity is a local property).
</div>

Pointwise convergence is not enough: $$f_n(x)=x^n$$ on $$[0,1]$$ are continuous and converge pointwise to the function that is $$0$$ on $$[0,1)$$ and $$1$$ at $$1$$, which is not continuous.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Interchanging limit and integral).** If $$g_n:[a,b]\to\mathbb{C}$$ are continuous and $$g_n\to g$$ uniformly on $$[a,b]$$, then $$\displaystyle\int_a^b g_n(t)\,dt\to\int_a^b g(t)\,dt$$.
</div>

<div class="textbook-proof" markdown="1">
The integral of a complex-valued function is $$\int g=\int\operatorname{Re}g+i\int\operatorname{Im}g$$, and $$\lvert\int_a^b h\rvert\le\int_a^b\lvert h\rvert$$ (proof: write $$\int h=Re^{i\theta}$$; then $$R=\int\operatorname{Re}(e^{-i\theta}h)\le\int\lvert h\rvert$$). Hence $$\big\lvert\int g_n-\int g\big\rvert\le(b-a)\lVert g_n-g\rVert_{[a,b]}\to0$$.
</div>

This theorem is used in Chapter 04 to interchange summation and contour integration.

## Series of functions and the Weierstrass M-test

A series of functions $$\sum f_n$$ converges uniformly if the sequence of partial sums $$S_N=\sum_{n\le N}f_n$$ converges uniformly.

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Weierstrass M-test).** If $$\lvert f_n(z)\rvert\le M_n$$ for all $$z\in S$$ and $$\sum M_n<\infty$$, then $$\sum f_n$$ converges absolutely and uniformly on $$S$$.
</div>

<div class="textbook-proof" markdown="1">
For $$p>m$$: $$\lVert S_p-S_m\rVert_S\le\sum_{n=m+1}^{p}M_n$$, which is arbitrarily small for large $$m$$. Apply Theorem 1. Absolute convergence at each point follows by comparison with $$\sum M_n$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** $$\sum_{n\ge1}\dfrac{z^n}{n^2}$$ converges uniformly on $$\overline{\mathbb{D}}$$ with $$M_n=1/n^2$$. Its sum is continuous on $$\overline{\mathbb{D}}$$ by Theorem 2. At $$z=1$$ the sum is $$\pi^2/6\approx1.644934$$ (proved with residues in Chapter 07).
</div>

<div class="textbook-example" markdown="1">
**Example 3 (the Dirichlet series of the zeta function).** For $$n\ge1$$ and $$z=x+iy$$ put $$n^{-z}=e^{-z\ln n}=n^{-x}e^{-iy\ln n}$$, so $$\lvert n^{-z}\rvert=n^{-x}$$. On the half-plane $$\{\operatorname{Re}z\ge\sigma_0\}$$ with $$\sigma_0>1$$: $$\lvert n^{-z}\rvert\le n^{-\sigma_0}$$ and $$\sum n^{-\sigma_0}<\infty$$. Hence $$\zeta(z)=\sum_{n\ge1}n^{-z}$$ converges uniformly on $$\{\operatorname{Re}z\ge\sigma_0\}$$, so uniformly on compact subsets of $$\{\operatorname{Re}z>1\}$$, and $$\zeta$$ is continuous there. This function returns in Chapter 13.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (uniform convergence without an M-bound).** $$\sum_{n\ge1}\dfrac{(-1)^n}{n+\lvert z\rvert}$$ on $$\mathbb{C}$$. There is no summable $$M_n$$ since $$\sup_z\frac{1}{n+\lvert z\rvert}=\frac1n$$. But for each $$z$$ this is an alternating series with decreasing terms, so the $$N$$-th remainder has modulus at most $$\frac{1}{N+1+\lvert z\rvert}\le\frac{1}{N+1}$$: uniform convergence on $$\mathbb{C}$$.
</div>

## Uniform convergence on compact sets

<div class="textbook-theorem" markdown="1">
**Theorem 5 (Local uniform convergence).** Let $$\Omega$$ be open. $$f_n\to f$$ uniformly on compact subsets of $$\Omega$$ if and only if each point $$z_0\in\Omega$$ has a disc $$D(z_0,r)\subset\Omega$$ on which $$f_n\to f$$ uniformly.
</div>

<div class="textbook-proof" markdown="1">
Forward: choose $$r$$ with $$\overline{D}(z_0,r)\subset\Omega$$, a compact set. Backward: let $$K\subset\Omega$$ be compact. The discs $$D(z_0,r_{z_0})$$, $$z_0\in K$$, cover $$K$$; take a finite subcover $$D_1,\dots,D_m$$. On each $$D_j$$ there is $$N_j$$ with $$\lVert f_n-f\rVert_{D_j}<\varepsilon$$ for $$n\ge N_j$$; take $$N=\max N_j$$.
</div>

<div class="textbook-statement" markdown="1">
**Convention in this course.** When we say a sequence or series of functions "converges uniformly on $$\Omega$$" for an open set $$\Omega$$, without further comment, we need at least uniform convergence on compact subsets. This is the natural mode of convergence for power series (Chapter 02), Weierstrass's theorem (Chapter 05) and infinite products (Chapter 13).
</div>

## Interactive

The tab "Uniform convergence" plots $$\sup_{\lvert z\rvert\le r}\lvert S_N(z)-f(z)\rvert$$ against $$N$$ for the geometric series: drag $$r$$ towards $$1$$ and watch the number of terms needed shoot up.

{% include interactive-frame.html
  title="Uniform convergence of the geometric series"
  description="Drag the radius r; left, the disc coloured by the error of the partial sum S_N; below, the largest error against N."
  path="interactives/chapter01/topology_sphere.html?tab=uniform&lang=en"
  height="660px"
%}

## Exercises

1. Prove that $$f_n(z)=\dfrac{z}{n}$$ converges uniformly on every bounded set but not on $$\mathbb{C}$$.
2. Does $$\sum_{n\ge0}\dfrac{z^n}{n!}$$ converge uniformly on $$\mathbb{C}$$? On compact sets?
3. For $$\lvert z\rvert\le r<1$$, prove $$\Big\lvert\dfrac{1}{1-z}-\sum_{n=0}^{N}z^n\Big\rvert\le\dfrac{r^{N+1}}{1-r}$$. How many terms make the error smaller than $$10^{-6}$$ on $$\lvert z\rvert\le0.9$$?
4. Prove that $$\sum_{n\ge1}\dfrac{1}{n^2+z}$$ converges uniformly on compact subsets of $$\mathbb{C}\setminus\{-1,-4,-9,\dots\}$$.
5. Suppose $$f_n\to f$$ uniformly on $$S$$ and every $$f_n$$ is bounded. Prove that $$f$$ is bounded and $$(f_n)$$ is uniformly bounded.

<details markdown="1">
<summary>Answers and hints</summary>

1. On $$\lvert z\rvert\le R$$: $$\lvert z/n\rvert\le R/n\to0$$. On $$\mathbb{C}$$: $$\sup\lvert z/n\rvert=\infty$$.
2. Not uniformly on $$\mathbb{C}$$: the $$N$$-th remainder at $$z=x>0$$ exceeds $$x^{N+1}/(N+1)!$$, unbounded in $$x$$. Uniformly on $$\overline{D}(0,R)$$ with $$M_n=R^n/n!$$, hence on compact sets.
3. The remainder is $$\dfrac{z^{N+1}}{1-z}$$ and $$\lvert1-z\rvert\ge1-r$$. With $$r=0.9$$: we need $$0.9^{N+1}/0.1<10^{-6}$$, that is $$N+1>\dfrac{\ln10^{-7}}{\ln0.9}\approx152.98$$, so $$N\ge152$$ ($$153$$ terms $$z^0,\dots,z^{152}$$).
4. Let $$K$$ be a compact subset of that set, $$K\subset\overline{D}(0,R)$$. For $$n^2\ge2R$$: $$\lvert n^2+z\rvert\ge n^2-R\ge n^2/2$$, so $$M_n=2/n^2$$. The finitely many first terms are continuous on $$K$$ (nonzero denominators) and do not affect uniform convergence.
5. Choose $$N$$ with $$\lVert f_n-f\rVert_S<1$$ for $$n\ge N$$. Then $$\lvert f\rvert\le\lVert f_N\rVert_S+1$$, and $$\lVert f_n\rVert_S\le\lVert f\rVert_S+1$$ for $$n\ge N$$; the finitely many remaining functions are bounded.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Uniform convergence: $$\sup_S\lvert f_n-f\rvert\to0$$. Uniform limits of continuous functions are continuous, and integrals over an interval commute with uniform limits.
- Weierstrass M-test: $$\lvert f_n\rvert\le M_n$$ with $$\sum M_n<\infty$$ gives absolute and uniform convergence.
- On open sets the right mode of convergence is uniform convergence on compact sets, equivalent to uniform convergence on a disc around each point.

</div>

The next lesson adds the point at infinity to the plane and builds the Riemann sphere.
