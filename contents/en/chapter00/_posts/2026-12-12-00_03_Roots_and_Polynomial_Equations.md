---
layout: post
title: "n-th Roots and Polynomial Equations"
chapter: '00'
order: 3
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Find all n-th roots of a complex number, the roots of unity and their sums, solve quadratic equations with complex coefficients and factor z^n - 1."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- find all $$n$$ of the $$n$$-th roots of a non-zero complex number and draw them as the vertices of a regular $$n$$-gon;
- prove the properties of the roots of unity, including $$\sum\omega^k=0$$ and the factorisation $$z^n-1=\prod(z-\omega^k)$$;
- solve quadratic equations with complex coefficients and compute the square roots of $$u+iv$$ by an explicit formula;
- avoid the mistakes that come from treating the root symbol as a single-valued function.

</div>

## The $$n$$-th roots of a complex number

In $$\mathbb{R}$$ the number $$8$$ has exactly one real cube root, and $$-1$$ has no square root. In $$\mathbb{C}$$ every non-zero number has exactly $$n$$ $$n$$-th roots, and with polar form finding them is a computation with a clear geometric picture.

<div class="textbook-theorem" markdown="1">
**Theorem 1 ($$n$$-th roots).** Let $$w=\rho e^{i\varphi}\neq0$$ and let $$n\ge1$$ be an integer. The equation $$z^n=w$$ has exactly $$n$$ distinct solutions

$$
z_k=\rho^{1/n}\exp\!\Big(i\,\frac{\varphi+2\pi k}{n}\Big),\qquad k=0,1,\dots,n-1,
$$

where $$\rho^{1/n}>0$$ is the positive real $$n$$-th root. They are the vertices of a regular $$n$$-gon inscribed in the circle of radius $$\rho^{1/n}$$ centred at $$0$$.
</div>

<div class="textbook-proof" markdown="1">
**Idea of the proof.** Write the unknown in polar form and compare moduli and arguments on both sides.

**Proof.** If $$z=re^{i\theta}$$ with $$r>0$$ then $$z^n=r^ne^{in\theta}$$ (de Moivre). The equation $$z^n=w$$ is equivalent to $$r^ne^{in\theta}=\rho e^{i\varphi}$$, that is, $$r^n=\rho$$ and $$e^{i(n\theta-\varphi)}=1$$. By Theorem 1 of the previous lesson the second condition means $$n\theta-\varphi\in2\pi\mathbb{Z}$$, that is, $$\theta=(\varphi+2\pi k)/n$$ with $$k\in\mathbb{Z}$$. Two values $$k,k'$$ give the same point if and only if $$(k-k')/n\in\mathbb{Z}$$, so $$k=0,\dots,n-1$$ give exactly $$n$$ distinct points. The angles are equally spaced by $$2\pi/n$$ on one circle, so the points form a regular $$n$$-gon.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**The root symbol is not a single-valued function.** Writing $$\sqrt[n]{w}$$ can mean the *set* of roots, or the *principal branch* $$\rho^{1/n}e^{i\operatorname{Arg}(w)/n}$$ (with the cut along the negative real axis). For the principal branch the familiar rules can fail: $$\sqrt{zw}=\sqrt z\sqrt w$$ is false in general. Take $$z=w=-1$$: the principal branch gives $$\sqrt{zw}=\sqrt1=1$$ but $$\sqrt z\sqrt w=i\cdot i=-1$$. From now on we always say which branch we use.
</div>

## Roots of unity

<div class="textbook-definition" markdown="1">
**Definition 1 ($$n$$-th roots of unity).** Put $$\omega=e^{2\pi i/n}$$. The solution set of $$z^n=1$$ is $$\mu_n=\{1,\omega,\omega^2,\dots,\omega^{n-1}\}$$. The number $$\omega$$ is called a primitive $$n$$-th root of unity.
</div>

By Theorem 1 with $$w=1$$, $$\rho=1$$, $$\varphi=0$$, the solutions are $$e^{2\pi ik/n}=\omega^k$$. The product and the inverse of elements of $$\mu_n$$ stay in $$\mu_n$$, so $$\mu_n$$ is a multiplicative group of order $$n$$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Properties of the roots of unity).** Let $$n\ge2$$ and $$\omega=e^{2\pi i/n}$$.

1. For every $$j\in\mathbb{Z}$$: $$\displaystyle\sum_{k=0}^{n-1}\omega^{jk}=\begin{cases}n,& n\mid j,\\ 0,& n\nmid j.\end{cases}$$ In particular the sum of the $$n$$ $$n$$-th roots of unity is $$0$$.
2. $$z^n-1=\displaystyle\prod_{k=0}^{n-1}(z-\omega^k)$$ and $$1+z+\dots+z^{n-1}=\displaystyle\prod_{k=1}^{n-1}(z-\omega^k)$$.
3. $$\displaystyle\prod_{k=1}^{n-1}(1-\omega^k)=n$$ and $$\displaystyle\prod_{k=1}^{n-1}\sin\frac{k\pi}{n}=\frac{n}{2^{n-1}}$$.
</div>

