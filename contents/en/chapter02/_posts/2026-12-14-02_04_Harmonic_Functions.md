---
layout: post
title: "Harmonic Functions and Harmonic Conjugates"
chapter: '02'
order: 4
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "The real and imaginary parts of a holomorphic function are harmonic; constructing a harmonic conjugate on a disc by integration; the counterexample log|z| on the punctured plane."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- prove that the real and imaginary parts of a holomorphic function (of class $$C^2$$) satisfy Laplace's equation;
- find a harmonic conjugate of a given harmonic function and write the corresponding holomorphic function in terms of $$z$$;
- prove that every harmonic function on a disc has a harmonic conjugate;
- explain why $$\ln\lvert z\rvert$$ has no harmonic conjugate on $$\mathbb{C}\setminus\{0\}$$.

</div>

Laplace's equation $$u_{xx}+u_{yy}=0$$ describes steady temperature in a flat plate, electrostatic potential in a charge-free region and the velocity potential of an ideal flow. This lesson shows that every holomorphic function produces two solutions of this equation and, conversely, that on a disc every solution is the real part of a holomorphic function. Chapter 11 uses this to solve the Dirichlet problem.

## Harmonic functions

<div class="textbook-definition" markdown="1">
**Definition 1 (Harmonic function).** A function $$u:\Omega\to\mathbb{R}$$ on an open set $$\Omega$$ is *harmonic* if $$u$$ has continuous second partial derivatives and

$$
\Delta u=u_{xx}+u_{yy}=0\quad\text{on }\Omega .
$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Real and imaginary parts are harmonic).** If $$f=u+iv$$ is holomorphic on $$\Omega$$ and $$u,v$$ have continuous second partial derivatives, then $$u$$ and $$v$$ are harmonic on $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
From $$u_x=v_y$$ and $$u_y=-v_x$$: $$u_{xx}=v_{yx}$$ and $$u_{yy}=-v_{xy}$$. Since the second partial derivatives are continuous, $$v_{xy}=v_{yx}$$ (Schwarz–Clairaut theorem), so $$u_{xx}+u_{yy}=0$$. Similarly $$v_{xx}=-u_{yx}$$ and $$v_{yy}=u_{xy}$$, so $$\Delta v=0$$.
</div>

The $$C^2$$ hypothesis will be dropped in Chapter 05: holomorphic functions are always infinitely differentiable, so the real and imaginary parts of every holomorphic function are harmonic.

<div class="textbook-definition" markdown="1">
**Definition 2 (Harmonic conjugate).** Let $$u$$ be harmonic on $$\Omega$$. A function $$v$$ harmonic on $$\Omega$$ is a *harmonic conjugate* of $$u$$ if $$u+iv$$ is holomorphic on $$\Omega$$, that is, $$u,v$$ satisfy Cauchy–Riemann.
</div>

Note the order: if $$v$$ is a harmonic conjugate of $$u$$, then a harmonic conjugate of $$v$$ is $$-u$$ (since $$v-iu=-i(u+iv)$$), not $$u$$.

<div class="textbook-theorem" markdown="1">
**Proposition 2 (Uniqueness up to a constant).** On a domain, two harmonic conjugates of the same function $$u$$ differ by a real constant.
</div>

<div class="textbook-proof" markdown="1">
If $$u+iv_1$$ and $$u+iv_2$$ are both holomorphic, their difference $$i(v_1-v_2)$$ is holomorphic with real part $$0$$; by Theorem 5 of lesson 02-02 it is constant.
</div>

## Constructing a harmonic conjugate on a disc

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Existence of a harmonic conjugate on a disc).** Let $$u$$ be harmonic on a disc $$D=D(z_0,R)$$, $$z_0=x_0+iy_0$$ ($$R=\infty$$ allowed). The function

$$
v(x,y)=\int_{y_0}^{y}u_x(x,t)\,dt-\int_{x_0}^{x}u_y(s,y_0)\,ds
$$

is a harmonic conjugate of $$u$$ on $$D$$. The result also holds on every open rectangle.
</div>

<div class="textbook-proof" markdown="1">
**Proof idea.** Go from $$(x_0,y_0)$$ horizontally to $$(x,y_0)$$ and then vertically to $$(x,y)$$, integrating "the derivatives that $$v$$ must have". This path stays in the disc: every point $$(s,y_0)$$ and $$(x,t)$$ on it is no farther from $$z_0$$ than $$(x,y)$$.

