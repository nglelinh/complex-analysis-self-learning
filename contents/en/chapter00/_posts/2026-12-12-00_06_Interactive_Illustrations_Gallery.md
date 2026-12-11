---
layout: post
title: "Interactive Illustrations Gallery"
chapter: '00'
order: 6
lang: en
categories:
- chapter00
lesson_type: optional
excerpt: "The four interactives of Chapter 00: arithmetic, polar form and powers, n-th roots, inversion 1/z; each comes with exploration questions and answers."
---

Chapter 00 uses only algebra and plane geometry, so every result can be *seen*: addition is vector addition, multiplication is a rotation plus a scaling, $$n$$-th roots form a regular polygon, and inversion bends circles into circles. This gallery gathers the four interactives of the chapter in one place, each with exploration questions so you can test a claim by experiment before proving it.

## Four phenomena to observe

<div class="textbook-statement" markdown="1">
**Key points.** Four things to *see* with your own eyes after playing with the interactives below:

1. The sum $$z_1+z_2$$ is the diagonal of the parallelogram built on the two arrows; the product $$z_1z_2$$ multiplies moduli and adds arguments.
2. The powers $$z,z^2,z^3,\dots$$ lie on a spiral: inward if $$\lvert z\rvert<1$$, outward if $$\lvert z\rvert>1$$, and around the circle if $$\lvert z\rvert=1$$.
3. The $$n$$-th roots of $$w$$ are the vertices of a regular $$n$$-gon, and their sum is $$0$$.
4. Under $$w=1/z$$ a circle not through $$0$$ becomes a circle; a circle through $$0$$ becomes a line.
</div>

## Interactive 1: arithmetic in the complex plane

{% include interactive-frame.html
  title="Arithmetic in the complex plane"
  description="Drag z₁, z₂ or type numbers; choose add, subtract, multiply or divide."
  path="interactives/chapter00/complex_plane.html?tab=arith&lang=en"
  height="640px"
%}

**Exploration questions.**

1. Set $$z_1=3+2i$$ and $$z_2=i$$ and choose multiplication. By how many degrees does the arrow $$z_1$$ turn, and what is the result?
2. For $$z_1=3+2i$$, $$z_2=1-i$$, what does division give? Compare the angle of the quotient with the difference of the two angles.
3. If $$\lvert z_2\rvert=1$$, how does the modulus of $$z_1z_2$$ compare with $$\lvert z_1\rvert$$?

<details markdown="1">
<summary>Hints</summary>

1. Multiplication by $$i$$ rotates by $$90^\circ$$ counter-clockwise: $$(3+2i)i=-2+3i$$.
2. $$\dfrac{3+2i}{1-i}=\dfrac{(3+2i)(1+i)}{2}=\dfrac{1+5i}{2}=0.5+2.5i$$. The angle of the quotient equals the angle of $$z_1$$ minus the angle of $$z_2$$ (about $$33.69^\circ-(-45^\circ)=78.69^\circ$$).
3. It is unchanged: $$\lvert z_1z_2\rvert=\lvert z_1\rvert\lvert z_2\rvert=\lvert z_1\rvert$$, and the multiplication is a pure rotation.

</details>

## Interactive 2: polar form and powers

{% include interactive-frame.html
  title="Polar form and the powers of z"
  description="Drag the point z or type numbers; choose the exponent k with the slider."
  path="interactives/chapter00/complex_plane.html?tab=polar&lang=en"
  height="640px"
%}

**Exploration questions.**

1. For $$z=1+i$$ and $$k=8$$, where do the powers go and what is $$z^8$$?
2. What about $$z=0.5+0.5i$$ and $$k=8$$?
3. For $$z=0.8+0.6i$$ ($$\lvert z\rvert=1$$), do the powers ever return exactly to the point $$1$$?

<details markdown="1">
<summary>Hints</summary>