<div class="textbook-proof" markdown="1">
1. If $$n\mid j$$ then $$\omega^{j}=1$$ and each term equals $$1$$. If $$n\nmid j$$ then $$q=\omega^j\ne1$$ and the geometric sum equals $$\dfrac{q^n-1}{q-1}=\dfrac{(\omega^n)^j-1}{q-1}=0$$.

2. $$z^n-1$$ is a monic polynomial of degree $$n$$ with $$n$$ distinct roots $$\omega^k$$. Each factor $$z-\omega^k$$ divides it (factor theorem), and since the factors are pairwise coprime their product divides it too; comparing degrees and leading coefficients gives equality. Dividing both sides by $$z-1$$ gives the second identity.

3. Put $$z=1$$ in the second identity of item 2 to get $$n=\prod_{k=1}^{n-1}(1-\omega^k)$$. Each factor has modulus $$\lvert1-e^{2\pi ik/n}\rvert=\lvert e^{i\pi k/n}\rvert\,\lvert e^{-i\pi k/n}-e^{i\pi k/n}\rvert=2\sin(k\pi/n)$$ (for $$0<k<n$$ we have $$\sin(k\pi/n)>0$$). Taking moduli gives $$2^{n-1}\prod\sin(k\pi/n)=n$$.
</div>

## Quadratic equations with complex coefficients

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Quadratic equation).** Let $$a,b,c\in\mathbb{C}$$, $$a\ne0$$, and let $$\delta\in\mathbb{C}$$ be *any* number with $$\delta^2=b^2-4ac$$. Then the solutions of $$az^2+bz+c=0$$ are

$$
z=\frac{-b\pm\delta}{2a}.
$$

There are two distinct solutions if $$b^2-4ac\ne0$$ and one double solution if $$b^2-4ac=0$$. Moreover, if $$w=u+iv$$ with $$v\ne0$$ then the two square roots of $$w$$ are

$$
\pm\left(\sqrt{\frac{\lvert w\rvert+u}{2}}+i\,\operatorname{sgn}(v)\sqrt{\frac{\lvert w\rvert-u}{2}}\right),
$$

where the roots on the right are non-negative real roots.
</div>

<div class="textbook-proof" markdown="1">
Complete the square: $$az^2+bz+c=a\big[(z+\tfrac{b}{2a})^2-\tfrac{b^2-4ac}{4a^2}\big]$$. The equation holds when $$(z+\tfrac{b}{2a})^2=\delta^2/(4a^2)$$, that is, $$z+\tfrac b{2a}=\pm\tfrac\delta{2a}$$ (a field has no zero divisors). For the explicit square root, put $$\alpha=\sqrt{(\lvert w\rvert+u)/2}$$, $$\beta=\sqrt{(\lvert w\rvert-u)/2}$$. Then $$\alpha^2-\beta^2=u$$ and $$(\alpha\beta)^2=(\lvert w\rvert^2-u^2)/4=v^2/4$$, so $$2\alpha\beta=\lvert v\rvert$$. Hence $$(\alpha+i\operatorname{sgn}(v)\beta)^2=\alpha^2-\beta^2+2i\operatorname{sgn}(v)\alpha\beta=u+iv$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**A counterexample for conjugate roots.** With *real* coefficients the non-real roots come in conjugate pairs. This fails when the coefficients are complex: $$z^2-(1+i)z+i=0$$ has the two roots $$1$$ and $$i$$ (sum $$1+i$$, product $$i$$), which are not conjugate to each other.
</div>

## Worked examples

<div class="textbook-example" markdown="1">
**Cube roots of $$8i$$.** $$8i=8e^{i\pi/2}$$, so $$z_k=2\exp\big(i(\pi/2+2\pi k)/3\big)$$:

$$
z_0=2e^{i\pi/6}=\sqrt3+i,\qquad z_1=2e^{5i\pi/6}=-\sqrt3+i,\qquad z_2=2e^{3i\pi/2}=-2i.
$$

Check: $$(-2i)^3=-8i^3=8i$$.
</div>

<div class="textbook-example" markdown="1">
**Fourth roots of $$-16$$.** $$-16=16e^{i\pi}$$, so $$z_k=2e^{i(\pi+2\pi k)/4}$$ for $$k=0,\dots,3$$, that is, $$\sqrt2(\pm1\pm i)$$. Check: $$(\sqrt2(1+i))^4=4(1+i)^4=4(2i)^2=-16$$.
</div>

