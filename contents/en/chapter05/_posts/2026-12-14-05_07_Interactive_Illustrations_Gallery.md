---
layout: post
title: "Interactive Illustrations Gallery"
chapter: '05'
order: 7
lang: en
categories:
- chapter05
lesson_type: optional
excerpt: "The five interactives of Chapter 05: Cauchy's integral formula as a running sum around a circle; Taylor partial sums and the disc of convergence; Cauchy's estimate as a function of the radius; domain colouring around zeros; a 3D graph of |f| with its maximum on the boundary. Each comes with exploration questions and hints."
---

Chapter 05 has one main idea: the values of a holomorphic function on a circle determine everything inside, from values and derivatives to the Taylor series and the place where $$\lvert f\rvert$$ is largest. The five interactives below let you check this numerically.

## What to look for

<div class="textbook-statement" markdown="1">
**Remember.** After trying the interactives below you should see that:

1. The integral $$\frac1{2\pi i}\oint\frac{f(w)}{w-z_0}dw$$ equals $$f(z_0)$$ when $$z_0$$ is inside the circle, $$0$$ when $$z_0$$ is outside, and fails when $$f$$ has a singular point in the disc.
2. Taylor partial sums converge in the disc whose radius is the distance to the nearest singular point, and do not converge outside it.
3. Cauchy's bound $$n!\,M(R)/R^n$$ always exceeds $$\lvert f^{(n)}(a)\rvert$$ and has a best radius; for a nonconstant entire function the bound does not tend to $$0$$ as $$R\to\infty$$ (unless $$n$$ exceeds the degree of a polynomial).
4. Around a zero of order $$m$$, the colour of $$\arg f$$ turns exactly $$m$$ times.
5. On a closed region, $$\lvert f\rvert$$ is largest on the boundary; a singular point inside breaks this.
</div>

## Interactive 1: Cauchy formula

