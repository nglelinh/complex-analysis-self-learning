---
layout: post
title: "Homotopy and the General Form of Cauchy's Theorem"
chapter: '04'
order: 6
lang: en
categories:
- chapter04
lesson_type: required
excerpt: "Two closed paths that are homotopic in a domain of holomorphy give the same integral; simply connected domains, where every holomorphic function has a primitive and every nonvanishing function has a branch of the logarithm; the cycle (Dixon) form of Cauchy's theorem in terms of winding numbers."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- define a homotopy between closed paths and a simply connected domain;
- prove that homotopic closed paths give the same integral of a holomorphic function;
- move a contour onto small circles around the singular points;
- state the cycle form of Cauchy's theorem and check its hypothesis with winding numbers.

</div>

Cauchy's theorem on star-shaped domains (lesson 04-04) covers discs, but not annuli, the plane minus a few points, or a U-shaped domain. Two natural questions: (1) on an arbitrary domain, when do two closed paths give the same integral for every holomorphic function? (2) On which domains is the integral over every closed path $$0$$? The first answer uses homotopy, the second uses winding numbers.

## Homotopy

<div class="textbook-definition" markdown="1">
**Definition 1 (Homotopy of closed paths).** Two closed paths $$\gamma_0,\gamma_1:[\alpha,\beta]\to\Omega$$ are *homotopic in $$\Omega$$* if there is a continuous map $$H:[0,1]\times[\alpha,\beta]\to\Omega$$ with

$$
H(0,t)=\gamma_0(t),\qquad H(1,t)=\gamma_1(t),\qquad H(s,\alpha)=H(s,\beta)\ \ \forall s .
$$

Each $$\gamma_s=H(s,\cdot)$$ is a closed path in $$\Omega$$; $$\gamma_0$$ deforms continuously into $$\gamma_1$$ without leaving $$\Omega$$. A closed path homotopic to a constant path is called *contractible*.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** In $$\mathbb{C}\setminus\{0\}$$, the boundary $$\gamma$$ of the square with vertices $$\pm1\pm i$$ is homotopic to $$C(0,1)$$ (reparametrized by angle) via $$H(s,t)=(1-s)\gamma(t)+s\dfrac{\gamma(t)}{\lvert\gamma(t)\rvert}$$: the points $$\gamma(t)$$ and $$\gamma(t)/\lvert\gamma(t)\rvert$$ lie on the same ray from the origin, so every point between them is nonzero.
</div>

## Cauchy's theorem, homotopy form

We need a lemma: two closed paths that are close enough give the same integral.

<div class="textbook-lemma" markdown="1">
**Lemma 1.** Let $$f$$ be holomorphic on $$\Omega$$ and $$\gamma_0,\gamma_1:[\alpha,\beta]\to\Omega$$ closed. Suppose there are a partition $$\alpha=t_0<\dots<t_m=\beta$$ and discs $$D_0,\dots,D_{m-1}\subset\Omega$$ with $$\gamma_0([t_j,t_{j+1}])\cup\gamma_1([t_j,t_{j+1}])\subset D_j$$. Then $$\oint_{\gamma_0}f\,dz=\oint_{\gamma_1}f\,dz$$.
</div>

<div class="textbook-proof" markdown="1">
By lesson 04-04, $$f$$ has a primitive $$F_j$$ on each disc $$D_j$$. Let $$z_j=\gamma_0(t_j)$$, $$w_j=\gamma_1(t_j)$$, and set $$D_m=D_0$$, $$F_m=F_0$$. For $$1\le j\le m$$, $$D_{j-1}\cap D_j$$ is an intersection of two convex sets, hence convex and connected, and contains $$z_j,w_j$$; on it $$F_j-F_{j-1}$$ has derivative $$0$$ and so is constant. Therefore

$$
F_{j-1}(w_j)-F_{j-1}(z_j)=F_j(w_j)-F_j(z_j).
$$

By Theorem 1 of lesson 04-02,

$$
\oint_{\gamma_1}f\,dz-\oint_{\gamma_0}f\,dz=\sum_{j=0}^{m-1}\Big(\big[F_j(w_{j+1})-F_j(z_{j+1})\big]-\big[F_j(w_j)-F_j(z_j)\big]\Big).
$$

