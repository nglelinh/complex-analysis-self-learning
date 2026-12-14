---
layout: post
title: "Topology of the Complex Plane"
chapter: '01'
order: 1
lang: en
categories:
- chapter01
lesson_type: required
excerpt: "Open and closed sets, closure and boundary; compact sets and the Heine–Borel theorem; connected and path-connected sets, domains."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- recognise open sets, closed sets, interior, closure and boundary of a subset of $$\mathbb{C}$$;
- state and prove the Heine–Borel theorem in $$\mathbb{C}$$ using the Bolzano–Weierstrass theorem;
- prove that an open set is connected if and only if any two of its points can be joined by a polygonal path;
- check whether a given set is a *domain* (open and connected).

</div>

The main theorems of complex analysis (Cauchy's theorem, the identity principle, the maximum modulus principle) are all stated for functions defined on a *domain*. The hypothesis is not decoration: the identity principle fails on disconnected sets, and Cauchy's theorem fails on domains with holes. This lesson sets up the topological language that gives these hypotheses a precise meaning.

## Distance and discs

On $$\mathbb{C}$$ we use the distance $$d(z,w)=\lvert z-w\rvert$$. This is the Euclidean distance of $$\mathbb{R}^2$$, so every notion below agrees with the familiar one in the plane. The triangle inequality $$\lvert z-w\rvert\le\lvert z-u\rvert+\lvert u-w\rvert$$ was proved in Chapter 00.

<div class="textbook-definition" markdown="1">
**Definition 1 (Discs, circles).** For $$a\in\mathbb{C}$$ and $$r>0$$:

- the open disc $$D(a,r)=\{z:\lvert z-a\rvert<r\}$$;
- the closed disc $$\overline{D}(a,r)=\{z:\lvert z-a\rvert\le r\}$$;
- the circle $$C(a,r)=\{z:\lvert z-a\rvert=r\}$$;
- the punctured disc $$D'(a,r)=D(a,r)\setminus\{a\}$$.

The unit disc is $$\mathbb{D}=D(0,1)$$.
</div>

## Open and closed sets

<div class="textbook-definition" markdown="1">
**Definition 2 (Open set, closed set).** Let $$S\subset\mathbb{C}$$.

- A point $$a$$ is an *interior point* of $$S$$ if $$D(a,r)\subset S$$ for some $$r>0$$. The set of interior points is the *interior* $$S^\circ$$.
- $$S$$ is *open* if every point of $$S$$ is an interior point, that is $$S=S^\circ$$.
- $$S$$ is *closed* if its complement $$\mathbb{C}\setminus S$$ is open.
- A point $$a$$ is a *limit point* of $$S$$ if every punctured disc $$D'(a,r)$$ contains at least one point of $$S$$. A point of $$S$$ that is not a limit point is an *isolated point*.
- The *closure* $$\overline{S}$$ is the union of $$S$$ and its limit points; the *boundary* is $$\partial S=\overline{S}\setminus S^\circ$$.
</div>

Example: $$D(a,r)$$ is open. Indeed, if $$z\in D(a,r)$$, put $$\delta=r-\lvert z-a\rvert>0$$; for $$w\in D(z,\delta)$$ we get $$\lvert w-a\rvert\le\lvert w-z\rvert+\lvert z-a\rvert<\delta+\lvert z-a\rvert=r$$. Similarly $$\overline{D}(a,r)$$ is closed and $$\partial D(a,r)=C(a,r)$$. The upper half-plane $$\mathbb{H}=\{\operatorname{Im}z>0\}$$ is open; the real axis $$\mathbb{R}$$ is closed with empty interior. The set $$\{1/n:n\ge1\}$$ is not closed: $$0$$ is its only limit point and does not belong to it.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Properties of open sets).**

1. $$\varnothing$$ and $$\mathbb{C}$$ are both open and closed.
2. Any union of open sets is open.
3. A finite intersection of open sets is open.
4. A set is closed if and only if it contains all its limit points, that is $$S=\overline{S}$$.
</div>

<div class="textbook-proof" markdown="1">
(1) and (2) follow directly from the definition. (3): if $$z\in U_1\cap\dots\cap U_n$$ and $$D(z,r_k)\subset U_k$$, then $$D(z,\min_k r_k)$$ lies in the intersection.

