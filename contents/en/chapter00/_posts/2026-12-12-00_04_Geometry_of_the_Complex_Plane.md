---
layout: post
title: "Geometry of the Complex Plane"
chapter: '00'
order: 4
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Lines and circles as one complex equation, Apollonius circles, similarities, inversion in the unit circle, and the cross ratio."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- write lines and circles as equations in $$z$$ and $$\bar z$$ and read off the centre and the radius;
- describe translations, rotations, dilations, reflections and the inversion $$z\mapsto1/\bar z$$ by complex formulas;
- prove that inversion maps lines and circles to lines or circles;
- use the cross ratio to test whether four points lie on one circle or line.

</div>

## Distance and lines

The distance between two points $$z,w$$ is $$\lvert z-w\rvert$$. The line through two distinct points $$a,b$$ consists of the points $$z=a+t(b-a)$$ with $$t\in\mathbb{R}$$. Equivalently, $$z$$ lies on that line if and only if the quotient $$\dfrac{z-a}{b-a}$$ is real, that is, $$\operatorname{Im}\dfrac{z-a}{b-a}=0$$. The segment $$[a,b]$$ corresponds to $$t\in[0,1]$$ and its midpoint is $$(a+b)/2$$.

## Equations of lines and circles

The circle with centre $$a$$ and radius $$\rho$$ is the set $$\lvert z-a\rvert=\rho$$. Since $$\lvert z-a\rvert^2=(z-a)(\bar z-\bar a)$$, this expands to $$z\bar z-\bar az-a\bar z+\lvert a\rvert^2-\rho^2=0$$. The line $$px+qy=r$$ can be written $$\bar\beta z+\beta\bar z=r$$ with $$\beta=(p+iq)/2$$, because $$2\operatorname{Re}(\bar\beta z)=px+qy$$. Both are special cases of one common form.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Equation of a generalised circle).** Let $$A,D\in\mathbb{R}$$ and $$\beta\in\mathbb{C}$$. The equation

$$
A\,z\bar z+\bar\beta z+\beta\bar z+D=0\qquad(\ast)
$$

has a solution set that is non-empty and not a single point if and only if $$\lvert\beta\rvert^2>AD$$; in that case:

- if $$A=0$$ (and $$\beta\ne0$$) the solution set is a line;
- if $$A\ne0$$ the solution set is the circle with centre $$-\beta/A$$ and radius $$\sqrt{\lvert\beta\rvert^2-AD}\,/\lvert A\rvert$$.

Conversely, every line and every circle has an equation of the form $$(\ast)$$. We call them both *generalised circles*.
</div>

<div class="textbook-proof" markdown="1">
The converse was shown above: the circle $$\lvert z-a\rvert=\rho$$ corresponds to $$A=1$$, $$\beta=-a$$, $$D=\lvert a\rvert^2-\rho^2$$, and then $$\lvert\beta\rvert^2-AD=\rho^2>0$$; the line $$px+qy=r$$ corresponds to $$A=0$$, $$\beta=(p+iq)/2$$, $$D=-r$$ and $$\lvert\beta\rvert^2=(p^2+q^2)/4>0=AD$$.

Let $$A\ne0$$. Divide $$(\ast)$$ by $$A$$ and add $$\lvert\beta\rvert^2/A^2$$ to both sides:

$$
\Big(z+\frac{\beta}{A}\Big)\Big(\bar z+\frac{\bar\beta}{A}\Big)=\frac{\lvert\beta\rvert^2-AD}{A^2},\qquad\text{that is}\qquad \Big\lvert z+\frac{\beta}{A}\Big\rvert^2=\frac{\lvert\beta\rvert^2-AD}{A^2}.
$$

