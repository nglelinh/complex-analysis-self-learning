---
layout: post
title: "Complex Powers and Branch Points"
chapter: '03'
order: 4
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Defining z^α = e^(α log z), the number of values of z^α depending on α, the value of i^i, the derivative of the principal branch, branch points, and how to choose cuts for √(z² − 1) and √(z(1 − z))."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- compute all values and the principal value of $$z^\alpha$$, for example $$i^i$$ and $$(1+i)^i$$;
- count the values of $$z^\alpha$$ depending on $$\alpha$$ (integer, rational, other);
- explain branch points by going around a point and multiplying the value by $$e^{2\pi i\alpha}$$;
- construct continuous branches of $$\sqrt{z^2-1}$$ and $$\sqrt{z(1-z)}$$ with a given cut, and record their values on both edges of the cut.

</div>

For $$x>0$$ and real $$\alpha$$, $$x^\alpha=e^{\alpha\ln x}$$. In the complex plane we do exactly the same, replacing $$\ln$$ by $$\log$$. Since $$\log$$ is multivalued, so is $$z^\alpha$$, and the number of values depends on $$\alpha$$.

## Definition and number of values

<div class="textbook-definition" markdown="1">
**Definition 1 (Complex power).** For $$z\ne0$$ and $$\alpha\in\mathbb{C}$$,

$$
z^\alpha=e^{\alpha\log z}=\{e^{\alpha(\operatorname{Log} z+2\pi ik)}:k\in\mathbb{Z}\}.
$$

The *principal value* is $$e^{\alpha\operatorname{Log} z}$$. When we speak of "the function $$z^\alpha$$" without further comment, we mean the principal branch, defined on $$\mathbb{C}\setminus\{0\}$$ and holomorphic on $$\mathbb{C}\setminus(-\infty,0]$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Number of values of $$z^\alpha$$).** Let $$z\ne0$$.

1. If $$\alpha\in\mathbb{Z}$$, $$z^\alpha$$ has exactly one value, the usual power.
2. If $$\alpha=p/q$$ in lowest terms with $$q\ge2$$, $$z^\alpha$$ has exactly $$q$$ values, given by $$k=0,1,\dots,q-1$$.
3. If $$\alpha$$ is irrational or not real, $$z^\alpha$$ has infinitely many values.
</div>

<div class="textbook-proof" markdown="1">
The values are $$e^{\alpha\operatorname{Log} z}\,e^{2\pi i\alpha k}$$. Two indices $$k,k'$$ give the same value if and only if $$e^{2\pi i\alpha(k-k')}=1$$, i.e. $$\alpha(k-k')\in\mathbb{Z}$$ (Theorem 3 of lesson 03-01). (1) For integer $$\alpha$$ this always holds, so every $$k$$ gives the same value $$e^{\alpha\operatorname{Log} z}=(e^{\operatorname{Log} z})^\alpha=z^\alpha$$ by the addition formula. (2) For $$\alpha=p/q$$ in lowest terms, $$p(k-k')/q\in\mathbb{Z}$$ if and only if $$q\mid k-k'$$, so there are exactly $$q$$ classes. (3) If $$\alpha$$ is irrational or not real, $$\alpha m\in\mathbb{Z}$$ with integer $$m$$ only for $$m=0$$, so the values are pairwise distinct.
</div>

<div class="textbook-example" markdown="1">
**Example 1 ($$i^i$$ is real).** $$\log i=i\left(\tfrac\pi2+2\pi k\right)$$, so

$$
i^i=e^{i\cdot i(\pi/2+2\pi k)}=e^{-\pi/2-2\pi k},\qquad k\in\mathbb{Z}.
$$

All values are positive reals. The principal value ($$k=0$$) is $$e^{-\pi/2}\approx0.20788$$; $$k=-1$$ gives $$e^{3\pi/2}\approx111.318$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.**

- $$(1+i)^i=e^{i(\ln\sqrt2+i(\pi/4+2\pi k))}=e^{-\pi/4-2\pi k}\big(\cos(\ln\sqrt2)+i\sin(\ln\sqrt2)\big)$$. Principal value $$\approx0.42883+0.15487i$$.
- $$2^i=e^{i\ln2}=\cos(\ln2)+i\sin(\ln2)\approx0.76924+0.63896i$$ (principal value, of modulus $$1$$).
- $$(-8)^{1/3}$$ has three values $$2e^{i\pi/3}$$, $$2e^{i\pi}=-2$$, $$2e^{5i\pi/3}$$. The principal value is $$1+i\sqrt3$$, *not* the real cube root $$-2$$. Many programming languages use the principal value: in Python, $$(-8)^{1/3}$$ with complex numbers gives $$1+1.732i$$.
- $$i^{1/3}$$ has three values $$e^{i\pi/6}=\tfrac{\sqrt3}2+\tfrac i2$$, $$e^{5i\pi/6}$$ and $$e^{3i\pi/2}=-i$$.
</div>

