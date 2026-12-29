---
layout: post
title: "The Maximum Modulus Principle"
chapter: '05'
order: 6
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The modulus of a nonconstant holomorphic function has no local maximum in the domain; on a bounded domain the maximum is attained on the boundary; the minimum modulus principle for functions without zeros; estimating polynomials outside the unit disc."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- prove the maximum modulus principle from the mean value property;
- find the largest value of $$\lvert f\rvert$$ on a closed bounded region by looking only at the boundary;
- state the minimum modulus principle and explain why the no-zeros hypothesis is needed;
- use the principle to estimate a function inside from its values on the boundary.

</div>

The real function $$1-x^2$$ has a maximum at $$x=0$$, inside the interval $$[-1,1]$$. Try a complex variable: $$\lvert1-z^2\rvert$$ at $$z=iy$$ equals $$1+y^2>1$$. In the imaginary direction, $$0$$ is the lowest point. The graph of $$\lvert f\rvert$$ over the plane has no peaks in the interior: every peak sits on the boundary. This lesson proves this for every holomorphic function.

## The maximum modulus principle

First a lemma about functions of constant modulus.

<div class="textbook-lemma" markdown="1">
**Lemma 1.** If $$f$$ is holomorphic on a domain $$\Omega$$ and $$\lvert f\rvert$$ is constant on $$\Omega$$, then $$f$$ is constant.
</div>

<div class="textbook-proof" markdown="1">
Suppose $$\lvert f\rvert=c$$. If $$c=0$$ then $$f\equiv0$$. If $$c>0$$, from $$f\bar f=c^2$$ we get $$\bar f=c^2/f$$ holomorphic on $$\Omega$$. Then $$\operatorname{Re} f=\frac12(f+\bar f)$$ and $$\operatorname{Im} f=\frac1{2i}(f-\bar f)$$ are holomorphic functions with only real values. By Cauchy–Riemann (lesson 02-02), a real-valued holomorphic function has derivative $$0$$, so it is constant on a domain. Hence $$f$$ is constant.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Maximum modulus principle).** Let $$f$$ be holomorphic on a domain $$\Omega$$. If there are $$a\in\Omega$$ and $$r>0$$ with $$\lvert f(z)\rvert\le\lvert f(a)\rvert$$ for all $$z\in D(a,r)\subset\Omega$$, then $$f$$ is constant on $$\Omega$$. In other words, the modulus of a nonconstant holomorphic function has no local maximum in $$\Omega$$.
</div>

*Proof idea.* $$f(a)$$ is the average of $$f$$ over every circle around $$a$$. An average equals the largest value only if every term equals that largest value.

<div class="textbook-proof" markdown="1">
For $$0<\rho<r$$, the mean value property (Corollary 2 of lesson 05-01) gives

$$
\lvert f(a)\rvert=\Big\lvert\frac1{2\pi}\int_0^{2\pi}f(a+\rho e^{i\theta})\,d\theta\Big\rvert\le\frac1{2\pi}\int_0^{2\pi}\lvert f(a+\rho e^{i\theta})\rvert\,d\theta\le\lvert f(a)\rvert .
$$

Both inequalities are equalities, so $$\int_0^{2\pi}\big(\lvert f(a)\rvert-\lvert f(a+\rho e^{i\theta})\rvert\big)d\theta=0$$ with a continuous nonnegative integrand. So $$\lvert f\rvert=\lvert f(a)\rvert$$ on $$C(a,\rho)$$ for every $$\rho<r$$, i.e. on all of $$D(a,r)$$. Lemma 1 makes $$f$$ constant on $$D(a,r)$$, and the identity theorem (lesson 05-05) makes $$f$$ constant on $$\Omega$$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 3 (Maximum on the boundary).** Let $$\Omega$$ be a bounded domain, $$f$$ continuous on $$\overline{\Omega}$$ and holomorphic on $$\Omega$$. Then

$$
\max_{\overline{\Omega}}\lvert f\rvert=\max_{\partial\Omega}\lvert f\rvert .
$$

If $$f$$ is nonconstant, $$\lvert f(z)\rvert<\max_{\partial\Omega}\lvert f\rvert$$ for every $$z\in\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
$$\overline{\Omega}$$ is compact, so $$\lvert f\rvert$$ attains its largest value at some $$z_0\in\overline{\Omega}$$. If $$f$$ is nonconstant, Theorem 2 rules out $$z_0\in\Omega$$, so $$z_0\in\partial\Omega$$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** Find $$\max\lvert\sin z\rvert$$ on the square $$Q=[0,2\pi]\times[0,2\pi]$$. With $$z=x+iy$$:

$$
\lvert\sin z\rvert^2=\sin^2x\cosh^2y+\cos^2x\sinh^2y=\sin^2x+\sinh^2y .
$$

By Corollary 3 only the boundary matters. The expression increases in $$y\ge0$$, so the maximum is on the side $$y=2\pi$$, at $$x=\frac\pi2$$ or $$\frac{3\pi}2$$, and equals $$\sqrt{1+\sinh^2 2\pi}=\cosh2\pi\approx267.747$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** On $$\overline{\mathbb{D}}$$, $$\lvert z^2-1\rvert$$ attains its maximum on $$C(0,1)$$: $$\lvert e^{2i\theta}-1\rvert=2\lvert\sin\theta\rvert$$, largest value $$2$$ at $$z=\pm i$$. And $$\lvert e^z\rvert=e^{\operatorname{Re} z}$$ has largest value $$e$$ at $$z=1$$.
</div>

**Counterexample: the domain must be bounded.** On the right half-plane $$\{\operatorname{Re} z>0\}$$, the function $$e^z$$ has $$\lvert e^{iy}\rvert=1$$ on the boundary, but $$\lvert e^{2}\rvert=e^2>1$$ inside. The version for unbounded domains needs an extra growth condition (the Phragmén–Lindelöf principle).

### Short Video: 3D Maximum Modulus Principle (20 s)

A light-studio 3D surface of $$\lvert f(z) \rvert$$ for the holomorphic function $$f(z) = z^2 + 0.55z + 0.35$$ on the unit disk $$\lvert z \rvert \le 1$$: probing the interior reveals no local peaks, while sweeping the boundary $$\lvert z \rvert = 1$$ attains the global maximum $$\lvert f(1) \rvert = 1.90$$ on the rim.

{% include reel.html src="max-modulus-studio3d.mp4" caption="3D Maximum Modulus Principle (20 s): |f(z)| has no interior peaks; the global maximum 1.90 lies on the boundary |z| = 1." %}

## The minimum modulus principle

<div class="textbook-theorem" markdown="1">
**Corollary 4 (Minimum modulus).** Let $$f$$ be holomorphic, nonconstant and without zeros on a domain $$\Omega$$. Then $$\lvert f\rvert$$ has no local minimum in $$\Omega$$. If moreover $$\Omega$$ is bounded and $$f$$ is continuous and nonzero on $$\overline{\Omega}$$, then $$\min_{\overline{\Omega}}\lvert f\rvert=\min_{\partial\Omega}\lvert f\rvert$$.
</div>

<div class="textbook-proof" markdown="1">
Apply Theorem 2 and Corollary 3 to $$1/f$$, holomorphic on $$\Omega$$.
</div>

The no-zeros hypothesis is needed: $$f(z)=z$$ on $$\overline{\mathbb{D}}$$ has $$\lvert f\rvert=1$$ on the boundary but $$\lvert f(0)\rvert=0$$. The minimum modulus principle gives another proof of the fundamental theorem of algebra: if a polynomial $$p$$ had no root, $$\lvert p\rvert$$ would attain its smallest value on a large disc at an interior point (since $$\lvert p\rvert$$ is large on the boundary circle), contradicting Corollary 4.

## Estimates from the boundary

<div class="textbook-example" markdown="1">
**Example 3 (polynomials outside the unit disc).** Let $$p$$ be a polynomial of degree $$n$$ with $$\lvert p\rvert\le M$$ on $$C(0,1)$$. Then $$\lvert p(z)\rvert\le M\lvert z\rvert^n$$ for $$\lvert z\rvert\ge1$$.

Put $$q(w)=w^np(1/w)$$, a polynomial (the negative powers cancel). On $$C(0,1)$$: $$\lvert q(w)\rvert=\lvert p(1/w)\rvert\le M$$ because $$1/w=\bar w$$ also lies on the circle. By Corollary 3, $$\lvert q\rvert\le M$$ on $$\overline{\mathbb{D}}$$. For $$\lvert z\rvert\ge1$$, put $$w=1/z\in\overline{\mathbb{D}}$$: $$\lvert p(z)\rvert=\lvert z\rvert^n\lvert q(1/z)\rvert\le M\lvert z\rvert^n$$.

For example $$p(z)=z^2+1$$: $$M=2$$, and $$\lvert p(2)\rvert=5\le2\cdot4=8$$.
</div>