This is a circle when the right side is positive. For $$A=0$$: $$\bar\beta z+\beta\bar z=2\operatorname{Re}(\bar\beta z)=-D$$ is a line when $$\beta\ne0$$ (and has no solution, or is the whole plane, if $$\beta=0$$).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Apollonius circles).** Let $$a\ne b$$ and $$k>0$$. The set $$\{z:\lvert z-a\rvert=k\lvert z-b\rvert\}$$ is the perpendicular bisector of $$[a,b]$$ if $$k=1$$; if $$k\ne1$$ it is the circle with centre $$\dfrac{a-k^2b}{1-k^2}$$ and radius $$\dfrac{k\lvert a-b\rvert}{\lvert1-k^2\rvert}$$.
</div>

<div class="textbook-proof" markdown="1">
Square both sides: $$(z-a)(\bar z-\bar a)=k^2(z-b)(\bar z-\bar b)$$, that is,

$$
(1-k^2)z\bar z-(\bar a-k^2\bar b)z-(a-k^2b)\bar z+\lvert a\rvert^2-k^2\lvert b\rvert^2=0.
$$

This is $$(\ast)$$ with $$A=1-k^2$$, $$\beta=-(a-k^2b)$$, $$D=\lvert a\rvert^2-k^2\lvert b\rvert^2$$. A direct computation gives $$\lvert\beta\rvert^2-AD=k^2\lvert a-b\rvert^2>0$$. Theorem 1 therefore gives the conclusion: a line for $$k=1$$ ($$A=0$$), and for $$k\ne1$$ a circle with the stated centre and radius.
</div>

## Basic transformations

The following table lists plane transformations written as complex formulas.

| Transformation | Formula | Geometric meaning |
|---|---|---|
| Translation | $$z\mapsto z+b$$ | shift by the vector $$b$$ |
| Rotation | $$z\mapsto e^{i\alpha}z$$ | rotate about $$0$$ by the angle $$\alpha$$ |
| Dilation | $$z\mapsto\lambda z$$, $$\lambda>0$$ | scale about $$0$$ by the ratio $$\lambda$$ |
| Similarity | $$z\mapsto az+b$$, $$a\ne0$$ | rotate by $$\arg a$$, scale by $$\lvert a\rvert$$, then translate |
| Reflection in the real axis | $$z\mapsto\bar z$$ | mirror image in the real axis |
| Inversion | $$z\mapsto 1/\bar z$$ | the point on the ray of $$z$$ with $$\lvert w\rvert\lvert z\rvert=1$$ |

The rotation by $$\alpha$$ about the centre $$c$$ is $$z\mapsto e^{i\alpha}(z-c)+c$$. The map $$z\mapsto 1/z$$ is the composition of the inversion $$z\mapsto1/\bar z$$ and the reflection in the real axis, since $$1/z=\overline{1/\bar z}$$. Inversion fixes every point of the unit circle, swaps inside and outside, and exchanges $$0$$ with the "point at infinity" (a notion made precise in Chapter 01).

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Inversion maps generalised circles to generalised circles).** Let $$J(z)=1/\bar z$$ for $$z\ne0$$. The image under $$J$$ of a generalised circle (omitting the point $$0$$) is a generalised circle. Precisely:

- a circle through $$0$$ becomes a line not through $$0$$, and conversely;
- a circle not through $$0$$ becomes a circle not through $$0$$;
- a line through $$0$$ is mapped to itself.

Since $$1/z=\overline{J(z)}$$ and conjugation maps generalised circles to generalised circles, the conclusion also holds for $$z\mapsto1/z$$.
</div>

<div class="textbook-proof" markdown="1">
Put $$w=1/\bar z$$, so $$z=1/\bar w$$ and $$\bar z=1/w$$. Substituting into $$(\ast)$$:

$$
\frac{A}{w\bar w}+\frac{\bar\beta}{\bar w}+\frac{\beta}{w}+D=0.
$$

Multiplying by $$w\bar w>0$$ gives $$D\,w\bar w+\bar\beta w+\beta\bar w+A=0$$. This is an equation of the form $$(\ast)$$ with $$(A,\beta,D)$$ replaced by $$(D,\beta,A)$$, and the condition $$\lvert\beta\rvert^2>AD$$ is unchanged. Substituting $$z=0$$ in $$(\ast)$$ shows that the original curve passes through $$0$$ if and only if $$D=0$$. The coefficient of $$w\bar w$$ in the image is $$D$$, so the image is a line if and only if $$D=0$$; and the image passes through $$0$$ if and only if the new constant term $$A$$ is $$0$$, that is, the original curve is a line. This gives the three cases stated.
</div>

