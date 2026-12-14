---
layout: post
title: "The Complex Derivative"
chapter: '02'
order: 1
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Definition of the complex derivative and of holomorphic functions, the rules of differentiation and the chain rule; the counterexamples z̄ and |z|², the latter differentiable at a single point."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- compute complex derivatives from the definition and with the rules of differentiation;
- prove the chain rule and the formula for the derivative of an inverse function;
- prove that $$\bar z$$ is differentiable nowhere and that $$\lvert z\rvert^2$$ is differentiable only at $$0$$;
- prove that a function with zero derivative on a domain is constant.

</div>

The definition of the complex derivative copies the one-variable definition word for word: the limit of a difference quotient. The only change is that the increment $$h$$ may tend to $$0$$ from every direction in the plane. This small-sounding condition turns out to be very restrictive: later chapters prove that a function complex differentiable on an open set is infinitely differentiable and equals the sum of its Taylor series, which is completely false for real functions.

## Definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Complex derivative, holomorphic function).** Let $$\Omega\subset\mathbb{C}$$ be open, $$f:\Omega\to\mathbb{C}$$ and $$z_0\in\Omega$$. The function $$f$$ is *complex differentiable* at $$z_0$$ if the limit

$$
f'(z_0)=\lim_{h\to0}\frac{f(z_0+h)-f(z_0)}{h}\qquad(h\in\mathbb{C},\ h\ne0)
$$

exists. $$f$$ is *holomorphic* on $$\Omega$$ if it is complex differentiable at every point of $$\Omega$$; $$f$$ is holomorphic at $$z_0$$ if it is holomorphic on some disc around $$z_0$$. A function holomorphic on all of $$\mathbb{C}$$ is called *entire*.
</div>

Note that "holomorphic at $$z_0$$" requires differentiability on a whole neighbourhood, which is stronger than "differentiable at $$z_0$$". An example below shows that the two notions differ.

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Linear approximation).** $$f$$ is complex differentiable at $$z_0$$ with derivative $$a$$ if and only if

$$
f(z_0+h)=f(z_0)+ah+\varepsilon(h)h,\qquad \varepsilon(h)\to0\ \text{as}\ h\to0 .
$$

In particular, a function complex differentiable at $$z_0$$ is continuous at $$z_0$$.
</div>

<div class="textbook-proof" markdown="1">
Put $$\varepsilon(h)=\dfrac{f(z_0+h)-f(z_0)}{h}-a$$ for $$h\ne0$$ and $$\varepsilon(0)=0$$; both statements say $$\varepsilon(h)\to0$$. Then $$f(z_0+h)-f(z_0)=(a+\varepsilon(h))h\to0$$.
</div>

Proposition 1 says that near $$z_0$$, $$f$$ is approximated by the map $$h\mapsto ah$$: multiplication by a complex number, that is, *rotation by $$\arg a$$ and scaling by $$\lvert a\rvert$$*. This geometric meaning is the subject of lesson 02-03.

## Rules of differentiation

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Rules).** If $$f,g$$ are complex differentiable at $$z_0$$ then so are $$f\pm g$$, $$fg$$ and (when $$g(z_0)\ne0$$) $$f/g$$, with

$$
(fg)'=f'g+fg',\qquad \Big(\frac fg\Big)'=\frac{f'g-fg'}{g^2}.
$$

In particular $$(z^n)'=nz^{n-1}$$ for every $$n\in\mathbb{Z}$$ ($$z\ne0$$ when $$n<0$$); every polynomial is entire and a rational function $$P/Q$$ is holomorphic on $$\{Q\ne0\}$$.
</div>

<div class="textbook-proof" markdown="1">
The proofs are the same as in the real case, since they only use the algebra of difference quotients and continuity (Proposition 1). For the product:

$$
\frac{f(z_0+h)g(z_0+h)-f(z_0)g(z_0)}{h}=\frac{f(z_0+h)-f(z_0)}{h}\,g(z_0+h)+f(z_0)\,\frac{g(z_0+h)-g(z_0)}{h}\to f'(z_0)g(z_0)+f(z_0)g'(z_0).
$$

For the quotient, apply the product rule to $$f\cdot(1/g)$$ and compute $$(1/g)'$$: $$\dfrac{1}{h}\Big(\dfrac{1}{g(z_0+h)}-\dfrac{1}{g(z_0)}\Big)=-\dfrac{g(z_0+h)-g(z_0)}{h}\cdot\dfrac{1}{g(z_0+h)g(z_0)}\to-\dfrac{g'(z_0)}{g(z_0)^2}$$. The formula $$(z^n)'=nz^{n-1}$$ for $$n\ge1$$ follows by induction from the product rule and $$z'=1$$; for $$n<0$$ use the quotient rule.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Chain rule).** If $$g$$ is complex differentiable at $$z_0$$ and $$f$$ is complex differentiable at $$g(z_0)$$, then $$f\circ g$$ is complex differentiable at $$z_0$$ and $$(f\circ g)'(z_0)=f'(g(z_0))\,g'(z_0)$$.
</div>

