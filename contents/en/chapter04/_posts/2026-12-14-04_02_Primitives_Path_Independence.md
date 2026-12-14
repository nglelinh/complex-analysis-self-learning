---
layout: post
title: "Primitives and Path Independence"
chapter: '04'
order: 2
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The fundamental theorem for contour integrals: if a function has a primitive, its integral depends only on the endpoints and vanishes over every closed path; the converse also holds. Why 1/z has no primitive on ℂ ∖ {0}, although it has the primitive Log z on ℂ ∖ (−∞, 0]."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- compute contour integrals with a primitive, without parametrizing;
- prove that three conditions are equivalent: having a primitive, path independence, and vanishing integrals over all closed paths;
- explain why $$1/z$$ has no primitive on $$\mathbb{C}\setminus\{0\}$$ but has one on the plane minus a ray.

</div>

Example 2 of lesson 04-01 showed that $$\int\bar z\,dz$$ from $$1$$ to $$-1$$ depends on the path, while $$\int z^2\,dz$$ apparently does not. In real analysis, $$\int_a^bF'(t)\,dt=F(b)-F(a)$$. This lesson carries that formula over to complex contour integrals.

## The fundamental theorem for contour integrals

<div class="textbook-definition" markdown="1">
**Definition 1 (Primitive).** Let $$U\subset\mathbb{C}$$ be open and $$f:U\to\mathbb{C}$$ continuous. A *primitive* of $$f$$ on $$U$$ is a holomorphic function $$F:U\to\mathbb{C}$$ with $$F'=f$$ on $$U$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** If $$f$$ is continuous on $$U$$ and has a primitive $$F$$ on $$U$$, then for every path $$\gamma$$ in $$U$$ from $$z_1$$ to $$z_2$$:

$$
\int_\gamma f(z)\,dz=F(z_2)-F(z_1).
$$

In particular $$\oint_\gamma f(z)\,dz=0$$ for every closed path $$\gamma$$ in $$U$$.
</div>

<div class="textbook-proof" markdown="1">
On each smooth piece $$[t_{j-1},t_j]$$, the chain rule (lesson 02-01, applied to a holomorphic function composed with a differentiable curve) gives $$\dfrac{d}{dt}F(\gamma(t))=F'(\gamma(t))\gamma'(t)=f(\gamma(t))\gamma'(t)$$. Applying the fundamental theorem of calculus to the real and imaginary parts:

$$
\int_{t_{j-1}}^{t_j}f(\gamma(t))\gamma'(t)\,dt=F(\gamma(t_j))-F(\gamma(t_{j-1})).
$$

Summing over $$j$$, the intermediate terms cancel and $$F(\gamma(b))-F(\gamma(a))$$ remains.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 2.** If $$U$$ is a domain (open and connected) and $$F'=0$$ on $$U$$, then $$F$$ is constant.
</div>

<div class="textbook-proof" markdown="1">
Any two points of a domain can be joined by a polygonal path in the domain (lesson 01-01). By Theorem 1 with $$f=0$$, $$F$$ takes the same value at the two points.
</div>

<div class="textbook-example" markdown="1">
**Example 1.**

- $$z^n$$ with $$n\ge0$$ has the primitive $$\dfrac{z^{n+1}}{n+1}$$ on $$\mathbb{C}$$; for $$n\le-2$$ the same holds on $$\mathbb{C}\setminus\{0\}$$. So $$\int_\gamma z^3\,dz=\dfrac{(1+i)^4}{4}=-1$$ along every path from $$0$$ to $$1+i$$. This is another way to see Theorem 2 of lesson 04-01 for $$n\ne-1$$.
- $$\int_\gamma e^z\,dz=e^{i\pi}-e^0=-2$$ along every path from $$0$$ to $$i\pi$$.
- $$\int_\gamma\cos z\,dz=\sin i=i\sinh1\approx1.1752i$$ along every path from $$0$$ to $$i$$.
- $$\displaystyle\int_\gamma\frac{dz}{z^2}=\Big[-\frac1z\Big]_1^{2i}=-\frac1{2i}+1=1+\frac i2$$ along every path from $$1$$ to $$2i$$ avoiding $$0$$.
</div>

## Three equivalent conditions

<div class="textbook-theorem" markdown="1">
**Theorem 3.** Let $$f$$ be continuous on a domain $$U$$. The following are equivalent:

1. $$f$$ has a primitive on $$U$$;
2. $$\oint_\gamma f\,dz=0$$ for every closed path $$\gamma$$ in $$U$$;
3. $$\int_\gamma f\,dz$$ depends only on the initial and final points of $$\gamma$$.
</div>

