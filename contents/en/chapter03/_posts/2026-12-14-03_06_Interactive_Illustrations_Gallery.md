---
layout: post
title: "Interactive Illustrations Gallery"
chapter: '03'
order: 6
lang: en
categories:
- chapter03
lesson_type: optional
excerpt: "The four interactives of Chapter 03: the image of a grid under e^z, sin z, cosh z; branches and cuts of log, roots, Arcsin, Arctan; the Riemann surface of log; the sheets of z^a. Each comes with exploration questions and hints."
---

Chapter 03 is built around one idea: the exponential repeats after every step of $$2\pi i$$, so its inverses (logarithm, powers, roots, inverse trigonometric functions) become functions only once we choose a branch and place a cut. The four interactives below show this both visually and numerically.

## What to look for

<div class="textbook-statement" markdown="1">
**Remember.** After trying the interactives below you should see that:

1. $$e^z$$ maps vertical lines to circles and horizontal lines to rays; a strip of height $$2\pi$$ covers the punctured plane exactly once, a taller strip covers it repeatedly.
2. $$\sin z$$ maps horizontal lines to ellipses and vertical lines to hyperbolas, all with foci $$\pm1$$.
3. The colour of a branch changes abruptly only on the cut; the jump of $$\log$$ is $$2\pi i$$, the jump of $$\sqrt{\cdot}$$ is a change of sign.
4. Going once around the origin, $$\log z$$ climbs one level; the level $$k$$ changes when the point crosses the cut, not when it returns to its starting point.
5. For $$a=p/q$$ the value of $$z^a$$ returns after exactly $$q$$ loops; for irrational $$a$$ it never does.
</div>

## Interactive 1: the image of a grid