<div class="textbook-proof" markdown="1">
**Proof idea.** Writing the difference quotient as a product of two difference quotients runs into trouble when $$g(z_0+h)=g(z_0)$$; the linear-approximation form avoids dividing by $$0$$.

Let $$w_0=g(z_0)$$. By Proposition 1, $$f(w_0+k)=f(w_0)+(f'(w_0)+\eta(k))k$$ with $$\eta(k)\to0$$, $$\eta(0)=0$$. Substitute $$k=g(z_0+h)-w_0$$, which tends to $$0$$ as $$h\to0$$:

$$
\frac{f(g(z_0+h))-f(g(z_0))}{h}=\big(f'(w_0)+\eta(k)\big)\,\frac{g(z_0+h)-g(z_0)}{h}\ \longrightarrow\ f'(w_0)\,g'(z_0),
$$

because $$\eta(k)\to0$$ (since $$k\to0$$ and $$\eta$$ is continuous at $$0$$).
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Derivative of an inverse function).** Let $$f$$ be holomorphic on an open set $$\Omega$$, let $$V$$ be open and $$g:V\to\Omega$$ continuous with $$f(g(w))=w$$ on $$V$$. If $$f'(g(w_0))\ne0$$ then $$g$$ is complex differentiable at $$w_0$$ and $$g'(w_0)=\dfrac{1}{f'(g(w_0))}$$.
</div>

<div class="textbook-proof" markdown="1">
Let $$z_0=g(w_0)$$, $$z=g(w)$$. Since $$f(g(w))=w$$, $$g$$ is injective, so $$z\ne z_0$$ when $$w\ne w_0$$. Since $$g$$ is continuous, $$z\to z_0$$ as $$w\to w_0$$. Hence

$$
\frac{g(w)-g(w_0)}{w-w_0}=\frac{z-z_0}{f(z)-f(z_0)}=\Big(\frac{f(z)-f(z_0)}{z-z_0}\Big)^{-1}\to\frac{1}{f'(z_0)} .
$$

</div>

Theorem 4 will give the derivatives of branches of the logarithm and of $$n$$-th roots in Chapter 03.

## Counterexamples

<div class="textbook-example" markdown="1">
**Example 1 ($$\bar z$$ is differentiable nowhere).** For $$f(z)=\bar z$$: $$\dfrac{f(z_0+h)-f(z_0)}{h}=\dfrac{\bar h}{h}$$. For $$h=t\in\mathbb{R}$$ the quotient is $$1$$, for $$h=it$$ it is $$-1$$. The limit exists at no $$z_0$$ (lesson 01-03, Example 2). The same holds for $$\operatorname{Re}z$$ (quotient $$\operatorname{Re}h/h$$ equal to $$1$$ or $$0$$) and for $$\operatorname{Im}z$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($$\lvert z\rvert^2$$ is differentiable only at $$0$$).** For $$f(z)=z\bar z$$:

$$
\frac{f(z_0+h)-f(z_0)}{h}=\frac{(z_0+h)(\bar z_0+\bar h)-z_0\bar z_0}{h}=\bar z_0+\bar h+z_0\frac{\bar h}{h}.
$$

As $$h\to0$$ the first two terms tend to $$\bar z_0$$, while $$z_0\bar h/h$$ has a limit if and only if $$z_0=0$$. So $$\lvert z\rvert^2$$ is complex differentiable exactly at $$z_0=0$$ (with derivative $$0$$) and is holomorphic nowhere, not even at $$0$$. Yet as a map $$\mathbb{R}^2\to\mathbb{R}$$, $$x^2+y^2$$ is a polynomial, infinitely differentiable. Complex differentiability asks for more than real differentiability; lessons 02-02 and 02-06 say exactly what more.
</div>

## Zero derivative

<div class="textbook-theorem" markdown="1">
**Theorem 5 (Zero derivative on a domain).** If $$f$$ is holomorphic on a domain $$\Omega$$ and $$f'\equiv0$$, then $$f$$ is constant.
</div>

<div class="textbook-proof" markdown="1">
Fix $$z\in\Omega$$. On a horizontal segment $$t\mapsto z+t$$ in $$\Omega$$, the function $$\varphi(t)=f(z+t)$$ has $$\varphi'(t)=f'(z+t)\cdot1=0$$ (chain rule with real $$t$$), so the real and imaginary parts of $$\varphi$$ are constant by the mean value theorem. On a vertical segment $$t\mapsto z+it$$, $$\psi'(t)=if'(z+it)=0$$, so it is constant too. By Theorem 6 of lesson 01-01, any two points of a domain can be joined by a polygonal path made of horizontal and vertical segments, so $$f$$ takes a single value.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 6.** If $$f,g$$ are holomorphic on a domain $$\Omega$$ and $$f'=g'$$, then $$f-g$$ is constant. The domain hypothesis is needed: on $$D(0,1)\cup D(3,1)$$, the function equal to $$0$$ on the first disc and $$1$$ on the second has zero derivative but is not constant.
</div>

## Worked examples

<div class="textbook-example" markdown="1">
**Example 3.** $$f(z)=\dfrac{2z+1}{z^2+1}$$ is holomorphic on $$\mathbb{C}\setminus\{\pm i\}$$ and

$$
f'(z)=\frac{2(z^2+1)-(2z+1)\cdot2z}{(z^2+1)^2}=\frac{-2z^2-2z+2}{(z^2+1)^2}.
$$

At $$z=1$$: $$f'(1)=\dfrac{-2}{4}=-\dfrac12$$, in agreement with the numerical quotient $$\dfrac{f(1+h)-f(1)}{h}$$ for $$h=10^{-6}e^{i\pi/3}$$ (any direction will do).
</div>

<div class="textbook-example" markdown="1">
**Example 4 (limits of the form $$0/0$$).** If $$f(z_0)=g(z_0)=0$$ and $$g'(z_0)\ne0$$ then $$\lim_{z\to z_0}\dfrac{f(z)}{g(z)}=\dfrac{f'(z_0)}{g'(z_0)}$$, because $$\dfrac{f(z)}{g(z)}=\dfrac{(f(z)-f(z_0))/(z-z_0)}{(g(z)-g(z_0))/(z-z_0)}$$. For instance $$\lim_{z\to i}\dfrac{z^{10}+1}{z^6+1}=\dfrac{10i^9}{6i^5}=\dfrac{10i}{6i}=\dfrac53$$.
</div>

## Interactive

The "Small square" tab draws a small square around $$z_0$$ and its image under $$f$$. For a holomorphic function the image is nearly a square rotated and scaled according to $$f'(z_0)$$; for $$\bar z$$ or $$\lvert z\rvert^2$$ it is not.

{% include interactive-frame.html
  title="The complex derivative and the image of a small square"
  description="Pick a function, drag z₀ and resize the square; compare the true image with the image under multiplication by f′(z₀)."
  path="interactives/chapter02/holomorphic.html?tab=square&lang=en"
  height="660px"
%}

## Exercises

1. Differentiate $$(z^3-2z)^5$$ and $$\dfrac{z}{(z-1)^2}$$.
2. Prove that $$f(z)=z\operatorname{Re}z$$ is complex differentiable only at $$z=0$$.
3. Prove that $$f(z)=\bar z^2$$ is complex differentiable only at $$z=0$$.
4. Compute $$\lim_{z\to e^{i\pi/4}}\dfrac{z^4+1}{z-e^{i\pi/4}}$$.
5. Let $$f$$ be holomorphic on a domain $$\Omega$$ and real-valued. Using the definition of the derivative along two directions, prove that $$f'\equiv0$$ and deduce that $$f$$ is constant.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$5(z^3-2z)^4(3z^2-2)$$. $$\Big(\dfrac{z}{(z-1)^2}\Big)'=\dfrac{(z-1)^2-2z(z-1)}{(z-1)^4}=\dfrac{-z-1}{(z-1)^3}$$.
2. $$\dfrac{f(z_0+h)-f(z_0)}{h}=\operatorname{Re}z_0+\operatorname{Re}h+z_0\dfrac{\operatorname{Re}h}{h}$$. The last term has a limit as $$h\to0$$ only if $$z_0=0$$ (it equals $$z_0$$ for real $$h$$ and $$0$$ for purely imaginary $$h$$).
3. $$\dfrac{(\bar z_0+\bar h)^2-\bar z_0^2}{h}=2\bar z_0\dfrac{\bar h}{h}+\dfrac{\bar h^2}{h}$$; the second term tends to $$0$$, the first has a limit only if $$z_0=0$$.
4. $$z_0=e^{i\pi/4}$$ is a root of $$z^4+1$$, so the limit is the derivative $$4z_0^3=4e^{3i\pi/4}=-2\sqrt2+2\sqrt2\,i$$.
5. At $$z_0$$, take $$h=t$$ real: $$f'(z_0)=\lim\frac{f(z_0+t)-f(z_0)}{t}\in\mathbb{R}$$. Take $$h=it$$: $$f'(z_0)=\lim\frac{f(z_0+it)-f(z_0)}{it}\in i\mathbb{R}$$. A number both real and purely imaginary is $$0$$. Apply Theorem 5.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$f'(z_0)=\lim_{h\to0}\frac{f(z_0+h)-f(z_0)}{h}$$ with complex $$h$$ tending to $$0$$ from every direction; holomorphic means complex differentiable on an open set.
- The sum, product, quotient, chain and inverse-function rules are exactly as in the real case; polynomials are entire.
- $$\bar z$$ and $$\operatorname{Re}z$$ are differentiable nowhere; $$\lvert z\rvert^2$$ is differentiable only at $$0$$ and holomorphic nowhere.
- On a domain, $$f'\equiv0$$ implies $$f$$ is constant.

</div>

The next lesson splits complex differentiability into two partial differential equations: the Cauchy–Riemann equations.