By this remark $$v$$ is defined on $$D$$. Differentiating in $$y$$ only affects the first integral: $$v_y(x,y)=u_x(x,y)$$. Differentiating in $$x$$: the first integral is differentiated under the integral sign (allowed since $$u_{xx}$$ is continuous on a compact segment), the second by the fundamental theorem of calculus:

$$
v_x(x,y)=\int_{y_0}^{y}u_{xx}(x,t)\,dt-u_y(x,y_0)=-\int_{y_0}^{y}u_{yy}(x,t)\,dt-u_y(x,y_0)=-u_y(x,y).
$$

So $$u_x=v_y$$ and $$u_y=-v_x$$, with continuous partial derivatives, and $$u+iv$$ is holomorphic by Theorem 2 of lesson 02-02; $$v$$ has continuous second partial derivatives because $$v_x=-u_y$$ and $$v_y=u_x$$.
</div>

On a general domain Theorem 3 can fail. Chapter 04 will show that it holds on every *simply connected* domain (one without holes), and the following counterexample shows that holes are the cause.

<div class="textbook-example" markdown="1">
**Example 1 ($$\ln\lvert z\rvert$$ has no conjugate on $$\mathbb{C}\setminus\{0\}$$).** $$u=\ln\lvert z\rvert=\tfrac12\ln(x^2+y^2)$$ has $$u_x=\dfrac{x}{x^2+y^2}$$, $$u_{xx}=\dfrac{y^2-x^2}{(x^2+y^2)^2}$$ and similarly $$u_{yy}=\dfrac{x^2-y^2}{(x^2+y^2)^2}$$, so $$u$$ is harmonic on $$\mathbb{C}\setminus\{0\}$$. Suppose it had a conjugate $$v$$. In polar coordinates $$u=\ln r$$, so $$u_r=1/r$$, and the polar Cauchy–Riemann equations (lesson 02-02) give $$v_\theta=ru_r=1$$. So on the unit circle, $$\varphi(\theta)=v(\cos\theta,\sin\theta)$$ has $$\varphi'(\theta)=1$$, i.e. $$\varphi(\theta)=\theta+c$$. But $$\varphi(2\pi)=\varphi(0)$$ since it is the same point, a contradiction. On every disc not containing $$0$$, or on the slit plane $$\mathbb{C}\setminus(-\infty,0]$$, a conjugate exists and is a branch of $$\arg z$$ (Chapter 03).
</div>

## Computing conjugates

<div class="textbook-example" markdown="1">
**Example 2.** $$u=x^3-3xy^2$$. $$u_{xx}=6x$$, $$u_{yy}=-6x$$, harmonic on $$\mathbb{C}$$. From $$v_y=u_x=3x^2-3y^2$$: $$v=3x^2y-y^3+\varphi(x)$$. From $$v_x=-u_y=6xy$$: $$6xy+\varphi'(x)=6xy$$, so $$\varphi$$ is constant. Hence $$v=3x^2y-y^3+c$$ and $$u+iv=z^3+ic$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $$u=e^x\cos y$$. $$u_{xx}=e^x\cos y=-u_{yy}$$. $$v_y=e^x\cos y$$ gives $$v=e^x\sin y+\varphi(x)$$; $$v_x=-u_y=e^x\sin y$$ gives $$\varphi'=0$$. So $$u+iv=e^x(\cos y+i\sin y)$$, the exponential of Example 3 in lesson 02-02.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (the formula of Theorem 3).** With $$u=x^2-y^2+2x$$ and $$z_0=0$$: $$u_x=2x+2$$, $$u_y=-2y$$. The formula gives $$v=\int_0^y(2x+2)\,dt-\int_0^x0\,ds=2xy+2y$$. So $$u+iv=z^2+2z$$.
</div>

## Physical meaning

<div class="textbook-statement" markdown="1">
**Complex potential.** If $$u$$ is a steady temperature (or an electrostatic potential) on a planar region, then $$u$$ is harmonic; heat flows along $$-\nabla u$$, perpendicular to the isotherms $$u=\text{const}$$. By Proposition 4 of lesson 02-03, the level curves of the harmonic conjugate $$v$$ are perpendicular to the isotherms, so they are exactly the *heat flow lines*. The holomorphic function $$F=u+iv$$ is called the *complex potential*; it holds both families of curves in one formula.
</div>

