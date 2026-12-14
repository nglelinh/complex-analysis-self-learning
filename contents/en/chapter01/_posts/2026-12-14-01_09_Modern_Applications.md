---
layout: post
title: "Modern Applications"
chapter: '01'
order: 9
lang: en
categories:
- chapter01
lesson_type: optional
excerpt: "Domain coloring in scientific visualization, stereographic projection in polar maps and fisheye lenses, and uniform error bounds when computers truncate power series."
---

The notions of Chapter 01 look purely theoretical, but three of them appear daily in software and devices: domain coloring in libraries that plot complex functions, stereographic projection on polar maps and in fisheye lenses, and uniform convergence in the way computers evaluate $$e^z$$ with a guaranteed error. Each section below has a numerical example you can check yourself.

## Three applications

<div class="textbook-statement" markdown="1">
**Key points.**

1. **Domain coloring** shows zeros, poles and their orders in one picture; libraries such as mpmath (the cplot function) and many visualization tools use exactly the rule of lesson 01-03.
2. **Stereographic projection** maps circles to circles and preserves angles, so it is used for polar maps (the UPS coordinate system) and for one type of fisheye lens.
3. **Uniform convergence** lets one truncate a power series with a single error bound for a whole region, which numerical libraries need to guarantee accuracy.
</div>

## Domain coloring in visualization

To read a complex function, scientists often look at its domain coloring before computing anything. The reading rule rests on one observation: near a zero of order $$m$$ at $$z_0$$, $$f(z)\approx c(z-z_0)^m$$, so $$\arg f$$ increases by $$2\pi m$$ as $$z$$ goes once around $$z_0$$ (made precise by the argument principle in Chapter 08). Near a pole of order $$m$$, $$\arg f$$ decreases by $$2\pi m$$.

<div class="textbook-example" markdown="1">
**Counting colours around a loop.** For $$f(z)=\dfrac{z^3-1}{z}$$, go once around the circle $$\lvert z\rvert=2$$. Inside are three simple zeros (the cube roots of unity) and a simple pole at $$0$$, so the colour wheel turns $$3-1=2$$ times. Numerically: take 2000 points $$z_k=2e^{2\pi ik/2000}$$, add up the jumps of $$\arg f(z_k)$$ reduced to $$(-\pi,\pi]$$, and divide by $$2\pi$$: the result is $$2.000$$.
</div>

<details markdown="1">
<summary>Check in Python</summary>

    import numpy as np
    z = 2*np.exp(2j*np.pi*np.arange(2001)/2000)
    a = np.angle((z**3 - 1)/z)
    print(np.sum(np.angle(np.exp(1j*np.diff(a))))/(2*np.pi))   # 2.0

</details>

## Stereographic projection: polar maps and fisheye lenses

The military and aviation coordinate system UPS (Universal Polar Stereographic) uses stereographic projection for the regions around the poles, where the UTM projection cannot be used. The reason: stereographic projection preserves angles, so compass bearings and the shapes of small regions are not distorted; the scale depends only on the distance from the centre.

With the projection of lesson 01-05, a small piece of length $$\lvert dz\rvert$$ in the plane corresponds to a piece of length $$\dfrac{2\lvert dz\rvert}{1+\lvert z\rvert^2}$$ on the unit sphere (let $$w\to z$$ in the chordal distance formula). The factor is the same in every direction, which is exactly angle preservation.

<div class="textbook-example" markdown="1">
**Scale factor.** Projecting from the north pole onto the equatorial plane: at the south pole ($$z=0$$) a piece of length $$1$$ in the plane corresponds to length $$2$$ on the sphere, so the map shrinks by half; on the equator ($$\lvert z\rvert=1$$) the scale is $$1$$. UPS maps use a secant plane and an extra scale factor $$0.994$$ to keep the scale error small over the whole region of use.
</div>

