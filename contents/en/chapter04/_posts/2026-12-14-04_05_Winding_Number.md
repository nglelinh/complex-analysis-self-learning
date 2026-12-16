---
layout: post
title: "The Winding Number of a Closed Curve"
chapter: '04'
order: 5
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The winding number n(γ, a) = (1/2πi)∮ dz/(z − a) counts how many times a curve winds around a: it is an integer, constant on each connected component of the complement, zero on the unbounded component, and equal to the change of argument divided by 2π."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- define the winding number $$n(\gamma,a)$$ and prove that it is an integer;
- prove that it is constant on each connected component of $$\mathbb{C}\setminus\gamma^*$$ and zero on the unbounded component;
- read winding numbers off a picture by counting turns of the argument;
- use winding numbers to integrate rational functions over closed paths.

</div>

Lesson 04-01 computed $$\oint_{C(a,r)}\frac{dz}{z-a}=2\pi i$$, and lesson 04-02 showed that the integral of $$\frac1{z-a}$$ changes by exactly $$2\pi i$$ each time the path goes around $$a$$ once more. This lesson turns that remark into a precise notion.

## Definition and integrality

<div class="textbook-definition" markdown="1">
**Definition 1 (Winding number).** Let $$\gamma$$ be a closed path and $$a\notin\gamma^*$$. The *winding number* (index) of $$\gamma$$ with respect to $$a$$ is

$$
n(\gamma,a)=\frac{1}{2\pi i}\oint_\gamma\frac{dz}{z-a}.
$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $$n(\gamma,a)$$ is an integer.
</div>