{% include interactive-frame.html
  title="Cauchy formula"
  description="A bright point runs around C(0, r); the small frame draws the running sum of the Cauchy integral."
  path="interactives/chapter05/cauchy.html?tab=formula&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$f=e^z$$, $$r=1.2$$, $$z_0=0.4+0.3i$$, read the value of the integral and compare with $$e^{z_0}$$ computed by hand.
2. Drag $$z_0$$ outside the circle. What is the integral? Why?
3. Choose $$f=\frac1{z-1.5}$$. Compare the integral with $$f(z_0)$$ for $$r=1.2$$ and for $$r=2$$.

<details markdown="1">
<summary>Hints</summary>

1. $$1.4252+0.4409i$$. By hand: $$e^{0.4}(\cos0.3+i\sin0.3)=1.49182\,(0.95534+0.29552i)$$.
2. $$0$$: with $$z_0$$ outside, $$w\mapsto f(w)/(w-z_0)$$ is holomorphic on a disc containing the circle, and Cauchy's theorem makes the integral $$0$$.
3. For $$r=1.2$$: the integral equals $$f(z_0)=-0.8462-0.2308i$$. For $$r=2$$ the singular point $$1.5$$ lies in the disc; splitting $$\frac{1}{(w-1.5)(w-z_0)}$$ into partial fractions, the two terms cancel and the integral is $$0$$, not $$f(z_0)$$.

</details>

## Interactive 2: Taylor series

{% include interactive-frame.html
  title="Taylor series"
  description="Colour by log₁₀|f − S_N|; the white circle is the circle of convergence."
  path="interactives/chapter05/cauchy.html?tab=taylor&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$\frac1{1+z^2}$$, $$a=0$$, $$N=8$$: read the error at $$a+R/2$$ and check it with the remainder of the geometric series.
2. Drag $$a$$ to $$1$$. What is the new radius of convergence?
3. Choose $$\frac1{1-z-z^2}$$ and read the coefficients $$c_0,\dots,c_5$$.
4. Choose $$\tan z$$. Why does $$\lvert c_N\rvert^{-1/N}$$ show "—" for even $$N$$?

<details markdown="1">
<summary>Hints</summary>

1. $$7.81\cdot10^{-4}$$. With $$x=\tfrac12$$: the remainder after the $$x^8$$ term is $$\frac{x^{10}}{1+x^2}=\frac{1/1024}{5/4}\approx7.81\cdot10^{-4}$$.
2. $$\lvert1-i\rvert=\sqrt2\approx1.4142$$.
3. $$1,1,2,3,5,8$$; radius $$0.6180$$.
4. $$\tan$$ is odd, so every even coefficient is $$0$$.

</details>

## Interactive 3: Cauchy estimate

{% include interactive-frame.html
  title="Cauchy estimate"
  description="Graph of n!·M(R)/Rⁿ against R, compared with |f⁽ⁿ⁾(a)|."
  path="interactives/chapter05/cauchy.html?tab=estimate&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$e^z$$, $$a=0$$, $$n=3$$: which radius gives the smallest bound, and what is it?
2. With $$z^3-2z+2$$ and $$n=3$$, how does the bound change as $$R$$ grows? With $$n=4$$?
3. With $$\sin z$$, why does the bound not tend to $$0$$ as $$R\to\infty$$?

<details markdown="1">
<summary>Hints</summary>

1. $$R=3$$, bound $$3!\,e^3/3^3\approx4.4635$$, while $$\lvert f'''(0)\rvert=1$$ (Example 5 of lesson 05-02).
2. For $$n=3$$: $$M(R)/R^3\to1$$, so the bound decreases to $$6=\lvert f'''(a)\rvert$$. For $$n=4$$: the bound decreases like $$24/R\to0$$, consistent with $$f^{(4)}=0$$. This is the argument of Theorem 2 of lesson 05-03.
3. $$M(R)$$ grows like $$e^R/2$$, faster than any power $$R^n$$: $$\sin$$ is unbounded, so Liouville does not apply.

</details>

## Interactive 4: zeros and order

{% include interactive-frame.html
  title="Zeros and order"
  description="Domain colouring by arg f; the number of colour turns around a zero equals its order."
  path="interactives/chapter05/cauchy.html?tab=zeros&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$\sin z-z$$, $$1-\cos z$$, $$z^2(z-1)$$: click on $$0$$ and read the number of colour turns. Compare with Example 1 of lesson 05-05.
2. With $$z^3-2z+2$$, click near each zero. What is the order of each?
3. With $$\sin(1/z)$$, move the zoom slider. What happens near $$0$$? Why is there no contradiction with the identity theorem?

<details markdown="1">
<summary>Hints</summary>

1. $$3$$, $$2$$, $$2$$ (at $$1$$, $$z^2(z-1)$$ gives $$1$$).
2. Three simple zeros, one turn each; the total $$3$$ equals the degree.
3. The zeros $$\pm\frac1{k\pi}$$ pile up at $$0$$. The limit point $$0$$ is not in the domain of holomorphy $$\mathbb{C}\setminus\{0\}$$.

</details>

## Interactive 5: maximum modulus

{% include interactive-frame.html
  title="Maximum modulus"
  description="3D graph of |f|; drag to rotate; the gold dot is where |f| is largest."
  path="interactives/chapter05/cauchy.html?tab=maxmod&lang=en"
  height="660px"
%}

**Exploration questions.**

1. For $$e^z$$, $$z^2-1$$, $$z^2+2z$$ on the disc: read the largest value and where it occurs.
2. For $$\sin z$$ on the square $$[0,2\pi]^2$$: what is the largest value on the grid? Compare with $$\cosh2\pi$$.
3. For $$\frac1{z-b}$$, set $$b=1.5$$, then $$b=0.3$$. Where is the gold dot?

<details markdown="1">
<summary>Hints</summary>

1. $$e\approx2.7183$$ at $$1$$; $$2$$ at $$\pm i$$; $$3$$ at $$1$$. All three on the boundary, as in Example 2 and Exercise 1 of lesson 05-06.
2. $$267.7467$$, on the side $$y=2\pi$$; $$\cosh2\pi\approx267.7468$$ (Example 1 of lesson 05-06). The grid does not pass exactly through $$x=\frac{3\pi}{2}$$, hence the tiny difference.
3. $$b=1.5$$: maximum $$2$$ at $$z=1$$, on the boundary. $$b=0.3$$: $$f$$ has a pole in the disc, a peak rises in the interior, and the holomorphy hypothesis fails.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Cauchy's formula is an average around a circle; it gives $$f(z_0)$$, or $$0$$ when $$z_0$$ is outside.
- The Taylor series converges exactly on the largest disc containing no singular point.
- Cauchy's estimate bounds derivatives from values on a circle and leads to Liouville.
- The order of a zero is read off as a number of colour turns; $$\lvert f\rvert$$ is largest on the boundary.

</div>
