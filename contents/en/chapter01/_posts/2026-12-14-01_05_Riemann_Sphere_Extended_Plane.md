---
layout: post
title: "The Riemann Sphere and the Extended Plane"
chapter: '01'
order: 5
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Adding the point at infinity, stereographic projection, the chordal distance, neighbourhoods of ∞; circles on the sphere correspond to circles or lines in the plane."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- write the stereographic projection between the unit sphere and $$\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}$$ in both directions;
- compute the chordal distance between two points of $$\hat{\mathbb{C}}$$, including $$\infty$$;
- prove that circles on the sphere correspond to circles or lines in the plane;
- state precisely $$\lim_{z\to\infty}f(z)=L$$ and $$\lim_{z\to z_0}f(z)=\infty$$, and extend rational functions to continuous maps $$\hat{\mathbb{C}}\to\hat{\mathbb{C}}$$.

</div>

In Chapter 00, inversion $$z\mapsto1/z$$ swapped $$0$$ with "a point at infinity" that was never defined. Riemann proposed adding exactly *one* point $$\infty$$ and seeing the extended plane as a sphere. Then $$1/z$$ is just a rotation of the sphere, and a line is a circle through $$\infty$$.

## Stereographic projection

Let $$S^2=\{(x_1,x_2,x_3)\in\mathbb{R}^3:x_1^2+x_2^2+x_3^2=1\}$$ be the unit sphere and $$N=(0,0,1)$$ its north pole. Identify $$\mathbb{C}$$ with the plane $$x_3=0$$ via $$x+iy\leftrightarrow(x,y,0)$$.

<div class="textbook-definition" markdown="1">
**Definition 1 (Stereographic projection).** For $$P=(x_1,x_2,x_3)\in S^2\setminus\{N\}$$, the line through $$N$$ and $$P$$ meets the plane $$x_3=0$$ in exactly one point $$z=\pi(P)$$. The map $$\pi:S^2\setminus\{N\}\to\mathbb{C}$$ is the *stereographic projection*. Put also $$\pi(N)=\infty$$ and $$\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}$$, the *extended complex plane* or *Riemann sphere*.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Formulas for stereographic projection).** Stereographic projection is a bijection $$S^2\to\hat{\mathbb{C}}$$ with

$$
\pi(x_1,x_2,x_3)=\frac{x_1+ix_2}{1-x_3},\qquad \pi^{-1}(z)=\left(\frac{2\operatorname{Re}z}{\lvert z\rvert^2+1},\ \frac{2\operatorname{Im}z}{\lvert z\rvert^2+1},\ \frac{\lvert z\rvert^2-1}{\lvert z\rvert^2+1}\right).
$$

</div>

<div class="textbook-proof" markdown="1">
The line through $$N$$ and $$P$$ is $$N+t(P-N)=(tx_1,tx_2,1+t(x_3-1))$$. The third coordinate vanishes for $$t=1/(1-x_3)$$ (defined because $$x_3<1$$), giving $$z=\dfrac{x_1+ix_2}{1-x_3}$$.

Conversely, given $$z=x+iy$$, a point on the line from $$N$$ to $$(x,y,0)$$ is $$(sx,sy,1-s)$$. It lies on $$S^2$$ when $$s^2\lvert z\rvert^2+(1-s)^2=1$$, that is $$s(s(\lvert z\rvert^2+1)-2)=0$$. The root $$s=0$$ is $$N$$; the other root $$s=2/(\lvert z\rvert^2+1)$$ gives the formula for $$\pi^{-1}$$. The two formulas are inverse to each other, so $$\pi$$ is a bijection from $$S^2\setminus\{N\}$$ onto $$\mathbb{C}$$, and from $$S^2$$ onto $$\hat{\mathbb{C}}$$.
</div>

Some points to remember: the south pole $$(0,0,-1)\mapsto0$$; the equator $$x_3=0$$ corresponds to the unit circle; the southern hemisphere corresponds to $$\mathbb{D}$$; $$\lvert z\rvert\to\infty$$ if and only if $$\pi^{-1}(z)\to N$$.

### Short Video: 3D Riemann Sphere & Stereographic Projection (24 s)

