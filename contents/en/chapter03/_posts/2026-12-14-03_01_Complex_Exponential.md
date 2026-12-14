---
layout: post
title: "The Complex Exponential"
chapter: '03'
order: 1
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Defining e^z by its power series, the addition formula e^(z+w) = e^z·e^w, Euler's formula, periodicity with period 2πi, and the image of horizontal strips under the exponential."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- define $$e^z$$ by a power series and prove the addition formula $$e^{z+w}=e^ze^w$$;
- write $$e^{x+iy}=e^x(\cos y+i\sin y)$$ and read off the modulus and argument of $$e^z$$;
- prove that $$e^z=1$$ if and only if $$z\in2\pi i\mathbb{Z}$$, and solve equations of the form $$e^z=w$$;
- describe the images of horizontal lines, vertical lines and horizontal strips of height $$2\pi$$ under the exponential.

</div>

On the real line $$e^x$$ is strictly increasing and has the inverse $$\ln x$$. In the complex plane the exponential keeps its addition formula and is still its own derivative, but it is no longer injective: it repeats after every step of $$2\pi i$$. All the "branch" issues of this chapter start from that fact.

## Definition and the addition formula

<div class="textbook-definition" markdown="1">
**Definition 1 (Complex exponential).** For $$z\in\mathbb{C}$$,

$$
e^z=\exp z=\sum_{n=0}^{\infty}\frac{z^n}{n!}=1+z+\frac{z^2}{2!}+\frac{z^3}{3!}+\cdots
$$

</div>

By the ratio test, $$\lvert z\rvert^{n+1}/(n+1)!\,:\,\lvert z\rvert^n/n!=\lvert z\rvert/(n+1)\to0$$, so the series has radius of convergence $$R=\infty$$. By lesson 02-05, $$\exp$$ is holomorphic on $$\mathbb{C}$$ and termwise differentiation gives

$$
(e^z)'=\sum_{n=1}^{\infty}\frac{nz^{n-1}}{n!}=\sum_{m=0}^{\infty}\frac{z^m}{m!}=e^z .
$$

A function holomorphic on all of $$\mathbb{C}$$ is called *entire*. For real $$z=x$$ the series is the Taylor series of $$e^x$$, so the definition extends the real exponential.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Addition formula).** For all $$z,w\in\mathbb{C}$$: $$e^{z+w}=e^ze^w$$. In particular $$e^ze^{-z}=1$$, so $$e^z\ne0$$ for every $$z$$.
</div>

<div class="textbook-proof" markdown="1">
Fix $$c\in\mathbb{C}$$ and let $$g(z)=e^ze^{c-z}$$. By the product and chain rules (lesson 02-01),

$$
g'(z)=e^ze^{c-z}-e^ze^{c-z}=0
$$

on the domain $$\mathbb{C}$$, so $$g$$ is constant (Theorem 5 of lesson 02-01): $$g(z)=g(0)=e^c$$. Taking $$c=z+w$$ gives $$e^ze^{w}=e^{z+w}$$. Taking $$w=-z$$ gives $$e^ze^{-z}=e^0=1$$.
</div>

## Euler's formula, modulus and argument

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Euler's formula).** For $$y\in\mathbb{R}$$: $$e^{iy}=\cos y+i\sin y$$. Hence for $$z=x+iy$$,

$$
e^{z}=e^x(\cos y+i\sin y),\qquad \lvert e^z\rvert=e^{\operatorname{Re} z},\qquad \arg e^z=\operatorname{Im} z+2\pi k .
$$

</div>

<div class="textbook-proof" markdown="1">
The series for $$e^{iy}$$ converges absolutely, so we may separate even and odd terms. Since $$i^{2m}=(-1)^m$$ and $$i^{2m+1}=i(-1)^m$$,

$$
e^{iy}=\sum_{m=0}^\infty\frac{(-1)^my^{2m}}{(2m)!}+i\sum_{m=0}^\infty\frac{(-1)^my^{2m+1}}{(2m+1)!}=\cos y+i\sin y .
$$

