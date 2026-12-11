---
layout: post
title: "Polar Form, Euler's Formula and de Moivre"
chapter: '00'
order: 2
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Write complex numbers with modulus and argument, separate the multivalued argument from its principal value, and prove that multiplication is a rotation plus a scaling."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- write a complex number in polar form $$z=re^{i\theta}$$ and distinguish $$\arg z$$ (multivalued) from $$\operatorname{Arg} z\in(-\pi,\pi]$$;
- prove $$e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$$ and explain complex multiplication as a rotation combined with a scaling;
- state and prove de Moivre's formula and use it to express $$\cos n\theta$$, $$\sin n\theta$$ and to sum trigonometric series;
- recognise when $$\operatorname{Arg}(zw)\neq\operatorname{Arg} z+\operatorname{Arg} w$$.

</div>

## From multiplication to rotation

A complex number $$w=a+bi$$ acts on the plane by multiplication $$z\mapsto wz$$. For $$z=x+iy$$ we have $$wz=(ax-by)+i(bx+ay)$$, so in the coordinates $$(x,y)$$ this map has the matrix

$$
\begin{pmatrix}a&-b\\ b&a\end{pmatrix}=\sqrt{a^2+b^2}\begin{pmatrix}\cos\varphi&-\sin\varphi\\ \sin\varphi&\cos\varphi\end{pmatrix},\qquad \cos\varphi=\frac{a}{\sqrt{a^2+b^2}},\;\sin\varphi=\frac{b}{\sqrt{a^2+b^2}}.
$$

This is a rotation by $$\varphi$$ followed by a scaling by $$\sqrt{a^2+b^2}$$. Polar coordinates turn this into algebra: angles add, lengths multiply.

## Modulus, argument and polar form

<div class="textbook-definition" markdown="1">
**Definition 1 (Argument).** Let $$z\ne0$$. A real number $$\theta$$ is an *argument* of $$z$$ if $$z=\lvert z\rvert(\cos\theta+i\sin\theta)$$. The set of all arguments of $$z$$ is written $$\arg z$$; it is a coset $$\theta_0+2\pi\mathbb{Z}$$. The unique one in $$(-\pi,\pi]$$ is the *principal argument*, written $$\operatorname{Arg} z$$. The number $$0$$ has no argument.

For $$\theta\in\mathbb{R}$$ we put $$e^{i\theta}=\cos\theta+i\sin\theta$$. Every $$z\ne0$$ then has a *polar form* $$z=re^{i\theta}$$ with $$r=\lvert z\rvert$$ and $$\theta\in\arg z$$.
</div>

Here $$e^{i\theta}$$ is a shorthand notation; in Chapter 03 we define $$e^z$$ by a power series and prove that the two definitions agree, so nothing will conflict later. The principal argument in coordinates:

<div class="textbook-statement" markdown="1">
**Rule for computing $$\operatorname{Arg}$$.** For $$z=x+iy\ne0$$:

$$
\operatorname{Arg} z=\begin{cases}
\arctan(y/x), & x>0,\\
\arctan(y/x)+\pi, & x<0,\ y\ge0,\\
\arctan(y/x)-\pi, & x<0,\ y<0,\\
\pi/2, & x=0,\ y>0,\\
-\pi/2, & x=0,\ y<0.
\end{cases}
$$

Always sketch the point $$z$$ to see its quadrant: $$\arctan$$ only returns values in $$(-\pi/2,\pi/2)$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Properties of $$e^{i\theta}$$).** For all $$\alpha,\beta,\theta\in\mathbb{R}$$:

1. $$e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$$;
2. $$\lvert e^{i\theta}\rvert=1$$ and $$\overline{e^{i\theta}}=e^{-i\theta}=(e^{i\theta})^{-1}$$;
3. $$e^{i\theta}=1$$ if and only if $$\theta\in2\pi\mathbb{Z}$$; hence $$e^{i\alpha}=e^{i\beta}$$ if and only if $$\alpha-\beta\in2\pi\mathbb{Z}$$.
</div>