A light-studio 3D animation tracing the stereographic ray from the North Pole $$N(\infty)$$ through the unit sphere to $$\mathbb{C}$$: $$0$$ sits at the South Pole, the unit circle is the equator, $$\lvert z \rvert \to \infty$$ climbs to $$N$$, and straight lines in $$\mathbb{C}$$ become circles through $$N$$.

{% include reel.html src="riemann-sphere-studio3d.mp4" caption="3D Riemann Sphere (24 s): stereographic projection connecting the North Pole N(∞) to the complex plane ℂ." %}

## The chordal distance

<div class="textbook-definition" markdown="1">
**Definition 2 (Chordal distance).** For $$z,w\in\hat{\mathbb{C}}$$, $$\chi(z,w)$$ is the Euclidean distance in $$\mathbb{R}^3$$ between $$\pi^{-1}(z)$$ and $$\pi^{-1}(w)$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Formula for the chordal distance).** For $$z,w\in\mathbb{C}$$,

$$
\chi(z,w)=\frac{2\lvert z-w\rvert}{\sqrt{(1+\lvert z\rvert^2)(1+\lvert w\rvert^2)}},\qquad \chi(z,\infty)=\frac{2}{\sqrt{1+\lvert z\rvert^2}} .
$$

</div>

<div class="textbook-proof" markdown="1">
For $$P,Q\in S^2$$: $$\lvert P-Q\rvert^2=2-2P\cdot Q$$. Put $$P=\pi^{-1}(z)$$, $$Q=\pi^{-1}(w)$$. By Theorem 1,

$$
P\cdot Q=\frac{4\operatorname{Re}(z\bar w)+(\lvert z\rvert^2-1)(\lvert w\rvert^2-1)}{(\lvert z\rvert^2+1)(\lvert w\rvert^2+1)} .
$$

Then $$2-2P\cdot Q=\dfrac{2\big[(\lvert z\rvert^2+1)(\lvert w\rvert^2+1)-(\lvert z\rvert^2-1)(\lvert w\rvert^2-1)\big]-8\operatorname{Re}(z\bar w)}{(\lvert z\rvert^2+1)(\lvert w\rvert^2+1)}$$. The numerator equals $$4\lvert z\rvert^2+4\lvert w\rvert^2-8\operatorname{Re}(z\bar w)=4\lvert z-w\rvert^2$$. Taking square roots gives the first formula. For $$Q=N$$: $$P\cdot N=x_3=\dfrac{\lvert z\rvert^2-1}{\lvert z\rvert^2+1}$$, so $$\lvert P-N\rvert^2=\dfrac{4}{\lvert z\rvert^2+1}$$.
</div>

Always $$\chi(z,w)\le2$$ and $$\chi(z,w)\le2\lvert z-w\rvert$$. On each bounded set, $$\chi$$ and $$\lvert z-w\rvert$$ are comparable (exercise 4), so they give the same open sets in $$\mathbb{C}$$.

<div class="textbook-example" markdown="1">
**Example 1.** $$\chi(0,\infty)=2$$ (opposite poles). $$\chi(1,i)=\dfrac{2\lvert1-i\rvert}{\sqrt{2\cdot2}}=\sqrt2$$, which is the distance between $$(1,0,0)$$ and $$(0,1,0)$$. $$\chi(1,-1)=\dfrac{2\cdot2}{2}=2$$: $$1$$ and $$-1$$ are antipodal points on the equator.
</div>

## Neighbourhoods of infinity and limits

<div class="textbook-definition" markdown="1">
**Definition 3 (Neighbourhoods of $$\infty$$, infinite limits).**

- A neighbourhood of $$\infty$$ is a set $$\{z:\lvert z\rvert>R\}\cup\{\infty\}$$ with $$R>0$$; it corresponds to a cap around $$N$$. A set $$U\subset\hat{\mathbb{C}}$$ is open if $$U\cap\mathbb{C}$$ is open and, when $$\infty\in U$$, $$U$$ contains a neighbourhood of $$\infty$$.
- $$\lim_{z\to\infty}f(z)=L$$ means $$\lim_{w\to0}f(1/w)=L$$.
- $$\lim_{z\to z_0}f(z)=\infty$$ means $$\lim_{z\to z_0}1/f(z)=0$$, that is $$\lvert f(z)\rvert\to\infty$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (The Riemann sphere is compact).** $$\hat{\mathbb{C}}$$ with the distance $$\chi$$ is a compact metric space: every sequence in $$\hat{\mathbb{C}}$$ has a subsequence converging to a point of $$\hat{\mathbb{C}}$$. The open sets for $$\chi$$ are exactly the open sets of Definition 3.
</div>

