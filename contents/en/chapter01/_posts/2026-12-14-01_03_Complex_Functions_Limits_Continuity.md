---
layout: post
title: "Complex Functions, Limits and Continuity"
chapter: '01'
order: 3
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Functions from C to C, ε–δ limits, continuity, continuous images of compact and connected sets, uniform continuity; picturing complex functions by domain coloring and grid images."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- write a complex function as $$f=u+iv$$ and compute limits from the $$\varepsilon$$–$$\delta$$ definition;
- prove that a limit does not exist by approaching the point along two different paths;
- prove that a continuous function on a compact set is bounded, attains the maximum of $$\lvert f\rvert$$ and is uniformly continuous;
- read a domain coloring picture: hue is the argument, brightness the modulus.

</div>

A complex function $$f:\mathbb{C}\to\mathbb{C}$$ has its graph in $$\mathbb{C}^2\cong\mathbb{R}^4$$, so it cannot be drawn like a function of one variable. This lesson defines limits and continuity, which are exactly as for maps $$\mathbb{R}^2\to\mathbb{R}^2$$, and introduces two ways of picturing complex functions used throughout the course.

## Complex functions

<div class="textbook-definition" markdown="1">
**Definition 1 (Complex function).** A complex function on $$S\subset\mathbb{C}$$ is a rule $$f:S\to\mathbb{C}$$. Writing $$z=x+iy$$ and $$f(z)=u(x,y)+iv(x,y)$$, the functions $$u=\operatorname{Re}f$$ and $$v=\operatorname{Im}f$$ are two real functions of two variables.
</div>

Examples: $$f(z)=z^2=(x^2-y^2)+i\,2xy$$; $$f(z)=1/z=\dfrac{x}{x^2+y^2}-i\dfrac{y}{x^2+y^2}$$ on $$\mathbb{C}\setminus\{0\}$$; $$f(z)=\bar z=x-iy$$.

## Limits

<div class="textbook-definition" markdown="1">
**Definition 2 (Limit).** Let $$f:S\to\mathbb{C}$$ and let $$z_0$$ be a limit point of $$S$$. We say $$\lim_{z\to z_0}f(z)=L$$ if for every $$\varepsilon>0$$ there is $$\delta>0$$ such that

$$
z\in S,\quad 0<\lvert z-z_0\rvert<\delta\ \Longrightarrow\ \lvert f(z)-L\rvert<\varepsilon .
$$

</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Properties of limits).**

1. A limit, if it exists, is unique.
2. $$\lim f=L$$ if and only if $$\lim u=\operatorname{Re}L$$ and $$\lim v=\operatorname{Im}L$$.
3. $$\lim_{z\to z_0}f(z)=L$$ if and only if $$f(z_n)\to L$$ for every sequence $$z_n\in S\setminus\{z_0\}$$ with $$z_n\to z_0$$.
4. If $$\lim f=L$$ and $$\lim g=M$$ then $$\lim(f\pm g)=L\pm M$$, $$\lim fg=LM$$, and $$\lim f/g=L/M$$ when $$M\ne0$$.
</div>

<div class="textbook-proof" markdown="1">
(2) follows from $$\max(\lvert\operatorname{Re}w\rvert,\lvert\operatorname{Im}w\rvert)\le\lvert w\rvert\le\lvert\operatorname{Re}w\rvert+\lvert\operatorname{Im}w\rvert$$. (3) The forward direction is the definition. Backward: if $$\lim f\ne L$$, there is $$\varepsilon>0$$ such that for each $$n$$ there is $$z_n\in S$$, $$0<\lvert z_n-z_0\rvert<1/n$$, with $$\lvert f(z_n)-L\rvert\ge\varepsilon$$; this sequence violates the hypothesis. (1) and (4) follow from (3) and the corresponding facts for sequences; for products, $$\lvert f g-LM\rvert\le\lvert f\rvert\lvert g-M\rvert+\lvert M\rvert\lvert f-L\rvert$$, and for quotients, when $$\lvert g-M\rvert<\lvert M\rvert/2$$ we have $$\lvert g\rvert>\lvert M\rvert/2$$ and $$\lvert1/g-1/M\rvert\le 2\lvert g-M\rvert/\lvert M\rvert^2$$.
</div>