## The cross ratio

<div class="textbook-definition" markdown="1">
**Definition 1 (Cross ratio).** For four distinct complex numbers $$z_1,z_2,z_3,z_4$$,

$$
(z_1,z_2;z_3,z_4)=\frac{(z_1-z_3)(z_2-z_4)}{(z_1-z_4)(z_2-z_3)}.
$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Concyclicity criterion).** Four distinct points $$z_1,z_2,z_3,z_4$$ lie on one circle or on one line if and only if $$(z_1,z_2;z_3,z_4)\in\mathbb{R}$$.
</div>

<div class="textbook-proof" markdown="1">
**Idea of the proof.** The argument of the cross ratio is a difference of two directed angles; they are equal (mod $$\pi$$) exactly when the two points see the segment $$z_3z_4$$ under the same angle.

We have $$\arg(z_1,z_2;z_3,z_4)=\arg\dfrac{z_1-z_3}{z_1-z_4}-\arg\dfrac{z_2-z_3}{z_2-z_4}$$. The number $$\arg\dfrac{z_j-z_3}{z_j-z_4}$$ is the directed angle at the vertex $$z_j$$ from the ray $$z_jz_4$$ to the ray $$z_jz_3$$. The cross ratio is real if and only if its argument lies in $$\pi\mathbb{Z}$$, that is, these two directed angles are equal modulo $$\pi$$. By the inscribed angle theorem (in its directed-angle form modulo $$\pi$$) this happens exactly when $$z_1,z_2,z_3,z_4$$ lie on one circle or line.
</div>

The cross ratio will be the central invariant of the Möbius transformations in Chapter 09; here we use it only as a test.

## Worked examples

<div class="textbook-example" markdown="1">
**An Apollonius circle.** The set $$\lvert z-1\rvert=2\lvert z+1\rvert$$ has $$a=1$$, $$b=-1$$, $$k=2$$. Centre: $$\dfrac{1-4(-1)}{1-4}=-\dfrac53$$; radius: $$\dfrac{2\cdot2}{\lvert1-4\rvert}=\dfrac43$$. Check with coordinates: $$(x-1)^2+y^2=4[(x+1)^2+y^2]$$ gives $$3x^2+3y^2+10x+3=0$$, that is, $$(x+\tfrac53)^2+y^2=\tfrac{16}9$$.
</div>