<div class="textbook-proof" markdown="1">
$$\pi^{-1}$$ is an isometry from $$(\hat{\mathbb{C}},\chi)$$ onto $$S^2$$ with the Euclidean distance, and $$S^2$$ is closed and bounded in $$\mathbb{R}^3$$, hence sequentially compact (Bolzano–Weierstrass in $$\mathbb{R}^3$$, proved as in lesson 01-01). For the open sets: $$\chi(z,\infty)<\varepsilon$$ if and only if $$\lvert z\rvert^2>4/\varepsilon^2-1$$, so the $$\chi$$-discs around $$\infty$$ are exactly the neighbourhoods $$\{\lvert z\rvert>R\}\cup\{\infty\}$$; on $$\mathbb{C}$$ the two distances give the same open sets.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (rational functions on $$\hat{\mathbb{C}}$$).** Let $$R=P/Q$$ with $$P,Q$$ without common roots, $$\deg P=m$$, $$\deg Q=n$$. Put $$R(z_0)=\infty$$ at the roots of $$Q$$, and $$R(\infty)=\lim_{z\to\infty}R(z)$$, which is $$0$$ if $$m<n$$, $$\infty$$ if $$m>n$$, and the ratio of leading coefficients if $$m=n$$. Then $$R:\hat{\mathbb{C}}\to\hat{\mathbb{C}}$$ is continuous for $$\chi$$. For example $$\dfrac{2z+1}{z-3}$$: $$3\mapsto\infty$$, $$\infty\mapsto2$$.
</div>

## Circles on the sphere

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Circles correspond to generalized circles).** Under stereographic projection, circles on $$S^2$$ correspond exactly to generalized circles in $$\mathbb{C}$$: a circle not through $$N$$ corresponds to a circle in $$\mathbb{C}$$, a circle through $$N$$ to a line (plus the point $$\infty$$).
</div>

<div class="textbook-proof" markdown="1">
Every circle on $$S^2$$ is the intersection of $$S^2$$ with a plane $$a_1x_1+a_2x_2+a_3x_3=a_0$$ at distance less than $$1$$ from the origin, that is $$a_1^2+a_2^2+a_3^2>a_0^2$$. Substitute the formula for $$\pi^{-1}(z)$$ with $$z=x+iy$$ and multiply by $$\lvert z\rvert^2+1$$:

$$
(a_3-a_0)(x^2+y^2)+2a_1x+2a_2y-(a_3+a_0)=0 .
$$

This is the equation $$A z\bar z+\bar\beta z+\beta\bar z+D=0$$ of Chapter 00 with $$A=a_3-a_0$$, $$\beta=a_1+ia_2$$, $$D=-(a_3+a_0)$$, and $$\lvert\beta\rvert^2-AD=a_1^2+a_2^2+a_3^2-a_0^2>0$$. By the theorem on generalized circles in lesson 00-04 it is a circle when $$A\ne0$$ and a line when $$A=0$$. And $$A=0\iff a_3=a_0\iff N$$ lies on the plane. Conversely, every equation $$(A,\beta,D)$$ with $$\lvert\beta\rvert^2>AD$$ comes from $$a_1=\operatorname{Re}\beta$$, $$a_2=\operatorname{Im}\beta$$, $$a_3=(A-D)/2$$, $$a_0=-(A+D)/2$$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 5 ($$1/z$$ is a rotation of the sphere).** Under stereographic projection, the map $$z\mapsto1/z$$ (with $$0\mapsto\infty$$, $$\infty\mapsto0$$) corresponds to the rotation by $$\pi$$ about the $$x_1$$-axis: $$(x_1,x_2,x_3)\mapsto(x_1,-x_2,-x_3)$$.
</div>

<div class="textbook-proof" markdown="1">
For $$z\ne0$$, $$1/z=\bar z/\lvert z\rvert^2$$. Substituting into the formula for $$\pi^{-1}$$: the first coordinate is $$\dfrac{2x/\lvert z\rvert^2}{1/\lvert z\rvert^2+1}=\dfrac{2x}{1+\lvert z\rvert^2}=x_1$$; the second is $$\dfrac{-2y}{1+\lvert z\rvert^2}=-x_2$$; the third is $$\dfrac{1/\lvert z\rvert^2-1}{1/\lvert z\rvert^2+1}=\dfrac{1-\lvert z\rvert^2}{1+\lvert z\rvert^2}=-x_3$$. The points $$0,\infty$$ are the two poles, which are swapped.
</div>

