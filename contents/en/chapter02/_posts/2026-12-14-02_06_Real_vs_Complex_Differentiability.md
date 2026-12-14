---
layout: post
title: "Real and Complex Differentiability"
chapter: '02'
order: 6
lang: en
categories:
- chapter02
lesson_type: required
excerpt: "Complex differentiability is real differentiability plus the condition that the derivative is multiplication by a complex number; an angle-preserving map with nonzero Jacobian satisfies Cauchy–Riemann."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- write every $$\mathbb{R}$$-linear map $$\mathbb{C}\to\mathbb{C}$$ in the form $$\alpha h+\beta\bar h$$ and recognise when it is $$\mathbb{C}$$-linear;
- prove that $$f$$ is complex differentiable at $$z_0$$ if and only if $$f$$ is real differentiable at $$z_0$$ and $$\partial f/\partial\bar z=0$$ there;
- prove that a real differentiable map with nonzero Jacobian that preserves oriented angles at $$z_0$$ is complex differentiable at $$z_0$$;
- compute the axis ratio of the ellipse that is the image of a small circle.

</div>

Lesson 02-02 showed that the Cauchy–Riemann equations alone are not enough (Example 2 there), while Cauchy–Riemann plus continuous partial derivatives is. This lesson puts everything into the precise framework of real analysis in two variables: complex differentiability is real differentiability with a derivative from a special class of linear maps.

## $$\mathbb{R}$$-linear maps of $$\mathbb{C}$$

<div class="textbook-theorem" markdown="1">
**Proposition 1 (The form $$\alpha h+\beta\bar h$$).** Every $$\mathbb{R}$$-linear map $$L:\mathbb{C}\to\mathbb{C}$$ can be written uniquely as

$$
L(h)=\alpha h+\beta\bar h,\qquad \alpha=\frac{L(1)-iL(i)}{2},\quad \beta=\frac{L(1)+iL(i)}{2}.
$$

$$L$$ is $$\mathbb{C}$$-linear (that is, $$L(h)=\alpha h$$) if and only if $$\beta=0$$, if and only if $$L(i)=iL(1)$$. The matrix of $$L$$ in the basis $$1,i$$ has determinant $$\lvert\alpha\rvert^2-\lvert\beta\rvert^2$$.
</div>

<div class="textbook-proof" markdown="1">
For $$h=s+it$$: $$L(h)=sL(1)+tL(i)$$. Substituting $$s=(h+\bar h)/2$$, $$t=(h-\bar h)/(2i)$$ gives $$L(h)=\alpha h+\beta\bar h$$ with $$\alpha,\beta$$ as stated. Uniqueness: if $$\alpha h+\beta\bar h=0$$ for all $$h$$, then $$h=1$$ gives $$\alpha+\beta=0$$ and $$h=i$$ gives $$\alpha-\beta=0$$. $$\beta=0$$ is equivalent to $$L(1)=-iL(i)$$, i.e. $$L(i)=iL(1)$$. Finally, writing $$\alpha=a+ib$$, $$\beta=c+id$$, the matrix of $$h\mapsto\alpha h$$ is $$\begin{pmatrix}a&-b\\ b&a\end{pmatrix}$$ and that of $$h\mapsto\beta\bar h$$ is $$\begin{pmatrix}c&d\\ d&-c\end{pmatrix}$$; the determinant of the sum is $$(a+c)(a-c)-(d-b)(b+d)=a^2+b^2-c^2-d^2$$.
</div>

So in the four-dimensional space of real $$2\times2$$ matrices, the $$\mathbb{C}$$-linear maps form the two-dimensional subspace $$\left\{\begin{pmatrix}a&-b\\ b&a\end{pmatrix}\right\}$$: rotations combined with uniform scaling.

## Real versus complex differentiability

<div class="textbook-definition" markdown="1">
**Definition 1 (Real differentiability).** $$f:\Omega\to\mathbb{C}$$ is *real differentiable* at $$z_0\in\Omega$$ if there is an $$\mathbb{R}$$-linear map $$L$$ such that

$$
f(z_0+h)=f(z_0)+L(h)+o(\lvert h\rvert)\qquad(h\to0).
$$

