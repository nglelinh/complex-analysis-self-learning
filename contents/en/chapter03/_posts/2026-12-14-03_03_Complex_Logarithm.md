---
layout: post
title: "The Complex Logarithm and the Principal Branch"
chapter: '03'
order: 3
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "The multivalued logarithm log z = ln|z| + i arg z, the principal branch Log z with cut (−∞, 0], its derivative 1/z, other branches, no continuous branch on ℂ ∖ {0}, and when Log(zw) ≠ Log z + Log w."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- list all values of $$\log z$$ and compute the principal branch $$\operatorname{Log} z$$;
- prove that $$\operatorname{Log}$$ is holomorphic on $$\mathbb{C}\setminus(-\infty,0]$$ with derivative $$1/z$$;
- prove that there is no continuous branch of $$\log$$ on $$\mathbb{C}\setminus\{0\}$$;
- construct a branch with its cut along any ray, and know when $$\operatorname{Log}(zw)=\operatorname{Log} z+\operatorname{Log} w$$.

</div>

By lesson 03-01, the equation $$e^w=z$$ with $$z\ne0$$ has infinitely many solutions, $$2\pi i$$ apart. To get a logarithm *function* we must pick one solution for each $$z$$, and pick it so that the result is continuous. This lesson shows that such a choice always costs a branch cut.

## The multivalued logarithm

<div class="textbook-definition" markdown="1">
**Definition 1 (Multivalued logarithm).** For $$z\ne0$$, $$\log z$$ is the set of all $$w$$ with $$e^w=z$$:

$$
\log z=\{\ln\lvert z\rvert+i(\operatorname{Arg} z+2\pi k): k\in\mathbb{Z}\}=\ln\lvert z\rvert+i\arg z .
$$

</div>

The formula follows from Theorems 2 and 3 of lesson 03-01: $$e^{x+iy}=z$$ if and only if $$e^x=\lvert z\rvert$$ and $$y$$ is an argument of $$z$$. The real part of every value is $$\ln\lvert z\rvert$$; only the imaginary part is multivalued.

<div class="textbook-example" markdown="1">
**Example 1.** $$\log(-1)=\{(2k+1)\pi i\}$$, $$\log i=\{i(\tfrac\pi2+2\pi k)\}$$, $$\log1=\{2\pi ik\}$$. So even $$\log1$$ has infinitely many values, only one of which is $$0$$.
</div>

## Branches of the logarithm, the principal branch

<div class="textbook-definition" markdown="1">
**Definition 2 (Branch, principal branch).** Let $$U\subset\mathbb{C}\setminus\{0\}$$ be open. A *branch of $$\log$$ on $$U$$* is a continuous function $$L:U\to\mathbb{C}$$ with $$e^{L(z)}=z$$ for all $$z\in U$$. The *principal branch* is

$$
\operatorname{Log} z=\ln\lvert z\rvert+i\operatorname{Arg} z,\qquad \operatorname{Arg} z\in(-\pi,\pi],
$$

defined on $$\mathbb{C}\setminus\{0\}$$ and a branch on $$\Omega_0=\mathbb{C}\setminus(-\infty,0]$$. The half-line $$(-\infty,0]$$ is called the *branch cut* of the principal branch.
</div>

$$\operatorname{Log}$$ is the inverse of $$\exp$$ on the fundamental strip $$-\pi<\operatorname{Im} w\le\pi$$ (Theorem 4 of lesson 03-01). On the cut $$\operatorname{Log}$$ still has values but is not continuous: for $$x<0$$,

$$
\lim_{\varepsilon\to0^+}\operatorname{Log}(x+i\varepsilon)=\ln\lvert x\rvert+i\pi,\qquad \lim_{\varepsilon\to0^+}\operatorname{Log}(x-i\varepsilon)=\ln\lvert x\rvert-i\pi .
$$

The two edges of the cut differ by exactly $$2\pi i$$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 ($$\operatorname{Log}$$ is holomorphic).** $$\operatorname{Log}$$ is holomorphic on $$\Omega_0=\mathbb{C}\setminus(-\infty,0]$$ and $$(\operatorname{Log} z)'=1/z$$.
</div>

*Proof idea.* First prove that $$\operatorname{Arg}$$ is continuous on $$\Omega_0$$ through an explicit formula. Then use $$e^{\operatorname{Log} z}=z$$ and the derivative of an inverse function.

<div class="textbook-proof" markdown="1">
*Continuity.* For $$z=x+iy\in\Omega_0$$ we have $$\lvert z\rvert+x>0$$ and

$$
\operatorname{Arg} z=2\arctan\frac{y}{\lvert z\rvert+x}.
$$