<div class="textbook-example" markdown="1">
**A quadratic with complex coefficients.** Solve $$z^2-(3+i)z+(4+3i)=0$$. The discriminant is $$(3+i)^2-4(4+3i)=8+6i-16-12i=-8-6i$$ (using $$(3+i)^2=8+6i$$). A square root of $$-8-6i$$: $$\lvert w\rvert=10$$, $$u=-8$$, $$v=-6<0$$ give $$\alpha=\sqrt{(10-8)/2}=1$$, $$\beta=\sqrt{(10+8)/2}=3$$, so $$\delta=1-3i$$. Indeed $$(1-3i)^2=1-6i-9=-8-6i$$. The solutions are $$z=\dfrac{(3+i)\pm(1-3i)}{2}$$, that is, $$z=2-i$$ or $$z=1+2i$$. Check: the sum is $$3+i$$ and the product $$(2-i)(1+2i)=4+3i$$.
</div>

## Interactive

Choose the modulus $$\rho$$, the angle $$\varphi$$ of $$w$$ and the order $$n$$: the roots form a regular $$n$$-gon and their sum is always $$0$$.

{% include interactive-frame.html
  title="The n-th roots of a complex number"
  description="Change ρ, φ and n; watch the regular n-gon and the sum of the roots."
  path="interactives/chapter00/complex_plane.html?tab=roots&lang=en"
  height="640px"
%}

## Exercises

1. Find the six sixth roots of $$1$$ in algebraic form and compute their sum.
2. Solve $$z^4+4=0$$.
3. Solve $$z^2-(4-i)z+(5+i)=0$$.
4. Use $$1+\omega+\omega^2+\omega^3+\omega^4=0$$ with $$\omega=e^{2\pi i/5}$$ to prove $$\cos\dfrac{2\pi}{5}=\dfrac{\sqrt5-1}{4}$$.
5. Compute $$\displaystyle\prod_{k=1}^{4}\sin\frac{k\pi}{5}$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\omega=e^{i\pi/3}$$ gives $$1,\ \tfrac{1+i\sqrt3}{2},\ \tfrac{-1+i\sqrt3}{2},\ -1,\ \tfrac{-1-i\sqrt3}{2},\ \tfrac{1-i\sqrt3}{2}$$. Real parts: $$1+\tfrac12-\tfrac12-1-\tfrac12+\tfrac12=0$$; the imaginary parts cancel in pairs, so the sum is $$0$$ (as Theorem 2 says).
2. $$z^4=-4=4e^{i\pi}$$, so $$z_k=\sqrt2e^{i(\pi+2\pi k)/4}$$, that is, $$z=\pm1\pm i$$. Check $$(1+i)^4=(2i)^2=-4$$.
3. The discriminant is $$(4-i)^2-4(5+i)=15-8i-20-4i=-5-12i$$; for its square root, $$\lvert w\rvert=13$$, $$\alpha=\sqrt{(13-5)/2}=2$$, $$\beta=\sqrt{(13+5)/2}=3$$, $$v<0$$ so $$\delta=2-3i$$ (check $$(2-3i)^2=4-12i-9=-5-12i$$). The solutions are $$\dfrac{(4-i)\pm(2-3i)}{2}$$, that is, $$3-2i$$ and $$1+i$$.
4. Put $$c=\omega+\omega^4=2\cos72^\circ$$ and $$d=\omega^2+\omega^3=2\cos144^\circ$$. Then $$c+d=-1$$ and $$cd=\omega^3+\omega^4+\omega^6+\omega^7=\omega^3+\omega^4+\omega+\omega^2=-1$$. So $$c,d$$ are the roots of $$t^2+t-1=0$$, namely $$\frac{-1\pm\sqrt5}{2}$$; since $$c>0$$, $$c=\frac{\sqrt5-1}{2}$$ and $$\cos\frac{2\pi}{5}=c/2=\frac{\sqrt5-1}{4}$$.
5. By Theorem 2 item 3 with $$n=5$$: $$\prod_{k=1}^4\sin\frac{k\pi}{5}=\dfrac{5}{2^4}=\dfrac5{16}$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A number $$w=\rho e^{i\varphi}\ne0$$ has exactly $$n$$ $$n$$-th roots: $$\rho^{1/n}e^{i(\varphi+2\pi k)/n}$$, the vertices of a regular $$n$$-gon.
- The roots of unity form a group of order $$n$$; $$\sum_{k=0}^{n-1}\omega^{jk}=0$$ when $$n\nmid j$$, and $$z^n-1=\prod(z-\omega^k)$$.
- Quadratic equations with complex coefficients are solved by the usual formula, with $$\delta$$ any square root of the discriminant; the root symbol is not a single-valued function.

</div>

The next lesson studies the geometry of the complex plane: lines, circles and transformations.
