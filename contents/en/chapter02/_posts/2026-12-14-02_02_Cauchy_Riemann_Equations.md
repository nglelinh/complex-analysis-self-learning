---
layout: post
title: "The Cauchy–Riemann Equations"
chapter: '02'
order: 2
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Complex differentiability gives two partial differential equations for the real and imaginary parts; with continuous partial derivatives they are also sufficient. Polar form, Wirtinger operators, and constrained holomorphic functions."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- derive the Cauchy–Riemann equations from the definition of the complex derivative;
- prove the sufficient condition: continuous partial derivatives satisfying Cauchy–Riemann give a holomorphic function;
- write the Cauchy–Riemann equations in polar form and with the operator $$\partial/\partial\bar z$$;
- use Cauchy–Riemann to prove that a holomorphic function with constant modulus, or constant real part, on a domain is constant.

</div>

The previous lesson showed that complex differentiability is stricter than real differentiability: $$\lvert z\rvert^2$$ is a polynomial in two variables but is complex differentiable at one point only. This lesson finds exactly the extra condition: two partial differential equations linking $$u=\operatorname{Re}f$$ and $$v=\operatorname{Im}f$$.

## Necessary condition

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Cauchy–Riemann, necessary condition).** Let $$f=u+iv$$ be complex differentiable at $$z_0=x_0+iy_0$$. Then the partial derivatives $$u_x,u_y,v_x,v_y$$ exist at $$(x_0,y_0)$$ and

$$
u_x=v_y,\qquad u_y=-v_x .
$$

Moreover $$f'(z_0)=u_x+iv_x=v_y-iu_y$$ (partial derivatives taken at $$(x_0,y_0)$$).
</div>

<div class="textbook-proof" markdown="1">
Let $$h=t\in\mathbb{R}$$ tend to $$0$$:

$$
f'(z_0)=\lim_{t\to0}\frac{u(x_0+t,y_0)-u(x_0,y_0)}{t}+i\,\frac{v(x_0+t,y_0)-v(x_0,y_0)}{t}=u_x+iv_x ,
$$

since the limit of a complex function exists if and only if the limits of its real and imaginary parts exist. Let $$h=it$$:

$$
f'(z_0)=\lim_{t\to0}\frac{u(x_0,y_0+t)-u(x_0,y_0)}{it}+i\,\frac{v(x_0,y_0+t)-v(x_0,y_0)}{it}=-iu_y+v_y .
$$

Comparing real and imaginary parts of the two expressions gives $$u_x=v_y$$ and $$v_x=-u_y$$.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** $$f(z)=z^2$$: $$u=x^2-y^2$$, $$v=2xy$$, $$u_x=2x=v_y$$, $$u_y=-2y=-v_x$$, and $$f'=u_x+iv_x=2x+2iy=2z$$. For $$f(z)=\bar z$$: $$u=x$$, $$v=-y$$, $$u_x=1\ne-1=v_y$$ at every point, in line with lesson 02-01.
</div>

## Sufficient condition

The Cauchy–Riemann equations at a single point are not enough for complex differentiability:

<div class="textbook-example" markdown="1">
**Example 2 (Cauchy–Riemann holds but $$f$$ is not differentiable).** $$f(z)=\sqrt{\lvert xy\rvert}$$, that is $$u=\sqrt{\lvert xy\rvert}$$, $$v=0$$. At $$0$$: $$u(t,0)=u(0,t)=0$$, so $$u_x=u_y=0=v_x=v_y$$ and Cauchy–Riemann holds. But along $$h=t(1+i)$$, $$t>0$$: $$\dfrac{f(h)-f(0)}{h}=\dfrac{t}{t(1+i)}=\dfrac{1-i}{2}$$, which differs from the value $$0$$ along the real direction. $$f$$ is not differentiable at $$0$$. Here $$u$$ is not differentiable as a function of two variables at $$0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Cauchy–Riemann, sufficient condition).** Let $$\Omega$$ be open and $$u,v:\Omega\to\mathbb{R}$$ have continuous first partial derivatives on $$\Omega$$ satisfying $$u_x=v_y$$, $$u_y=-v_x$$ at every point. Then $$f=u+iv$$ is holomorphic on $$\Omega$$ and $$f'=u_x+iv_x$$.
</div>

<div class="textbook-proof" markdown="1">
**Proof idea.** Continuous partial derivatives give real linear approximations of $$u$$ and $$v$$; Cauchy–Riemann makes that real linear map coincide with multiplication by a complex number.