Using the identity above to replace $$F_j$$ by $$F_{j+1}$$ in the first bracket, the sum telescopes, leaving $$\big[F_m(w_m)-F_m(z_m)\big]-\big[F_0(w_0)-F_0(z_0)\big]=0$$ because $$w_m=w_0$$, $$z_m=z_0$$, $$F_m=F_0$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Cauchy, homotopy form).** Let $$f$$ be holomorphic on $$\Omega$$. If $$\gamma_0,\gamma_1$$ are closed paths homotopic in $$\Omega$$, then

$$
\oint_{\gamma_0}f(z)\,dz=\oint_{\gamma_1}f(z)\,dz .
$$

In particular, if $$\gamma$$ is contractible in $$\Omega$$ then $$\oint_\gamma f\,dz=0$$.
</div>

*Proof idea.* The image of the homotopy is compact and has positive distance from the boundary of $$\Omega$$. By uniform continuity, two paths $$\gamma_s,\gamma_{s'}$$ with $$s,s'$$ close satisfy Lemma 1. Divide $$[0,1]$$ into finitely many small steps.

<div class="textbook-proof" markdown="1">
Let $$K=H([0,1]\times[\alpha,\beta])$$, a compact set. Choose $$\varepsilon>0$$ with $$D(z,3\varepsilon)\subset\Omega$$ for all $$z\in K$$ (if $$\Omega\ne\mathbb{C}$$, take $$3\varepsilon<\operatorname{dist}(K,\mathbb{C}\setminus\Omega)$$, which is positive because $$K$$ is compact). $$H$$ is uniformly continuous, so there is $$\delta>0$$ such that $$\lvert s-s'\rvert<\delta$$ and $$\lvert t-t'\rvert<\delta$$ imply $$\lvert H(s,t)-H(s',t')\rvert<\varepsilon$$. Choose a partition $$t_j$$ of $$[\alpha,\beta]$$ with mesh less than $$\delta$$. For $$\lvert s-s'\rvert<\delta$$ let $$D_j=D(H(s,t_j),2\varepsilon)\subset\Omega$$; all points $$\gamma_s(t)$$ and $$\gamma_{s'}(t)$$ with $$t\in[t_j,t_{j+1}]$$ are within $$2\varepsilon$$ of $$H(s,t_j)$$. Lemma 1 gives $$\oint_{\gamma_s}f=\oint_{\gamma_{s'}}f$$. Divide $$[0,1]$$ by $$0=s_0<\dots<s_N=1$$ with mesh less than $$\delta$$ and chain the equalities.

Here we assumed each $$\gamma_s$$ is piecewise smooth. In general, when the $$\gamma_s$$ are only continuous, replace each intermediate $$\gamma_s$$ by the polygon through the points $$\gamma_s(t_j)$$; it still satisfies Lemma 1 with the same discs.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** By Example 1 and Theorem 2, the integral of $$1/z$$ over the boundary of the square with vertices $$\pm1\pm i$$ equals $$\oint_{C(0,1)}dz/z=2\pi i$$ (a numerical computation over the four sides also gives $$6.28319i$$). Similarly, the boundary of the square with vertices $$\pm2\pm2i$$ gives $$\oint\frac{dz}{z-1}=2\pi i$$.
</div>

## Simply connected domains

<div class="textbook-definition" markdown="1">
**Definition 2 (Simply connected domain).** A domain $$\Omega$$ is *simply connected* if every closed path in $$\Omega$$ is contractible in $$\Omega$$.
</div>

A domain star-shaped with respect to $$z_*$$ is simply connected: $$H(s,t)=z_*+(1-s)\big(\gamma(t)-z_*\big)$$ contracts $$\gamma$$ to $$z_*$$ along segments. $$\mathbb{C}\setminus\{0\}$$ and annuli are not simply connected: if $$C(0,r)$$ were contractible, then $$\oint_{C(0,r)}dz/z=0$$, a contradiction.

<div class="textbook-theorem" markdown="1">
**Corollary 3.** Let $$\Omega$$ be simply connected and $$f$$ holomorphic on $$\Omega$$.

1. $$\oint_\gamma f\,dz=0$$ for every closed path $$\gamma$$ in $$\Omega$$, and $$f$$ has a primitive on $$\Omega$$.
2. If $$0\notin\Omega$$, there is a branch of $$\log z$$ on $$\Omega$$.
</div>

<div class="textbook-proof" markdown="1">
(1) Theorem 2 and Theorem 3 of lesson 04-02. (2) Repeat the proof of Corollary 3 of lesson 04-04 with a primitive $$F$$ of $$1/z$$ in place of the integral along a segment: $$L=F-F(z_*)+c$$ with $$e^c=z_*$$.
</div>

This is the promise made in lesson 03-03: on a simply connected domain not containing $$0$$, a branch of $$\log$$ always exists. For example, the plane minus a spiral from $$0$$ to infinity is simply connected, although not star-shaped.

## The cycle form of Cauchy's theorem

Homotopy is not easy to check in practice, and it does not apply to integrals over several paths at once (such as the two boundary circles of an annulus). The following form only requires computing winding numbers.

<div class="textbook-definition" markdown="1">
**Definition 3 (Cycle).** A *cycle* $$\Gamma=\gamma_1+\dots+\gamma_k$$ is a formal sum of closed paths (integer coefficients allowed, such as $$-\gamma$$ for a reversed path). Define $$\oint_\Gamma f\,dz=\sum_j\oint_{\gamma_j}f\,dz$$ and $$n(\Gamma,a)=\sum_jn(\gamma_j,a)$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 4 (Cauchy, cycle form).** Let $$\Omega$$ be open and $$\Gamma$$ a cycle in $$\Omega$$ with $$n(\Gamma,a)=0$$ for all $$a\notin\Omega$$. Then for every $$f$$ holomorphic on $$\Omega$$:

$$
\oint_\Gamma f(z)\,dz=0,
$$

and for every $$z\in\Omega\setminus\Gamma^*$$:

$$
n(\Gamma,z)f(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}\,dw .
$$

</div>

The proof (following J. D. Dixon, 1971) uses Cauchy's integral formula for discs and Liouville's theorem, so it is given in lesson 05-01. The condition "$$n(\Gamma,a)=0$$ for all $$a\notin\Omega$$" says that $$\Gamma$$ does not wind around any hole of $$\Omega$$. The counterexample $$1/z$$ on $$C(0,1)$$ violates exactly this condition at $$a=0$$.

<div class="textbook-example" markdown="1">
**Example 3 (an annulus).** Let $$A=\{\tfrac12<\lvert z\rvert<3\}$$ and $$\Gamma=C(0,2)-C(0,1)$$. For $$\lvert a\rvert\le\tfrac12$$: $$n(\Gamma,a)=1-1=0$$; for $$\lvert a\rvert\ge3$$: $$0-0=0$$. Theorem 4 gives $$\oint_{C(0,2)}f\,dz=\oint_{C(0,1)}f\,dz$$ for every $$f$$ holomorphic on $$A$$. For instance $$f(z)=e^{1/z}=\sum_{n\ge0}\frac{z^{-n}}{n!}$$ converges uniformly on each circle $$C(0,r)$$; integrating term by term (Corollary 4 and Theorem 2 of lesson 04-01) keeps only the term $$n=1$$, so $$\oint_{C(0,r)}e^{1/z}\,dz=2\pi i$$ for every $$r>0$$, as Theorem 4 predicts.
</div>

<div class="textbook-example" markdown="1">
**Example 4 (moving onto small circles).** Let $$f(z)=\dfrac1{z(z-1)(z-2)}=\dfrac1{2z}-\dfrac1{z-1}+\dfrac1{2(z-2)}$$. For a closed $$\gamma$$ avoiding $$0,1,2$$, by lesson 04-05,

$$
\oint_\gamma f\,dz=2\pi i\Big(\tfrac12n(\gamma,0)-n(\gamma,1)+\tfrac12n(\gamma,2)\Big).
$$

$$C(0,3)$$ gives $$2\pi i(\tfrac12-1+\tfrac12)=0$$; $$C(0,\tfrac32)$$ gives $$2\pi i(\tfrac12-1)=-\pi i$$. More generally, if $$\gamma$$ winds $$n_k$$ times around each singular point $$a_k$$, the cycle $$\gamma-\sum_kn_kC(a_k,r)$$ (with small $$r$$) satisfies the hypothesis of Theorem 4 on $$\mathbb{C}\setminus\{a_k\}$$, so the integral over $$\gamma$$ equals the sum of the integrals over the small circles. This is the framework of the residue theorem in Chapter 07.
</div>

## Interactive

The "Deforming the curve" tab deforms a closed curve from a small circle around $$0$$ into a large flower-shaped curve. There are two singular points: $$0$$ and a draggable point $$b$$. The value $$\frac1{2\pi i}\oint f\,dz$$ changes only when the curve sweeps across $$b$$.

{% include interactive-frame.html
  title="Deforming the curve"
  description="Drag the slider s to deform the curve; the integral stays the same until the curve sweeps across the singular point b."
  path="interactives/chapter04/contour.html?tab=homotopy&lang=en"
  height="660px"
%}

## Exercises

1. Prove that every convex domain is simply connected. Is $$\mathbb{C}\setminus[-1,1]$$ simply connected?
2. Compute the integral of $$\dfrac{1}{z-1}$$ over the boundary of the square with vertices $$\pm2\pm2i$$ using a homotopy to $$C(1,1)$$.
3. Compute $$\oint_{C(0,r)}z^2e^{1/z}\,dz$$ for $$r>0$$.
4. Let $$\Gamma=C(1,\tfrac12)-C(-1,\tfrac12)$$. Compute $$n(\Gamma,1)$$, $$n(\Gamma,-1)$$ and $$\oint_\Gamma\dfrac{dz}{z^2-1}$$.
5. With $$\Omega=\mathbb{C}\setminus\{0,1,2\}$$ and $$f$$ as in Example 4, find a closed path $$\gamma$$ in $$\Omega$$ winding around all three points with $$\oint_\gamma f\,dz=0$$. Does this mean $$\gamma$$ is contractible?
6. Prove: if $$\Omega$$ is simply connected and $$\gamma$$ is a closed path in $$\Omega$$, then $$n(\gamma,a)=0$$ for all $$a\notin\Omega$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. A convex domain is star-shaped with respect to every point, hence simply connected. $$\mathbb{C}\setminus[-1,1]$$ is not: $$C(0,2)$$ lies in it and $$\oint_{C(0,2)}dz/z=2\pi i\ne0$$, while $$1/z$$ is holomorphic on this domain.
2. $$H(s,t)=(1-s)\gamma(t)+s\Big(1+\dfrac{\gamma(t)-1}{\lvert\gamma(t)-1\rvert}\Big)$$ avoids $$1$$ (same reason as Example 1). The result is $$2\pi i$$.
3. $$z^2e^{1/z}=\sum_n\frac{z^{2-n}}{n!}$$; the $$z^{-1}$$ term corresponds to $$n=3$$, coefficient $$\tfrac16$$. The integral is $$\tfrac{2\pi i}{6}=\tfrac{\pi i}3$$.
4. $$n(\Gamma,1)=1$$, $$n(\Gamma,-1)=-1$$. By Example 4 of lesson 04-05: $$\pi i\big(1-(-1)\big)=2\pi i$$.
5. $$\gamma=C(0,3)$$ gives $$0$$. No: $$\oint_{C(0,3)}\frac{dz}{z}=2\pi i\ne0$$, so $$C(0,3)$$ is not contractible in $$\Omega$$. A zero integral for one particular function does not imply a homotopy.
6. For $$a\notin\Omega$$, $$\frac1{z-a}$$ is holomorphic on $$\Omega$$; by Corollary 3, $$\oint_\gamma\frac{dz}{z-a}=0$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Two closed paths homotopic in $$\Omega$$ give the same integral for every function holomorphic on $$\Omega$$.
- Simply connected domain: every closed path is contractible; there every holomorphic function has a primitive and (if $$0\notin\Omega$$) $$\log z$$ has a branch.
- **Cycle form:** if $$n(\Gamma,a)=0$$ for all $$a\notin\Omega$$ then $$\oint_\Gamma f\,dz=0$$ (proof in lesson 05-01).
- Move the contour onto small circles around the singular points, each counted by its winding number.

</div>