Some fisheye lenses use the *stereographic mapping*: a ray arriving at angle $$\theta$$ from the optical axis lands on the sensor at distance $$r=2f\tan(\theta/2)$$ from the centre, where $$f$$ is the focal length. This is exactly stereographic projection from the opposite pole, so circles in the scene stay circles and objects near the edge are less squashed than with the equidistant mapping $$r=f\theta$$.

<div class="textbook-example" markdown="1">
**Comparing two mappings.** With $$f=8$$ mm and a ray at the edge of a $$180^\circ$$ field of view ($$\theta=90^\circ$$): the stereographic mapping gives $$r=16\tan45^\circ=16$$ mm, the equidistant mapping $$r=8\cdot\pi/2\approx12.57$$ mm. The stereographic mapping gives more sensor area to the edge, so objects near the edge look less compressed.
</div>

## Uniform convergence and computing $$e^z$$

A numerical library wants to compute $$e^z$$ for every $$z$$ in the disc $$\lvert z\rvert\le R$$ with error less than $$\varepsilon$$ *for every* $$z$$. That is exactly a uniform convergence requirement. For $$\lvert z\rvert\le R$$ and $$N+2>R$$, the remainder of the Taylor series is bounded by

$$
\Big\lvert e^z-\sum_{n=0}^{N}\frac{z^n}{n!}\Big\rvert\le\sum_{n>N}\frac{R^n}{n!}\le\frac{R^{N+1}}{(N+1)!}\cdot\frac{1}{1-\frac{R}{N+2}},
$$

because the ratio of consecutive terms $$R^{n+1}/(n+1)!$$ and $$R^n/n!$$ is at most $$R/(N+2)$$ for $$n\ge N+1$$. The bound does not depend on $$z$$ (it is the M-test of lesson 01-04).

<div class="textbook-example" markdown="1">
**How many terms?** With $$R=2$$, $$\varepsilon=10^{-10}$$: $$N=16$$ gives a bound $$\approx4.1\cdot10^{-10}$$, not enough; $$N=17$$ gives $$\approx4.6\cdot10^{-11}$$. So the $$18$$ terms $$z^0,\dots,z^{17}$$ suffice for every $$z$$ in the disc. In practice libraries also use $$e^z=(e^{z/2^k})^{2^k}$$ to move $$z$$ into a small disc first, which needs far fewer terms.
</div>

For the series $$\sum z^n$$ on $$\mathbb{D}$$ there is no such common bound (Interactive 5 of lesson 01-07): near $$z=1$$ arbitrarily many terms are needed. That is why libraries do not compute $$1/(1-z)$$ by the geometric series when $$\lvert z\rvert$$ is close to $$1$$.

## Questions for reflection

1. Using the factor $$2/(1+\lvert z\rvert^2)$$, compute the map scale at a point with $$\lvert z\rvert=0.5$$, and find its latitude on the sphere (taking the south pole as $$z=0$$).
2. With $$R=1$$ and $$\varepsilon=10^{-10}$$, how many terms of the series for $$e^z$$ does the bound above require?
3. In the domain coloring of $$\dfrac{(z-1)^2}{z+1}$$, how many times and in which direction does the colour wheel turn around $$z=1$$, around $$z=-1$$, and around the circle $$\lvert z\rvert=3$$?

<details markdown="1">
<summary>Hints</summary>

1. The factor is $$2/1.25=1.6$$. The third coordinate of $$\pi^{-1}(z)$$ is $$x_3=\dfrac{0.25-1}{1.25}=-0.6$$, so the latitude is $$\arcsin(-0.6)\approx-36.87^\circ$$ (southern hemisphere).
2. $$N=13$$: the bound is $$\dfrac{1}{14!}\cdot\dfrac{1}{1-1/15}\approx1.2\cdot10^{-11}$$; with $$N=12$$ it is $$\approx1.7\cdot10^{-10}$$. So $$14$$ terms.
3. Around $$1$$: twice counter-clockwise (a zero of order $$2$$). Around $$-1$$: once clockwise (a simple pole). Around $$\lvert z\rvert=3$$: $$2-1=1$$ turn counter-clockwise.

</details>
