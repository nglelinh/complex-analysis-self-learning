---
layout: post
title: "Modern Applications"
chapter: '04'
order: 9
lang: en
categories:
- chapter04
lesson_type: optional
excerpt: "Complex contour integrals in aerodynamics: circulation, the Blasius formula and the Kutta–Joukowski theorem compute lift using only integrals of z^n over circles; winding numbers in algorithms that count and locate polynomial roots (the Delves–Lyness method)."
---

Chapter 04 provides two computational tools: $$\oint_{C(a,r)}(z-a)^n\,dz$$ is nonzero only for $$n=-1$$, and the winding number $$n(\gamma,a)$$ counts turns. This lesson shows both tools at work in computing the lift of a wing and in root-finding algorithms.

## Two applications

<div class="textbook-statement" markdown="1">
**Overview.**

1. **Aerodynamics:** for an ideal planar flow, the force on a body is given by a complex contour integral around the body (the Blasius formula). Only the coefficient of $$1/z$$ in the expansion of the complex velocity contributes, which yields the lift $$\rho V\Gamma$$ (the Kutta–Joukowski theorem).
2. **Root finding:** the number of roots of a polynomial $$p$$ inside a curve equals the winding number of the image curve $$p\circ\gamma$$ around $$0$$; the integrals $$\frac1{2\pi i}\oint z^k\frac{p'}{p}\,dz$$ give power sums of the roots, enough to recover the roots themselves.
</div>

## Circulation and lift

Consider a two-dimensional, incompressible, irrotational flow of a liquid (or of air at low speed) around a body. The velocity $$(u,v)$$ is the gradient of a velocity potential $$\varphi$$, and there is a stream function $$\psi$$ such that $$\varphi+i\psi=W(z)$$ is holomorphic, the *complex potential*. By Cauchy–Riemann, $$W'(z)=\varphi_x+i\psi_x=u-iv$$: the derivative of the complex potential is the *conjugate complex velocity*.

<div class="textbook-theorem" markdown="1">
**Proposition 1.** For a closed path $$\gamma$$ in the flow region,

$$
\oint_\gamma W'(z)\,dz=\Gamma+iQ,\qquad \Gamma=\oint_\gamma(u\,dx+v\,dy),\quad Q=\oint_\gamma(u\,dy-v\,dx).
$$

$$\Gamma$$ is the *circulation* around $$\gamma$$, $$Q$$ is the outward flux through $$\gamma$$.
</div>

<div class="textbook-proof" markdown="1">
$$(u-iv)(dx+i\,dy)=(u\,dx+v\,dy)+i(u\,dy-v\,dx)$$.
</div>

<div class="textbook-example" markdown="1">
**Example 1 (flow past a circular cylinder with circulation).** A cylinder of radius $$a$$, a far-field velocity $$V$$ in the $$x$$ direction, plus a vortex around the cylinder:

$$
W(z)=V\Big(z+\frac{a^2}{z}\Big)+\frac{i\Gamma}{2\pi}\log z,\qquad W'(z)=V\Big(1-\frac{a^2}{z^2}\Big)+\frac{i\Gamma}{2\pi z}.
$$

$$\log z$$ is multivalued, but $$W'$$ is single-valued and holomorphic outside the cylinder. By Theorem 2 of lesson 04-01, on every circle $$C(0,R)$$, $$R>a$$, only the term $$\frac{i\Gamma}{2\pi z}$$ contributes:

$$
\oint_{C(0,R)}W'(z)\,dz=\frac{i\Gamma}{2\pi}\cdot2\pi i=-\Gamma .
$$

So the counterclockwise circulation is $$-\Gamma$$: for $$\Gamma>0$$ the air circulates clockwise around the cylinder, moving faster above it and slower below. By the cycle form of Cauchy's theorem (lesson 04-06), every closed path winding once around the cylinder gives the same value.
</div>

The force on the body (per metre of length perpendicular to the plane) is given by the Blasius formula, derived from Bernoulli's law $$p+\tfrac12\rho\lvert W'\rvert^2=\text{const}$$ (we take the formula as given here):

<div class="textbook-statement" markdown="1">
**Blasius formula.** If $$\gamma$$ is a closed path winding once around the body and $$\rho$$ is the density of the fluid, the force $$F=(F_x,F_y)$$ satisfies

$$
F_x-iF_y=\frac{i\rho}{2}\oint_\gamma\big(W'(z)\big)^2\,dz .
$$

</div>

<div class="textbook-example" markdown="1">
**Example 2 (the Kutta–Joukowski theorem for a cylinder).** The square of the complex velocity in Example 1 is a finite sum of powers of $$z$$:

$$
\big(W'\big)^2=V^2\Big(1-\frac{a^2}{z^2}\Big)^2+\frac{i\Gamma V}{\pi}\cdot\frac1z\Big(1-\frac{a^2}{z^2}\Big)-\frac{\Gamma^2}{4\pi^2z^2}.
$$

Only the term $$\frac{i\Gamma V}{\pi z}$$ has exponent $$-1$$, so $$\oint(W')^2\,dz=2\pi i\cdot\frac{i\Gamma V}{\pi}=-2\Gamma V$$ and

$$
F_x-iF_y=\frac{i\rho}2(-2\Gamma V)=-i\rho V\Gamma,\qquad F_x=0,\quad F_y=\rho V\Gamma .
$$

The force points upward with magnitude $$\rho V\Gamma$$, and there is no drag. For air with $$\rho=1.225$$ kg/m³, $$V=50$$ m/s, $$\Gamma=100$$ m²/s, the lift is $$1.225\cdot50\cdot100=6125$$ N per metre, the weight of about $$624$$ kg. Numerical integration over $$C(0,2)$$ with $$a=1$$ gives exactly $$-10000$$ and $$-6125i$$.
</div>

The result $$F_y=\rho V\Gamma$$ holds for every body, not only the circular cylinder: far from the body, $$W'(z)=V+\frac{c_{-1}}{z}+\frac{c_{-2}}{z^2}+\cdots$$ (a Laurent expansion, Chapter 06), and the argument above only uses the coefficient $$c_{-1}=\frac{i\Gamma}{2\pi}$$ (with the sign convention of Example 1). For an aircraft wing, the circulation $$\Gamma$$ is chosen so that the flow leaves the trailing edge smoothly (the Kutta condition); Chapter 09 builds a wing with the Joukowski map and computes $$\Gamma$$ explicitly. The fact that ideal flow produces no drag (d'Alembert's paradox) also shows up in the computation above: $$F_x=0$$.

## Counting and finding roots with winding numbers

<div class="textbook-theorem" markdown="1">
**Proposition 2.** Let $$p$$ be a polynomial of degree $$n\ge1$$ with roots $$z_1,\dots,z_n$$ (counted with multiplicity), and $$\gamma$$ a closed path through none of them. Then for every integer $$k\ge0$$:

$$
\frac1{2\pi i}\oint_\gamma z^k\frac{p'(z)}{p(z)}\,dz=\sum_{j=1}^nn(\gamma,z_j)\,z_j^k .
$$

In particular for $$k=0$$ the left-hand side equals $$n(p\circ\gamma,0)$$, and if $$\gamma$$ is a simple curve with winding number $$1$$ around the points inside it, this is the number of roots inside $$\gamma$$.
</div>

<div class="textbook-proof" markdown="1">
From $$p(z)=c\prod_j(z-z_j)$$, take the logarithmic derivative: $$\dfrac{p'}{p}=\sum_j\dfrac1{z-z_j}$$. Write $$z^k=\big((z-z_j)+z_j\big)^k=z_j^k+(z-z_j)q_j(z)$$ with $$q_j$$ a polynomial. Then $$\dfrac{z^k}{z-z_j}=\dfrac{z_j^k}{z-z_j}+q_j(z)$$; the first term gives $$2\pi i\,n(\gamma,z_j)z_j^k$$, the second has a primitive and gives $$0$$. For $$k=0$$, substitute $$w=p(\gamma(t))$$: $$\oint_{p\circ\gamma}\frac{dw}{w}=\int\frac{p'(\gamma(t))\gamma'(t)}{p(\gamma(t))}dt$$.
</div>

Chapter 08 extends Proposition 2 to arbitrary holomorphic functions (the argument principle). For polynomials it already gives an algorithm: compute the integrals $$s_k=\frac1{2\pi i}\oint_\gamma z^k\frac{p'}{p}\,dz$$ numerically with the trapezoidal rule on a circle (very accurate for smooth periodic functions), read off $$s_0$$ to know how many roots lie inside, then use $$s_1,s_2,\dots$$ to reconstruct the roots. L. M. Delves and J. N. Lyness proposed this approach in 1967; it is still used to find roots of holomorphic functions in a given region when there is no good starting point for Newton's method.

<div class="textbook-example" markdown="1">
**Example 3.** $$p(z)=z^3-2z+2$$ has one real root $$\approx-1.76929$$ and two complex roots $$\approx0.88465\pm0.58974i$$ of modulus $$\approx1.06320$$. Numerically on the circles $$C(0,r)$$:

| $$r$$ | $$s_0$$ | $$s_1$$ | $$s_2$$ |
|---|---|---|---|
| $$1$$ | $$0$$ | $$0$$ | $$0$$ |
| $$1.5$$ | $$2$$ | $$1.76929$$ | $$0.86960$$ |
| $$2$$ | $$3$$ | $$0$$ | $$4$$ |

For $$r=1.5$$: there are $$2$$ roots inside, with sum $$s_1=1.76929$$ and product $$e_2=\frac{s_1^2-s_2}{2}=1.13040$$. Solving $$z^2-1.76929z+1.13040=0$$ gives exactly $$0.88465\pm0.58974i$$. For $$r=2$$: $$s_1=0$$ and $$s_2=4$$ match the coefficients of $$p$$ (the three roots sum to $$0$$, and the sum of their squares is $$0^2-2\cdot(-2)=4$$).
</div>

## Questions for reflection

1. In Example 2, if the vortex is removed ($$\Gamma=0$$), what is the force? Does that agree with intuition about a cylinder placed in the wind?
2. Why does the lift depend only on the coefficient of $$1/z$$ and not on the detailed shape of the body?
3. In Example 3, what happens to the numerical computation when $$r$$ is very close to $$1.0632$$?

<details markdown="1">
<summary>Hints</summary>

1. $$F=0$$: no lift and no drag. In reality a cylinder in the wind experiences drag due to viscosity and flow separation behind it, which the ideal model ignores. The lift really is $$0$$ when the flow is symmetric. When the cylinder spins, viscosity creates circulation and there is lift (the Magnus effect).
2. By the cycle form of Cauchy's theorem, the Blasius integral can be taken over a very large circle, where only the expansion of $$W'$$ far from the body matters. On it, by Theorem 2 of lesson 04-01, every power except $$z^{-1}$$ integrates to $$0$$.
3. The circle passes close to two roots, $$p'/p$$ is very large on a short arc, and the trapezoidal rule needs many points to be accurate; when $$r$$ equals the modulus of the roots, the integral is not defined. Practical algorithms choose circles far from the roots or subdivide the region.

</details>
