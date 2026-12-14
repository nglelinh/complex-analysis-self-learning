---
layout: post
title: "Cauchy's Theorem on Star-Shaped Domains"
chapter: '04'
order: 4
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "From Goursat's theorem we build a primitive of a holomorphic function on a star-shaped domain, deduce Cauchy's theorem for discs and convex domains, the existence of a branch of the logarithm on star-shaped domains avoiding 0, and evaluate the Gaussian integral with a cosine using a rectangle."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- recognize star-shaped and convex domains;
- prove that every holomorphic function on a star-shaped domain has a primitive, and deduce Cauchy's theorem;
- construct a branch of $$\log z$$ on a star-shaped domain not containing $$0$$;
- use Cauchy's theorem on a rectangle or a sector to compute real integrals.

</div>

By Theorem 3 of lesson 04-02, a primitive exists as soon as integrals are path independent. Goursat's theorem only gives this for boundaries of triangles. This lesson uses triangles sharing a common vertex to define a primitive as an integral along a segment.

## Star-shaped domains

<div class="textbook-definition" markdown="1">
**Definition 1 (Star-shaped domain).** An open set $$\Omega$$ is *star-shaped with respect to $$z_*\in\Omega$$* if for every $$z\in\Omega$$ the segment $$[z_*,z]$$ lies in $$\Omega$$. $$\Omega$$ is *convex* if it is star-shaped with respect to each of its points.
</div>

<div class="textbook-example" markdown="1">
**Example 1.**

- Discs, half-planes, open rectangles and open sectors are convex.
- $$\mathbb{C}\setminus(-\infty,0]$$ is star-shaped with respect to $$1$$ (and every point of $$(0,\infty)$$), but not convex: the segment from $$-1+i$$ to $$-1-i$$ crosses the cut.
- The unit disc minus the segment $$[0,1)$$ is star-shaped with respect to $$-\tfrac12$$.
- $$\mathbb{C}\setminus\{0\}$$ and the annulus $$\{1<\lvert z\rvert<2\}$$ are not star-shaped with respect to any point: for every $$z_*$$, the point $$-z_*$$ (or $$-\tfrac32z_*/\lvert z_*\rvert$$ for the annulus) cannot be joined to $$z_*$$ by a segment inside the set.
</div>

## Primitives on star-shaped domains

<div class="textbook-theorem" markdown="1">
**Theorem 1.** Let $$\Omega$$ be star-shaped with respect to $$z_*$$, $$p\in\Omega$$, and $$f$$ continuous on $$\Omega$$ and holomorphic on $$\Omega\setminus\{p\}$$ (the case where $$f$$ is holomorphic on all of $$\Omega$$ is a special case). Then

$$
F(z)=\int_{[z_*,z]}f(w)\,dw
$$

is a primitive of $$f$$ on $$\Omega$$.
</div>

*Proof idea.* For nearby $$z$$ and $$z+h$$, the triangle with vertices $$z_*,z,z+h$$ lies in $$\Omega$$. Goursat says the integral over its boundary is $$0$$, so $$F(z+h)-F(z)$$ is the integral over the short segment $$[z,z+h]$$, and the rest is identical to the proof of Theorem 3 of lesson 04-02.

<div class="textbook-proof" markdown="1">
Fix $$z\in\Omega$$ and choose $$r>0$$ with $$D(z,r)\subset\Omega$$. Let $$0<\lvert h\rvert<r$$. Every point $$w$$ of the segment $$[z,z+h]$$ lies in $$D(z,r)\subset\Omega$$, so the segment $$[z_*,w]\subset\Omega$$. The triangle $$T$$ with vertices $$z_*,z,z+h$$ is the union of the segments $$[z_*,w]$$, $$w\in[z,z+h]$$, so $$T\subset\Omega$$. By Theorem 3 of lesson 04-03,

$$
\int_{[z_*,z]}f\,dw+\int_{[z,z+h]}f\,dw+\int_{[z+h,z_*]}f\,dw=0,
$$

that is, $$F(z+h)-F(z)=\int_{[z,z+h]}f(w)\,dw$$. As in lesson 04-02,

$$
\Big\lvert\frac{F(z+h)-F(z)}{h}-f(z)\Big\rvert=\Big\lvert\frac1h\int_{[z,z+h]}\big(f(w)-f(z)\big)\,dw\Big\rvert\le\max_{w\in[z,z+h]}\lvert f(w)-f(z)\rvert\to0 .
$$

Hence $$F'(z)=f(z)$$. (If the triangle is degenerate, i.e. $$z_*,z,z+h$$ are collinear, the identity above is additivity of the integral along a segment.)
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Cauchy on star-shaped domains).** With $$\Omega$$ and $$f$$ as in Theorem 1, for every closed path $$\gamma$$ in $$\Omega$$:

$$
\oint_\gamma f(z)\,dz=0 .
$$

In particular this holds for every $$f$$ holomorphic on a disc or a convex domain.
</div>

<div class="textbook-proof" markdown="1">
$$f$$ has a primitive on $$\Omega$$ (Theorem 1); apply Theorem 1 of lesson 04-02.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (counterexample).** $$1/z$$ is holomorphic on $$\mathbb{C}\setminus\{0\}$$ but $$\oint_{C(0,1)}dz/z=2\pi i$$. There is no contradiction: $$\mathbb{C}\setminus\{0\}$$ is not star-shaped. On $$\mathbb{C}\setminus(-\infty,0]$$, a star-shaped domain, Theorem 1 gives the primitive $$\int_{[1,z]}dw/w$$, which is exactly $$\operatorname{Log} z$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $$\displaystyle\oint_{C(0,1)}\frac{e^z}{z-2}\,dz=0$$ and $$\displaystyle\oint_{C(0,1)}\frac{dz}{z^2+4}=0$$: both functions are holomorphic on the convex disc $$D(0,2)$$, which contains $$C(0,1)$$. Similarly $$\oint_{C(2,1)}\operatorname{Log} z\,dz=0$$ because $$\operatorname{Log}$$ is holomorphic on $$D(2,2)\subset\mathbb{C}\setminus(-\infty,0]$$.
</div>

## Branches of the logarithm on star-shaped domains

<div class="textbook-theorem" markdown="1">
**Corollary 3.** If $$\Omega$$ is star-shaped and $$0\notin\Omega$$, there is a branch $$L$$ of $$\log z$$ on $$\Omega$$, that is, $$L$$ is holomorphic and $$e^{L(z)}=z$$. Then $$e^{L/2}$$ is a branch of $$\sqrt z$$ on $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Let $$z_*$$ be the star centre and choose $$c$$ with $$e^c=z_*$$. Put $$L(z)=c+\int_{[z_*,z]}\dfrac{dw}{w}$$; by Theorem 1, $$L'=1/z$$. The function $$h(z)=ze^{-L(z)}$$ has $$h'=e^{-L}-z\cdot\tfrac1z\,e^{-L}=0$$, so $$h$$ is constant on the domain $$\Omega$$ (Corollary 2 of lesson 04-02), and $$h(z_*)=z_*e^{-c}=1$$. Hence $$e^{L}=z$$.
</div>

Example: on $$\mathbb{C}\setminus[0,\infty)$$, star-shaped with respect to $$-1$$, the branch with $$L(-1)=i\pi$$ has argument in $$(0,2\pi)$$; it gives $$L(i)=\tfrac{i\pi}2$$, $$L(-i)=\tfrac{3i\pi}2$$. Once Chapter 05 proves that the derivative of a holomorphic function is holomorphic, the same argument with $$g'/g$$ in place of $$1/z$$ gives a branch of $$\log g$$ for every holomorphic $$g$$ without zeros on a star-shaped domain. Lesson 04-06 extends both results to simply connected domains.

## Computing a real integral with a rectangle

<div class="textbook-example" markdown="1">
**Example 4 (the Gaussian integral with a cosine).** Prove that for $$b\in\mathbb{R}$$:

$$
\int_0^\infty e^{-x^2}\cos(2bx)\,dx=\frac{\sqrt\pi}{2}e^{-b^2}.
$$

Apply Theorem 2 to the entire function $$f(z)=e^{-z^2}$$ on the boundary of the rectangle with vertices $$-R$$, $$R$$, $$R+ib$$, $$-R+ib$$ (assume $$b>0$$):

- the bottom side gives $$\int_{-R}^Re^{-x^2}\,dx\to\sqrt\pi$$;
- the top side, traversed from $$R+ib$$ to $$-R+ib$$, gives $$-\int_{-R}^Re^{-(x+ib)^2}\,dx=-e^{b^2}\int_{-R}^Re^{-x^2}e^{-2ibx}\,dx$$;
- on the vertical sides $$z=\pm R+iy$$, $$0\le y\le b$$: $$\lvert e^{-z^2}\rvert=e^{-R^2+y^2}\le e^{-R^2+b^2}$$, length $$b$$, so by the $$ML$$ estimate both integrals tend to $$0$$.

Letting $$R\to\infty$$: $$\int_{-\infty}^{\infty}e^{-x^2}e^{-2ibx}\,dx=\sqrt\pi\,e^{-b^2}$$. Taking real parts and using that $$e^{-x^2}\cos2bx$$ is even gives the result. For $$b=1$$: $$\dfrac{\sqrt\pi}{2e}\approx0.32602$$, matching numerical integration.
</div>