Fix $$(x,y)\in\Omega$$ and small $$h=s+it$$. Write $$u(x+s,y+t)-u(x,y)=[u(x+s,y+t)-u(x,y+t)]+[u(x,y+t)-u(x,y)]$$ and apply the mean value theorem to each bracket:

$$
u(x+s,y+t)-u(x,y)=u_x(x+\theta_1s,y+t)\,s+u_y(x,y+\theta_2t)\,t
$$

with $$\theta_1,\theta_2\in(0,1)$$. Since $$u_x,u_y$$ are continuous, $$u(x+s,y+t)-u(x,y)=u_xs+u_yt+\varepsilon_1(h)\lvert h\rvert$$ with $$\varepsilon_1\to0$$ (partial derivatives at $$(x,y)$$, and $$\lvert s\rvert,\lvert t\rvert\le\lvert h\rvert$$). Likewise $$v(x+s,y+t)-v(x,y)=v_xs+v_yt+\varepsilon_2(h)\lvert h\rvert$$. Using $$v_y=u_x$$ and $$u_y=-v_x$$:

$$
f(z+h)-f(z)=(u_xs-v_xt)+i(v_xs+u_xt)+(\varepsilon_1+i\varepsilon_2)\lvert h\rvert=(u_x+iv_x)(s+it)+(\varepsilon_1+i\varepsilon_2)\lvert h\rvert .
$$

Divide by $$h$$: $$\dfrac{f(z+h)-f(z)}{h}-(u_x+iv_x)$$ has modulus at most $$\lvert\varepsilon_1\rvert+\lvert\varepsilon_2\rvert\to0$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** $$f(x+iy)=e^x(\cos y+i\sin y)$$: $$u=e^x\cos y$$, $$v=e^x\sin y$$. The partial derivatives are continuous on $$\mathbb{R}^2$$ and $$u_x=e^x\cos y=v_y$$, $$u_y=-e^x\sin y=-v_x$$. By Theorem 2, $$f$$ is entire and $$f'=u_x+iv_x=f$$. This is the exponential $$e^z$$ of Chapter 03.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (differentiable on a line).** $$f=x^2+iy^2$$: $$u_x=2x$$, $$v_y=2y$$, $$u_y=0=-v_x$$. Cauchy–Riemann holds if and only if $$y=x$$. By Theorems 1 and 2 (using the local form of the proof, since the partial derivatives are continuous), $$f$$ is complex differentiable exactly at the points of the line $$y=x$$, with $$f'=2x$$, but holomorphic nowhere because a line contains no disc.
</div>

## Polar form

<div class="textbook-theorem" markdown="1">
**Proposition 3 (Cauchy–Riemann in polar form).** On a domain not containing $$0$$, write $$z=re^{i\theta}$$ and $$f=u(r,\theta)+iv(r,\theta)$$ with $$u,v$$ having continuous partial derivatives. Then $$f$$ is holomorphic if and only if

$$
u_r=\frac1r\,v_\theta,\qquad v_r=-\frac1r\,u_\theta,
$$

and then $$f'(z)=e^{-i\theta}(u_r+iv_r)$$.
</div>

<div class="textbook-proof" markdown="1">
With $$x=r\cos\theta$$, $$y=r\sin\theta$$, the chain rule gives $$u_r=u_x\cos\theta+u_y\sin\theta$$, $$u_\theta=-u_xr\sin\theta+u_yr\cos\theta$$, and similarly for $$v$$. If Cauchy–Riemann holds: $$\frac1rv_\theta=-v_x\sin\theta+v_y\cos\theta=u_y\sin\theta+u_x\cos\theta=u_r$$, and $$-\frac1ru_\theta=u_x\sin\theta-u_y\cos\theta=v_y\sin\theta+v_x\cos\theta=v_r$$. Conversely, the two polar equations together with the invertible change-of-variable formulas (Jacobian determinant $$r\ne0$$) give back $$u_x=v_y$$, $$u_y=-v_x$$. Finally $$u_r+iv_r=(u_x+iv_x)\cos\theta+(u_y+iv_y)\sin\theta=(u_x+iv_x)(\cos\theta+i\sin\theta)$$ because $$u_y+iv_y=-v_x+iu_x=i(u_x+iv_x)$$; hence $$f'=u_x+iv_x=e^{-i\theta}(u_r+iv_r)$$.
</div>

<div class="textbook-example" markdown="1">
**Example 5.** $$f(z)=z^n=r^ne^{in\theta}$$: $$u=r^n\cos n\theta$$, $$v=r^n\sin n\theta$$; $$u_r=nr^{n-1}\cos n\theta=\frac1rv_\theta$$, $$v_r=nr^{n-1}\sin n\theta=-\frac1ru_\theta$$. And $$f'=e^{-i\theta}nr^{n-1}e^{in\theta}=nz^{n-1}$$.
</div>

