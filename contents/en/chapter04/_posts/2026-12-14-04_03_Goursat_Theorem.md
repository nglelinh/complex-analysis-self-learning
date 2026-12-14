---
layout: post
title: "Goursat's Theorem"
chapter: '04'
order: 3
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "The integral of a holomorphic function over the boundary of a triangle is 0. The proof subdivides the triangle into four pieces again and again and uses only the existence of f′, not its continuity; an extension to functions continuous everywhere and holomorphic except at one point."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- state and prove Goursat's theorem for triangles;
- explain why repeated subdivision into four triangles forces the integral to be $$0$$;
- extend the result to functions that are continuous and holomorphic except at one point;
- use $$\bar z$$ and $$1/z$$ to see that holomorphy is needed.

</div>

Lesson 04-02 reduced the question "when is there a primitive" to "when do integrals over closed paths vanish". If we already know that $$f'$$ is continuous, Green's theorem gives a quick answer: with $$f=u+iv$$, the real and imaginary parts of $$\oint_{\partial T}f\,dz$$ are double integrals of $$-(v_x+u_y)$$ and $$u_x-v_y$$, both $$0$$ by Cauchy–Riemann. But the definition of a holomorphic function only requires that $$f'$$ exist. Goursat proved that this is enough.

In this lesson a *triangle* $$T$$ is a closed triangle (including its interior), and $$\partial T$$ is its boundary, traversed once counterclockwise along the three sides. We write $$d(T)$$ for its diameter (longest side) and $$p(T)$$ for its perimeter.

## Goursat's theorem

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Goursat).** Let $$\Omega$$ be open, $$f$$ holomorphic on $$\Omega$$, and $$T\subset\Omega$$ a triangle. Then

$$
\oint_{\partial T}f(z)\,dz=0 .
$$

</div>

*Proof idea.* Joining the midpoints of the sides splits $$T$$ into four similar triangles of half the size. The integral over $$\partial T$$ is the sum of the four integrals, so at least one small triangle carries at least a quarter of it. Repeating gives nested triangles shrinking to a point $$z_0$$. Near $$z_0$$, $$f$$ is almost linear, and linear functions have integral $$0$$; the error is smaller than any multiple of $$4^{-n}$$.

<div class="textbook-proof" markdown="1">
*Step 1: subdivide.* Let $$T^{(0)}=T$$ and $$I=\oint_{\partial T}f\,dz$$. Joining the midpoints of the sides gives four triangles $$T_1,\dots,T_4$$, each oriented counterclockwise. The interior sides are traversed twice in opposite directions, so they cancel (Proposition 1 of lesson 04-01):

$$
I=\sum_{k=1}^4\oint_{\partial T_k}f\,dz .
$$

Let $$T^{(1)}$$ be a $$T_k$$ for which $$\big\lvert\oint_{\partial T_k}f\,dz\big\rvert$$ is largest; then $$\lvert I\rvert\le4\big\lvert\oint_{\partial T^{(1)}}f\,dz\big\rvert$$. Repeating, we get $$T^{(0)}\supset T^{(1)}\supset\cdots$$ with

$$
\lvert I\rvert\le4^n\Big\lvert\oint_{\partial T^{(n)}}f\,dz\Big\rvert,\qquad d\big(T^{(n)}\big)=2^{-n}d,\qquad p\big(T^{(n)}\big)=2^{-n}p,
$$

where $$d=d(T)$$ and $$p=p(T)$$.

*Step 2: the limit point.* The $$T^{(n)}$$ are nested nonempty compact sets with diameters tending to $$0$$, so their intersection is exactly one point $$z_0\in T\subset\Omega$$ (lesson 01-01).

*Step 3: linear approximation.* Since $$f$$ is complex differentiable at $$z_0$$,

$$
f(z)=f(z_0)+f'(z_0)(z-z_0)+\psi(z)(z-z_0),\qquad \lim_{z\to z_0}\psi(z)=0 .
$$

The function $$f(z_0)+f'(z_0)(z-z_0)$$ has a primitive (a quadratic polynomial), so its integral over $$\partial T^{(n)}$$ is $$0$$ (Theorem 1 of lesson 04-02). Given $$\varepsilon>0$$, choose $$\delta>0$$ with $$\lvert\psi(z)\rvert<\varepsilon$$ for $$\lvert z-z_0\rvert<\delta$$. Once $$n$$ is large enough that $$2^{-n}d<\delta$$, every $$z\in\partial T^{(n)}$$ satisfies $$\lvert z-z_0\rvert\le d(T^{(n)})<\delta$$, and the $$ML$$ estimate gives