Proposition 5 gives another proof of the theorem in lesson 00-04 that $$1/z$$ maps generalized circles to generalized circles: a rotation maps circles on the sphere to circles. Stereographic projection also *preserves angles* between curves; we prove this in Chapter 09 when we study conformal maps.

## Interactive

Drag to rotate the sphere. Choose a point $$z$$ in the plane (or the circle $$\lvert z-c\rvert=r$$): the ray from the north pole gives the corresponding point on the sphere, and the chordal distances appear in the side panel.

{% include interactive-frame.html
  title="The Riemann sphere and stereographic projection"
  description="Drag to rotate the sphere; change the centre and radius of the circle in the plane to see its image on the sphere."
  path="interactives/chapter01/topology_sphere.html?tab=sphere&lang=en"
  height="660px"
%}

## Exercises

1. Find $$\pi^{-1}(z)$$ for $$z=1+i$$ and check that the point lies on $$S^2$$.
2. Find the image on the sphere of the upper half-plane $$\mathbb{H}$$ and of the line $$\operatorname{Re}z=1$$.
3. Prove that $$z,w\in\mathbb{C}$$ have antipodal images on the sphere if and only if $$w=-1/\bar z$$.
4. Prove that for $$\lvert z\rvert,\lvert w\rvert\le R$$: $$\dfrac{2\lvert z-w\rvert}{1+R^2}\le\chi(z,w)\le2\lvert z-w\rvert$$.
5. Compute $$\lim_{z\to\infty}\dfrac{iz^2+1}{(1+i)z^2-z}$$ and $$\lim_{z\to-i}\dfrac{z}{z^2+1}$$ in $$\hat{\mathbb{C}}$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\lvert z\rvert^2=2$$, $$\pi^{-1}(1+i)=\big(\tfrac23,\tfrac23,\tfrac13\big)$$, and $$\tfrac49+\tfrac49+\tfrac19=1$$.
2. $$\operatorname{Im}z>0\iff x_2>0$$: the hemisphere $$x_2>0$$. $$\operatorname{Re}z=1$$ is the line $$z+\bar z=2$$, so $$A=0$$, $$\beta=1$$, $$D=-2$$; by the proof of Theorem 4 it is the plane $$x_1+x_3=1$$ (through $$N$$ and $$(1,0,0)$$).
3. The antipode of $$P=\pi^{-1}(z)$$ is $$-P$$, and $$\pi(-P)=\dfrac{-x_1-ix_2}{1+x_3}$$. For $$P=\pi^{-1}(z)$$ we have $$1+x_3=\dfrac{2\lvert z\rvert^2}{\lvert z\rvert^2+1}$$, so $$\pi(-P)=\dfrac{-2z}{2\lvert z\rvert^2}=-\dfrac{1}{\bar z}$$.
4. The denominator $$\sqrt{(1+\lvert z\rvert^2)(1+\lvert w\rvert^2)}$$ lies between $$1$$ and $$1+R^2$$.
5. The first limit is $$\dfrac{i}{1+i}=\dfrac{1+i}{2}$$. Second: $$z^2+1=(z-i)(z+i)$$ has a simple zero at $$-i$$ while the numerator is nonzero, so the limit is $$\infty$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$\hat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}$$ is identified with the unit sphere by stereographic projection $$\pi(x_1,x_2,x_3)=(x_1+ix_2)/(1-x_3)$$.
- The chordal distance $$\chi(z,w)=2\lvert z-w\rvert/\sqrt{(1+\lvert z\rvert^2)(1+\lvert w\rvert^2)}$$ makes $$\hat{\mathbb{C}}$$ compact; neighbourhoods of $$\infty$$ are $$\{\lvert z\rvert>R\}\cup\{\infty\}$$.
- Circles on the sphere correspond to circles or lines in $$\mathbb{C}$$; $$1/z$$ is a $$180^\circ$$ rotation of the sphere.

</div>

The next lesson defines curves and paths, in preparation for contour integrals in Chapter 04.