Unlike limits in one real variable, $$z$$ can approach $$z_0$$ along infinitely many directions and paths. Theorem 1(3) gives a way to prove that a limit does *not* exist: find two sequences (or two paths) with different limits.

<div class="textbook-example" markdown="1">
**Example 1 (the limit exists).** $$\displaystyle\lim_{z\to i}\frac{z^2+1}{z-i}=\lim_{z\to i}(z+i)=2i$$, because for $$z\ne i$$ the two expressions agree and $$\lvert(z+i)-2i\rvert=\lvert z-i\rvert$$: take $$\delta=\varepsilon$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (the limit does not exist).** $$f(z)=\bar z/z$$ on $$\mathbb{C}\setminus\{0\}$$. On the real axis, $$z=t>0$$, $$f=1$$; on the imaginary axis, $$z=it$$, $$f=-it/(it)=-1$$. In general, for $$z=re^{i\theta}$$, $$f(z)=e^{-2i\theta}$$ depends only on the direction of approach. So $$\lim_{z\to0}f(z)$$ does not exist.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (straight lines are not enough).** $$f(z)=\dfrac{x^2y}{x^4+y^2}$$ ($$z\ne0$$, real values). Along every line through $$0$$, $$f\to0$$: with $$y=mx$$, $$f=\dfrac{mx}{x^2+m^2}\to0$$, and on the imaginary axis $$f=0$$. But on the parabola $$y=x^2$$, $$f=\tfrac12$$. The limit does not exist: checking all lines is not enough.
</div>

## Continuous functions

<div class="textbook-definition" markdown="1">
**Definition 3 (Continuity).** $$f:S\to\mathbb{C}$$ is *continuous at* $$z_0\in S$$ if for every $$\varepsilon>0$$ there is $$\delta>0$$ such that $$z\in S$$, $$\lvert z-z_0\rvert<\delta$$ imply $$\lvert f(z)-f(z_0)\rvert<\varepsilon$$. $$f$$ is *continuous on* $$S$$ if it is continuous at every point of $$S$$. $$f$$ is *uniformly continuous* on $$S$$ if $$\delta$$ can be chosen depending only on $$\varepsilon$$, not on $$z_0$$.
</div>

By Theorem 1, sums, products, quotients (where the denominator is nonzero) and compositions of continuous functions are continuous. The functions $$z\mapsto\operatorname{Re}z$$, $$\operatorname{Im}z$$, $$\bar z$$, $$\lvert z\rvert$$ are continuous (indeed $$\big\lvert\lvert z\rvert-\lvert w\rvert\big\rvert\le\lvert z-w\rvert$$). Hence every polynomial is continuous on $$\mathbb{C}$$ and every rational function $$P/Q$$ is continuous on $$\{Q\ne0\}$$.

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Continuity and open sets).** Let $$\Omega$$ be open. A function $$f:\Omega\to\mathbb{C}$$ is continuous if and only if for every open set $$V\subset\mathbb{C}$$ the preimage $$f^{-1}(V)$$ is open.
</div>

<div class="textbook-proof" markdown="1">
Suppose $$f$$ is continuous, $$V$$ is open and $$z_0\in f^{-1}(V)$$. There is $$\varepsilon>0$$ with $$D(f(z_0),\varepsilon)\subset V$$; choose $$\delta$$ for this $$\varepsilon$$ and such that $$D(z_0,\delta)\subset\Omega$$; then $$D(z_0,\delta)\subset f^{-1}(V)$$. Conversely, apply the hypothesis to $$V=D(f(z_0),\varepsilon)$$: $$f^{-1}(V)$$ is open and contains $$z_0$$, so it contains a disc $$D(z_0,\delta)$$; that is the required $$\delta$$.
</div>

