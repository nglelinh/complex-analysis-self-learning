---
layout: post
title: "Interactive Illustrations Gallery"
chapter: '02'
order: 7
lang: en
categories:
- chapter02
lesson_type: optional
excerpt: "The four interactives of Chapter 02: the small square and the Jacobian, the angle between two curves, level curves of the real and imaginary parts, the radius of convergence of a power series; each with exploration questions and answers."
---

Chapter 02 revolves around one idea: near a point, a holomorphic function behaves like multiplication by a complex number $$f'(z_0)$$, that is, a rotation combined with uniform scaling. The four interactives below let you see this idea, and see what happens when the function is not holomorphic or when $$f'(z_0)=0$$.

## What to look for

<div class="textbook-statement" markdown="1">
**Take-aways.** After trying the interactives below you should have seen that:

1. A holomorphic function with $$f'(z_0)\neq0$$ maps a small square to a small square; a non-holomorphic function maps it to a skewed parallelogram.
2. The Jacobian determinant of a holomorphic function equals $$\lvert f'\rvert^2$$, never negative; $$\bar z$$ has negative determinant.
3. The angle between two curves is kept where $$f'\neq0$$ and multiplied where $$f'=0$$.
4. The level curves of $$u$$ and of $$v$$ are perpendicular, except at zeros of $$f'$$.
5. Partial sums of a power series approximate well inside the disc of convergence and get worse outside, however many terms are used.
</div>

## Interactive 1: the small square and the Jacobian

{% include interactive-frame.html
  title="The small square and the Jacobian"
  description="Drag z₀; the lower half shows the image of the square under f and under the linear part Df(z₀)."
  path="interactives/chapter02/holomorphic.html?tab=square&lang=en"
  height="660px"
%}

**Exploration questions.**

1. Choose $$f=z^2$$, set $$z_0=1$$ and a small side (about $$0.1$$). Read off $$f'(z_0)$$ and $$\det J$$. Drag $$z_0$$ to $$i$$: how does the image change?
2. Choose $$x+2iy$$. What are $$u_x-v_y$$ and $$u_y+v_x$$? Read off the ratio $$K$$ and explain it with lesson 02-06.
3. Choose $$\bar z$$. What is the determinant? Is the image still a square, and what differs from $$z^2$$?
4. Choose $$\lvert z\rvert^2$$ and set $$z_0=1+0.5i$$. What does the image of the square look like? Why?

<details markdown="1">
<summary>Hints</summary>

1. $$f'(1)=2$$, $$\det J=4=\lvert f'\rvert^2$$: the image is a square with twice the side, not rotated. At $$z_0=i$$: $$f'(i)=2i$$, the image is still a square with twice the side but rotated by $$90^\circ$$.
2. $$u_x-v_y=1-2=-1$$ and $$u_y+v_x=0$$: Cauchy–Riemann fails. $$K=2$$: $$f=\tfrac32z-\tfrac12\bar z$$, so $$K=\dfrac{3/2+1/2}{3/2-1/2}=2$$; the square becomes a rectangle twice as tall as it is wide.
3. $$\det J=-1$$. The image is still a square of the same size but flipped: going around the edges of the image runs in the opposite direction to going around the original square. Here $$\bar\partial f=1$$, $$\partial f=0$$ and $$K=1$$ (circles stay circles), but orientation is reversed.
4. The image is a segment on the real axis: $$v=0$$, so all values are real, and $$J=\begin{pmatrix}2&1\\0&0\end{pmatrix}$$ has determinant $$0$$.

</details>

## Interactive 2: the angle between two curves

{% include interactive-frame.html
  title="The angle between two curves"
  description="Two segments through z₀ and their images; the image angle is measured with short chords."
  path="interactives/chapter02/holomorphic.html?tab=angles&lang=en"
  height="660px"
%}

**Exploration questions.**

1. Choose $$f=z^2$$, $$z_0=0$$, direction 1 at $$0^\circ$$ and direction 2 at $$60^\circ$$. What is the angle between the images? Change direction 2 to $$100^\circ$$: what is the reading, and why is it negative?
2. Keep $$f=z^2$$ but drag $$z_0$$ to $$1$$. What is the image angle now?
3. Choose $$\bar z$$ with directions $$0^\circ$$ and $$60^\circ$$. What is the image angle?
4. Choose $$x+2iy$$ with directions $$0^\circ$$ and $$45^\circ$$. What is the image angle?

<details markdown="1">
<summary>Hints</summary>

1. $$120^\circ$$: at $$0$$, $$f'(0)=0$$ and $$z^2$$ doubles angles (Example 3 of lesson 02-03). With $$100^\circ$$ the image angle is $$200^\circ$$; the interactive reports angles in $$(-180^\circ,180^\circ]$$, so it shows $$-160^\circ$$.
2. $$60^\circ$$: $$f'(1)=2\neq0$$, so $$z^2$$ is conformal at $$1$$.
3. $$-60^\circ$$: the size is kept and the orientation reversed.
4. About $$63.4^\circ=\arctan 2$$: the $$45^\circ$$ direction goes to the direction of $$1+2i$$, while the $$0^\circ$$ direction stays fixed.