Harmonic functions also satisfy a maximum principle: if $$u=\operatorname{Re} f$$ has a maximum at an interior point, so does $$\lvert e^f\rvert=e^u$$, hence $$e^f$$ is constant, and so is $$f$$. Chapter 11 uses this to solve the Dirichlet problem.

## Interactive

The "Maximum modulus" tab draws the 3D graph of $$\lvert f\rvert$$ over a disc or a square. Drag to rotate. The gold dot is where $$\lvert f\rvert$$ is largest on the grid, always on the boundary. For $$1/(z-b)$$, drag $$b$$ inside the region to see the holomorphy hypothesis fail and a peak appear inside.

{% include interactive-frame.html
  title="Maximum modulus"
  description="3D graph of |f| over a closed region; the maximum is always on the boundary when f is holomorphic."
  path="interactives/chapter05/cauchy.html?tab=maxmod&lang=en"
  height="660px"
%}

## Exercises

1. Find $$\max\lvert z^2+2z\rvert$$ on $$\overline{\mathbb{D}}$$ and where it is attained.
2. Find $$\max\lvert e^{z^2}\rvert$$ on $$\overline{\mathbb{D}}$$.
3. Find $$\min\lvert e^z\rvert$$ on $$\overline{\mathbb{D}}$$. Why is there no contradiction with Corollary 4?
4. Let $$f$$ be entire with $$\lvert f(z)\rvert=1$$ for $$\lvert z\rvert=1$$ and no zeros in $$\mathbb{D}$$. Prove $$f$$ is constant on $$\mathbb{D}$$.
5. Let $$f$$ be holomorphic on $$\mathbb{D}$$, continuous on $$\overline{\mathbb{D}}$$, with $$\lvert f\rvert\le1$$ on $$\overline{\mathbb{D}}$$ and $$f(0)=0$$. Prove $$\lvert f(z)\rvert\le\lvert z\rvert$$. (Hint: consider $$f(z)/z$$ on $$\overline{D}(0,r)$$.)
6. Let $$u$$ be harmonic on a bounded domain $$\Omega$$, continuous on $$\overline{\Omega}$$, with $$u=0$$ on $$\partial\Omega$$. Prove $$u\equiv0$$, assuming $$u=\operatorname{Re} f$$ with $$f$$ holomorphic on $$\Omega$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\lvert z\rvert\lvert z+2\rvert\le1\cdot3=3$$ on $$\overline{\mathbb{D}}$$, with equality at $$z=1$$. Maximum $$3$$.
2. $$\lvert e^{z^2}\rvert=e^{x^2-y^2}$$; on $$C(0,1)$$ this is $$e^{\cos2\theta}$$, largest value $$e$$ at $$z=\pm1$$.
3. $$e^{\operatorname{Re} z}$$ is smallest, equal to $$e^{-1}$$, at $$z=-1$$, on the boundary. Exactly as Corollary 4 says, since $$e^z$$ has no zeros.
4. Corollary 3 gives $$\lvert f\rvert\le1$$ on $$\overline{\mathbb{D}}$$; Corollary 4 gives $$\lvert f\rvert\ge1$$. So $$\lvert f\rvert=1$$ on $$\mathbb{D}$$, and Lemma 1 makes $$f$$ constant.
5. $$g(z)=f(z)/z$$ (with $$g(0)=f'(0)$$) is holomorphic on $$\mathbb{D}$$ by Theorem 1 of lesson 05-05. On $$C(0,r)$$: $$\lvert g\rvert\le1/r$$, so $$\lvert g\rvert\le1/r$$ on $$\overline{D}(0,r)$$. Letting $$r\to1$$: $$\lvert g\rvert\le1$$. This is the Schwarz lemma, studied in lesson 08-05.
6. $$e^f$$ and $$e^{-f}$$ have moduli $$e^{\pm u}$$, equal to $$1$$ on the boundary, so $$e^{u}\le1$$ and $$e^{-u}\le1$$ inside. Hence $$u\equiv0$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The modulus of a nonconstant holomorphic function has no local maximum in the domain.
- On a bounded domain: $$\max_{\overline{\Omega}}\lvert f\rvert=\max_{\partial\Omega}\lvert f\rvert$$.
- Without zeros, the minimum is also on the boundary; $$f(z)=z$$ shows this hypothesis is needed.
- On an unbounded domain the principle can fail ($$e^z$$ on the right half-plane).

</div>