Consequence: sets such as $$\{\lvert z^2-1\rvert<1\}$$ and $$\{\operatorname{Re}(z^3)>0\}$$ are open; $$\{\lvert z^2-1\rvert\le1\}$$ is closed (the preimage of a closed set under a continuous function on $$\mathbb{C}$$ is closed, by taking complements).

## Continuous functions on compact and connected sets

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Images of compact sets).** If $$K$$ is compact and $$f:K\to\mathbb{C}$$ is continuous, then:

1. $$f(K)$$ is compact;
2. $$\lvert f\rvert$$ attains its maximum and minimum on $$K$$;
3. $$f$$ is uniformly continuous on $$K$$.
</div>

<div class="textbook-proof" markdown="1">
(1) Take a sequence $$w_n=f(z_n)$$ in $$f(K)$$. By Heine–Borel (lesson 01-01) a subsequence $$z_{n_k}\to z\in K$$, and $$w_{n_k}=f(z_{n_k})\to f(z)\in f(K)$$. So $$f(K)$$ is sequentially compact.

(2) $$\lvert f\rvert(K)$$ is a compact subset of $$\mathbb{R}$$, hence closed and bounded, so it contains its sup and inf.

(3) Suppose not: there are $$\varepsilon>0$$ and points $$z_n,z'_n\in K$$ with $$\lvert z_n-z'_n\rvert<1/n$$ but $$\lvert f(z_n)-f(z'_n)\rvert\ge\varepsilon$$. Take a subsequence $$z_{n_k}\to z\in K$$; then also $$z'_{n_k}\to z$$, and by continuity at $$z$$, $$\lvert f(z_{n_k})-f(z'_{n_k})\rvert\to0$$, a contradiction.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Images of connected sets).** If $$S$$ is connected and $$f:S\to\mathbb{C}$$ is continuous, then $$f(S)$$ is connected. In particular, a real-valued continuous function on a connected set has the intermediate value property.
</div>

<div class="textbook-proof" markdown="1">
If open sets $$U,V$$ separate $$f(S)$$, then $$f^{-1}(U)$$, $$f^{-1}(V)$$ are relatively open subsets of $$S$$ separating $$S$$: concretely, by continuity, each $$z\in S\cap f^{-1}(U)$$ has a disc $$D_z$$ with $$f(D_z\cap S)\subset U$$; put $$U'=\bigcup D_z$$, build $$V'$$ in the same way, and $$U',V'$$ are open and separate $$S$$, a contradiction. The last part: the connected subsets of $$\mathbb{R}$$ are intervals.
</div>

Compactness is needed in Theorem 3: $$f(z)=1/(1-z)$$ is continuous on $$\mathbb{D}$$ but unbounded; $$f(z)=1/z$$ is continuous on $$D'(0,1)$$ but not uniformly continuous.

## Picturing complex functions

<div class="textbook-statement" markdown="1">
**Two ways to see a function $$f:\Omega\to\mathbb{C}$$.**

1. **Domain coloring.** Colour the point $$z$$ with hue $$\arg f(z)$$ and brightness increasing with $$\lvert f(z)\rvert$$ (often with level rings of $$\ln\lvert f\rvert$$). A zero is where all colours meet; around a zero of order $$m$$ the colour wheel turns $$m$$ times.
2. **Grid image.** Draw the images under $$f$$ of the lines $$x=\text{const}$$ and $$y=\text{const}$$ (or circles and rays). If $$f$$ only rotates and scales each small piece, small squares become nearly square, which Chapter 02 explains.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (the grid under $$z^2$$).** The line $$x=a$$ ($$a\ne0$$): $$u=a^2-y^2$$, $$v=2ay$$; eliminating $$y$$ gives the parabola $$u=a^2-\dfrac{v^2}{4a^2}$$ opening to the left. The line $$y=b$$ ($$b\ne0$$) gives $$u=\dfrac{v^2}{4b^2}-b^2$$, a parabola opening to the right. The two families meet at right angles: at the intersection of $$x=a$$ and $$y=b$$ the tangent vectors are $$(-2y,2a)$$ and $$(2x,2b)$$ with $$(x,y)=(a,b)$$, whose dot product is $$-4ab+4ab=0$$.
</div>

## Interactive

Choose $$f$$ from the list. The tab "Domain coloring" colours by $$\arg f$$; the tab "Image of a grid" draws the image of a square grid.

{% include interactive-frame.html
  title="Domain coloring of a complex function"
  description="Choose a function; hue is the argument of f(z), the level rings show the modulus. Hover to read values."
  path="interactives/chapter01/topology_sphere.html?tab=color&lang=en"
  height="660px"
%}

{% include interactive-frame.html
  title="Image of a grid under a complex function"
  description="The faint square grid and its bright image under f; change the function and the grid size."
  path="interactives/chapter01/topology_sphere.html?tab=grid&lang=en"
  height="660px"
%}

## Exercises

1. Write $$f(z)=z^3$$ and $$f(z)=\dfrac{z}{\bar z+1}$$ in the form $$u+iv$$.
2. Compute or show nonexistence: (a) $$\lim_{z\to0}\dfrac{(\operatorname{Re}z)^2}{\lvert z\rvert}$$; (b) $$\lim_{z\to0}\dfrac{z\operatorname{Re}z}{\lvert z\rvert^2}$$; (c) $$\lim_{z\to1+i}\dfrac{z^2-2i}{z-1-i}$$.
3. Prove that $$f(z)=z^2$$ is uniformly continuous on $$\overline{\mathbb{D}}$$ but not on $$\mathbb{C}$$.
4. Find the maximum of $$\lvert z^2-1\rvert$$ on $$\overline{\mathbb{D}}$$ and the points where it is attained.
5. Let $$f$$ be continuous on a domain $$\Omega$$ with values in $$\{1,-1\}$$. Prove that $$f$$ is constant.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$z^3=(x^3-3xy^2)+i(3x^2y-y^3)$$. $$\dfrac{z}{\bar z+1}=\dfrac{z(z+1)}{\lvert z+1\rvert^2}=\dfrac{(x^2-y^2+x)+i(2xy+y)}{(x+1)^2+y^2}$$ (for $$z\ne-1$$).
2. (a) $$0$$, since $$\dfrac{x^2}{\lvert z\rvert}\le\lvert z\rvert$$. (b) Does not exist: it equals $$1$$ on the real axis and $$0$$ on the imaginary axis. (c) $$2+2i$$: $$z^2-2i=(z-1-i)(z+1+i)$$ because $$(1+i)^2=2i$$.
3. On $$\overline{\mathbb{D}}$$: $$\lvert z^2-w^2\rvert=\lvert z+w\rvert\lvert z-w\rvert\le2\lvert z-w\rvert$$. On $$\mathbb{C}$$: $$z_n=n+1/n$$, $$w_n=n$$ have $$\lvert z_n-w_n\rvert\to0$$ but $$\lvert z_n^2-w_n^2\rvert=2+1/n^2\ge2$$.
4. $$\lvert z^2-1\rvert\le\lvert z\rvert^2+1\le2$$, with equality when $$\lvert z\rvert=1$$ and $$z^2=-1$$, that is $$z=\pm i$$. The maximum is $$2$$.
5. $$f(\Omega)\subset\{1,-1\}$$ is connected by Theorem 4, hence a single point.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Limits and continuity of complex functions are defined by $$\varepsilon$$–$$\delta$$ as in $$\mathbb{R}^2$$; the limit must be the same along every way of approach.
- On an open set, $$f$$ is continuous if and only if preimages of open sets are open.
- On a compact set a continuous function is bounded, $$\lvert f\rvert$$ attains its max and min, and $$f$$ is uniformly continuous. Continuous images of connected sets are connected.
- Domain coloring and grid images are two ways of seeing maps $$\mathbb{C}\to\mathbb{C}$$.

</div>

The next lesson studies sequences and series of functions and uniform convergence.