Then $$L=Df(z_0)$$ has Jacobian matrix $$\begin{pmatrix}u_x&u_y\\ v_x&v_y\end{pmatrix}$$, and by Proposition 1, $$L(h)=\alpha h+\beta\bar h$$ with $$\alpha=\dfrac{\partial f}{\partial z}(z_0)$$, $$\beta=\dfrac{\partial f}{\partial\bar z}(z_0)$$ (the Wirtinger operators of lesson 02-02).
</div>

Indeed $$L(1)=f_x$$ and $$L(i)=f_y$$, so $$\alpha=\tfrac12(f_x-if_y)$$ and $$\beta=\tfrac12(f_x+if_y)$$, exactly the definitions of $$\partial f/\partial z$$ and $$\partial f/\partial\bar z$$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Characterisation of complex differentiability).** $$f$$ is complex differentiable at $$z_0$$ if and only if $$f$$ is real differentiable at $$z_0$$ and $$\dfrac{\partial f}{\partial\bar z}(z_0)=0$$, i.e. $$u,v$$ satisfy Cauchy–Riemann at $$z_0$$. Then $$f'(z_0)=\dfrac{\partial f}{\partial z}(z_0)$$.
</div>

<div class="textbook-proof" markdown="1">
($$\Rightarrow$$) By Proposition 1 of lesson 02-01, $$f(z_0+h)=f(z_0)+f'(z_0)h+o(\lvert h\rvert)$$. The map $$h\mapsto f'(z_0)h$$ is $$\mathbb{R}$$-linear, so $$f$$ is real differentiable with $$\alpha=f'(z_0)$$, $$\beta=0$$.

($$\Leftarrow$$) If $$\beta=0$$ then $$f(z_0+h)-f(z_0)=\alpha h+o(\lvert h\rvert)$$; dividing by $$h$$ gives $$\dfrac{f(z_0+h)-f(z_0)}{h}=\alpha+\dfrac{o(\lvert h\rvert)}{h}\to\alpha$$.
</div>

Theorem 2 explains Example 2 of lesson 02-02: that function has partial derivatives satisfying Cauchy–Riemann at $$0$$ but is not real differentiable at $$0$$. And Theorem 2 of lesson 02-02 holds because continuous partial derivatives imply real differentiability.

<div class="textbook-example" markdown="1">
**Example 1.** $$f(z)=\lvert z\rvert^2z=z^2\bar z$$ is real differentiable everywhere (a polynomial in $$x,y$$). $$\dfrac{\partial f}{\partial\bar z}=z^2$$ vanishes only at $$z=0$$. So $$f$$ is complex differentiable at exactly one point and holomorphic nowhere, with $$f'(0)=\dfrac{\partial f}{\partial z}(0)=2z\bar z\big\rvert_{0}=0$$.
</div>

## Geometry of $$\alpha h+\beta\bar h$$

The image of the circle $$\lvert h\rvert=\varepsilon$$ under $$L(h)=\alpha h+\beta\bar h$$ is an ellipse. Writing $$h=\varepsilon e^{i\theta}$$, $$\alpha=\lvert\alpha\rvert e^{ia}$$, $$\beta=\lvert\beta\rvert e^{ib}$$:

$$
\lvert L(h)\rvert=\varepsilon\left\lvert\lvert\alpha\rvert+\lvert\beta\rvert e^{i(b-a-2\theta)}\right\rvert,
$$

which lies between $$\varepsilon(\lvert\alpha\rvert-\lvert\beta\rvert)$$ and $$\varepsilon(\lvert\alpha\rvert+\lvert\beta\rvert)$$ and attains both values.

<div class="textbook-statement" markdown="1">
**Small circles become ellipses.** If $$f$$ is real differentiable at $$z_0$$ with $$\lvert\partial f\rvert\neq\lvert\bar\partial f\rvert$$, then a small circle around $$z_0$$ has image approximately an ellipse with axis ratio

$$
K=\frac{\lvert\partial f\rvert+\lvert\bar\partial f\rvert}{\bigl\lvert\lvert\partial f\rvert-\lvert\bar\partial f\rvert\bigr\rvert}\ge1 .
$$