## Derivative and identities

<div class="textbook-theorem" markdown="1">
**Proposition 2.** The principal branch $$z^\alpha=e^{\alpha\operatorname{Log} z}$$ is holomorphic on $$\Omega_0=\mathbb{C}\setminus(-\infty,0]$$ and

$$
\frac{d}{dz}z^\alpha=\alpha z^{\alpha-1},
$$

where both sides use the principal branch.
</div>

<div class="textbook-proof" markdown="1">
By the chain rule and Theorem 1 of lesson 03-03: $$\dfrac{d}{dz}e^{\alpha\operatorname{Log} z}=e^{\alpha\operatorname{Log} z}\cdot\dfrac{\alpha}{z}=\alpha e^{\alpha\operatorname{Log} z}e^{-\operatorname{Log} z}=\alpha e^{(\alpha-1)\operatorname{Log} z}$$.
</div>

For the same $$z$$ and the principal branch, $$z^\alpha z^\beta=e^{(\alpha+\beta)\operatorname{Log} z}=z^{\alpha+\beta}$$ still holds. The next two identities fail in general:

<div class="textbook-example" markdown="1">
**Example 3 (identities that fail for the principal branch).**

- $$(zw)^\alpha\ne z^\alpha w^\alpha$$: with $$z=w=-1$$, $$\alpha=\tfrac12$$, we get $$(zw)^{1/2}=1^{1/2}=1$$ but $$(-1)^{1/2}(-1)^{1/2}=i\cdot i=-1$$. In general $$(zw)^\alpha=z^\alpha w^\alpha e^{2\pi i\alpha N}$$ with $$N$$ as in Proposition 4 of lesson 03-03.
- $$(z^\alpha)^\beta\ne z^{\alpha\beta}$$: $$\big((-1)^2\big)^{1/2}=1$$, whereas $$(-1)^{2\cdot\frac12}=-1$$.
</div>

## Going around the origin and branch points

Let $$z$$ run on the circle $$z(t)=re^{i(\theta_0+t)}$$, $$t\in[0,2\pi]$$, and follow the value $$r^\alpha e^{i\alpha(\theta_0+t)}$$, continuous in $$t$$. As $$t$$ goes from $$0$$ to $$2\pi$$, the point returns to where it started, but the value is multiplied by

$$
e^{2\pi i\alpha}.
$$

For $$\alpha=\tfrac12$$ the factor is $$-1$$: after one loop $$\sqrt z$$ changes sign, and it takes two loops to return. For $$\alpha=\tfrac13$$ the factor is $$e^{2\pi i/3}$$, and three loops are needed. For $$\log z$$ each loop adds $$2\pi i$$ and the value never returns.

<div class="textbook-definition" markdown="1">
**Definition 2 (Branch point).** Let $$F$$ be a multivalued expression (such as $$\log$$, $$z^\alpha$$, $$\sqrt{p(z)}$$) with local holomorphic branches. A point $$z_0$$ is a *branch point* of $$F$$ if for every small circle $$C(z_0,r)$$, following a branch of $$F$$ continuously once around the circle does not return the starting value. The point $$\infty$$ is a branch point if $$0$$ is a branch point of $$w\mapsto F(1/w)$$, i.e. going once around a very large circle changes the value.
</div>

<div class="textbook-example" markdown="1">
**Example 4.** $$0$$ and $$\infty$$ are the branch points of $$\log z$$ and of $$z^\alpha$$ for $$\alpha\notin\mathbb{Z}$$. There are no others: around $$z_0\ne0$$ a small circle does not enclose the origin, and on a disc containing it (and not containing $$0$$) there is a holomorphic branch.
</div>

A valid cut must block every closed path around a branch point that changes the value. For $$\log$$ and $$z^\alpha$$ the cut must join $$0$$ to $$\infty$$: any ray, or any curve going off to infinity.

### Short Video: Two-Sheet Riemann Surface of $$\sqrt{z}$$ (22 s)

A light-studio 3D animation showing how winding once around the branch point $$0$$ moves $$\sqrt{1}$$ from the upper sheet ($$+1$$) to the opposite sheet ($$-1$$), while a **second** full turn closes the loop smoothly back at $$+1$$.

{% include reel.html src="sqrt-riemann-studio3d.mp4" caption="Two-sheet Riemann surface of √z (22 s): one turn around 0 flips +1 → −1; two turns return to +1." %}