The idea: instead of computing a hard real integral, shift the line of integration to a parallel line where the function is easier to handle. Cauchy's theorem guarantees that the shift does not change the result, as long as the connecting sides tend to $$0$$.

## Interactive

The "Deforming the curve" tab in lesson 04-06 shows the same idea in general form. Here, in the "Contour integral" tab, choose $$e^z$$ or $$z^2$$ and bend the path: the integral does not change, because the whole plane is convex.

{% include interactive-frame.html
  title="Integrals on a convex domain"
  description="A function holomorphic on the whole plane: however the path is bent, the integral stays the same."
  path="interactives/chapter04/contour.html?tab=integral&lang=en"
  height="660px"
%}

## Exercises

1. Which of the following sets are star-shaped, and with respect to which points: the half-plane $$\operatorname{Re} z>0$$; $$\mathbb{C}\setminus[0,\infty)$$; $$\mathbb{C}\setminus\{0\}$$; the cross $$\{\lvert x\rvert<1\}\cup\{\lvert y\rvert<1\}$$?
2. Explain why $$\oint_\gamma\dfrac{\sin z}{z^2+9}\,dz=0$$ for every closed path $$\gamma$$ in the disc $$D(0,3)$$.
3. Compute $$\int_0^\infty e^{-x^2}\cos x\,dx$$.
4. (Fresnel integrals.) Apply Theorem 2 to $$e^{iz^2}$$ on the boundary of the sector $$\{re^{i\theta}:0\le r\le R,\ 0\le\theta\le\pi/4\}$$. Use $$\sin2\theta\ge\tfrac{4\theta}{\pi}$$ on $$[0,\tfrac\pi4]$$ to show that the integral over the arc tends to $$0$$, and deduce $$\int_0^\infty\cos(x^2)\,dx=\int_0^\infty\sin(x^2)\,dx=\sqrt{\pi/8}$$.
5. Find the branch $$L$$ of $$\log z$$ on $$\mathbb{C}\setminus[0,\infty)$$ with $$L(-1)=-i\pi$$. Compute $$L(i)$$.
6. Where does the proof of Theorem 1 break down for the annulus $$\{1<\lvert z\rvert<2\}$$?

<details markdown="1">
<summary>Answers and hints</summary>

1. The half-plane is convex. $$\mathbb{C}\setminus[0,\infty)$$ is star-shaped with respect to every point of $$(-\infty,0)$$. $$\mathbb{C}\setminus\{0\}$$ is not star-shaped. The cross is star-shaped with respect to every point of the square $$\{\lvert x\rvert<1,\lvert y\rvert<1\}$$, but not convex.
2. $$z^2+9=0$$ at $$\pm3i$$, outside $$D(0,3)$$; the function is holomorphic on this convex disc.
3. Example 4 with $$b=\tfrac12$$: $$\dfrac{\sqrt\pi}2e^{-1/4}\approx0.69019$$.
4. On the side $$[0,R]$$: $$\int_0^Re^{ix^2}dx$$. On the side $$z=re^{i\pi/4}$$: $$e^{iz^2}=e^{-r^2}$$, giving $$-e^{i\pi/4}\int_0^Re^{-r^2}dr$$. On the arc: $$\lvert e^{iz^2}\rvert=e^{-R^2\sin2\theta}$$, so the modulus of the integral is at most $$\int_0^{\pi/4}e^{-4R^2\theta/\pi}R\,d\theta<\dfrac{\pi}{4R}\to0$$. Hence $$\int_0^\infty e^{ix^2}dx=e^{i\pi/4}\dfrac{\sqrt\pi}2=\dfrac{\sqrt\pi}{2\sqrt2}(1+i)$$, and $$\dfrac{\sqrt\pi}{2\sqrt2}=\sqrt{\pi/8}\approx0.62666$$.
5. $$L$$ has argument in $$(-2\pi,0)$$: $$L(i)=\tfrac{i\pi}2-2\pi i=-\tfrac{3i\pi}2$$.
6. There is no point $$z_*$$ such that every segment $$[z_*,z]$$ stays in the annulus, so $$F$$ cannot be defined. And the conclusion really fails: $$\oint_{C(0,3/2)}dz/z=2\pi i$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- On a star-shaped domain, $$F(z)=\int_{[z_*,z]}f\,dw$$ is a primitive of every holomorphic $$f$$ (one point of mere continuity is allowed).
- **Cauchy's theorem:** $$\oint_\gamma f\,dz=0$$ for every closed path in a star-shaped domain, in particular in discs and convex domains.
- A star-shaped domain not containing $$0$$ carries branches of $$\log z$$ and $$\sqrt z$$.
- Shift the line of integration (rectangles, sectors) to compute real integrals such as $$\int_0^\infty e^{-x^2}\cos2bx\,dx$$ and the Fresnel integrals.

</div>