$$K=1$$ (the ellipse is a circle) exactly when $$\bar\partial f=0$$ or $$\partial f=0$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (stretching in one direction).** $$f(x+iy)=x+2iy$$. Here $$x=\tfrac{z+\bar z}2$$ and $$y=\tfrac{z-\bar z}{2i}$$, so $$f=\tfrac32z-\tfrac12\bar z$$: $$\alpha=\tfrac32$$, $$\beta=-\tfrac12$$. The determinant is $$\tfrac94-\tfrac14=2$$, equal to $$\det\begin{pmatrix}1&0\\0&2\end{pmatrix}$$. The ratio is $$K=\dfrac{2}{1}=2$$: the unit circle becomes an ellipse with semi-axes $$1$$ and $$2$$. The direction $$h=1$$ stays fixed, while $$h=e^{i\pi/4}$$ goes to the direction of $$1+2i$$, at angle $$\arctan2\approx63.43^\circ$$: the $$45^\circ$$ angle between the real axis and the diagonal is not preserved.
</div>

## Angle preservation implies Cauchy–Riemann

Lesson 02-03 proved that a holomorphic function with $$f'\neq0$$ is conformal. The converse also holds, assuming real differentiability.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Preserving oriented angles implies complex differentiability).** Let $$f$$ be real differentiable at $$z_0$$ with $$\det Df(z_0)\neq0$$. If $$L=Df(z_0)$$ preserves oriented angles, i.e. $$\arg L(w_2)-\arg L(w_1)=\arg w_2-\arg w_1\pmod{2\pi}$$ for all $$w_1,w_2\neq0$$, then $$\dfrac{\partial f}{\partial\bar z}(z_0)=0$$; hence $$f$$ is complex differentiable at $$z_0$$ and $$f'(z_0)\neq0$$.
</div>

<div class="textbook-proof" markdown="1">
**Proof idea.** Preserving oriented angles means $$L(w)/w$$ has constant argument. But as $$w$$ runs over the unit circle, $$L(w)/w$$ runs over a circle with centre $$\alpha$$ and radius $$\lvert\beta\rvert$$; a circle fits inside a ray only if its radius is $$0$$.

Since $$\det L\neq0$$, $$L(w)\neq0$$ for $$w\neq0$$. Taking $$w_1=1$$, the hypothesis gives $$\arg\dfrac{L(w)}{w}=\arg L(1)$$ for all $$w\neq0$$, i.e. $$\dfrac{L(w)}{w}$$ lies on the open ray $$\{tL(1):t>0\}$$. For $$w=e^{i\theta}$$:

$$
\frac{L(e^{i\theta})}{e^{i\theta}}=\alpha+\beta e^{-2i\theta}.
$$

As $$\theta$$ runs over $$[0,\pi]$$, this point traces the whole circle with centre $$\alpha$$ and radius $$\lvert\beta\rvert$$. If $$\beta\neq0$$ this circle has positive radius; it does not lie on any line, let alone on a ray. Hence $$\beta=0$$, and $$\alpha\neq0$$ because $$\det L=\lvert\alpha\rvert^2\neq0$$. Theorem 2 gives the conclusion.
</div>

Both hypotheses are needed. Counterexamples:

<div class="textbook-example" markdown="1">
**Example 3.** (a) $$f(z)=\bar z$$ preserves the size of angles but reverses their sign: $$\alpha=0$$, $$\beta=1$$, $$\det=-1$$; it is complex differentiable nowhere. Theorem 3 needs *oriented* angles. (b) $$f(x+iy)=x$$ (projection onto the real axis) has $$\det Df=0$$; every non-horizontal direction is sent to the same line, and angles cannot be defined.
</div>

<div class="textbook-statement" markdown="1">
**Note: quasiconformal maps.** The ratio $$\mu=\bar\partial f/\partial f$$ is called the *Beltrami coefficient*. A map with $$\lvert\mu\rvert\le k<1$$ everywhere sends infinitesimal circles to ellipses with axis ratio at most $$\dfrac{1+k}{1-k}$$; these are the *quasiconformal* maps, used in Teichmüller theory and in computational mesh generation. Holomorphic functions correspond to $$\mu=0$$.
</div>