Indeed, if $$z=re^{i\theta}$$ with $$\theta\in(-\pi,\pi)$$, then $$\dfrac{y}{r+x}=\dfrac{\sin\theta}{1+\cos\theta}=\tan\dfrac\theta2$$ and $$\tfrac\theta2\in(-\tfrac\pi2,\tfrac\pi2)$$. The right-hand side is continuous on $$\Omega_0$$, so $$\operatorname{Log}$$ is continuous on $$\Omega_0$$.

*Differentiability.* Fix $$z\in\Omega_0$$, let $$w=\operatorname{Log} z$$, and for small $$h\ne0$$ let $$w_h=\operatorname{Log}(z+h)$$. Since $$\operatorname{Log}$$ is injective, $$w_h\ne w$$, and since $$\operatorname{Log}$$ is continuous, $$w_h\to w$$ as $$h\to0$$. Therefore

$$
\frac{\operatorname{Log}(z+h)-\operatorname{Log} z}{h}=\frac{w_h-w}{e^{w_h}-e^{w}}\longrightarrow\frac{1}{(e^w)'}=\frac1{e^w}=\frac1z .
$$

</div>

## Any two branches differ by a constant $$2\pi ik$$

<div class="textbook-theorem" markdown="1">
**Theorem 2.** If $$L_1,L_2$$ are branches of $$\log$$ on a domain $$U$$ (open and connected), then there is $$k\in\mathbb{Z}$$ with $$L_1-L_2\equiv2\pi ik$$ on $$U$$. Every branch is holomorphic with derivative $$1/z$$.
</div>

<div class="textbook-proof" markdown="1">
$$e^{L_1-L_2}=z/z=1$$, so $$g=(L_1-L_2)/(2\pi i)$$ takes integer values (Theorem 3 of lesson 03-01). $$g$$ is continuous, $$U$$ is connected, and the integers form a discrete set, so $$g$$ is constant (Chapter 01: a continuous image of a connected set is connected). For the derivative: around each $$z_0\in U$$ choose a ray $$\rho$$ from the origin that misses $$z_0$$; the branch $$\log_\alpha$$ below is holomorphic on $$\mathbb{C}\setminus\rho$$ with derivative $$1/z$$, and on a small disc around $$z_0$$, $$L$$ equals $$\log_\alpha$$ plus a constant.
</div>

<div class="textbook-definition" markdown="1">
**Definition 3 (Branch with cut along the ray $$\alpha$$).** For $$\alpha\in\mathbb{R}$$ let $$\arg_\alpha z$$ be the unique argument in $$(\alpha,\alpha+2\pi]$$ and set $$\log_\alpha z=\ln\lvert z\rvert+i\arg_\alpha z$$. The cut is the closed ray $$\{\rho e^{i\alpha}:\rho\ge0\}$$.
</div>

We have $$\log_\alpha z=\operatorname{Log}\big(ze^{-i(\alpha+\pi)}\big)+i(\alpha+\pi)$$: the rotation $$z\mapsto ze^{-i(\alpha+\pi)}$$ takes the ray $$\alpha$$ to the negative real axis. Hence $$\log_\alpha$$ is holomorphic off the ray $$\alpha$$, with derivative $$1/z$$. The principal branch corresponds to $$\alpha=-\pi$$.

<div class="textbook-example" markdown="1">
**Example 2.** The branch whose cut is the negative imaginary axis corresponds to $$\alpha=-\pi/2$$, with arguments in $$(-\tfrac\pi2,\tfrac{3\pi}2]$$. For this branch $$\log_{-\pi/2}(-1)=i\pi$$ and $$\log_{-\pi/2}(-1-i)=\ln\sqrt2+\tfrac{5\pi}{4}i$$, while $$\operatorname{Log}(-1-i)=\ln\sqrt2-\tfrac{3\pi}4i\approx0.3466-2.3562i$$. The two values differ by $$2\pi i$$. This branch is continuous on the whole negative real axis, where the principal branch is cut.
</div>

## No continuous logarithm around the origin

<div class="textbook-theorem" markdown="1">
**Theorem 3.** There is no continuous branch of $$\log$$ on the unit circle $$C(0,1)$$. Hence there is none on $$\mathbb{C}\setminus\{0\}$$, nor on any open set containing a circle around the origin.
</div>

<div class="textbook-proof" markdown="1">
Suppose $$L$$ is continuous on $$C(0,1)$$ with $$e^{L(z)}=z$$. The arc $$A=C(0,1)\setminus\{-1\}$$ is connected, and both $$L$$ and $$\operatorname{Log}$$ are continuous on $$A$$. The argument of Theorem 2 gives $$L-\operatorname{Log}\equiv2\pi ik$$ on $$A$$. Letting $$\theta\to\pi^-$$ and $$\theta\to-\pi^+$$:

$$
L(-1)=\lim_{\theta\to\pi^-}\big(i\theta+2\pi ik\big)=i\pi+2\pi ik,\qquad L(-1)=\lim_{\theta\to-\pi^+}\big(i\theta+2\pi ik\big)=-i\pi+2\pi ik .
$$

The two values differ by $$2\pi i$$: a contradiction.
</div>

Consequence: $$1/z$$ has no primitive on $$\mathbb{C}\setminus\{0\}$$. A primitive $$F$$ of $$1/z$$ (holomorphic, hence continuous) would make $$ze^{-F(z)}$$ have derivative $$e^{-F}-z\cdot\tfrac1ze^{-F}=0$$, so $$e^{F}=cz$$ with $$c\ne0$$, and $$F-\operatorname{Log} c$$ would be a continuous branch of $$\log$$. Chapter 04 computes $$\oint_{C(0,1)}dz/z=2\pi i\ne0$$ and proves that on a simply connected domain not containing $$0$$ a branch of $$\log$$ always exists.

### Short Video: 3D Riemann Surface of the Complex Logarithm (31 s)

A light-studio 3D animation showing how winding once around the origin lifts $$\log z$$ up one floor by $$2\pi i$$ on the helicoid, whereas any closed loop that misses the origin returns to its starting sheet.

{% include reel.html src="complex-log-studio3d.mp4" caption="3D Riemann helicoid of the Complex Logarithm (31 s): every turn around 0 adds 2πi, while loops missing 0 return to the same floor." %}

## Which identities survive

<div class="textbook-theorem" markdown="1">
**Proposition 4.** For $$z,w\ne0$$:

1. $$e^{\operatorname{Log} z}=z$$ always; $$\operatorname{Log}(e^z)=z$$ if and only if $$-\pi<\operatorname{Im} z\le\pi$$.
2. $$\operatorname{Log}(zw)=\operatorname{Log} z+\operatorname{Log} w+2\pi iN$$ with $$N\in\{-1,0,1\}$$, and $$N=0$$ if and only if $$\operatorname{Arg} z+\operatorname{Arg} w\in(-\pi,\pi]$$.
3. The multivalued form $$\log(zw)=\log z+\log w$$ (an equality of sets) always holds.
</div>

<div class="textbook-proof" markdown="1">
(1) By definition and Theorem 4 of lesson 03-01. (2) Both sides have real part $$\ln\lvert z\rvert+\ln\lvert w\rvert$$. Imaginary parts: $$\operatorname{Arg} z+\operatorname{Arg} w\in(-2\pi,2\pi]$$ is an argument of $$zw$$, so the difference $$\operatorname{Arg} z+\operatorname{Arg} w-\operatorname{Arg}(zw)$$ is a multiple of $$2\pi$$. This difference lies in $$(-3\pi,3\pi)$$, so it equals $$-2\pi N$$ with $$N\in\{-1,0,1\}$$, and $$N=0$$ exactly when the sum lies in $$(-\pi,\pi]$$. (3) $$e^{a+b}=e^ae^b$$, and every element of $$\log(zw)$$ has the form $$\operatorname{Log} z+\operatorname{Log} w+2\pi im$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (identities that fail after a change of branch).**

- $$z=w=-1$$: $$\operatorname{Log}(1)=0$$ but $$\operatorname{Log}(-1)+\operatorname{Log}(-1)=2\pi i$$. Here $$\operatorname{Arg} z+\operatorname{Arg} w=2\pi$$, so $$N=-1$$.
- $$z=-1+i$$: $$\operatorname{Log}(z^2)=\operatorname{Log}(-2i)=\ln2-\tfrac{\pi}{2}i$$, whereas $$2\operatorname{Log} z=\ln2+\tfrac{3\pi}2i$$.
- $$\operatorname{Log}(1/z)=-\operatorname{Log} z$$ holds off the negative axis, but $$\operatorname{Log}\big(1/(-1)\big)=i\pi\ne-i\pi$$.
</div>

## The power series of $$\operatorname{Log}(1+z)$$

<div class="textbook-theorem" markdown="1">
**Proposition 5.** For $$\lvert z\rvert<1$$: $$\displaystyle\operatorname{Log}(1+z)=\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}z^n$$.
</div>

