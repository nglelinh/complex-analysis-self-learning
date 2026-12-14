---
layout: post
title: "Curves and Paths"
chapter: '01'
order: 6
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Continuous, smooth and piecewise smooth curves, reparametrization, reversed and joined paths, arc length, Jordan curves and the Jordan curve theorem."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- distinguish continuous, smooth, piecewise smooth (paths), closed and simple curves;
- parametrize segments, positively oriented circles and arcs, and join paths;
- compute the length of a curve and prove that it does not depend on the parametrization;
- state the Jordan curve theorem and know when a curve is "positively oriented".

</div>

The contour integral $$\int_\gamma f(z)\,dz$$ of Chapter 04 is taken along a *path*, and its value depends on the direction of travel. This lesson prepares the notions and notation for curves.

## Curves

<div class="textbook-definition" markdown="1">
**Definition 1 (Curve).** A *curve* is a continuous map $$\gamma:[a,b]\to\mathbb{C}$$. Its initial point is $$\gamma(a)$$, its end point $$\gamma(b)$$; the image $$\gamma^*=\gamma([a,b])$$ is the *trace* of $$\gamma$$.

- $$\gamma$$ is *closed* if $$\gamma(a)=\gamma(b)$$.
- $$\gamma$$ is *simple* if $$\gamma$$ is injective on $$[a,b)$$ and (when not closed) on $$[a,b]$$. A simple closed curve is a *Jordan curve*.
- $$\gamma$$ is *smooth* if $$\gamma'(t)$$ exists and is continuous on $$[a,b]$$ (one-sided at the end points) and $$\gamma'(t)\ne0$$.
- $$\gamma$$ is *piecewise smooth* if there is a partition $$a=t_0<t_1<\dots<t_n=b$$ such that $$\gamma$$ is smooth on each $$[t_{k-1},t_k]$$. In this course a *path* (contour) is a piecewise smooth curve.
</div>

Here $$\gamma'(t)=x'(t)+iy'(t)$$ if $$\gamma=x+iy$$; the condition $$\gamma'\ne0$$ guarantees a tangent line at every point. Since $$\gamma^*$$ is a continuous image of the interval $$[a,b]$$ (compact, connected), by lesson 01-03 the trace of every curve is compact and connected.

<div class="textbook-example" markdown="1">
**Standard paths.**

- The segment $$[z_1,z_2]$$: $$\gamma(t)=z_1+t(z_2-z_1)$$, $$t\in[0,1]$$, $$\gamma'=z_2-z_1$$.
- The positively oriented circle $$C(a,r)$$: $$\gamma(t)=a+re^{it}$$, $$t\in[0,2\pi]$$, $$\gamma'(t)=ire^{it}$$. It runs counter-clockwise with $$D(a,r)$$ on the left.
- The arc from angle $$\alpha$$ to angle $$\beta$$: $$a+re^{it}$$, $$t\in[\alpha,\beta]$$.
- The polygonal path $$[z_0,z_1,\dots,z_n]$$: the segments $$[z_{k-1},z_k]$$ joined in order.
- Boundaries of squares, triangles, half-discs: polygonal paths or segments joined to arcs, all piecewise smooth.
</div>

## Reparametrization, reversed paths, joined paths

<div class="textbook-definition" markdown="1">
**Definition 2 (Reparametrization, reverse, join).**

- If $$\varphi:[c,d]\to[a,b]$$ is a $$C^1$$ bijection with $$\varphi'>0$$, then $$\gamma\circ\varphi$$ is a *reparametrization* of $$\gamma$$ (same direction).
- The *reverse* of $$\gamma:[a,b]\to\mathbb{C}$$ is $$\gamma^-(t)=\gamma(a+b-t)$$, with the same trace traversed in the opposite direction.
- If $$\gamma_1:[a,b]\to\mathbb{C}$$, $$\gamma_2:[b,c]\to\mathbb{C}$$ and $$\gamma_1(b)=\gamma_2(b)$$, the *join* $$\gamma_1+\gamma_2$$ is the map on $$[a,c]$$ equal to $$\gamma_1$$ on $$[a,b]$$ and to $$\gamma_2$$ on $$[b,c]$$. (If the parameter intervals do not match, shift the parameter of $$\gamma_2$$ first.)
</div>

Joining two paths gives a path; but there may be a corner at the junction, which is why we need the class of piecewise smooth curves and not just smooth ones.

## Length

<div class="textbook-definition" markdown="1">
**Definition 3 (Length).** The length of a path $$\gamma:[a,b]\to\mathbb{C}$$ is

$$
L(\gamma)=\int_a^b\lvert\gamma'(t)\rvert\,dt=\int_a^b\sqrt{x'(t)^2+y'(t)^2}\,dt,
$$

summed over the smooth pieces.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Properties of length).**