*Proof idea.* (1)⇒(2) is Theorem 1. (2)⇔(3) because two paths with the same endpoints, one of them reversed, form a closed path. The main part is (3)⇒(1): fix $$z_0$$, let $$F(z)$$ be the integral from $$z_0$$ to $$z$$, and prove $$F'=f$$ with the $$ML$$ estimate.

<div class="textbook-proof" markdown="1">
(2)⇒(3): if $$\gamma_1,\gamma_2$$ both run from $$z_1$$ to $$z_2$$, then $$\gamma_1+\gamma_2^-$$ is closed, so $$0=\int_{\gamma_1}f\,dz-\int_{\gamma_2}f\,dz$$. (3)⇒(2): a closed path from $$z_1$$ back to $$z_1$$ gives the same integral as the constant path, namely $$0$$.

(3)⇒(1): fix $$z_0\in U$$, and for $$z\in U$$ let $$F(z)=\int_{\gamma_z}f\,dw$$, where $$\gamma_z$$ is any path in $$U$$ from $$z_0$$ to $$z$$ (one exists since $$U$$ is connected; the value does not depend on the choice by (3)). Given $$z\in U$$, choose $$r>0$$ with $$D(z,r)\subset U$$. For $$0<\lvert h\rvert<r$$, following $$\gamma_z$$ by the segment $$[z,z+h]$$ gives a path to $$z+h$$, so

$$
F(z+h)-F(z)=\int_{[z,z+h]}f(w)\,dw,\qquad \frac{F(z+h)-F(z)}{h}-f(z)=\frac1h\int_{[z,z+h]}\big(f(w)-f(z)\big)\,dw,
$$

since $$\int_{[z,z+h]}dw=h$$. By the $$ML$$ estimate the modulus of the right-hand side is at most $$\max_{w\in[z,z+h]}\lvert f(w)-f(z)\rvert$$, which tends to $$0$$ as $$h\to0$$ because $$f$$ is continuous. Hence $$F'(z)=f(z)$$.
</div>

## The case of $$1/z$$

<div class="textbook-example" markdown="1">
**Example 2 ($$1/z$$ has no primitive on $$\mathbb{C}\setminus\{0\}$$).** By Theorem 2 of lesson 04-01, $$\oint_{C(0,1)}\dfrac{dz}{z}=2\pi i\ne0$$. Condition (2) of Theorem 3 fails, so $$1/z$$ has no primitive on $$\mathbb{C}\setminus\{0\}$$. This is a second proof of the conclusion reached after Theorem 3 of lesson 03-03.
</div>

On $$\Omega_0=\mathbb{C}\setminus(-\infty,0]$$, however, $$1/z$$ has the primitive $$\operatorname{Log} z$$ (Theorem 1 of lesson 03-03). Therefore:

- From $$1$$ to $$1+i$$ along any path in $$\Omega_0$$: $$\int\dfrac{dz}{z}=\operatorname{Log}(1+i)=\ln\sqrt2+\dfrac{i\pi}4\approx0.3466+0.7854i$$.
- From $$-i$$ to $$i$$ through the right half-plane: $$\operatorname{Log} i-\operatorname{Log}(-i)=i\pi$$.
- From $$1$$ to $$-1$$: the upper semicircle gives $$i\pi$$, the lower semicircle gives $$-i\pi$$. Both paths end at $$-1$$, which lies on the cut, so they require two different branches (or limits from the two sides of the cut). The difference $$2\pi i$$ is exactly the integral over the whole circle.

<div class="textbook-statement" markdown="1">
**Rule.** The integral of $$1/(z-a)$$ over a closed path measures how many times the path winds around $$a$$, times $$2\pi i$$. Lesson 04-05 turns this remark into the definition of the *winding number*.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (partial fractions).** Compute $$\oint_{C(0,1)}\dfrac{dz}{z(z-2)}$$. We have $$\dfrac1{z(z-2)}=-\dfrac1{2z}+\dfrac1{2(z-2)}$$. The first term gives $$-\tfrac12\cdot2\pi i=-\pi i$$. The second has the primitive $$\tfrac12\operatorname{Log}(2-z)$$ on $$D(0,2)$$: for $$\lvert z\rvert<2$$, $$\operatorname{Re}(2-z)>0$$, so $$\operatorname{Log}(2-z)$$ is holomorphic with derivative $$\dfrac{-1}{2-z}=\dfrac1{z-2}$$. The integral of the second term is $$0$$. Result: $$-\pi i$$.
</div>