1. $$\lvert z\rvert=\sqrt2>1$$, so the spiral opens outward; $$(1+i)^8=(2i)^4=16$$.
2. $$\lvert z\rvert=\tfrac1{\sqrt2}<1$$, so the spiral closes inward, $$\lvert z^8\rvert=\tfrac1{16}$$.
3. The powers stay on the unit circle but never return to $$1$$: $$z$$ is a root of $$5z^2-8z+5=0$$, a non-monic polynomial that is irreducible over $$\mathbb{Q}$$, while every root of unity is a root of a monic integer polynomial. So $$z$$ is not a root of unity even though $$\lvert z\rvert=1$$. This illustrates that the angle $$\arctan(3/4)$$ is not a rational multiple of $$\pi$$.

</details>

## Interactive 3: $$n$$-th roots

{% include interactive-frame.html
  title="The n-th roots of a complex number"
  description="Change ρ, φ and n; watch the regular n-gon and the sum of the roots."
  path="interactives/chapter00/complex_plane.html?tab=roots&lang=en"
  height="640px"
%}

**Exploration questions.**

1. Set $$\rho=64$$, $$\varphi=0$$, $$n=6$$. What is the radius of the hexagon?
2. Set $$\rho=8$$, $$\varphi=90^\circ$$, $$n=3$$. Read off the three roots and compare with Lesson 3.
3. Drag $$\varphi$$ from $$-180^\circ$$ to $$180^\circ$$ (the point $$w$$ makes a full turn and returns to where it started). Does the set of roots change, and where has the root $$z_0$$ (the gold one) gone?

<details markdown="1">
<summary>Hints</summary>

1. $$64^{1/6}=2$$, so the regular hexagon is inscribed in the circle of radius $$2$$.
2. $$\sqrt3+i$$, $$-\sqrt3+i$$ and $$-2i$$, exactly as in the example of the cube roots of $$8i$$.
3. The set of roots is unchanged, but each root moves to the position of the next one: $$z_k$$ arrives where $$z_{k+1}$$ was (add the angle $$2\pi/n$$), so $$z_0$$ stands where $$z_1$$ used to be. This observation is the starting point of branches and Riemann surfaces in Chapters 03 and 12.

</details>

## Interactive 4: inversion $$1/z$$

{% include interactive-frame.html
  title="The image of a circle under the inversion 1/z"
  description="Drag the centre c, change the radius r; compare the plotted points with the closed formula."
  path="interactives/chapter00/complex_plane.html?tab=geom&lang=en"
  height="640px"
%}

**Exploration questions.**

1. Set the centre $$c=2+i$$ and $$r=1.2$$. Read off the centre and radius of the image.
2. Set $$c=1$$, $$r=1$$ (a circle through $$0$$). What is the image?
3. Set $$c=0$$. What is the image of the circle of radius $$r$$?

<details markdown="1">
<summary>Hints</summary>

1. The image is the circle with centre $$\dfrac{\bar c}{\lvert c\rvert^2-r^2}=\dfrac{2-i}{3.56}\approx0.562-0.281i$$ and radius $$\dfrac{r}{\lvert\lvert c\rvert^2-r^2\rvert}=\dfrac{1.2}{3.56}\approx0.337$$.
2. The image is the line $$\operatorname{Re}w=\tfrac12$$ (a circle through the origin becomes a line).
3. The image is the circle centred at $$0$$ with radius $$1/r$$: inversion swaps the concentric circles inside and outside the unit circle.

</details>

## Questions to think about

1. Which interactive shows most clearly that $$\operatorname{Arg}$$ does not add while $$\arg$$ adds as sets?
2. Why can the fact that the $$n$$-th roots sum to $$0$$ be "seen" from the symmetry of the regular polygon?
3. What does inversion suggest about how to picture the function $$1/z$$ in Chapter 01 (the Riemann sphere)?

## Links to the main lessons

- [00.01 The Field of Complex Numbers]({{ site.baseurl }}/contents/en/chapter00/00_01_Complex_Number_Field/)
- [00.02 Polar Form, Euler's Formula and de Moivre]({{ site.baseurl }}/contents/en/chapter00/00_02_Polar_Form_Euler_de_Moivre/)
- [00.03 n-th Roots and Polynomial Equations]({{ site.baseurl }}/contents/en/chapter00/00_03_Roots_and_Polynomial_Equations/)
- [00.04 Geometry of the Complex Plane]({{ site.baseurl }}/contents/en/chapter00/00_04_Geometry_of_the_Complex_Plane/)