(4) Suppose $$S$$ is closed and $$a\notin S$$. Since $$\mathbb{C}\setminus S$$ is open, there is $$r>0$$ with $$D(a,r)\cap S=\varnothing$$, so $$a$$ is not a limit point. Hence all limit points lie in $$S$$. Conversely, suppose $$S$$ contains all its limit points and $$a\notin S$$. Then $$a$$ is not a limit point, so $$D'(a,r)\cap S=\varnothing$$ for some $$r>0$$; since $$a\notin S$$, the whole disc $$D(a,r)$$ misses $$S$$. So $$\mathbb{C}\setminus S$$ is open.
</div>

An infinite intersection of open sets need not be open: $$\bigcap_{n\ge1}D(0,1/n)=\{0\}$$.

## Convergent sequences and completeness

<div class="textbook-definition" markdown="1">
**Definition 3 (Convergent sequence, Cauchy sequence).** A sequence $$(z_n)$$ *converges* to $$z$$ if for every $$\varepsilon>0$$ there is $$N$$ with $$\lvert z_n-z\rvert<\varepsilon$$ for all $$n\ge N$$. It is a *Cauchy sequence* if for every $$\varepsilon>0$$ there is $$N$$ with $$\lvert z_n-z_m\rvert<\varepsilon$$ for all $$m,n\ge N$$.
</div>

From $$\max(\lvert x\rvert,\lvert y\rvert)\le\lvert x+iy\rvert\le\lvert x\rvert+\lvert y\rvert$$: $$z_n\to z$$ if and only if $$\operatorname{Re}z_n\to\operatorname{Re}z$$ and $$\operatorname{Im}z_n\to\operatorname{Im}z$$; $$(z_n)$$ is Cauchy if and only if its real and imaginary parts are Cauchy. Since $$\mathbb{R}$$ is complete:

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Completeness of $$\mathbb{C}$$).** Every Cauchy sequence in $$\mathbb{C}$$ converges. Moreover, $$a\in\overline{S}$$ if and only if some sequence $$(z_n)\subset S$$ converges to $$a$$.
</div>

<div class="textbook-proof" markdown="1">
The first part was explained above. Second part: if $$a\in S$$ take the constant sequence; if $$a$$ is a limit point, choose $$z_n\in D'(a,1/n)\cap S$$, so $$\lvert z_n-a\rvert<1/n$$. Conversely, if $$z_n\in S$$, $$z_n\to a$$ and $$a\notin S$$, then every punctured disc $$D'(a,r)$$ contains the $$z_n$$ for large $$n$$, so $$a$$ is a limit point.
</div>

## Compact sets and the Heine–Borel theorem

<div class="textbook-definition" markdown="1">
**Definition 4 (Compact).** A set $$K\subset\mathbb{C}$$ is *compact* if every open cover of $$K$$ (a family of open sets whose union contains $$K$$) has a finite subcover. $$K$$ is *sequentially compact* if every sequence in $$K$$ has a subsequence converging to a point of $$K$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Bolzano–Weierstrass).** Every bounded sequence in $$\mathbb{C}$$ has a convergent subsequence.
</div>

<div class="textbook-proof" markdown="1">
If $$\lvert z_n\rvert\le M$$, then $$(\operatorname{Re}z_n)$$ is bounded in $$\mathbb{R}$$, so by the Bolzano–Weierstrass theorem on $$\mathbb{R}$$ there is a subsequence $$(z_{n_k})$$ whose real parts converge. The imaginary parts of this subsequence are still bounded, so a further subsequence has convergent imaginary parts; its real parts still converge. By the remark after Definition 3, the second subsequence converges.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Heine–Borel).** For $$K\subset\mathbb{C}$$ the following are equivalent:

1. $$K$$ is closed and bounded;
2. $$K$$ is sequentially compact;
3. $$K$$ is compact.
</div>

<div class="textbook-proof" markdown="1">
**Proof idea.** (1)⇒(2) is Bolzano–Weierstrass plus closedness. To pass from sequences to open covers we need a "Lebesgue number": every small enough disc around a point of $$K$$ fits inside one set of the cover. (3)⇒(1) uses two concrete covers.