*Proof idea.* The function $$g(t)=\int_a^t\frac{\gamma'(s)}{\gamma(s)-a}\,ds$$ is a "logarithm followed continuously" of $$\gamma(t)-a$$ along the path. After one full traversal $$\gamma$$ returns to its starting point, so $$e^{g}$$ returns to its old value, forcing $$g$$ to increase by a multiple of $$2\pi i$$.

<div class="textbook-proof" markdown="1">
Let $$\gamma:[\alpha,\beta]\to\mathbb{C}$$. Put $$g(t)=\int_\alpha^t\dfrac{\gamma'(s)}{\gamma(s)-a}\,ds$$, continuous on $$[\alpha,\beta]$$ and differentiable except at finitely many points, with $$g'(t)=\dfrac{\gamma'(t)}{\gamma(t)-a}$$. Consider $$h(t)=e^{-g(t)}\big(\gamma(t)-a\big)$$. At points of differentiability,

$$
h'(t)=e^{-g(t)}\Big(-g'(t)\big(\gamma(t)-a\big)+\gamma'(t)\Big)=0,
$$

so $$h$$ is constant on each piece and, being continuous, constant on $$[\alpha,\beta]$$. Thus $$e^{-g(\beta)}(\gamma(\beta)-a)=e^{-g(\alpha)}(\gamma(\alpha)-a)=\gamma(\alpha)-a$$. Since $$\gamma(\beta)=\gamma(\alpha)\ne a$$, we get $$e^{g(\beta)}=1$$, i.e. $$g(\beta)=2\pi ik$$ with $$k\in\mathbb{Z}$$ (lesson 03-01). But $$g(\beta)=\oint_\gamma\frac{dz}{z-a}$$, so $$n(\gamma,a)=k$$.
</div>

The proof also gives a geometric reading. Write $$\gamma(t)-a=r(t)e^{i\theta(t)}$$ with $$r>0$$ and $$\theta$$ continuous (an argument followed continuously). Then $$g(t)=\ln\frac{r(t)}{r(\alpha)}+i\big(\theta(t)-\theta(\alpha)\big)$$, and

<div class="textbook-statement" markdown="1">
**Reading the winding number.** $$n(\gamma,a)=\dfrac{\theta(\beta)-\theta(\alpha)}{2\pi}$$: the total signed angle turned by the vector from $$a$$ to the moving point on $$\gamma$$, divided by $$2\pi$$. Counterclockwise turning counts as positive.
</div>

## Constant on each component

<div class="textbook-theorem" markdown="1">
**Theorem 2.** The function $$a\mapsto n(\gamma,a)$$ is constant on each connected component of $$\mathbb{C}\setminus\gamma^*$$, and equals $$0$$ on the unbounded component.
</div>

<div class="textbook-proof" markdown="1">
$$\gamma^*$$ is compact, so $$U=\mathbb{C}\setminus\gamma^*$$ is open. For $$a\in U$$ let $$\delta=\operatorname{dist}(a,\gamma^*)>0$$. For $$\lvert b-a\rvert<\delta/2$$ and $$z\in\gamma^*$$ we have $$\lvert z-b\rvert>\delta/2$$ and

$$
\lvert n(\gamma,b)-n(\gamma,a)\rvert=\frac1{2\pi}\Big\lvert\oint_\gamma\frac{(b-a)\,dz}{(z-a)(z-b)}\Big\rvert\le\frac{\lvert b-a\rvert\,L(\gamma)}{2\pi\cdot\delta\cdot\delta/2}.
$$

So $$n(\gamma,\cdot)$$ is continuous on $$U$$. A continuous integer-valued function on a connected set is constant (lesson 01-01), so $$n(\gamma,\cdot)$$ is constant on each component.

Choose $$R$$ with $$\gamma^*\subset D(0,R)$$. The set $$\{\lvert z\rvert>R\}$$ is connected and misses $$\gamma^*$$, so it lies in one component, which is the unique unbounded component. For $$\lvert a\rvert>R$$, $$\lvert z-a\rvert\ge\lvert a\rvert-R$$ on $$\gamma^*$$, so $$\lvert n(\gamma,a)\rvert\le\dfrac{L(\gamma)}{2\pi(\lvert a\rvert-R)}<1$$ for $$\lvert a\rvert$$ large enough. Being an integer, it is $$0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 3.** $$n(\gamma^-,a)=-n(\gamma,a)$$. If $$\gamma_1,\gamma_2$$ are closed with the same base point, then $$n(\gamma_1+\gamma_2,a)=n(\gamma_1,a)+n(\gamma_2,a)$$.
</div>

<div class="textbook-proof" markdown="1">
Immediate from Proposition 1 of lesson 04-01.
</div>

## Examples

<div class="textbook-example" markdown="1">
**Example 1 (a circle traversed several times).** $$\gamma(t)=a+re^{ikt}$$, $$t\in[0,2\pi]$$, $$k\in\mathbb{Z}$$. Direct integration: $$\frac1{2\pi i}\int_0^{2\pi}\frac{ikre^{ikt}}{re^{ikt}}\,dt=k$$. So $$n(\gamma,b)=k$$ for $$\lvert b-a\rvert<r$$, and $$0$$ for $$\lvert b-a\rvert>r$$ (Theorem 2).
</div>

<div class="textbook-example" markdown="1">
**Example 2 (an ellipse yields a real integral).** Let $$\gamma(t)=2\cos t+i\sin t$$, $$t\in[0,2\pi]$$. Compare with the circle $$\gamma_0(t)=2e^{it}$$: $$\lvert\gamma(t)-\gamma_0(t)\rvert=\lvert\sin t\rvert<2=\lvert\gamma_0(t)\rvert$$, so by exercise 6 below, $$n(\gamma,0)=n(\gamma_0,0)=1$$. On the other hand:

$$
\frac{\gamma'(t)}{\gamma(t)}=\frac{(-2\sin t+i\cos t)(2\cos t-i\sin t)}{4\cos^2t+\sin^2t}=\frac{-3\sin t\cos t+2i}{4\cos^2t+\sin^2t}.
$$

The real part integrates to $$0$$ over $$[0,2\pi]$$ (substitute $$t\to2\pi-t$$). From $$n(\gamma,0)=1$$ we get

$$
\int_0^{2\pi}\frac{dt}{4\cos^2t+\sin^2t}=\pi .
$$

The argument "the winding number is an integer" gives the value of a real integral without finding an antiderivative. In general, for $$a,b>0$$, $$\int_0^{2\pi}\frac{dt}{a^2\cos^2t+b^2\sin^2t}=\frac{2\pi}{ab}$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (Pascal's limaçon).** $$\gamma(t)=(1+2\cos t)e^{it}$$, $$t\in[0,2\pi]$$, has a large loop and a small loop inside it (where $$1+2\cos t<0$$, i.e. $$t\in(\tfrac{2\pi}3,\tfrac{4\pi}3)$$). The small loop meets the real axis at $$0$$ and $$1$$. Counting turns:

- $$a=0.5$$ (inside the small loop): $$n(\gamma,a)=2$$;
- $$a=2$$ (inside the large loop, outside the small one): $$n(\gamma,a)=1$$;
- $$a=-0.5$$ and $$a=1.5i$$ (outside both): $$n(\gamma,a)=0$$.

These values were checked by numerical integration (mpmath).
</div>

<div class="textbook-example" markdown="1">
**Example 4 (a rational function over a closed path).** For $$\gamma$$ closed and avoiding $$\pm1$$, split $$\dfrac1{z^2-1}=\dfrac12\Big(\dfrac1{z-1}-\dfrac1{z+1}\Big)$$:

$$
\oint_\gamma\frac{dz}{z^2-1}=\pi i\big(n(\gamma,1)-n(\gamma,-1)\big).
$$

For $$\gamma=C(1,1)$$: $$n(\gamma,1)=1$$, $$n(\gamma,-1)=0$$, the integral is $$\pi i$$. For $$\gamma=C(0,2)$$: both winding numbers are $$1$$, the integral is $$0$$.
</div>

## Crossing the curve

Theorem 2 says the winding number can change only when $$a$$ crosses $$\gamma^*$$. One can prove (using Theorem 2 of lesson 04-01 for a small circular arc around the crossing point) that:

<div class="textbook-statement" markdown="1">
**Crossing rule.** When $$a$$ crosses a smooth arc of $$\gamma$$ that $$\gamma$$ traverses exactly once, from the right side to the left side with respect to the direction of $$\gamma$$, the winding number increases by exactly $$1$$.
</div>

This gives a quick way to read winding numbers: start from the unbounded component (winding number $$0$$), cross inward and add or subtract $$1$$ at each crossing. For the limaçon of Example 3, entering the large loop from outside gives $$1$$, entering the small loop next gives $$2$$.

We do not prove the Jordan curve theorem in this course. It adds that for a simple closed curve (no self-intersections) the complement has exactly two components and the winding number on the bounded one is $$\pm1$$.

## Interactive

The "Winding number" tab colours the plane by $$n(\gamma,a)$$ for several curves (a circle traversed several times, an ellipse, a limaçon, a figure eight, a square). Drag the point $$a$$ and the parameter $$t$$: the arrow from $$a$$ to $$\gamma(t)$$ turns and accumulates angle.

{% include interactive-frame.html
  title="The winding number of a curve"
  description="Drag the point a; the arrow from a to γ(t) turns, and the accumulated angle divided by 2π is n(γ, a). The background is coloured by the winding number."
  path="interactives/chapter04/contour.html?tab=winding&lang=en"
  height="660px"
%}

The reel below looks at the winding number another way: it draws the imaginary part of an antiderivative as a mesh surface in space. For holomorphic functions and for $$\frac{1}{z^2}$$ the surface closes up, so the integral over a closed path is $$0$$. For $$\frac{1}{z}$$ the surface is the helical staircase of $$\log z$$: each turn around the origin climbs $$2\pi$$, so a path that winds $$n$$ times climbs exactly $$n$$ levels. The end of the reel previews the residue theorem from chapter 07.

{% include reel.html src="residue-3d.mp4" caption="The residue theorem in 3D: z to the n, e to the z and 1/z² give a closed mesh (integral 0); Res/z tears the mesh into a helical staircase that climbs 2π·Res per turn; the Riemann surface of log z; two poles with three paths; a curve that winds twice; the formula ∮ f dz = 2πi Σ Res (Vietnamese on-screen text, no narration yet, about 5 min 6 s)." %}

## Exercises

1. For $$\gamma(t)=e^{3it}$$, $$t\in[0,2\pi]$$, compute $$n(\gamma,0)$$, $$n(\gamma,\tfrac12i)$$ and $$n(\gamma,2)$$.
2. Compute $$\displaystyle\oint_{C(0,2)}\frac{3z-1}{z(z-1)}\,dz$$.
3. Use Example 2 with $$\gamma(t)=3\cos t+2i\sin t$$ to compute $$\int_0^{2\pi}\dfrac{dt}{9\cos^2t+4\sin^2t}$$.
4. Prove: if $$\gamma^*$$ lies in an open half-plane not containing $$a$$, then $$n(\gamma,a)=0$$.
5. For the limaçon of Example 3, compute $$\oint_\gamma\dfrac{dz}{z-\tfrac12}+\oint_\gamma\dfrac{dz}{z-2}$$.
6. Prove that if $$\gamma_0,\gamma_1$$ are closed and parametrized on the same $$[\alpha,\beta]$$, and $$\lvert\gamma_1(t)-\gamma_0(t)\rvert<\lvert\gamma_0(t)-a\rvert$$ for all $$t$$, then $$n(\gamma_1,a)=n(\gamma_0,a)$$. Hint: consider $$\sigma(t)=\dfrac{\gamma_1(t)-a}{\gamma_0(t)-a}$$, which lies in the disc $$D(1,1)$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$3$$, $$3$$, $$0$$ (Example 1).
2. $$\dfrac{3z-1}{z(z-1)}=\dfrac1z+\dfrac2{z-1}$$; both $$0$$ and $$1$$ lie inside $$C(0,2)$$: $$2\pi i(1+2)=6\pi i$$.
3. $$\dfrac{2\pi}{3\cdot2}=\dfrac\pi3\approx1.0472$$.
4. A half-plane $$H$$ not containing $$a$$ is convex, and $$\frac1{z-a}$$ is holomorphic on $$H$$; by Theorem 2 of lesson 04-04, the integral is $$0$$.
5. $$2\pi i(2+1)=6\pi i$$.
6. $$\sigma$$ is closed and $$\sigma^*\subset D(1,1)$$ does not contain $$0$$, so $$n(\sigma,0)=0$$ (exercise 4). Since $$\dfrac{\sigma'}{\sigma}=\dfrac{\gamma_1'}{\gamma_1-a}-\dfrac{\gamma_0'}{\gamma_0-a}$$, we get $$0=n(\sigma,0)=n(\gamma_1,a)-n(\gamma_0,a)$$. (This is the "dog-walking theorem" of Chapter 08.)

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$n(\gamma,a)=\frac1{2\pi i}\oint_\gamma\frac{dz}{z-a}$$ is an integer: the total turning angle of $$\gamma(t)-a$$ divided by $$2\pi$$.
- The winding number is constant on each component of $$\mathbb{C}\setminus\gamma^*$$, zero on the unbounded component, and increases by $$1$$ when crossing the curve from right to left.
- Simple partial fractions: $$\oint_\gamma\sum_k\frac{c_k}{z-a_k}\,dz=2\pi i\sum_kc_k\,n(\gamma,a_k)$$.

</div>

The next lesson uses the winding number to state Cauchy's theorem in its most general form.

## Reference videos

- [The residue theorem in 3D](https://www.facebook.com/reel/1636548565165235): only the Res/z term tears the surface into a helical ramp.