</details>

## Interactive 3: level curves of the real and imaginary parts

{% include interactive-frame.html
  title="Level curves of u and v"
  description="Level curves u = const (blue) and v = const (orange); they are perpendicular where f′ ≠ 0."
  path="interactives/chapter02/holomorphic.html?tab=levels&lang=en"
  height="660px"
%}

**Exploration questions.**

1. Choose $$z^2$$. What are the two families of level curves? Are they still perpendicular at the origin?
2. Choose $$\operatorname{Log}z$$. What are the blue and orange curves? What does the red line indicate?
3. Choose $$z+1/z$$. Which level curve contains the unit circle? What do the orange curves look like far from the origin? Read off $$\nabla u\cdot\nabla v$$ at a few points.

<details markdown="1">
<summary>Hints</summary>

1. $$u=x^2-y^2$$: hyperbolas with asymptotes $$y=\pm x$$; $$v=2xy$$: hyperbolas with the axes as asymptotes. At the origin $$f'(0)=0$$: the level set $$u=0$$ is the two diagonals and $$v=0$$ is the two axes; they meet at $$45^\circ$$, not at right angles.
2. The blue curves $$\ln\lvert z\rvert=c$$ are circles centred at $$0$$; the orange curves $$\operatorname{Arg}z=c$$ are rays. The red line is the negative real axis, where $$\operatorname{Arg}$$ jumps from nearly $$\pi$$ to nearly $$-\pi$$: exactly the point of Example 1 in lesson 02-04, which shows there is no continuous conjugate on all of $$\mathbb{C}\setminus\{0\}$$.
3. $$v=y-\dfrac{y}{x^2+y^2}$$ is $$0$$ on the unit circle and on the real axis. Far from the origin $$v\approx y$$, so the orange curves are nearly horizontal: a uniform flow passing a cylinder (lesson 02-09). $$\nabla u\cdot\nabla v=0$$ at every point.

</details>

## Interactive 4: the radius of convergence

{% include interactive-frame.html
  title="The radius of convergence"
  description="Colour is log₁₀ of the error between the partial sum S_N and the exact sum; the white circle bounds the disc of convergence."
  path="interactives/chapter02/holomorphic.html?tab=radius&lang=en"
  height="660px"
%}

**Exploration questions.**

1. Choose $$\sum(-1)^kz^{2k}$$. Put the point near $$0.5$$ with $$N=12$$, then near $$0.9$$ with $$N=12$$ and $$N=60$$, then near $$1.1$$ with $$N=12$$ and $$N=60$$. How does the error change?
2. Same series: the function $$1/(1+x^2)$$ is smooth on the whole real line, so why does the good-approximation region stop at $$\lvert z\rvert=1$$? Look at the colours near $$\pm i$$.
3. Choose $$\sum2^kz^{2k}$$. What radius of convergence is displayed? Compare the error near $$0.6$$ and near $$0.75$$ with $$N=40$$.
4. Choose $$\sum z^n/n!$$. Put the point near $$2+2i$$ and increase $$N$$ from $$5$$ to $$10$$ and then $$20$$.

<details markdown="1">
<summary>Hints</summary>

1. At $$0.5$$, $$N=12$$: about $$5\cdot10^{-5}$$. At $$0.9$$: about $$0.13$$ with $$N=12$$ and $$8\cdot10^{-4}$$ with $$N=60$$, decreasing. At $$1.1$$: about $$1.7$$ with $$N=12$$ and about $$170$$ with $$N=60$$, *increasing* with $$N$$: this point is outside the disc of convergence.
2. $$1/(1+z^2)$$ is undefined at $$\pm i$$, at distance $$1$$ from the origin (Example 6 of lesson 02-05). The radius of convergence is the distance to the nearest singularity, even when that singularity is off the real axis.
3. $$R=1/\sqrt2\approx0.7071$$. With $$N=40$$: near $$0.6$$ the error is about $$4\cdot10^{-3}$$; near $$0.75$$ (already outside the disc) it is about $$95$$.
4. The error is about $$0.94$$, $$3\cdot10^{-3}$$ and $$7\cdot10^{-11}$$. $$R=\infty$$, so there is no white circle; the partial sums converge everywhere, faster once $$N$$ exceeds $$\lvert z\rvert$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A small square shows at once whether a function is holomorphic at that point: a square or a skewed parallelogram.
- $$\det J=\lvert f'\rvert^2$$ for holomorphic functions; a negative sign means orientation is reversed.
- Angles are kept where $$f'\neq0$$ and multiplied at zeros of $$f'$$.
- The level curves of $$u$$ and $$v$$ form a perpendicular net; they are the equipotentials and streamlines of a physical problem.
- The radius of convergence is the distance to the nearest complex singularity.

</div>