## Interactive

The "Small square" tab also offers non-holomorphic functions such as $$x+2iy$$ and $$\bar z$$: the image of the small square is a skewed parallelogram, and the quantities $$u_x-v_y$$, $$u_y+v_x$$ are nonzero.

{% include interactive-frame.html
  title="Real and complex differentiability"
  description="The image of a small square: a rotated and scaled square when f is holomorphic, a skewed parallelogram when it is not."
  path="interactives/chapter02/holomorphic.html?tab=square&lang=en"
  height="660px"
%}

## Exercises

1. For $$f(x+iy)=2x+iy$$, compute $$\alpha,\beta$$, the determinant and the ratio $$K$$.
2. Find the set of points where $$f(x+iy)=x^2+y^2+2ixy$$ is complex differentiable. Is $$f$$ holomorphic on any open set?
3. Let $$L$$ be an $$\mathbb{R}$$-linear map of $$\mathbb{C}$$ preserving lengths: $$\lvert L(h)\rvert=\lvert h\rvert$$. Prove that $$L(h)=\alpha h$$ or $$L(h)=\beta\bar h$$ with $$\lvert\alpha\rvert=1$$ or $$\lvert\beta\rvert=1$$.
4. Prove that if $$f$$ is real differentiable at $$z_0$$ then $$\det Df(z_0)=\lvert\partial f(z_0)\rvert^2-\lvert\bar\partial f(z_0)\rvert^2$$, and deduce that a holomorphic function has $$\det Df=\lvert f'\rvert^2\ge0$$.
5. Let $$f=u+iv$$ be real differentiable at $$z_0$$ (then so is $$\bar f$$). Prove that $$f$$ and $$\bar f$$ are both complex differentiable at $$z_0$$ if and only if $$Df(z_0)=0$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$f=\tfrac32z+\tfrac12\bar z$$: $$\alpha=\tfrac32$$, $$\beta=\tfrac12$$, $$\det=2$$, $$K=\dfrac{2}{1}=2$$.
2. $$u_x=2x=v_y$$ always; $$u_y=2y$$ and $$-v_x=-2y$$ are equal when $$y=0$$. The partial derivatives are continuous, so $$f$$ is complex differentiable exactly on the real axis. A line contains no open set, so $$f$$ is holomorphic nowhere.
3. $$\lvert\alpha+\beta e^{-2i\theta}\rvert=1$$ for all $$\theta$$: a circle with centre $$\alpha$$ and radius $$\lvert\beta\rvert$$ lies on the unit circle, so either $$\beta=0$$, $$\lvert\alpha\rvert=1$$, or $$\alpha=0$$, $$\lvert\beta\rvert=1$$.
4. Proposition 1 with $$L=Df(z_0)$$. For holomorphic $$f$$, $$\bar\partial f=0$$ and $$\partial f=f'$$.
5. $$\bar\partial\bar f=\overline{\partial f}$$. Both are complex differentiable when $$\bar\partial f=0$$ and $$\partial f=0$$, i.e. $$\alpha=\beta=0$$, i.e. $$Df(z_0)=0$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Every $$\mathbb{R}$$-linear map of $$\mathbb{C}$$ has the form $$\alpha h+\beta\bar h$$; it is $$\mathbb{C}$$-linear when $$\beta=0$$.
- Complex differentiable = real differentiable + $$\partial f/\partial\bar z=0$$; then $$f'=\partial f/\partial z$$.
- Small circles become ellipses with axis ratio $$(\lvert\partial f\rvert+\lvert\bar\partial f\rvert)/\bigl\lvert\lvert\partial f\rvert-\lvert\bar\partial f\rvert\bigr\rvert$$; the ratio is $$1$$ for holomorphic functions.
- Real differentiability, nonzero Jacobian and preservation of oriented angles imply complex differentiability.

</div>

The next three lessons are the Interactive Illustrations Gallery, the history and the applications of Chapter 02.