(1)⇒(2). A sequence in $$K$$ is bounded, so it has a subsequence converging to some $$a$$; by Theorem 2, $$a\in\overline{K}=K$$.

(2)⇒(3). Let $$\{U_\alpha\}$$ be an open cover of $$K$$. *Step 1: there is $$\rho>0$$ such that for every $$z\in K$$ the disc $$D(z,\rho)$$ lies in some $$U_\alpha$$.* If not, for each $$n$$ there is $$z_n\in K$$ such that $$D(z_n,1/n)$$ lies in no $$U_\alpha$$. Take a subsequence $$z_{n_k}\to a\in K$$; then $$a\in U_\beta$$ for some $$\beta$$ and $$D(a,r)\subset U_\beta$$. For large $$k$$, $$\lvert z_{n_k}-a\rvert<r/2$$ and $$1/n_k<r/2$$, so $$D(z_{n_k},1/n_k)\subset D(a,r)\subset U_\beta$$, a contradiction. *Step 2.* Pick $$w_1\in K$$; if $$D(w_1,\rho)\not\supset K$$ pick $$w_2\in K\setminus D(w_1,\rho)$$, and so on, $$w_{m+1}\in K\setminus\bigcup_{j\le m}D(w_j,\rho)$$. The chosen points are at least $$\rho$$ apart, so no subsequence is Cauchy; by (2) the process must stop after finitely many steps $$m$$. Then $$K\subset\bigcup_{j\le m}D(w_j,\rho)$$, and each $$D(w_j,\rho)$$ lies in some $$U_{\alpha_j}$$: a finite subcover.

(3)⇒(1). The discs $$D(0,n)$$, $$n\ge1$$, cover $$K$$; a finite subcover gives $$K\subset D(0,N)$$, so $$K$$ is bounded. If $$a\notin K$$, the open sets $$U_n=\{z:\lvert z-a\rvert>1/n\}$$ cover $$K$$; a finite subcover gives $$K\subset U_N$$, that is $$D(a,1/N)\cap K=\varnothing$$. So the complement of $$K$$ is open and $$K$$ is closed.
</div>

Closed discs, circles, segments and finite sets are compact. The open disc $$\mathbb{D}$$ is not: the sequence $$1-1/n$$ has no subsequence converging in $$\mathbb{D}$$; $$\mathbb{R}$$ is not compact because it is unbounded.

<div class="textbook-theorem" markdown="1">
**Corollary 5 (Cantor, nested compact sets).** If $$K_1\supset K_2\supset\cdots$$ are nonempty compact sets, then $$\bigcap_n K_n\ne\varnothing$$. If moreover $$\operatorname{diam}K_n\to0$$, the intersection is a single point.
</div>

<div class="textbook-proof" markdown="1">
Choose $$z_n\in K_n\subset K_1$$. By Theorem 4 a subsequence converges to some $$a\in K_1$$. For each $$m$$, the terms with index $$\ge m$$ lie in the closed set $$K_m$$, so $$a\in K_m$$. Hence $$a$$ lies in the intersection. If $$a,b$$ both lie in it, then $$\lvert a-b\rvert\le\operatorname{diam}K_n\to0$$.
</div>

This corollary will be one of the main steps in the proof of the Cauchy–Goursat theorem in Chapter 04 (repeatedly splitting a triangle into four smaller ones).

## Connectedness and domains

<div class="textbook-definition" markdown="1">
**Definition 5 (Connected, path-connected, domain).**

- A set $$S$$ is *disconnected* if there are open sets $$U,V$$ with $$S\subset U\cup V$$, $$S\cap U\ne\varnothing$$, $$S\cap V\ne\varnothing$$ and $$S\cap U\cap V=\varnothing$$. Otherwise $$S$$ is *connected*.
- $$S$$ is *path-connected* if for all $$z,w\in S$$ there is a continuous map $$\gamma:[0,1]\to S$$ with $$\gamma(0)=z$$, $$\gamma(1)=w$$.
- A *domain* is a nonempty open connected set.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 6 (Connected open sets are polygonally connected).** Let $$\Omega\subset\mathbb{C}$$ be open and nonempty. The following are equivalent:

1. $$\Omega$$ is connected;
2. $$\Omega$$ is path-connected;
3. any two points of $$\Omega$$ can be joined by a polygonal path in $$\Omega$$ whose segments are parallel to the coordinate axes.
</div>

<div class="textbook-proof" markdown="1">
(3)⇒(2) is clear. (2)⇒(1): suppose $$\Omega\subset U\cup V$$ as in the definition, take $$z\in\Omega\cap U$$, $$w\in\Omega\cap V$$ and a path $$\gamma$$ joining them. Put $$A=\{t\in[0,1]:\gamma(t)\in U\}$$, $$B=\{t:\gamma(t)\in V\}$$. Since $$\gamma$$ is continuous, $$A,B$$ are open in $$[0,1]$$, disjoint, nonempty, with union $$[0,1]$$. This contradicts the connectedness of $$[0,1]$$ (if $$0\in A$$, put $$s=\sup\{t:[0,t]\subset A\}$$; $$s$$ cannot lie in $$A$$ because $$A$$ is open, nor in $$B$$ because $$B$$ is open).

(1)⇒(3). Fix $$z_0\in\Omega$$ and let $$U$$ be the set of points of $$\Omega$$ that can be joined to $$z_0$$ by a polygonal path as in (3), $$V=\Omega\setminus U$$. If $$z\in\Omega$$ and $$D(z,r)\subset\Omega$$, every point $$w$$ of the disc can be joined to $$z$$ by two segments (horizontal, then vertical) inside the disc. Hence: if $$z\in U$$ the whole disc lies in $$U$$; if $$z\in V$$ the whole disc lies in $$V$$. So $$U,V$$ are open, disjoint, with union $$\Omega$$, and $$z_0\in U$$. Since $$\Omega$$ is connected, $$V=\varnothing$$.
</div>

For sets that are not open, connected does not imply path-connected: the topologist's sine curve $$\{x+i\sin(1/x):0<x\le1\}\cup\{iy:-1\le y\le1\}$$ is connected but not path-connected. We shall work almost only with open sets, so this does not arise.

<div class="textbook-theorem" markdown="1">
**Corollary 7 (Zero partial derivatives on a domain).** If $$u:\Omega\to\mathbb{R}$$ satisfies $$u_x=u_y=0$$ everywhere on a domain $$\Omega$$, then $$u$$ is constant.
</div>

<div class="textbook-proof" markdown="1">
On a horizontal segment in $$\Omega$$, $$u$$ is a function of one variable with derivative $$u_x=0$$, hence constant by the mean value theorem; likewise on vertical segments. By Theorem 6 any two points are joined by a polygonal path made of such segments, so $$u$$ takes the same value at both.
</div>

This corollary is used in Chapter 02: a holomorphic function with zero derivative on a domain is constant. On a disconnected set the conclusion fails: the function equal to $$0$$ on $$D(0,1)$$ and $$1$$ on $$D(3,1)$$ has zero partial derivatives but is not constant.

<div class="textbook-definition" markdown="1">
**Definition 6 (Connected components).** The connected component of an open set $$\Omega$$ containing $$z$$ is the union of all connected subsets of $$\Omega$$ containing $$z$$. Each component of an open set is a domain, and an open set in $$\mathbb{C}$$ has at most countably many components (each contains a point with rational coordinates).
</div>

## Examples

<div class="textbook-example" markdown="1">
**Example 1.** The set $$S=\{z:\lvert z-1\rvert<\lvert z+1\rvert\}$$. With $$z=x+iy$$: $$(x-1)^2+y^2<(x+1)^2+y^2\iff x>0$$. So $$S$$ is the right half-plane $$\{\operatorname{Re}z>0\}$$: open (the preimage of an open interval under the continuous function $$\operatorname{Re}$$) and convex, hence connected. $$S$$ is a domain; $$\partial S$$ is the imaginary axis.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** The annulus $$A=\{1<\lvert z\rvert<2\}$$ is a domain: it is open, and two points $$r_1e^{i\theta_1}$$, $$r_2e^{i\theta_2}$$ are joined by an arc of the circle of radius $$r_1$$ followed by a segment on the ray $$\arg z=\theta_2$$. Its boundary is $$C(0,1)\cup C(0,2)$$. The set $$\{\lvert z\rvert\ne1\}$$ is open but not connected: $$U=\mathbb{D}$$ and $$V=\{\lvert z\rvert>1\}$$ separate it.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** The slit plane $$\mathbb{C}\setminus(-\infty,0]$$ is a domain; it will be the domain of the principal branch $$\operatorname{Log}z$$ in Chapter 03. Every point $$z$$ in it is joined to $$1$$ by the segment $$[1,z]$$ (the set is star-shaped with respect to $$1$$).
</div>