{% include interactive-frame.html
  title="The image of a grid under e^z, sin z, cosh z"
  description="A rectangular grid (top) and its image (bottom); drag the gold point and change the rectangle."
  path="interactives/chapter03/elementary.html?tab=grid&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$e^z$$ and the default rectangle $$[-1,1]\times[-\pi,\pi]$$, what is the image? Count the points with the same image as $$z_0$$.
2. Raise the height $$h$$ to about $$3\pi\approx9.42$$. What is the covering number? Put $$z_0$$ near $$0.5-2i$$ and read the number of points with the same image. Why is there only one at $$0.5+i$$?
3. Choose $$\sin z$$. What is the image of the default rectangle $$[-\tfrac\pi2,\tfrac\pi2]\times[0,2]$$? What does the top edge $$y=2$$ become?
4. Still with $$\sin z$$, set $$a=\pi$$, $$y_0=-2$$, $$h=4$$. How many points share the image of $$z_0=0.6+0.8i$$, and which are they?

<details markdown="1">
<summary>Hints</summary>

1. The annulus $$e^{-1}\le\lvert w\rvert\le e$$, covered exactly once (Theorem 4 of lesson 03-01). The interactive shows $$1$$ point.
2. $$h/2\pi\approx1.5$$, so the maximal covering number is $$2$$. At $$0.5-2i$$ there is the extra point $$0.5+(2\pi-2)i\approx0.5+4.28i$$, which lies in the vertical range $$[-\pi,2\pi]$$: the interactive shows $$2$$. At $$0.5+i$$, both points $$0.5+(1\pm2\pi)i$$ fall outside that range.
3. The upper half of the elliptical region $$\dfrac{u^2}{\cosh^22}+\dfrac{v^2}{\sinh^22}\le1$$; the top edge becomes the upper half of the ellipse with semi-axes $$\cosh2\approx3.762$$ and $$\sinh2\approx3.627$$. The vertical sides $$x=\pm\tfrac\pi2$$ become the segments $$[1,\cosh2]$$ and $$[-\cosh2,-1]$$ of the real axis.
4. $$2$$ points: $$z_0$$ and $$\pi-z_0\approx2.542-0.8i$$, since $$\sin(\pi-z)=\sin z$$ (exercise 3 of lesson 03-02).

</details>

## Interactive 2: branches and cuts

{% include interactive-frame.html
  title="Branches and cuts"
  description="Colouring by the value of the branch; drag the probe and read the values on both edges of the cut."
  path="interactives/chapter03/elementary.html?tab=cut&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$\log z$$ and $$\alpha=-180^\circ$$ (principal branch), the probe is at $$-1.2+0.25i$$. Read both edges and the jump. Move the probe to $$-1.2-0.25i$$, then set $$\alpha=90^\circ$$: how does the value change?
2. Choose $$\sqrt z$$ and then $$\sqrt[3]{z}$$, probe near $$-1.2$$. How are the two edges related?
3. Choose $$\sqrt{z-1}\sqrt{z+1}$$. Read the value at $$2i$$ and both edges near $$0.5$$. Switch to $$\sqrt{1-z^2}$$ and read again at $$2i$$.
4. Choose $$\operatorname{Arcsin} z$$, probe near $$1.6+0.2i$$. Which edge matches the value SymPy gives for $$\operatorname{Arcsin}1.6$$?
5. Choose $$\operatorname{Arctan} z$$, probe near $$0.2+1.6i$$. What is the jump?

<details markdown="1">
<summary>Hints</summary>

1. Upper edge $$\ln1.2+i\pi\approx0.1823+3.1416i$$, lower edge $$0.1823-3.1416i$$, jump $$2\pi i\approx6.2832i$$. At $$-1.2-0.25i$$ the principal branch gives $$0.2036-2.9362i$$; with $$\alpha=90^\circ$$ (arguments in $$(\tfrac\pi2,\tfrac{5\pi}2]$$) the value is $$0.2036+3.3470i$$, larger by exactly $$2\pi i$$. The negative axis is no longer a cut, so the panel shows "none".
2. $$\sqrt z$$: the edges are $$\pm1.0954i$$, opposite (factor $$e^{i\pi}=-1$$). $$\sqrt[3]z$$: the edges are $$0.5313\pm0.9203i$$; the lower edge is the upper edge times $$e^{-2\pi i/3}$$.
3. $$\sqrt{z-1}\sqrt{z+1}$$ at $$2i$$ equals $$2.2361i=i\sqrt5$$; the edges at $$0.5$$ are $$\pm0.8660i$$ (Example 5 of lesson 03-04). $$\sqrt{1-z^2}$$ at $$2i$$ equals $$\sqrt5\approx2.2361$$: on the upper half-plane the first branch is $$i$$ times the second.
4. Upper edge $$1.5708+1.0470i$$, lower edge $$1.5708-1.0470i$$. SymPy and mpmath return the lower edge (as for $$\operatorname{Arcsin}2$$ in Example 2 of lesson 03-05); cmath with $$1.6+0i$$ returns the upper edge.
5. Right edge $$1.5708+0.7332i$$, left edge $$-1.5708+0.7332i$$: the jump is $$\pi$$, while the imaginary part $$\tfrac12\ln\tfrac{2.6}{0.6}\approx0.7332$$ is continuous.

</details>

## Interactive 3: the Riemann surface of log

{% include interactive-frame.html
  title="The Riemann surface of log"
  description="Drag the angle travelled; the gold point climbs the helicoid while its shadow turns in the z-plane."
  path="interactives/chapter03/elementary.html?tab=surface&lang=en"
  height="660px"
%}

**Exploration questions.**

1. The starting point is $$e^{i\pi/6}$$. Set the angle travelled to $$360^\circ$$ and then $$-360^\circ$$. Read the continuously followed $$\log$$, $$\operatorname{Log} z$$ and the level $$k$$.
2. Set the angle travelled to $$150^\circ$$ and then $$151^\circ$$. Where does the level $$k$$ change, and why?
3. Why can this surface not be drawn in the plane without cutting?

<details markdown="1">
<summary>Hints</summary>

1. With $$360^\circ$$: $$z$$ returns to $$e^{i\pi/6}$$, the followed value is $$i(\tfrac\pi6+2\pi)\approx6.8068i$$, $$\operatorname{Log} z=0.5236i$$, level $$k=1$$. With $$-360^\circ$$: $$-5.7596i$$, level $$k=-1$$.
2. At $$150^\circ$$ the point is at $$z=-1$$, the value $$i\pi$$ agrees with the principal branch, $$k=0$$. At $$151^\circ$$ the point has just crossed the negative axis: the followed value is $$3.1590i$$ while $$\operatorname{Log} z=-3.1241i$$, so $$k=1$$. The level index is a convention of the principal branch: it changes when crossing the cut.
3. In the $$z$$-plane, the point $$e^{i\pi/6}$$ corresponds to infinitely many points of the surface (one per level). To make $$\log$$ a single-valued continuous function we must either cut the plane (a branch cut) or replace the plane by this helicoid itself: that is Riemann's idea (Chapter 12).

</details>

## Interactive 4: the sheets of $$z^a$$

{% include interactive-frame.html
  title="Sheets of z^a"
  description="Choose the exponent a and drag the angle travelled; follow the value of z^a loop by loop."
  path="interactives/chapter03/elementary.html?tab=sheets&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$a=\tfrac12$$, set the angle travelled to $$360^\circ$$ and then $$720^\circ$$. Compare the followed value with the principal value.
2. With $$a=\tfrac13$$ and $$a=\tfrac25$$, how many loops does it take to return to the starting value? Read the factor per loop.
3. With $$a=\sqrt2-1$$, does the value ever return? How are the grey dots distributed?

<details markdown="1">
<summary>Hints</summary>

1. The starting value is $$e^{i\pi/12}\approx0.9659+0.2588i$$. After one loop: $$-0.9659-0.2588i$$, the negative of the principal value ($$k=1$$). After two loops it is back ($$k=2$$, $$k\bmod2=0$$).
2. $$a=\tfrac13$$: factor $$e^{2\pi i/3}=-0.5+0.866i$$, back after $$3$$ loops. $$a=\tfrac25$$: factor $$e^{4\pi i/5}\approx-0.809+0.588i$$, back after $$5$$ loops (Theorem 1 of lesson 03-04). Each loop turns the gold point by another $$144^\circ$$ on the circle, skipping one dot, and after $$5$$ loops it has visited all five dots.
3. No: $$e^{2\pi i(\sqrt2-1)m}=1$$ only for $$m=0$$. The interactive draws the first $$40$$ values; they spread around the circle and no two coincide.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The exponential covers the punctured plane once on each strip of height $$2\pi$$; $$\sin z$$ gives a grid of confocal ellipses and hyperbolas.
- A branch is continuous everywhere except on its cut; the jump across the cut shows the kind of multivaluedness: $$2\pi i$$ for $$\log$$, a factor $$e^{2\pi ia}$$ for $$z^a$$, $$\pi$$ for $$\operatorname{Arctan}$$.
- Following a value continuously around a branch point moves it to another level; the Riemann surface gathers all levels into one surface.
- The number of loops needed to return to the starting value is the denominator $$q$$ of $$a=p/q$$.

</div>