## Wirtinger operators

Treat $$z=x+iy$$ and $$\bar z=x-iy$$ as two "independent variables", that is $$x=(z+\bar z)/2$$, $$y=(z-\bar z)/(2i)$$. The formal chain rule suggests the following definition.

<div class="textbook-definition" markdown="1">
**Definition 1 (Wirtinger operators).** For $$f$$ with partial derivatives in $$x$$, $$y$$:

$$
\frac{\partial f}{\partial z}=\frac12\Big(\frac{\partial f}{\partial x}-i\frac{\partial f}{\partial y}\Big),\qquad \frac{\partial f}{\partial\bar z}=\frac12\Big(\frac{\partial f}{\partial x}+i\frac{\partial f}{\partial y}\Big).
$$

</div>

<div class="textbook-theorem" markdown="1">
**Proposition 4.** For $$f=u+iv$$: $$\dfrac{\partial f}{\partial\bar z}=\dfrac12\big[(u_x-v_y)+i(v_x+u_y)\big]$$. Hence Cauchy–Riemann is equivalent to $$\dfrac{\partial f}{\partial\bar z}=0$$, and when $$f$$ is complex differentiable, $$f'=\dfrac{\partial f}{\partial z}$$.
</div>

<div class="textbook-proof" markdown="1">
$$f_x+if_y=(u_x+iv_x)+i(u_y+iv_y)=(u_x-v_y)+i(v_x+u_y)$$. When Cauchy–Riemann holds, $$\frac{\partial f}{\partial z}=\frac12(f_x-if_y)=\frac12\big[(u_x+v_y)+i(v_x-u_y)\big]=u_x+iv_x=f'$$.
</div>

These operators obey the sum and product rules like ordinary derivatives, and $$\partial z/\partial z=1$$, $$\partial z/\partial\bar z=0$$, $$\partial\bar z/\partial z=0$$, $$\partial\bar z/\partial\bar z=1$$. This gives a quick rule: an expression in $$x,y$$, rewritten in $$z,\bar z$$, is holomorphic when it "does not contain $$\bar z$$".

<div class="textbook-example" markdown="1">
**Example 6.** $$\dfrac{\partial}{\partial\bar z}(z\bar z)=z$$, which vanishes only at $$z=0$$, matching Example 2 of lesson 02-01. For $$\dfrac{\partial}{\partial\bar z}(x^2+iy^2)$$: write $$x^2+iy^2=\frac{(z+\bar z)^2}{4}-\frac{i(z-\bar z)^2}{4}$$, so the $$\bar z$$-derivative is $$\frac{z+\bar z}{2}+\frac{i(z-\bar z)}{2}=x-y$$, which vanishes exactly on the line $$y=x$$, as in Example 4.
</div>

## Consequences

<div class="textbook-theorem" markdown="1">
**Theorem 5 (Constrained holomorphic functions are constant).** Let $$f=u+iv$$ be holomorphic on a domain $$\Omega$$, with $$u,v$$ having continuous partial derivatives. If one of the following holds, then $$f$$ is constant:

1. $$u$$ is constant (or $$v$$ is constant);
2. $$\lvert f\rvert$$ is constant;
3. $$f$$ is real-valued.
</div>

<div class="textbook-proof" markdown="1">
(1) If $$u$$ is constant then $$u_x=u_y=0$$; by Cauchy–Riemann $$v_x=v_y=0$$, so $$f'=u_x+iv_x=0$$ and $$f$$ is constant by Theorem 5 of lesson 02-01. (3) is the case $$v\equiv0$$ of (1).

(2) Suppose $$u^2+v^2=c$$. If $$c=0$$ then $$f\equiv0$$. If $$c>0$$, differentiate in $$x$$ and $$y$$: $$uu_x+vv_x=0$$, $$uu_y+vv_y=0$$. Using Cauchy–Riemann to replace $$v_x=-u_y$$, $$v_y=u_x$$:

$$
uu_x-vu_y=0,\qquad vu_x+uu_y=0 .
$$

This is a linear system in $$(u_x,u_y)$$ with determinant $$u^2+v^2=c\ne0$$, so $$u_x=u_y=0$$. By (1), $$f$$ is constant.
</div>

The hypothesis of continuous partial derivatives in Theorem 5 in fact always holds for holomorphic functions: Chapter 05 proves that holomorphic functions are infinitely differentiable. From then on we will not need to state it.