Examples: $$F(z)=z$$ is a uniform horizontal flow; $$F(z)=z^2$$ is flow around a right-angled corner, with streamlines $$2xy=\text{const}$$; $$F(z)=\ln\lvert z\rvert$$ (the real part of $$\operatorname{Log}z$$) is the potential of a point source at the origin. Chapters 10 and 11 develop these applications.

## Interactive

The "Level curves" tab draws the level curves of $$u$$ (blue) and of the conjugate $$v$$ (orange). Choose $$\operatorname{Log}z$$ (real part $$\ln\lvert z\rvert$$) to see that the level curves of $$v=\arg z$$ are rays, and that the ray $$\theta=\pi$$ is where $$v$$ jumps.

{% include interactive-frame.html
  title="Harmonic functions and harmonic conjugates"
  description="Level curves u = const (blue) and v = const (orange); they are perpendicular where f′ ≠ 0."
  path="interactives/chapter02/holomorphic.html?tab=levels&lang=en"
  height="660px"
%}

## Exercises

1. For which $$a$$ is $$u=ax^2+y^2$$ harmonic? Find a harmonic conjugate and the corresponding holomorphic function.
2. Prove that $$u=\sinh x\sin y$$ is harmonic and find a harmonic conjugate.
3. Prove that $$u=\dfrac{y}{x^2+y^2}$$ is harmonic on $$\mathbb{C}\setminus\{0\}$$ and find a harmonic conjugate. Does the conjugate exist on all of $$\mathbb{C}\setminus\{0\}$$?
4. Let $$u$$ be harmonic on a domain $$\Omega$$ with $$u^2$$ also harmonic. Prove that $$u$$ is constant.
5. Let $$v$$ be a harmonic conjugate of $$u$$. Prove that $$uv$$ and $$u^2-v^2$$ are harmonic.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\Delta u=2a+2=0$$ when $$a=-1$$. $$u=y^2-x^2$$; $$v_y=u_x=-2x$$ gives $$v=-2xy+\varphi(x)$$, and $$v_x=-u_y=-2y$$ gives $$\varphi$$ constant. $$u+iv=-(x^2-y^2+2ixy)=-z^2$$.
2. $$u_{xx}=\sinh x\sin y$$, $$u_{yy}=-\sinh x\sin y$$. $$v_y=\cosh x\sin y$$ gives $$v=-\cosh x\cos y+\varphi(x)$$, and $$v_x=-\sinh x\cos y+\varphi'=-u_y=-\sinh x\cos y$$, so $$\varphi$$ is constant. The holomorphic function is $$u+iv=-i\cosh z$$ (Chapter 03).
3. $$u=\operatorname{Re}(i/z)$$ since $$\dfrac{i}{z}=\dfrac{i\bar z}{\lvert z\rvert^2}=\dfrac{y+ix}{x^2+y^2}$$. A conjugate is $$v=\dfrac{x}{x^2+y^2}$$, defined on all of $$\mathbb{C}\setminus\{0\}$$: a domain with a hole does not always prevent it.
4. $$\Delta(u^2)=2u\Delta u+2\lvert\nabla u\rvert^2=2\lvert\nabla u\rvert^2$$. If this is $$0$$ then $$u_x=u_y=0$$ and $$u$$ is constant on the domain.
5. $$(u+iv)^2=(u^2-v^2)+2iuv$$ is holomorphic, so its real part $$u^2-v^2$$ and imaginary part $$2uv$$ are harmonic.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- The real and imaginary parts of a holomorphic function are harmonic: $$\Delta u=\Delta v=0$$.
- On a disc (or a rectangle), every harmonic function $$u$$ has a harmonic conjugate $$v$$, unique up to a constant, built by integrating $$u_x$$ and $$-u_y$$.
- On a domain with a hole there may be no conjugate: $$\ln\lvert z\rvert$$ on $$\mathbb{C}\setminus\{0\}$$ would need $$v=\arg z$$, which cannot be continuous.
- The complex potential $$u+iv$$ packs equipotentials and flow lines into one holomorphic function.

</div>

The next lesson studies the most important class of holomorphic functions: sums of power series.