## Choosing a cut for $$\sqrt{z^2-1}$$

The expression $$\sqrt{z^2-1}=\sqrt{(z-1)(z+1)}$$ has branch points at $$\pm1$$: a small loop around $$1$$ changes the sign of $$\sqrt{z-1}$$ only. A large loop around both points changes the sign of both factors, so the product is unchanged and $$\infty$$ is *not* a branch point. There are two common choices of cut.

<div class="textbook-example" markdown="1">
**Example 5 (cut $$[-1,1]$$).** Let $$f(z)=\sqrt{z-1}\,\sqrt{z+1}$$, each root the principal one. $$\sqrt{z-1}$$ has cut $$(-\infty,1]$$ and $$\sqrt{z+1}$$ has cut $$(-\infty,-1]$$.

- On $$(-\infty,-1)$$ both factors change sign when crossing the real axis, so the product is continuous there. Hence $$f$$ is holomorphic on $$\mathbb{C}\setminus[-1,1]$$ and $$f^2=z^2-1$$.
- On $$(-1,1)$$ only $$\sqrt{z-1}$$ jumps: $$f(x\pm i0)=\pm i\sqrt{1-x^2}$$. For example $$f(0.5\pm i0)=\pm0.8660i$$.
- Some values: $$f(3)=\sqrt2\cdot2=2\sqrt2\approx2.8284$$, $$f(-3)=-2\sqrt2$$, $$f(2i)=i\sqrt5\approx2.2361i$$. For large $$\lvert z\rvert$$, $$f(z)\approx z$$.
</div>

<div class="textbook-example" markdown="1">
**Example 6 (cut $$(-\infty,-1]\cup[1,\infty)$$).** Let $$g(z)=\sqrt{1-z^2}$$ with the principal root. The principal $$\sqrt{\,\cdot\,}$$ is cut where $$1-z^2\in(-\infty,0]$$, i.e. $$z^2$$ real and $$\ge1$$, i.e. $$z$$ real with $$\lvert z\rvert\ge1$$. So $$g$$ is holomorphic on $$\mathbb{C}\setminus\big((-\infty,-1]\cup[1,\infty)\big)$$, $$g(0)=1$$ and $$g(\pm2i)=\sqrt5$$. On the edges of $$[1,\infty)$$: $$g(3\pm i0)=\mp2\sqrt2\,i$$.
</div>

Compare $$f$$ and $$g$$ on the common part of their domains, $$\mathbb{C}\setminus\mathbb{R}$$: $$f(2i)=i\sqrt5=i\,g(2i)$$ while $$f(-2i)=-i\sqrt5=-i\,g(-2i)$$. Both $$f$$ and $$\pm ig$$ are square roots of $$z^2-1$$, so on each connected component they agree or are negatives of each other. Here $$f=ig$$ on the upper half-plane and $$f=-ig$$ on the lower half-plane. This is why every use of a square root must state which branch.

## Choosing a cut for $$\sqrt{z(1-z)}$$

<div class="textbook-example" markdown="1">
**Example 7.** The branch points are $$0$$ and $$1$$; as above, $$\infty$$ is not a branch point, so the cut $$[0,1]$$ suffices. Let

$$
h(z)=-i\sqrt z\,\sqrt{z-1},
$$

with both roots principal. Then $$h^2=-z(z-1)=z(1-z)$$. As in Example 5, $$\sqrt z\sqrt{z-1}$$ is continuous across $$(-\infty,0)$$, so $$h$$ is holomorphic on $$\mathbb{C}\setminus[0,1]$$. On the upper edge of $$(0,1)$$: $$\sqrt{x}>0$$, $$\sqrt{x-1+i0}=i\sqrt{1-x}$$, so $$h(x+i0)=\sqrt{x(1-x)}>0$$; on the lower edge, $$h(x-i0)=-\sqrt{x(1-x)}$$. For example $$h(0.5\pm i0)=\pm0.5$$, $$h(2)=-i\sqrt2$$, $$h(-1)=i\sqrt2$$, and $$h(z)\approx-iz$$ for large $$\lvert z\rvert$$. Lesson 07-06 uses this branch to compute integrals such as $$\int_0^1\sqrt{x(1-x)}\,dx$$ with a contour around the cut.
</div>

## Interactive

The "Sheets of $$z^a$$" tab moves $$z$$ around the origin and draws the continuously followed value of $$z^a$$ in the image plane. The grey dots are all the values; the gold point jumps to the next dot after each loop. The "Branches and cuts" tab also contains $$\sqrt{z^2-1}$$ with the two cuts above and $$\sqrt{z(1-z)}$$.