<div class="textbook-proof" markdown="1">
If $$\lvert z\rvert<1$$ then $$\operatorname{Re}(1+z)>0$$, so $$1+z\in\Omega_0$$ and the left-hand side is holomorphic on $$\mathbb{D}$$ with derivative $$\dfrac1{1+z}$$. The series on the right has radius of convergence $$1$$, and termwise differentiation gives $$\sum_{n\ge1}(-1)^{n+1}z^{n-1}=\dfrac1{1+z}$$. The difference of the two sides has zero derivative on the disc and vanishes at $$z=0$$, so it is $$0$$.
</div>

## Interactive

The "Branches and cuts" tab colours the plane by the imaginary part of the chosen branch; rotate the angle $$\alpha$$ to rotate the cut, and read the values on its two edges. The "Riemann surface of log" tab moves a point around the origin: the value of $$\log z$$, followed continuously, climbs by $$2\pi i$$ per loop.

{% include interactive-frame.html
  title="Branches of the logarithm and the cut"
  description="Colour by Im log_α z; rotate the cut and read the 2πi jump between its edges."
  path="interactives/chapter03/elementary.html?tab=cut&lang=en"
  height="660px"
%}

{% include interactive-frame.html
  title="The Riemann surface of log"
  description="The helicoid (x, y, arg); drag the angle travelled to watch log climb one 2πi level at a time."
  path="interactives/chapter03/elementary.html?tab=surface&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\operatorname{Log}(-3)$$, $$\operatorname{Log}(1-i\sqrt3)$$ and all values of $$\log(-e)$$.
2. Solve $$\operatorname{Log} z=2-\tfrac{i\pi}2$$ and $$\operatorname{Log} z=1+4i$$.
3. Find the set of $$z\ne0$$ with $$\operatorname{Log}(z^2)=2\operatorname{Log} z$$.
4. For the branch $$\log_{\pi/2}$$ (cut along the positive imaginary axis), compute $$\log_{\pi/2}(1)$$, $$\log_{\pi/2}(-1)$$ and $$\log_{\pi/2}(-i)$$.
5. Prove that $$\operatorname{Log}$$ is discontinuous at every point of $$(-\infty,0)$$.
6. Find the branch $$L$$ of $$\log$$ on $$\mathbb{C}\setminus(-\infty,0]$$ with $$L(1)=2\pi i$$, and compute $$L(i)$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\operatorname{Log}(-3)=\ln3+i\pi$$. $$1-i\sqrt3=2e^{-i\pi/3}$$, so $$\operatorname{Log}=\ln2-\tfrac{i\pi}3$$. $$\log(-e)=\{1+(2k+1)\pi i\}$$.
2. $$z=e^2e^{-i\pi/2}=-e^2i$$, valid since $$-\tfrac\pi2\in(-\pi,\pi]$$. The second equation has no solution: $$\operatorname{Im}\operatorname{Log} z\in(-\pi,\pi]$$ while $$4>\pi$$.
3. By Proposition 4 we need $$2\operatorname{Arg} z\in(-\pi,\pi]$$, i.e. $$\operatorname{Arg} z\in(-\tfrac\pi2,\tfrac\pi2]$$: the open right half-plane $$\operatorname{Re} z>0$$ together with the positive imaginary axis.
4. Arguments in $$(\tfrac\pi2,\tfrac{5\pi}2]$$: $$\log_{\pi/2}(1)=2\pi i$$, $$\log_{\pi/2}(-1)=\pi i$$, $$\log_{\pi/2}(-i)=\tfrac{3\pi}2i$$.
5. At $$x<0$$ the limit of $$\operatorname{Log}$$ from the upper half-plane is $$\ln\lvert x\rvert+i\pi$$ and from the lower half-plane $$\ln\lvert x\rvert-i\pi$$.
6. By Theorem 2, $$L=\operatorname{Log}+2\pi ik$$; $$L(1)=2\pi i$$ gives $$k=1$$. So $$L(i)=\tfrac{i\pi}2+2\pi i=\tfrac{5\pi}2i$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$\log z=\ln\lvert z\rvert+i\arg z$$ has infinitely many values, $$2\pi i$$ apart.
- $$\operatorname{Log} z=\ln\lvert z\rvert+i\operatorname{Arg} z$$ is holomorphic on $$\mathbb{C}\setminus(-\infty,0]$$ with derivative $$1/z$$; the two edges of the cut differ by $$2\pi i$$.
- On a domain two branches differ by a constant $$2\pi ik$$; the branch $$\log_\alpha$$ has its cut along the ray at angle $$\alpha$$.
- There is no continuous branch on a circle around the origin; $$\operatorname{Log}(zw)=\operatorname{Log} z+\operatorname{Log} w$$ holds only when $$\operatorname{Arg} z+\operatorname{Arg} w\in(-\pi,\pi]$$.

</div>

The next lesson uses $$\log$$ to define $$z^\alpha$$ and studies branch points.
