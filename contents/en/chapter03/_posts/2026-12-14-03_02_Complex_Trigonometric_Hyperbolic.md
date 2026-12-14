---
layout: post
title: "Complex Trigonometric and Hyperbolic Functions"
chapter: '03'
order: 2
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Defining sin z, cos z, sinh z, cosh z through the exponential; the relation cos(iz) = cosh z; real part, imaginary part and modulus; zeros only on the real axis; sin z and cos z are unbounded."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- define $$\sin z$$, $$\cos z$$, $$\sinh z$$, $$\cosh z$$ and move between trigonometric and hyperbolic forms;
- split $$\sin(x+iy)$$ and $$\cos(x+iy)$$ into real and imaginary parts and compute their moduli;
- prove that $$\sin z$$ vanishes only at $$k\pi$$ and is unbounded on $$\mathbb{C}$$;
- solve $$\cos z=a$$ and $$\sin z=a$$ by substituting $$t=e^{iz}$$.

</div>

On the real line $$\lvert\sin x\rvert\le1$$. In the complex plane this inequality fails: $$\cos z=3$$ has solutions. The reason is Euler's formula: $$\sin$$ and $$\cos$$ are combinations of $$e^{iz}$$ and $$e^{-iz}$$, and $$\lvert e^{\pm iz}\rvert=e^{\mp\operatorname{Im} z}$$ becomes arbitrarily large along the imaginary axis.

## Definition

<div class="textbook-definition" markdown="1">
**Definition 1 (Complex trigonometric and hyperbolic functions).** For $$z\in\mathbb{C}$$,

$$
\cos z=\frac{e^{iz}+e^{-iz}}{2},\quad \sin z=\frac{e^{iz}-e^{-iz}}{2i},\quad \cosh z=\frac{e^{z}+e^{-z}}{2},\quad \sinh z=\frac{e^{z}-e^{-z}}{2}.
$$

Where $$\cos z\ne0$$ let $$\tan z=\sin z/\cos z$$; similarly $$\tanh z=\sinh z/\cosh z$$.
</div>

For real $$z=x$$, Euler's formula (Theorem 2 of lesson 03-01) gives the familiar $$\cos x$$ and $$\sin x$$. All four functions are entire, and from $$(e^{\pm iz})'=\pm ie^{\pm iz}$$:

$$
(\sin z)'=\cos z,\quad(\cos z)'=-\sin z,\quad(\sinh z)'=\cosh z,\quad(\cosh z)'=\sinh z .
$$

Replacing $$e^z$$ by its power series gives the familiar series, convergent on all of $$\mathbb{C}$$: $$\sin z=\sum_{m\ge0}(-1)^mz^{2m+1}/(2m+1)!$$, $$\cos z=\sum_{m\ge0}(-1)^mz^{2m}/(2m)!$$.

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Trigonometric and hyperbolic relations, identities).** For all $$z,w\in\mathbb{C}$$:

1. $$\cos(iz)=\cosh z$$, $$\sin(iz)=i\sinh z$$, $$\cosh(iz)=\cos z$$, $$\sinh(iz)=i\sin z$$;
2. $$\sin^2z+\cos^2z=1$$ and $$\cosh^2z-\sinh^2z=1$$;
3. $$\sin(z+w)=\sin z\cos w+\cos z\sin w$$, $$\cos(z+w)=\cos z\cos w-\sin z\sin w$$;
4. $$\sin$$ and $$\cos$$ have period $$2\pi$$; $$\sinh$$ and $$\cosh$$ have period $$2\pi i$$.
</div>

<div class="textbook-proof" markdown="1">
(1) Direct substitution: $$\cos(iz)=\tfrac12(e^{-z}+e^{z})=\cosh z$$ and $$\sin(iz)=\tfrac1{2i}(e^{-z}-e^{z})=\tfrac{i}{2}(e^{z}-e^{-z})=i\sinh z$$; the other two are similar. (2) Let $$p=e^{iz}$$, $$q=e^{-iz}$$, so $$pq=1$$: $$\cos^2z+\sin^2z=\tfrac14(p+q)^2-\tfrac14(p-q)^2=pq=1$$. The hyperbolic identity follows from (1). (3) With $$p=e^{iz}$$, $$q=e^{-iz}$$, $$r=e^{iw}$$, $$s=e^{-iw}$$, the right-hand side of the sine formula is $$\tfrac1{4i}\big[(p-q)(r+s)+(p+q)(r-s)\big]=\tfrac1{4i}(2pr-2qs)=\tfrac{e^{i(z+w)}-e^{-i(z+w)}}{2i}$$, using Theorem 1 of lesson 03-01. The cosine formula is similar. (4) Follows from the period $$2\pi i$$ of the exponential.
</div>

## Real part, imaginary part and modulus

<div class="textbook-theorem" markdown="1">
**Proposition 2.** For $$z=x+iy$$:

$$
\sin z=\sin x\cosh y+i\cos x\sinh y,\qquad \cos z=\cos x\cosh y-i\sin x\sinh y,
$$

$$
\lvert\sin z\rvert^2=\sin^2x+\sinh^2y,\qquad \lvert\cos z\rvert^2=\cos^2x+\sinh^2y .
$$

</div>

<div class="textbook-proof" markdown="1">
By the addition formula and Proposition 1, $$\sin(x+iy)=\sin x\cos(iy)+\cos x\sin(iy)=\sin x\cosh y+i\cos x\sinh y$$. Then $$\lvert\sin z\rvert^2=\sin^2x\cosh^2y+\cos^2x\sinh^2y=\sin^2x(1+\sinh^2y)+\cos^2x\sinh^2y=\sin^2x+\sinh^2y$$. The computation for $$\cos z$$ is similar.
</div>

<div class="textbook-example" markdown="1">
**Example 1.**

- $$\cos i=\cosh1\approx1.5431$$, larger than $$1$$.
- $$\sin(1+i)=\sin1\cosh1+i\cos1\sinh1\approx1.2985+0.6350i$$.
- $$\lvert\sin(1+2i)\rvert=\sqrt{\sin^21+\sinh^22}\approx3.7232$$.
- $$\tan i=\dfrac{i\sinh1}{\cosh1}=i\tanh1\approx0.7616i$$.
</div>

## Zeros and unboundedness

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Zeros of $$\sin$$ and $$\cos$$).** $$\sin z=0$$ if and only if $$z=k\pi$$, $$k\in\mathbb{Z}$$. $$\cos z=0$$ if and only if $$z=\tfrac\pi2+k\pi$$. There are no zeros off the real axis.
</div>

<div class="textbook-proof" markdown="1">
By Proposition 2, $$\sin z=0$$ if and only if $$\sin^2x+\sinh^2y=0$$, i.e. $$\sin x=0$$ and $$\sinh y=0$$. The second condition gives $$y=0$$ (real $$\sinh$$ is injective and $$\sinh0=0$$), the first gives $$x=k\pi$$. The case of $$\cos$$ is similar.
</div>

Hence $$\tan z$$ is defined and holomorphic on $$\mathbb{C}\setminus\{\tfrac\pi2+k\pi\}$$, with no "bad points" besides the known ones on the real axis.

<div class="textbook-theorem" markdown="1">
**Proposition 4 ($$\sin$$ and $$\cos$$ are unbounded).** For $$z=x+iy$$: $$\lvert\sinh y\rvert\le\lvert\sin z\rvert\le\cosh y$$. In particular $$\lvert\sin(iy)\rvert=\lvert\sinh y\rvert\to\infty$$ as $$\lvert y\rvert\to\infty$$.
</div>

<div class="textbook-proof" markdown="1">
From $$\lvert\sin z\rvert^2=\sin^2x+\sinh^2y$$ and $$0\le\sin^2x\le1$$ we get $$\sinh^2y\le\lvert\sin z\rvert^2\le1+\sinh^2y=\cosh^2y$$.
</div>

In Chapter 05, Liouville's theorem says that a bounded entire function is constant. Proposition 4 agrees with this: $$\sin$$ is not constant, so it cannot be bounded on $$\mathbb{C}$$, although it is bounded on the real axis.

## Solving complex trigonometric equations

Let $$t=e^{iz}$$ (never $$0$$). The equation $$\cos z=a$$ becomes $$t+1/t=2a$$, i.e. $$t^2-2at+1=0$$.

<div class="textbook-example" markdown="1">
**Example 2 ($$\cos z=3$$).** $$t^2-6t+1=0$$ gives $$t=3\pm2\sqrt2$$, two positive numbers with product $$1$$. From $$e^{iz}=t$$: $$iz=\ln t+2\pi ik$$, so $$z=2\pi k-i\ln(3\pm2\sqrt2)$$. Since $$\ln(3-2\sqrt2)=-\ln(3+2\sqrt2)$$, the solutions are

$$
z=2\pi k\pm i\ln(3+2\sqrt2)\approx2\pi k\pm1.7627\,i,\qquad k\in\mathbb{Z}.
$$

Check: $$\cos(1.7627\,i)=\cosh1.7627\approx3.0000$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 ($$\sin z=2$$).** $$\dfrac{t-1/t}{2i}=2$$ gives $$t^2-4it-1=0$$, i.e. $$t=i(2\pm\sqrt3)$$. Then $$iz=\ln(2\pm\sqrt3)+i\left(\tfrac\pi2+2\pi k\right)$$ and

$$
z=\frac\pi2+2\pi k\mp i\ln(2+\sqrt3)\approx\frac\pi2+2\pi k\mp1.3170\,i .
$$

Check with Proposition 2: $$\sin\left(\tfrac\pi2+iy\right)=\cosh y$$, and $$\cosh1.3170\approx2$$.
</div>

## The image of a grid under $$\sin z$$