By Theorem 1, $$e^{x+iy}=e^xe^{iy}$$. Since $$\lvert\cos y+i\sin y\rvert=1$$ and $$e^x>0$$, the modulus and argument follow.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $$e^{2+i\pi/3}=e^2\left(\tfrac12+i\tfrac{\sqrt3}{2}\right)\approx3.6945+6.3991i$$. The modulus is $$e^2\approx7.389$$ and the argument is $$\pi/3$$. Also $$e^{i\pi}=-1$$ and $$e^{2\pi i}=1$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($$\lvert e^{z^2}\rvert$$).** For $$z=x+iy$$, $$z^2=x^2-y^2+2ixy$$, so $$\lvert e^{z^2}\rvert=e^{x^2-y^2}$$. On the real axis it grows very fast, but on the imaginary axis it equals $$e^{-y^2}$$ and tends to $$0$$. An entire function can be large in one direction and small in another.
</div>

## Periodicity

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Period $$2\pi i$$).** $$e^z=1$$ if and only if $$z=2\pi ik$$ with $$k\in\mathbb{Z}$$. Consequently $$e^z=e^w$$ if and only if $$z-w\in2\pi i\mathbb{Z}$$.
</div>

<div class="textbook-proof" markdown="1">
If $$z=2\pi ik$$ then $$e^z=\cos2\pi k+i\sin2\pi k=1$$. Conversely, if $$e^{x+iy}=1$$ then $$e^x=\lvert e^z\rvert=1$$, so $$x=0$$. Then $$\cos y=1$$ and $$\sin y=0$$, so $$y=2\pi k$$. For the second part: by Theorem 1, $$e^z=e^w$$ is equivalent to $$e^{z-w}=1$$.
</div>

The real exponential is injective; the complex one is not. Every value $$w\ne0$$ is taken at infinitely many points, spaced $$2\pi i$$ apart vertically.

<div class="textbook-example" markdown="1">
**Example 3 (solving $$e^z=w$$).**

- $$e^z=-2$$: write $$-2=2e^{i\pi}$$; we need $$e^x=2$$ and $$y=\pi+2\pi k$$. Solutions: $$z=\ln2+i(2k+1)\pi$$, $$k\in\mathbb{Z}$$.
- $$e^z=1+i$$: $$\lvert1+i\rvert=\sqrt2$$, $$\arg(1+i)=\pi/4+2\pi k$$. Solutions: $$z=\ln\sqrt2+i\left(\tfrac\pi4+2\pi k\right)\approx0.3466+i(0.7854+6.2832k)$$.
- $$e^z=0$$: no solution, by Theorem 1.
</div>

## Images of lines and horizontal strips

From $$e^{x+iy}=e^xe^{iy}$$:

- the horizontal line $$y=b$$ maps onto the open ray $$\{\rho e^{ib}:\rho>0\}$$, running from near $$0$$ (as $$x\to-\infty$$) out to infinity;
- the vertical segment $$\{a+iy: y_0\le y\le y_0+2\pi\}$$ maps onto the circle of radius $$e^a$$, traced exactly once counterclockwise.

Rays and circles centred at $$0$$ are perpendicular, as conformality (lesson 02-03) predicts, since $$(e^z)'=e^z\ne0$$.

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Image of a horizontal strip).** For each $$a\in\mathbb{R}$$ let $$S_a=\{z: a<\operatorname{Im} z\le a+2\pi\}$$. The exponential is a bijection from $$S_a$$ onto $$\mathbb{C}\setminus\{0\}$$. The open strip $$\{a<\operatorname{Im} z<a+2\pi\}$$ is mapped bijectively onto $$\mathbb{C}$$ minus the closed ray $$\{\rho e^{ia}:\rho\ge0\}$$.
</div>

<div class="textbook-proof" markdown="1">
Surjective: given $$w\ne0$$, write $$w=\rho e^{i\varphi}$$ with $$\rho>0$$ and choose $$\varphi\in(a,a+2\pi]$$ (always possible, since the arguments of $$w$$ are $$2\pi$$ apart). Then $$z=\ln\rho+i\varphi\in S_a$$ and $$e^z=w$$. Injective: if $$z,w\in S_a$$ and $$e^z=e^w$$, then $$z-w\in2\pi i\mathbb{Z}$$ by Theorem 3, while $$\lvert\operatorname{Im}(z-w)\rvert<2\pi$$, so $$z=w$$. For the open strip $$\varphi$$ ranges over the open interval $$(a,a+2\pi)$$, so the ray with argument $$a$$ is not covered.
</div>

The strip $$S_{-\pi}=\{-\pi<\operatorname{Im} z\le\pi\}$$ is called the *fundamental strip*. In lesson 03-03 the inverse of $$\exp$$ on this strip is the principal branch of the logarithm.