1. $$L(\gamma\circ\varphi)=L(\gamma)$$ for every reparametrization; $$L(\gamma^-)=L(\gamma)$$; $$L(\gamma_1+\gamma_2)=L(\gamma_1)+L(\gamma_2)$$.
2. $$\lvert\gamma(b)-\gamma(a)\rvert\le L(\gamma)$$: the segment is the shortest path.
</div>

<div class="textbook-proof" markdown="1">
(1) For $$\eta=\gamma\circ\varphi$$: $$\eta'(s)=\gamma'(\varphi(s))\varphi'(s)$$ and $$\varphi'>0$$, so the substitution $$t=\varphi(s)$$ gives $$\int_c^d\lvert\gamma'(\varphi(s))\rvert\varphi'(s)\,ds=\int_a^b\lvert\gamma'(t)\rvert\,dt$$. For the reverse, substitute $$s=a+b-t$$. Additivity is additivity of the integral.

(2) On each smooth piece, $$\gamma(t_k)-\gamma(t_{k-1})=\int_{t_{k-1}}^{t_k}\gamma'(t)\,dt$$ (fundamental theorem of calculus for real and imaginary parts). The inequality $$\lvert\int h\rvert\le\int\lvert h\rvert$$ from lesson 01-04 gives $$\lvert\gamma(t_k)-\gamma(t_{k-1})\rvert\le\int_{t_{k-1}}^{t_k}\lvert\gamma'\rvert$$; add up and use the triangle inequality.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** The circle $$C(a,r)$$: $$\lvert\gamma'(t)\rvert=r$$, $$L=2\pi r$$. Going around twice, $$\gamma(t)=a+re^{it}$$ with $$t\in[0,4\pi]$$, has the same trace but length $$4\pi r$$: length belongs to the path, not to the trace.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (a spiral of finite length).** $$\gamma(t)=e^{(-0.1+i)t}$$, $$t\in[0,T]$$, winds around $$0$$ about $$T/(2\pi)$$ times. Since $$\gamma'(t)=(-0.1+i)e^{(-0.1+i)t}$$, $$\lvert\gamma'(t)\rvert=\sqrt{1.01}\,e^{-0.1t}$$ and

$$
L=\sqrt{1.01}\int_0^T e^{-0.1t}\,dt=10\sqrt{1.01}\,(1-e^{-0.1T})\ \xrightarrow{T\to\infty}\ 10\sqrt{1.01}\approx10.0499 .
$$

This spiral winds infinitely many times around the origin yet has total length less than $$10.05$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (an ellipse, numerically).** $$\gamma(t)=2\cos t+i\sin t$$, $$t\in[0,2\pi]$$: $$L=\int_0^{2\pi}\sqrt{4\sin^2t+\cos^2t}\,dt\approx9.68845$$. This is an elliptic integral with no elementary formula; the value above is computed numerically.
</div>

## Jordan curves

<div class="textbook-statement" markdown="1">
**The Jordan curve theorem** (not proved in this course). If $$\gamma$$ is a Jordan curve, then $$\mathbb{C}\setminus\gamma^*$$ has exactly two connected components: a bounded one (the *interior*) and an unbounded one (the *exterior*), and $$\gamma^*$$ is the common boundary of both.
</div>

The statement sounds obvious but the proof is hard, because a Jordan curve can be very complicated (the Koch snowflake has infinite length, for instance). For polygons and for the concrete paths of this course (circles, boundaries of triangles and rectangles, keyhole contours) the interior and exterior are always evident. In Chapter 04 we define the *winding number* $$n(\gamma,a)$$ of any closed path by an integral and prove that it is $$0$$ in the exterior, so the main theorems do not need the Jordan curve theorem.

<div class="textbook-definition" markdown="1">
**Definition 4 (Positive orientation).** A piecewise smooth Jordan curve is *positively oriented* if, as you travel along it, the interior is always on your left; for the tangent $$\gamma'(t)$$, the vector $$i\gamma'(t)$$ (rotated $$90^\circ$$ counter-clockwise) points into the interior. In Chapter 04 this is made precise with the winding number: $$n(\gamma,a)=1$$ for every $$a$$ in the interior.
</div>

## Paths in open sets