<div class="textbook-proof" markdown="1">
1. By the angle-addition formulas,

$$
(\cos\alpha+i\sin\alpha)(\cos\beta+i\sin\beta)=(\cos\alpha\cos\beta-\sin\alpha\sin\beta)+i(\sin\alpha\cos\beta+\cos\alpha\sin\beta)=\cos(\alpha+\beta)+i\sin(\alpha+\beta).
$$

2. $$\lvert e^{i\theta}\rvert^2=\cos^2\theta+\sin^2\theta=1$$, and $$\overline{e^{i\theta}}=\cos\theta-i\sin\theta=e^{-i\theta}$$; since $$\lvert e^{i\theta}\rvert=1$$ the inverse equals the conjugate.

3. $$e^{i\theta}=1$$ means $$\cos\theta=1$$ and $$\sin\theta=0$$, that is, $$\theta\in2\pi\mathbb{Z}$$. The second statement follows by applying this to $$e^{i(\alpha-\beta)}$$ with items 1 and 2.
</div>

So $$\theta\mapsto e^{i\theta}$$ is a homomorphism from the additive group $$(\mathbb{R},+)$$ onto the multiplicative group of the unit circle, with kernel $$2\pi\mathbb{Z}$$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Multiplication is rotation plus scaling).** If $$z=re^{i\theta}$$ and $$w=se^{i\varphi}$$ with $$r,s>0$$, then

$$
zw=rs\,e^{i(\theta+\varphi)},\qquad \frac{z}{w}=\frac{r}{s}\,e^{i(\theta-\varphi)},\qquad z^{-1}=\frac1r\,e^{-i\theta}.
$$

Hence $$\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$$ and, as sets, $$\arg(zw)=\arg z+\arg w$$, $$\arg(z/w)=\arg z-\arg w$$. The map $$z\mapsto wz$$ is the rotation about $$0$$ by $$\arg w$$ composed with the dilation about $$0$$ of ratio $$\lvert w\rvert$$.
</div>

<div class="textbook-proof" markdown="1">
The formulas follow directly from items 1 and 2 of Theorem 1: $$zw=rs\,e^{i\theta}e^{i\varphi}=rs\,e^{i(\theta+\varphi)}$$, and $$z/w=z\cdot w^{-1}$$ with $$w^{-1}=s^{-1}e^{-i\varphi}$$. Because $$rs>0$$, the angle $$\theta+\varphi$$ is an argument of $$zw$$. Any other argument of $$zw$$ differs from it by a multiple of $$2\pi$$, so $$\arg(zw)=\arg z+\arg w$$ with set addition of cosets. The geometric statement follows from the definition of multiplication by $$w$$ on the points $$re^{i\theta}$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Warning about the principal argument.** The identity $$\operatorname{Arg}(zw)=\operatorname{Arg} z+\operatorname{Arg} w$$ is in general *false*; it only holds up to an integer multiple of $$2\pi$$: $$\operatorname{Arg}(zw)=\operatorname{Arg} z+\operatorname{Arg} w+2\pi k$$ with $$k\in\{-1,0,1\}$$. For example $$z=w=e^{3\pi i/4}$$ has $$\operatorname{Arg} z+\operatorname{Arg} w=3\pi/2\notin(-\pi,\pi]$$, while $$zw=e^{3\pi i/2}=-i$$ has $$\operatorname{Arg}(zw)=-\pi/2$$, so $$k=-1$$. Likewise $$z=w=-1$$ gives $$\operatorname{Arg} z+\operatorname{Arg} w=2\pi$$ but $$\operatorname{Arg}(1)=0$$.
</div>

## de Moivre's formula

<div class="textbook-theorem" markdown="1">
**Theorem 3 (de Moivre).** For all $$\theta\in\mathbb{R}$$ and $$n\in\mathbb{Z}$$,