<div class="textbook-example" markdown="1">
**Example 4 (a strip taller than $$2\pi$$).** The rectangle $$[0,1]\times[0,3\pi]$$ maps onto the annulus $$1\le\lvert w\rvert\le e$$, but the part with argument in $$[0,\pi]$$ is covered twice: $$z$$ and $$z+2\pi i$$ have the same image. The interactive below counts the covering number as you stretch the strip.
</div>

## Counterexample: $$e^{\bar z}$$

<div class="textbook-example" markdown="1">
**Example 5.** $$f(z)=e^{\bar z}=e^x(\cos y-i\sin y)$$, i.e. $$f=\overline{e^z}$$. We have $$u=e^x\cos y$$, $$v=-e^x\sin y$$, so $$u_x=e^x\cos y$$ and $$v_y=-e^x\cos y$$. The equation $$u_x=v_y$$ requires $$\cos y=0$$; the equation $$u_y=-v_x$$ requires $$-e^x\sin y=e^x\sin y$$, i.e. $$\sin y=0$$. Both cannot hold at once, so $$e^{\bar z}$$ is complex differentiable nowhere, although it is smooth in the real sense.
</div>

## Interactive

The "Image of a grid" tab draws a rectangular grid inside a horizontal strip and its image under $$e^z$$. Stretch the strip beyond height $$2\pi$$ to see the circles covered repeatedly; drag the gold point to see that all points with the same image are $$2\pi i$$ apart.

{% include interactive-frame.html
  title="The exponential maps a horizontal strip onto the punctured plane"
  description="A rectangular grid (top) and its image under e^z (bottom); change the strip height and drag the gold point."
  path="interactives/chapter03/elementary.html?tab=grid&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$e^{1-i\pi/2}$$ and $$e^{-i\pi/4}\cdot e^{3i\pi/4}$$.
2. Solve $$e^z=-i$$ and $$e^{2z}=-1$$.
3. Prove that $$\lvert e^{iz}\rvert\le1$$ if and only if $$\operatorname{Im} z\ge0$$.
4. Find the image under $$e^z$$ of the half-strip $$\{x<0,\ 0<y<\pi\}$$.
5. Prove $$\overline{e^z}=e^{\bar z}$$ using the power series.
6. Prove that if $$f$$ is entire, $$f'=f$$ and $$f(0)=1$$, then $$f=e^z$$. (Hint: consider $$f(z)e^{-z}$$.)

<details markdown="1">
<summary>Answers and hints</summary>

1. $$e^{1-i\pi/2}=e\cdot(-i)=-ei\approx-2.7183i$$. The second product equals $$e^{i\pi/2}=i$$.
2. $$-i=e^{-i\pi/2}$$, so $$z=i\left(-\tfrac\pi2+2\pi k\right)$$. For $$e^{2z}=-1$$: $$2z=i(\pi+2\pi k)$$, so $$z=i\left(\tfrac\pi2+\pi k\right)$$.
3. $$iz=-y+ix$$, so $$\lvert e^{iz}\rvert=e^{-y}$$, and $$e^{-y}\le1\iff y\ge0$$.
4. The horizontal line $$y=b\in(0,\pi)$$ with $$x<0$$ maps onto the segment $$\{\rho e^{ib}:0<\rho<1\}$$. Together: the upper half of the unit disc, $$\{\lvert w\rvert<1,\ \operatorname{Im} w>0\}$$.
5. $$\overline{\sum z^n/n!}=\sum\bar z^n/n!$$ because conjugation is continuous and commutes with addition and multiplication.
6. $$g=fe^{-z}$$ has $$g'=f'e^{-z}-fe^{-z}=0$$, so $$g\equiv g(0)=1$$, i.e. $$f=e^z$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$e^z=\sum z^n/n!$$ is entire, $$(e^z)'=e^z$$, $$e^{z+w}=e^ze^w$$, and $$e^z\ne0$$.
- $$e^{x+iy}=e^x(\cos y+i\sin y)$$: modulus $$e^x$$, argument $$y$$.
- $$e^z=e^w\iff z-w\in2\pi i\mathbb{Z}$$: the exponential has period $$2\pi i$$.
- Each strip $$a<\operatorname{Im} z\le a+2\pi$$ maps bijectively onto $$\mathbb{C}\setminus\{0\}$$; horizontal lines become rays, vertical lines become circles.

</div>

The next lesson uses $$e^{iz}$$ to define $$\sin z$$ and $$\cos z$$ and shows that they are no longer bounded.