<div class="textbook-example" markdown="1">
**Example 4 ($$\bar z$$ has no primitive on any open set).** If $$F'=\bar z$$ on a disc $$D$$, then $$\oint_{C}\bar z\,dz=0$$ for every circle $$C$$ in $$D$$. But for $$C=C(a,r)$$, $$\bar z=\bar a+r^2/(z-a)$$ on $$C$$, so the integral equals $$2\pi ir^2\ne0$$. Another argument: if $$F$$ is holomorphic then $$F'$$ is holomorphic too (Chapter 05), and $$\bar z$$ fails the Cauchy–Riemann equations.
</div>

## The remaining question

Theorem 3 turns the question "when is there a primitive" into "when does the integral over every closed path vanish". For $$z^n$$ ($$n\ne-1$$), $$e^z$$, $$\cos z$$ we can find primitives by hand. For an arbitrary holomorphic function, such as $$e^{z^2}$$ or $$\dfrac{1}{1+z^4}$$ on a disc, we have no method yet. The next three lessons give the answer: on a disc, on a star-shaped domain, and on a simply connected domain, *every* holomorphic function has a primitive.

## Interactive

In the "Contour integral" tab, choose $$f=1/z$$ and bend the path from $$A$$ to $$B$$ until it crosses the origin. The value of the integral jumps by exactly $$2\pi i$$ at the moment the path sweeps across $$0$$; for $$z^2$$ and $$e^z$$ the value does not change.

{% include interactive-frame.html
  title="Path independence"
  description="For a function with a primitive, bending the path does not change the integral; for 1/z the value jumps by 2πi when the path crosses the origin."
  path="interactives/chapter04/contour.html?tab=integral&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\int_\gamma ze^{z^2}\,dz$$ along any path from $$0$$ to $$i\pi$$.
2. Compute $$\int_\gamma(3z^2-2z+1)\,dz$$ along any path from $$i$$ to $$1$$.
3. Compute $$\int_\gamma\dfrac{dz}{z}$$ along the path from $$1$$ to $$e^{3i}$$ running counterclockwise on $$C(0,1)$$ (the angle increases from $$0$$ to $$3$$), and along the clockwise path (the angle decreases from $$0$$ to $$3-2\pi$$).
4. Show that $$\oint_\gamma\dfrac{dz}{(z-a)^k}=0$$ for every closed path $$\gamma$$ avoiding $$a$$ and every integer $$k\ge2$$.
5. Does $$f(z)=\dfrac{1}{z^2-1}$$ have a primitive on $$\mathbb{C}\setminus\{-1,1\}$$? Hint: compute $$\oint_{C(1,1)}f\,dz$$ using partial fractions as in Example 3.
6. Prove: if $$f$$ is continuous on a domain $$U$$ and has two primitives $$F_1,F_2$$, then $$F_1-F_2$$ is constant.

<details markdown="1">
<summary>Answers and hints</summary>

1. Primitive $$\tfrac12e^{z^2}$$: $$\tfrac12\big(e^{(i\pi)^2}-1\big)=\tfrac12(e^{-\pi^2}-1)\approx-0.49997$$.
2. Primitive $$z^3-z^2+z$$: at $$1$$ it equals $$1$$; at $$i$$ it equals $$-i+1+i=1$$. The integral is $$0$$.
3. Counterclockwise: along the path $$\log z=it$$ followed continuously, so the integral is $$3i$$. Clockwise: $$(3-2\pi)i\approx-3.2832i$$. The difference is $$2\pi i$$.
4. $$(z-a)^{-k}$$ has the primitive $$\dfrac{(z-a)^{1-k}}{1-k}$$ on $$\mathbb{C}\setminus\{a\}$$; apply Theorem 1.
5. No. $$f=\tfrac12\big(\tfrac1{z-1}-\tfrac1{z+1}\big)$$. On $$C(1,1)$$ the term $$\tfrac1{z-1}$$ gives $$2\pi i$$; the term $$\tfrac1{z+1}$$ has the primitive $$\operatorname{Log}(z+1)$$ on $$\operatorname{Re} z>-1$$, which contains $$C(1,1)$$, so it gives $$0$$. Hence $$\oint_{C(1,1)}f\,dz=\pi i\ne0$$.
6. $$(F_1-F_2)'=0$$ on the domain; apply Corollary 2.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- If $$F'=f$$ and $$\gamma$$ runs from $$z_1$$ to $$z_2$$, then $$\int_\gamma f\,dz=F(z_2)-F(z_1)$$, and the integral over every closed path is $$0$$.
- On a domain: primitive ⇔ path independence ⇔ zero integral over every closed path.
- $$1/z$$ has no primitive on $$\mathbb{C}\setminus\{0\}$$ because $$\oint_{C(0,1)}dz/z=2\pi i$$; on the plane minus a ray it has one ($$\operatorname{Log} z$$ or $$\log_\alpha z$$).
- Still to prove: a holomorphic function on a disc always has a primitive (lessons 04-03 and 04-04).

</div>