## Interactive

The "Small square" tab shows the Jacobian matrix $$\begin{pmatrix}u_x&u_y\\ v_x&v_y\end{pmatrix}$$ at the dragged point $$z_0$$, computed by finite differences, together with the two quantities $$u_x-v_y$$ and $$u_y+v_x$$. For a holomorphic function both vanish everywhere.

{% include interactive-frame.html
  title="Checking the Cauchy–Riemann equations"
  description="Pick a function and drag z₀; the panel shows the Jacobian matrix and the differences u_x − v_y, u_y + v_x."
  path="interactives/chapter02/holomorphic.html?tab=square&lang=en"
  height="660px"
%}

## Exercises

1. Check Cauchy–Riemann for $$f(z)=z^3$$ and $$f(z)=1/z$$ ($$z\ne0$$), and find $$f'$$ from $$u_x+iv_x$$.
2. Find the points where $$f(x+iy)=x^3+i(1-y)^3$$ is complex differentiable. Is it holomorphic anywhere?
3. Find real constants $$a,b,c$$ such that $$f=x^2+axy+by^2+i(cx^2+2xy+y^2)$$ is entire, and write $$f$$ in terms of $$z$$.
4. Let $$f$$ be holomorphic on a domain $$\Omega$$ with $$\operatorname{Re}f=(\operatorname{Im}f)^2$$. Prove that $$f$$ is constant.
5. Compute $$\partial f/\partial\bar z$$ for $$f=\lvert z\rvert^4$$ and $$f=z^2\bar z$$. Which is complex differentiable, and where?

<details markdown="1">
<summary>Answers and hints</summary>

1. $$z^3$$: $$u=x^3-3xy^2$$, $$v=3x^2y-y^3$$; $$u_x=3x^2-3y^2=v_y$$, $$u_y=-6xy=-v_x$$; $$f'=3x^2-3y^2+6ixy=3z^2$$. $$1/z$$: $$u=\frac{x}{x^2+y^2}$$, $$v=\frac{-y}{x^2+y^2}$$; $$u_x=\frac{y^2-x^2}{(x^2+y^2)^2}=v_y$$, $$u_y=\frac{-2xy}{(x^2+y^2)^2}=-v_x$$; $$f'=u_x+iv_x=\frac{y^2-x^2+2ixy}{(x^2+y^2)^2}=-\frac{\bar z^2}{\lvert z\rvert^4}=-\frac1{z^2}$$.
2. $$u_x=3x^2$$, $$v_y=-3(1-y)^2$$; $$u_y=0=-v_x$$. We need $$3x^2=-3(1-y)^2$$, i.e. $$x=0$$, $$y=1$$. Complex differentiable only at $$z=i$$, holomorphic nowhere.
3. $$u_x=2x+ay$$, $$v_y=2x+2y$$, so $$a=2$$; $$u_y=ax+2by$$, $$-v_x=-2cx-2y$$, so $$a=-2c$$ and $$2b=-2$$, i.e. $$c=-1$$, $$b=-1$$. Then $$f=(x^2+2xy-y^2)+i(-x^2+2xy+y^2)=(1-i)(x+iy)^2=(1-i)z^2$$.
4. $$u=v^2$$. Cauchy–Riemann: $$u_x=2vv_x=v_y$$ and $$u_y=2vv_y=-v_x$$. Hence $$v_y=2v(-2vv_y)$$, i.e. $$v_y(1+4v^2)=0$$, so $$v_y=0$$ and then $$v_x=0$$. So $$v$$ is constant and $$f$$ is constant by Theorem 5.
5. $$\lvert z\rvert^4=z^2\bar z^2$$: $$\partial/\partial\bar z=2z^2\bar z$$, zero only at $$0$$. $$z^2\bar z$$: $$\partial/\partial\bar z=z^2$$, zero only at $$0$$. Both have continuous partial derivatives, so each is complex differentiable exactly at $$z=0$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Complex differentiability at a point implies Cauchy–Riemann $$u_x=v_y$$, $$u_y=-v_x$$ and $$f'=u_x+iv_x$$.
- Continuous partial derivatives plus Cauchy–Riemann imply holomorphy. Cauchy–Riemann at a single point is not enough.
- Polar form: $$u_r=v_\theta/r$$, $$v_r=-u_\theta/r$$. Wirtinger form: $$\partial f/\partial\bar z=0$$.
- A holomorphic function on a domain with constant real part, constant modulus or real values is constant.

</div>

The next lesson explains the geometric meaning: a holomorphic function with $$f'\ne0$$ preserves angles.