By Proposition 2, with $$w=u+iv=\sin z$$:

- the horizontal line $$y=c\ne0$$ maps onto the ellipse $$\dfrac{u^2}{\cosh^2c}+\dfrac{v^2}{\sinh^2c}=1$$;
- the vertical line $$x=c$$ (with $$\sin c,\cos c\ne0$$) maps into the hyperbola $$\dfrac{u^2}{\sin^2c}-\dfrac{v^2}{\cos^2c}=1$$.

Since $$\cosh^2c-\sinh^2c=1$$ and $$\sin^2c+\cos^2c=1$$, all these ellipses and hyperbolas share the foci $$\pm1$$. The two families cross at right angles except at $$\pm1$$, the images of the zeros $$\tfrac\pi2+k\pi$$ of $$(\sin z)'=\cos z$$.

<div class="textbook-example" markdown="1">
**Example 4.** The image of the line $$y=1$$ is the ellipse with semi-axes $$\cosh1\approx1.5431$$ (horizontal) and $$\sinh1\approx1.1752$$ (vertical), foci at $$\pm\sqrt{\cosh^21-\sinh^21}=\pm1$$. As $$x$$ runs over one period $$[0,2\pi)$$, the image goes once around the ellipse.
</div>

{% include interactive-frame.html
  title="The image of a grid under sin z"
  description="Choose sin z: horizontal lines become ellipses, vertical lines become hyperbolas with common foci ±1."
  path="interactives/chapter03/elementary.html?tab=grid&fn=sin&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\cos\left(\tfrac\pi2+i\right)$$ and $$\sinh(1+i)$$.
2. Solve $$\cosh z=-1$$.
3. Prove that $$\sin z=\sin w$$ if and only if $$w=z+2\pi k$$ or $$w=\pi-z+2\pi k$$.
4. Prove that $$\tan z$$ never takes the values $$i$$ or $$-i$$.
5. Prove $$\lvert\cos z\rvert\ge\lvert\sinh y\rvert$$ and deduce that $$\lvert\tan z\rvert\to1$$ as $$\lvert y\rvert\to\infty$$, uniformly in $$x$$.
6. Solve $$\sin z=i$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\cos\left(\tfrac\pi2+i\right)=\cos\tfrac\pi2\cosh1-i\sin\tfrac\pi2\sinh1=-i\sinh1\approx-1.1752i$$. Directly, $$\sinh(1+i)=\sinh1\cos1+i\cosh1\sin1\approx0.6350+1.2985i$$.
2. $$\cosh z=-1\iff e^z+e^{-z}+2=0\iff(e^z+1)^2=0\iff e^z=-1$$, so $$z=(2k+1)\pi i$$. Each solution is a double root: $$(\cosh z)'=\sinh z$$ also vanishes there.
3. $$\sin z-\sin w=2\cos\tfrac{z+w}{2}\sin\tfrac{z-w}{2}$$ (from the addition formulas). It vanishes when $$\tfrac{z-w}2=k\pi$$ or $$\tfrac{z+w}2=\tfrac\pi2+k\pi$$, by Theorem 3.
4. $$\tan z=i$$ gives $$e^{iz}-e^{-iz}=-(e^{iz}+e^{-iz})$$, i.e. $$2e^{iz}=0$$: impossible. For $$-i$$ we get $$2e^{-iz}=0$$.
5. $$\lvert\cos z\rvert^2=\cos^2x+\sinh^2y\ge\sinh^2y$$. Then $$\lvert\tan z\rvert^2=\dfrac{\sin^2x+\sinh^2y}{\cos^2x+\sinh^2y}$$; numerator and denominator differ by at most $$1$$, and the denominator is $$\ge\sinh^2y\to\infty$$.
6. $$t^2+2t-1=0$$ with $$t=e^{iz}$$ gives $$t=-1\pm\sqrt2$$. For $$t=\sqrt2-1>0$$: $$z=2\pi k-i\ln(\sqrt2-1)=2\pi k+i\ln(1+\sqrt2)$$. For $$t=-(1+\sqrt2)<0$$: $$z=(2k+1)\pi-i\ln(1+\sqrt2)$$. Here $$\ln(1+\sqrt2)\approx0.8814$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$\cos z$$, $$\sin z$$, $$\cosh z$$, $$\sinh z$$ are combinations of the exponential, they are entire, and $$\cos(iz)=\cosh z$$, $$\sin(iz)=i\sinh z$$.
- Algebraic identities ($$\sin^2+\cos^2=1$$, addition formulas) still hold.
- $$\lvert\sin z\rvert^2=\sin^2x+\sinh^2y$$: the only zeros are $$k\pi$$, and $$\sin$$ is unbounded in the vertical direction.
- The equations $$\cos z=a$$ and $$\sin z=a$$ always have solutions, found by substituting $$t=e^{iz}$$.

</div>

The next lesson inverts the exponential: the complex logarithm, which has infinitely many values.