$$
(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta,\qquad\text{that is, }(e^{i\theta})^n=e^{in\theta}.
$$

Consequently, if $$z=re^{i\theta}$$ then $$z^n=r^ne^{in\theta}$$ for all $$n\in\mathbb{Z}$$.
</div>

<div class="textbook-proof" markdown="1">
For $$n\ge0$$ use induction: $$n=0$$ is clear; if it holds for $$n$$ then $$(e^{i\theta})^{n+1}=e^{in\theta}e^{i\theta}=e^{i(n+1)\theta}$$ by Theorem 1. For $$n<0$$: $$(e^{i\theta})^{n}=\big((e^{i\theta})^{-1}\big)^{-n}=(e^{-i\theta})^{-n}=e^{i(-n)(-\theta)}=e^{in\theta}$$ by the case $$-n>0$$ just proved.
</div>

## Worked examples

<div class="textbook-example" markdown="1">
**Converting to polar form.** For $$z=-\sqrt3+i$$: $$r=\sqrt{3+1}=2$$; the point is in the second quadrant ($$x<0$$, $$y>0$$), so $$\operatorname{Arg} z=\arctan(-1/\sqrt3)+\pi=-\pi/6+\pi=5\pi/6$$. Hence $$z=2e^{5\pi i/6}$$. For $$z=-1-i$$: $$r=\sqrt2$$ and the point is in the third quadrant, so $$\operatorname{Arg} z=\arctan(1)-\pi=-3\pi/4$$.
</div>

<div class="textbook-example" markdown="1">
**A large power.** Compute $$(1+i)^{10}$$. Since $$1+i=\sqrt2\,e^{i\pi/4}$$,

$$
(1+i)^{10}=(\sqrt2)^{10}e^{10\pi i/4}=32\,e^{5\pi i/2}=32\,e^{i\pi/2}=32i.
$$

Algebraic check: $$(1+i)^2=2i$$, so $$(1+i)^{10}=(2i)^5=32i^5=32i$$.
</div>

<div class="textbook-example" markdown="1">
**Expressing $$\cos3\theta$$.** Expand $$(\cos\theta+i\sin\theta)^3$$ with the binomial theorem:

$$
\cos3\theta+i\sin3\theta=\cos^3\theta+3i\cos^2\theta\sin\theta-3\cos\theta\sin^2\theta-i\sin^3\theta.
$$

Comparing real parts: $$\cos3\theta=\cos^3\theta-3\cos\theta\sin^2\theta=4\cos^3\theta-3\cos\theta$$ (using $$\sin^2\theta=1-\cos^2\theta$$). Comparing imaginary parts: $$\sin3\theta=3\cos^2\theta\sin\theta-\sin^3\theta$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Trigonometric sums).** If $$\theta\notin2\pi\mathbb{Z}$$ and $$n\ge1$$ then

$$
\sum_{k=1}^{n}e^{ik\theta}=e^{i(n+1)\theta/2}\,\frac{\sin(n\theta/2)}{\sin(\theta/2)}.
$$

Taking real and imaginary parts:

$$
\sum_{k=1}^{n}\cos k\theta=\frac{\sin(n\theta/2)\cos((n+1)\theta/2)}{\sin(\theta/2)},\qquad
\sum_{k=1}^{n}\sin k\theta=\frac{\sin(n\theta/2)\sin((n+1)\theta/2)}{\sin(\theta/2)}.
$$

</div>

<div class="textbook-proof" markdown="1">
Since $$q=e^{i\theta}\ne1$$, the geometric sum equals $$q\dfrac{q^n-1}{q-1}$$. Use $$e^{i\gamma}-1=e^{i\gamma/2}(e^{i\gamma/2}-e^{-i\gamma/2})=2i\,e^{i\gamma/2}\sin(\gamma/2)$$ for $$\gamma=n\theta$$ and $$\gamma=\theta$$:

$$
e^{i\theta}\frac{2i\,e^{in\theta/2}\sin(n\theta/2)}{2i\,e^{i\theta/2}\sin(\theta/2)}=e^{i(n+1)\theta/2}\frac{\sin(n\theta/2)}{\sin(\theta/2)}.
$$