<div class="textbook-example" markdown="1">
**The image of the line $$\operatorname{Re}z=1$$ under $$z\mapsto1/z$$.** The line $$z+\bar z=2$$ has $$A=0$$, $$\beta=1$$, $$D=-2$$. Its image under $$J$$ has $$(A',\beta',D')=(-2,1,0)$$, that is, $$-2w\bar w+w+\bar w=0$$, or $$\lvert w\rvert^2=\operatorname{Re}w$$, or $$\lvert w-\tfrac12\rvert=\tfrac12$$. This circle is symmetric in the real axis, so $$1/z$$ gives the same image. Check: $$z=1+it$$ gives $$1/z=\dfrac{1-it}{1+t^2}$$, and $$(\tfrac1{1+t^2}-\tfrac12)^2+\tfrac{t^2}{(1+t^2)^2}=\tfrac14$$.
</div>

<div class="textbook-example" markdown="1">
**Cross ratios.** For $$1,i,-1,-i$$: $$(1,i;-1,-i)=\dfrac{(1+1)(i+i)}{(1+i)(i+1)}=\dfrac{4i}{2i}=2\in\mathbb{R}$$, as expected because the four points lie on the unit circle. For $$1,2,3,4$$: $$\dfrac{(1-3)(2-4)}{(1-4)(2-3)}=\dfrac43\in\mathbb{R}$$, since the four points are collinear.
</div>

## Interactive

Drag the centre $$c$$ and change the radius $$r$$ of the circle $$\lvert z-c\rvert=r$$; its image under $$w=1/z$$ is always a circle, unless the circle passes through the origin, in which case the image is a line.

{% include interactive-frame.html
  title="The image of a circle under the inversion 1/z"
  description="Drag the centre c, change the radius r; compare the plotted points with the closed formula."
  path="interactives/chapter00/complex_plane.html?tab=geom&lang=en"
  height="640px"
%}

## Exercises

1. Show that $$\lvert z\rvert^2-2\operatorname{Re}z+4\operatorname{Im}z-4=0$$ is a circle and find its centre and radius.
2. Find the image of the circle $$\lvert z-1\rvert=1$$ under $$w=1/z$$.
3. Find the centre and radius of the set $$\lvert z\rvert=2\lvert z-3\rvert$$.
4. Prove that $$z_1,z_2,z_3$$ are the vertices of a (non-degenerate) equilateral triangle if and only if $$z_1^2+z_2^2+z_3^2=z_1z_2+z_2z_3+z_3z_1$$.
5. Use the cross ratio to prove that the four points $$0,1,i,1+i$$ lie on a circle.

<details markdown="1">
<summary>Answers and hints</summary>

1. With $$z=x+iy$$: $$x^2+y^2-2x+4y-4=0\iff(x-1)^2+(y+2)^2=9$$. This is the circle with centre $$1-2i$$ and radius $$3$$.
2. The circle $$\lvert z-1\rvert=1$$ has $$A=1$$, $$\beta=-1$$, $$D=0$$ (it passes through $$0$$). Its image under $$J$$ has $$(A',\beta',D')=(0,-1,1)$$: $$-w-\bar w+1=0$$, that is, $$\operatorname{Re}w=\tfrac12$$. This line is symmetric in the real axis, so the image under $$1/z$$ is also $$\operatorname{Re}w=\tfrac12$$. Check: $$z=2\mapsto\tfrac12$$ and $$z=1+i\mapsto\tfrac{1-i}{2}$$.
3. Apply Theorem 2 with $$a=0$$, $$b=3$$, $$k=2$$: centre $$\dfrac{0-4\cdot3}{1-4}=4$$, radius $$\dfrac{2\cdot3}{3}=2$$. That is, $$(x-4)^2+y^2=4$$.
4. Put $$u=z_2-z_1$$, $$v=z_3-z_1$$. The triangle is equilateral if and only if $$v=e^{\pm i\pi/3}u$$, that is, $$t=v/u$$ satisfies $$t^2-t+1=0$$ (the two roots of this equation are exactly $$e^{\pm i\pi/3}$$). Multiplying by $$u^2$$: $$v^2-uv+u^2=0$$. Expanding, $$(z_3-z_1)^2-(z_3-z_1)(z_2-z_1)+(z_2-z_1)^2=z_1^2+z_2^2+z_3^2-z_1z_2-z_2z_3-z_3z_1$$, so the given condition is equivalent to the triangle being equilateral.
5. $$(0,1;i,1+i)=\dfrac{(0-i)(1-1-i)}{(0-1-i)(1-i)}=\dfrac{(-i)(-i)}{-(1+i)(1-i)}=\dfrac{-1}{-2}=\dfrac12\in\mathbb{R}$$, so the four points are concyclic (they are the vertices of the unit square).

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Lines and circles share the equation $$A z\bar z+\bar\beta z+\beta\bar z+D=0$$ with $$A,D$$ real; a circle when $$A\ne0$$, a line when $$A=0$$.
- Inversion $$z\mapsto1/\bar z$$ swaps $$(A,\beta,D)\to(D,\beta,A)$$, so it maps generalised circles to generalised circles; so does $$z\mapsto 1/z$$.
- Four points are concyclic or collinear if and only if their cross ratio is real.

</div>

The next lesson reviews the real-analysis tools used throughout the course.