$$
\Big\lvert\oint_{\partial T^{(n)}}f\,dz\Big\rvert=\Big\lvert\oint_{\partial T^{(n)}}\psi(z)(z-z_0)\,dz\Big\rvert\le\varepsilon\cdot2^{-n}d\cdot2^{-n}p .
$$

*Step 4: conclusion.* $$\lvert I\rvert\le4^n\cdot\varepsilon\,4^{-n}dp=\varepsilon\,dp$$. Since $$\varepsilon$$ is arbitrary, $$I=0$$.
</div>

In the proof $$f'$$ is used only at the single point $$z_0$$, and it need not be continuous. The two factors $$2^{-n}$$ (one from size, one from perimeter) exactly compensate the factor $$4^n$$ from subdividing; this works only because the remainder is $$o(\lvert z-z_0\rvert)$$, that is, because of differentiability.

<div class="textbook-theorem" markdown="1">
**Corollary 2.** The conclusion of Theorem 1 also holds for the boundary of every rectangle, and every convex polygon, contained in $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
Split the convex polygon into triangles by the diagonals from one vertex. The diagonals are traversed twice in opposite directions, so the integral over the boundary of the polygon is the sum of the integrals over the boundaries of the triangles, all $$0$$.
</div>

## Holomorphy is needed

<div class="textbook-example" markdown="1">
**Example 1 ($$\bar z$$: the integral is proportional to the area).** For the triangle $$T$$ with vertices $$0,1,i$$, compute side by side:

- $$[0,1]$$: $$z=t$$, $$\int_0^1t\,dt=\tfrac12$$;
- $$[1,i]$$: $$z=1+(i-1)t$$, $$\bar z=1-(1+i)t$$, $$\int_0^1\big(1-(1+i)t\big)(i-1)\,dt=(i-1)\big(1-\tfrac{1+i}2\big)=(i-1)\tfrac{1-i}{2}=i$$;
- $$[i,0]$$: $$z=i(1-t)$$, $$\bar z=-i(1-t)$$, $$dz=-i\,dt$$, $$\int_0^1-i(1-t)(-i)\,dt=-\tfrac12$$.

Total: $$\oint_{\partial T}\bar z\,dz=i$$. In general, let $$A(T)$$ be the area of $$T$$; Green's theorem gives $$\oint_{\partial T}\bar z\,dz=2i\,A(T)$$. Here $$A(T)=\tfrac12$$. Each small triangle has a quarter of the area, so the integral over $$T^{(n)}$$ is exactly $$4^{-n}I$$: the inequality in Step 1 becomes an equality and nothing is forced to $$0$$. Step 3 fails because $$\bar z$$ has no approximation of the form $$a+b(z-z_0)$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 ($$1/z$$: one point where holomorphy fails).** Take the triangle with vertices $$-1-i$$, $$2-i$$, $$i$$, which contains $$0$$ in its interior. Numerically $$\oint_{\partial T}\frac{dz}{z}=2\pi i$$ (lesson 04-05 explains why: the triangle winds once around $$0$$). In the subdivision, the chosen triangle is always the one containing $$0$$, and its integral is still $$2\pi i$$ at every step. The limit $$z_0=0$$ is exactly the point where $$f$$ is not differentiable.
</div>

## Allowing one exceptional point

Chapter 05 needs Cauchy's theorem for the function $$g(z)=\dfrac{f(z)-f(a)}{z-a}$$, which is only known to be continuous at $$a$$. The following version is enough for that.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Goursat with one exceptional point).** Let $$\Omega$$ be open, $$p\in\Omega$$, and $$f$$ continuous on $$\Omega$$ and holomorphic on $$\Omega\setminus\{p\}$$. Then $$\oint_{\partial T}f\,dz=0$$ for every triangle $$T\subset\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
If $$p\notin T$$, this is Theorem 1 (applied on the open set $$\Omega\setminus\{p\}$$). Suppose $$p$$ is a vertex of $$T$$, say $$T$$ has vertices $$p,b,c$$. Choose $$b'$$ on the side $$[p,b]$$ and $$c'$$ on the side $$[p,c]$$, close to $$p$$. Then $$T$$ splits into the small triangle $$p,b',c'$$ and the two triangles $$b',b,c$$ and $$b',c,c'$$ not containing $$p$$; the latter two give integral $$0$$. Hence