## Interactive

The tab "Open sets and domains" tests whether a point is an interior point: drag the point $$z$$ and watch the largest disc around $$z$$ that stays inside the set.

{% include interactive-frame.html
  title="Open sets, boundary and domains"
  description="Choose a set and drag z; the gold disc is the largest disc centred at z inside the set."
  path="interactives/chapter01/topology_sphere.html?tab=sets&lang=en"
  height="660px"
%}

## Exercises

1. Find the interior, closure and boundary of $$S=\{z:0<\lvert z\rvert\le1\}\cup\{2\}$$. Which points of $$S$$ are isolated?
2. Prove that $$\{z:\operatorname{Re}z\cdot\operatorname{Im}z>1\}$$ is open but not connected.
3. Prove that a union of two compact sets is compact and that an intersection of compact sets is compact.
4. Let $$K$$ be compact, $$F$$ closed, $$K\cap F=\varnothing$$. Prove $$\inf\{\lvert z-w\rvert:z\in K,w\in F\}>0$$. Give a counterexample when both sets are only closed.
5. Prove that if $$S$$ is connected and $$S\subset T\subset\overline{S}$$, then $$T$$ is connected.
6. A nonempty set that is both open and closed in $$\mathbb{C}$$ equals $$\mathbb{C}$$. Why?

<details markdown="1">
<summary>Answers and hints</summary>

1. $$S^\circ=D'(0,1)$$; $$\overline{S}=\overline{D}(0,1)\cup\{2\}$$; $$\partial S=\{0\}\cup C(0,1)\cup\{2\}$$. The only isolated point is $$2$$.
2. The set is the preimage of $$(1,\infty)$$ under the continuous function $$xy$$, so it is open. It lies in $$\{xy>0\}$$, the union of the first and third quadrants; $$U=\{x>0,y>0\}$$ and $$V=\{x<0,y<0\}$$ separate it, and both parts are nonempty (they contain $$2+2i$$ and $$-2-2i$$).
3. Use Theorem 4: a union of two closed bounded sets is closed and bounded; an intersection of closed sets is closed, and it is bounded because it lies in one compact set.
4. The function $$d(z)=\inf_{w\in F}\lvert z-w\rvert$$ is continuous (indeed $$\lvert d(z)-d(z')\rvert\le\lvert z-z'\rvert$$) and positive on $$K$$ because $$F$$ is closed; a continuous function on a compact set attains its minimum (proved in lesson 01-03), and this minimum is positive. Counterexample: $$F_1=\mathbb{R}$$ and $$F_2=\{x+i/x:x>0\}$$ are closed, disjoint, at distance $$0$$.
5. If $$U,V$$ separate $$T$$ they separate $$S$$, unless $$S$$ lies entirely in one of them, say $$U$$. Then $$S\cap V=\varnothing$$, and since $$V$$ is open, $$\overline{S}\cap V=\varnothing$$, so $$T\cap V=\varnothing$$, a contradiction.
6. $$\mathbb{C}$$ is connected (convex, hence path-connected). If $$\Omega\ne\mathbb{C}$$, then $$\Omega$$ and $$\mathbb{C}\setminus\Omega$$ are two disjoint nonempty open sets covering $$\mathbb{C}$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Open set: every point has a disc inside the set. Closed set: contains all its limit points, equivalently the limits of all convergent sequences in the set.
- Heine–Borel: in $$\mathbb{C}$$, compact ⇔ sequentially compact ⇔ closed and bounded. Nested compact sets have nonempty intersection.
- For open sets: connected ⇔ path-connected ⇔ polygonally connected. A domain is a connected open set.

</div>

The next lesson uses the completeness of $$\mathbb{C}$$ to study complex sequences and series.