The denominator $$\sin(\theta/2)\ne0$$ because $$\theta\notin2\pi\mathbb{Z}$$. The real and imaginary parts of the factor $$e^{i(n+1)\theta/2}$$ give the two other formulas.
</div>

## Interactive

Enter a complex number $$z$$, raise the exponent $$k$$ and watch the powers $$z,z^2,\dots,z^k$$: they lie on a spiral, and on the unit circle when $$\lvert z\rvert=1$$.

{% include interactive-frame.html
  title="Polar form and the powers of z"
  description="Drag the point z or type numbers; choose the exponent k with the slider."
  path="interactives/chapter00/complex_plane.html?tab=polar&lang=en"
  height="640px"
%}

## Exercises

1. Write $$1-\sqrt3\,i$$ in polar form.
2. Compute $$\dfrac{(1+i\sqrt3)^{12}}{(1-i)^{8}}$$.
3. Use de Moivre's formula to express $$\cos4\theta$$ and $$\sin4\theta$$ in terms of $$\cos\theta$$ and $$\sin\theta$$.
4. For $$z=w=e^{3\pi i/4}$$ find the integer $$k$$ with $$\operatorname{Arg}(zw)=\operatorname{Arg} z+\operatorname{Arg} w+2\pi k$$.
5. Check the formula for $$\sum_{k=1}^{n}\sin k\theta$$ in Theorem 4 for $$n=5$$, $$\theta=\pi/3$$ by evaluating both sides directly.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$r=\sqrt{1+3}=2$$; the point is in the fourth quadrant, $$\operatorname{Arg}=\arctan(-\sqrt3)=-\pi/3$$. So $$1-\sqrt3\,i=2e^{-i\pi/3}$$.
2. $$1+i\sqrt3=2e^{i\pi/3}$$, so $$(1+i\sqrt3)^{12}=2^{12}e^{4\pi i}=4096$$. Also $$1-i=\sqrt2e^{-i\pi/4}$$, so $$(1-i)^8=16e^{-2\pi i}=16$$. The quotient is $$4096/16=256$$.
3. Expand $$(c+is)^4=c^4+4ic^3s-6c^2s^2-4ics^3+s^4$$ with $$c=\cos\theta$$, $$s=\sin\theta$$. Real part: $$\cos4\theta=c^4-6c^2s^2+s^4=8c^4-8c^2+1$$. Imaginary part: $$\sin4\theta=4c^3s-4cs^3=\sin\theta\,(8c^3-4c)$$.
4. $$\operatorname{Arg} z=3\pi/4$$, so $$\operatorname{Arg} z+\operatorname{Arg} w=3\pi/2$$; $$zw=e^{3\pi i/2}=-i$$ has $$\operatorname{Arg}(zw)=-\pi/2=3\pi/2-2\pi$$. So $$k=-1$$.
5. Left side: $$\sin60^\circ+\sin120^\circ+\sin180^\circ+\sin240^\circ+\sin300^\circ=\tfrac{\sqrt3}2+\tfrac{\sqrt3}2+0-\tfrac{\sqrt3}2-\tfrac{\sqrt3}2=0$$. The right side contains the factor $$\sin((n+1)\theta/2)=\sin\pi=0$$, so it is also $$0$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$z=re^{i\theta}$$ with $$r=\lvert z\rvert$$; $$\arg z$$ is the set $$\theta_0+2\pi\mathbb{Z}$$, and $$\operatorname{Arg} z\in(-\pi,\pi]$$ is its principal value.
- $$e^{i\alpha}e^{i\beta}=e^{i(\alpha+\beta)}$$: multiplying complex numbers multiplies moduli and adds arguments, a rotation combined with a scaling.
- $$(e^{i\theta})^n=e^{in\theta}$$ (de Moivre); $$\operatorname{Arg}$$ does not add, only $$\arg$$ adds as sets.

</div>

The next lesson uses polar form to solve $$z^n=w$$ and to find $$n$$-th roots of complex numbers.