$$
\Big\lvert\oint_{\partial T}f\,dz\Big\rvert=\Big\lvert\oint_{\partial(p\,b'c')}f\,dz\Big\rvert\le\max_T\lvert f\rvert\cdot p(p\,b'c'),
$$

and the perimeter of the small triangle tends to $$0$$ as $$b',c'\to p$$. If $$p$$ lies on a side or in the interior of $$T$$, split $$T$$ into two or three triangles having $$p$$ as a vertex and use the case just treated.
</div>

Example 2 shows that the hypothesis of *continuity* at $$p$$ cannot be dropped: $$1/z$$ is unbounded near $$0$$, so the last estimate is unavailable.

## Interactive

The "Goursat subdivision" tab draws the subdivision steps and highlights the triangle chosen at each step. The panel lists $$\lvert I(T^{(n)})\rvert$$ and $$4^n\lvert I(T^{(n)})\rvert$$ for $$z^2$$, $$\bar z$$, $$\lvert z\rvert^2$$ and $$1/z$$.

{% include interactive-frame.html
  title="Goursat subdivision"
  description="Increase the number of subdivision steps; follow the chosen triangle and the integral over its boundary for different functions."
  path="interactives/chapter04/contour.html?tab=goursat&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\oint\bar z\,dz$$ over the boundary of the square with vertices $$0,1,1+i,i$$ (counterclockwise).
2. Compute $$\oint_{\partial T}\operatorname{Re} z\,dz$$ where $$T$$ is the triangle with vertices $$0,2,2i$$. Hint: $$\operatorname{Re} z=\tfrac12(z+\bar z)$$.
3. Let $$T$$ have vertices $$0,4,4i$$. Compute the perimeter of $$T^{(3)}$$ in Goursat's proof.
4. Let $$f(z)=\dfrac1{z-3}$$ and $$T$$ the triangle with vertices $$0,1,i$$. Without computing, give $$\oint_{\partial T}f\,dz$$.
5. Prove the case "$$p$$ in the interior of $$T$$" of Theorem 3 by splitting $$T$$ into three triangles.
6. For $$f(z)=\lvert z\rvert^2$$, show that $$\oint_{\partial T}f\,dz=2i\iint_Tz\,dx\,dy$$ (use Green's theorem), and evaluate it for $$T$$ with vertices $$0,1,i$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$2i\,A=2i$$ with $$A=1$$ the area of the square (check by parametrizing the four sides, or numerically).
2. $$\tfrac12\oint z\,dz+\tfrac12\oint\bar z\,dz=0+\tfrac12\cdot2i\cdot2=2i$$.
3. $$p(T)=8+4\sqrt2$$, so $$p(T^{(3)})=\dfrac{8+4\sqrt2}{8}=1+\dfrac{\sqrt2}2\approx1.7071$$.
4. $$f$$ is holomorphic on $$\mathbb{C}\setminus\{3\}$$, which contains $$T$$; the integral is $$0$$.
5. Join $$p$$ to the three vertices; each small triangle has $$p$$ as a vertex. The segments from $$p$$ are traversed twice in opposite directions, so the integral over $$\partial T$$ is the sum of three integrals, all $$0$$.
6. With $$f=u+iv$$, Green's theorem gives $$\oint f\,dz=\iint_T\big(i f_x-f_y\big)\,dx\,dy=2i\iint_T\frac{\partial f}{\partial\bar z}\,dx\,dy$$. For $$f=z\bar z$$, $$\partial f/\partial\bar z=z$$, so the result is $$2i\iint_Tz\,dx\,dy$$. For $$T$$ with vertices $$0,1,i$$: $$\iint_T z\,dx\,dy=\tfrac16+\tfrac i6$$, so the integral is $$2i\cdot\tfrac{1+i}6=\dfrac{-1+i}3$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Goursat:** if $$f$$ is holomorphic on $$\Omega\supset T$$ then $$\oint_{\partial T}f\,dz=0$$; continuity of $$f'$$ is not needed.
- Proof: subdivide into four, keep the triangle with the largest integral, $$\lvert I\rvert\le4^n\lvert I(T^{(n)})\rvert\le\varepsilon\,d\,p$$.
- The conclusion still holds if $$f$$ is only continuous at one point $$p$$ and holomorphic elsewhere.
- $$\bar z$$ gives $$2i$$ times the area of the triangle; $$1/z$$ gives $$2\pi i$$ on a triangle containing $$0$$.

</div>

The next lesson uses Goursat's theorem to build primitives on star-shaped domains.