<div class="textbook-theorem" markdown="1">
**Proposition 2 (Paths stay away from the boundary).** If $$\gamma$$ is a curve whose trace lies in an open set $$\Omega\ne\mathbb{C}$$, then $$\rho=\operatorname{dist}(\gamma^*,\mathbb{C}\setminus\Omega)>0$$, and every disc $$D(\gamma(t),\rho)$$ lies in $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
The function $$t\mapsto d(\gamma(t))$$ with $$d(z)=\inf_{w\notin\Omega}\lvert z-w\rvert$$ is continuous on $$[a,b]$$ (because $$\lvert d(z)-d(z')\rvert\le\lvert z-z'\rvert$$) and positive at each point because $$\Omega$$ is open. By lesson 01-03 it attains a minimum $$\rho>0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Corollary 3 (Polygonal approximation).** For a curve $$\gamma$$ in an open set $$\Omega$$ there is a polygonal path $$[\gamma(t_0),\gamma(t_1),\dots,\gamma(t_n)]$$ in $$\Omega$$ with the same end points, such that each segment $$[\gamma(t_{k-1}),\gamma(t_k)]$$, together with the arc $$\gamma\vert_{[t_{k-1},t_k]}$$, lies in a disc $$D(\gamma(t_{k-1}),\rho)\subset\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
$$\gamma$$ is uniformly continuous on $$[a,b]$$ (lesson 01-03), so there is $$\delta$$ with $$\lvert\gamma(s)-\gamma(t)\rvert<\rho$$ when $$\lvert s-t\rvert<\delta$$. Choose a partition with mesh less than $$\delta$$. Then the arc on $$[t_{k-1},t_k]$$ lies in the disc $$D(\gamma(t_{k-1}),\rho)$$, which is convex and hence contains the segment $$[\gamma(t_{k-1}),\gamma(t_k)]$$, and lies in $$\Omega$$ by Proposition 2.
</div>

This corollary will let us replace an arbitrary path by a polygonal one when proving Cauchy's theorem in Chapter 04.

## Interactive

The tab "Curves" draws a chosen parametric curve (circle, ellipse, spiral, cardioid), runs a bright dot along the parameter and shows the tangent vector and the length travelled so far.

{% include interactive-frame.html
  title="Curves, tangents and length"
  description="Choose a curve and drag t; the arrow is γ′(t), the panel shows the length travelled, computed numerically."
  path="interactives/chapter01/topology_sphere.html?tab=curves&lang=en"
  height="660px"
%}

## Exercises

1. Parametrize the boundary of the square with vertices $$0,1,1+i,i$$, positively oriented, as a polygonal path on $$[0,4]$$.
2. Parametrize the boundary of the upper half-disc $$\{\lvert z\rvert\le R,\operatorname{Im}z\ge0\}$$, positively oriented, and compute its length.
3. Compute the length of the cycloid $$\gamma(t)=(t-\sin t)+i(1-\cos t)$$, $$t\in[0,2\pi]$$.
4. Is the curve $$\gamma(t)=t+it\sin(1/t)$$ ($$t\in(0,1]$$), $$\gamma(0)=0$$, continuous? Does it have finite length?
5. Prove that if $$\gamma$$ is a path and $$\varphi:[c,d]\to[a,b]$$ is a $$C^1$$ bijection with $$\varphi'<0$$, then $$\gamma\circ\varphi$$ has the same length but its initial and end points are swapped.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\gamma(t)=t$$ on $$[0,1]$$; $$1+i(t-1)$$ on $$[1,2]$$; $$1+i-(t-2)$$ on $$[2,3]$$; $$i-i(t-3)$$ on $$[3,4]$$.
2. The segment $$[-R,R]$$ then the arc $$Re^{it}$$, $$t\in[0,\pi]$$. Length $$2R+\pi R$$.
3. $$\lvert\gamma'\rvert^2=(1-\cos t)^2+\sin^2t=2-2\cos t=4\sin^2(t/2)$$, so $$L=\int_0^{2\pi}2\sin(t/2)\,dt=8$$.
4. Continuous at $$0$$ since $$\lvert t\sin(1/t)\rvert\le t$$. Infinite length: at the points $$t_k=\dfrac{1}{\pi/2+k\pi}$$ the imaginary part is $$\pm t_k$$ with alternating signs, so the length exceeds $$\sum_k(t_k+t_{k+1})$$, which diverges like the harmonic series. (This curve is not piecewise smooth on $$[0,1]$$, since $$\gamma'$$ is unbounded near $$0$$.)
5. Substitution with $$\varphi'<0$$: $$\int_c^d\lvert\gamma'(\varphi(s))\rvert\lvert\varphi'(s)\rvert ds=\int_a^b\lvert\gamma'\rvert dt$$; $$\varphi(c)=b$$, $$\varphi(d)=a$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A path is a piecewise smooth curve $$\gamma:[a,b]\to\mathbb{C}$$; its trace is compact and connected.
- The length $$L(\gamma)=\int\lvert\gamma'\rvert$$ is unchanged by reparametrization, additive under joining, and at least the distance between the end points.
- The Jordan curve theorem splits the plane into the interior and exterior of a Jordan curve; this course does not prove it and uses the winding number of Chapter 04 instead.
- A path in an open set stays a positive distance from the boundary and can be approximated by a polygonal path in that set.

</div>

The three closing lessons of the chapter gather the interactives, tell the history and present modern applications of the ideas just learned.