{% include interactive-frame.html
  title="Sheets of z^a"
  description="Drag the angle travelled; each loop multiplies the value by e^(2πia). For a = p/q it returns only after q loops."
  path="interactives/chapter03/elementary.html?tab=sheets&lang=en"
  height="660px"
%}

{% include interactive-frame.html
  title="Cuts for √(z² − 1)"
  description="Compare two branches: cut [−1, 1] and cut (−∞, −1] ∪ [1, ∞)."
  path="interactives/chapter03/elementary.html?tab=cut&fn=sq21&lang=en"
  height="660px"
%}

## Exercises

1. Find all values of $$(-1)^i$$ and of $$1^{\sqrt2}$$. Where does the second set of values lie?
2. Compute the principal values of $$\sqrt{1+i}$$ and of $$8^{2/3}$$, then list all values of $$8^{2/3}$$.
3. For the principal branch, prove $$z^\alpha z^\beta=z^{\alpha+\beta}$$ and find $$z,w$$ with $$(zw)^{1/3}\ne z^{1/3}w^{1/3}$$.
4. Is $$\infty$$ a branch point of $$\sqrt{z(z-1)(z+1)}$$? Of $$\sqrt[3]{z(z-1)}$$?
5. Find the branch of $$\sqrt z$$ on $$\mathbb{C}\setminus[0,+\infty)$$ with $$\sqrt{-1}=i$$, and compute its value at $$-i$$.
6. For $$f$$ in Example 5, prove $$f(-z)=-f(z)$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$(-1)^i=e^{i\cdot i(2k+1)\pi}=e^{-(2k+1)\pi}$$, principal value $$e^{-\pi}\approx0.04321$$. $$1^{\sqrt2}=e^{2\pi i\sqrt2k}$$: infinitely many points on the unit circle, for example $$k=1$$ gives $$\approx-0.8582+0.5133i$$. Since $$\sqrt2$$ is irrational, the set is dense in the circle (Kronecker's theorem, not proved here).
2. $$\sqrt{1+i}=2^{1/4}e^{i\pi/8}\approx1.0987+0.4551i$$. The principal $$8^{2/3}$$ is $$e^{\frac23\ln8}=4$$; the three values are $$4$$, $$4e^{4\pi i/3}=-2-2\sqrt3i$$ and $$4e^{8\pi i/3}=-2+2\sqrt3i$$.
3. $$e^{\alpha\operatorname{Log} z}e^{\beta\operatorname{Log} z}=e^{(\alpha+\beta)\operatorname{Log} z}$$. Example $$z=w=-1$$: $$1^{1/3}=1$$ but $$(-1)^{1/3}(-1)^{1/3}=e^{2\pi i/3}\ne1$$.
4. Going around a large circle multiplies $$\sqrt{z(z-1)(z+1)}$$ by $$(-1)^3=-1$$: $$\infty$$ is a branch point. For $$\sqrt[3]{z(z-1)}$$ the factor is $$(e^{2\pi i/3})^2\ne1$$: also a branch point.
5. Use $$\log_0$$ (arguments in $$(0,2\pi]$$): $$\sqrt z=e^{\frac12\log_0 z}$$. At $$-1$$: $$e^{i\pi/2}=i$$. At $$-i$$: $$e^{\frac12\cdot\frac{3\pi}{2}i}=e^{3\pi i/4}=\tfrac{-1+i}{\sqrt2}$$.
6. $$f(-z)$$ and $$-f(z)$$ are both square roots of $$z^2-1$$, continuous on the connected domain $$\mathbb{C}\setminus[-1,1]$$, so they agree or are opposite on the whole domain. At $$z=3$$: $$f(-3)=-2\sqrt2=-f(3)$$, so they agree.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$z^\alpha=e^{\alpha\log z}$$; the principal value $$e^{\alpha\operatorname{Log} z}$$ is holomorphic off $$(-\infty,0]$$ with derivative $$\alpha z^{\alpha-1}$$.
- Number of values: $$1$$ for integer $$\alpha$$, $$q$$ for $$\alpha=p/q$$ in lowest terms, infinitely many otherwise; $$i^i=e^{-\pi/2-2\pi k}$$.
- Going once around the origin multiplies the value by $$e^{2\pi i\alpha}$$; a branch point is a point around which a small loop changes the value.
- A cut must block every loop that changes the value: $$[-1,1]$$ or $$(-\infty,-1]\cup[1,\infty)$$ for $$\sqrt{z^2-1}$$, $$[0,1]$$ for $$\sqrt{z(1-z)}$$.

</div>

The next lesson writes $$\arcsin$$ and $$\arctan$$ in terms of logarithms and practises checking branches numerically.
