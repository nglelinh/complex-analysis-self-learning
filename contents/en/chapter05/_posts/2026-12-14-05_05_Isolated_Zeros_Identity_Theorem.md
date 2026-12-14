---
layout: post
title: "Isolated Zeros and the Identity Theorem"
chapter: '05'
order: 5
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The order of a zero; the zeros of a holomorphic function that is not identically 0 are isolated; two holomorphic functions that agree on a set with a limit point in the domain agree on the whole domain; identities true on the real axis remain true in the complex plane."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- compute the order of a zero from the Taylor series or from derivatives;
- prove that the zeros of a holomorphic function that is not identically $$0$$ on a domain are isolated;
- use the identity theorem to extend identities from $$\mathbb{R}$$ to $$\mathbb{C}$$ and to show a function cannot exist;
- explain the roles of the hypotheses "connected domain" and "limit point inside the domain".

</div>

A smooth function on $$\mathbb{R}$$ can vanish on the whole half-line $$(-\infty,0]$$ and still be nonzero on $$(0,\infty)$$, for example $$e^{-1/x}$$ for $$x>0$$ and $$0$$ for $$x\le0$$. For a holomorphic function, knowing that it vanishes on a sequence of points converging inside the domain is enough to know it vanishes everywhere. The reason is the Taylor series: holomorphic functions are far more constrained than smooth ones.

## The order of a zero

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Local structure of zeros).** Let $$f$$ be holomorphic on a disc $$D(a,R)$$, $$f(a)=0$$, and $$f$$ not identically $$0$$ on $$D(a,R)$$. Then there are a unique integer $$m\ge1$$ and a function $$g$$ holomorphic on $$D(a,R)$$ with

$$
f(z)=(z-a)^m g(z),\qquad g(a)\ne0 .
$$

The number $$m$$ is the smallest index with $$f^{(m)}(a)\ne0$$.
</div>

<div class="textbook-proof" markdown="1">
By lesson 05-02, $$f(z)=\sum_{n\ge0}c_n(z-a)^n$$ on $$D(a,R)$$. If every $$c_n=0$$ then $$f\equiv0$$ on $$D(a,R)$$, contrary to assumption. Let $$m$$ be the smallest index with $$c_m\ne0$$; $$m\ge1$$ because $$c_0=f(a)=0$$. Put $$g(z)=\sum_{n\ge m}c_n(z-a)^{n-m}$$: this series has the same radius of convergence, so $$g$$ is holomorphic on $$D(a,R)$$, $$g(a)=c_m\ne0$$ and $$f=(z-a)^mg$$. Uniqueness: if $$(z-a)^mg=(z-a)^kh$$ with $$k<m$$, then $$h(z)=(z-a)^{m-k}g(z)$$ for $$z\ne a$$; letting $$z\to a$$ gives $$h(a)=0$$, a contradiction.
</div>

<div class="textbook-definition" markdown="1">
**Definition 1 (Order of a zero).** The number $$m$$ in Theorem 1 is the *order* of the zero $$a$$, written $$\operatorname{ord}_a f$$. A zero of order $$1$$ is called *simple*.
</div>

<div class="textbook-example" markdown="1">
**Example 1.** From the Taylor series at $$0$$:

- $$\sin z-z=-\frac{z^3}{6}+\frac{z^5}{120}-\cdots$$: order $$3$$.
- $$1-\cos z=\frac{z^2}{2}-\frac{z^4}{24}+\cdots$$: order $$2$$.
- $$\sin z-z\cos z=\frac{z^3}{3}-\frac{z^5}{30}+\cdots$$: order $$3$$.
- $$(e^z-1)^2$$ at $$2\pi i$$: $$e^z-1=e^{z-2\pi i}-1=(z-2\pi i)+\cdots$$ has a simple zero, so the square has order $$2$$.

</div>

<div class="textbook-theorem" markdown="1">
**Corollary 2 (Isolated zeros).** With $$f$$ and $$a$$ as in Theorem 1, there is $$\delta>0$$ such that $$f(z)\ne0$$ for $$0<\lvert z-a\rvert<\delta$$.
</div>

<div class="textbook-proof" markdown="1">
$$g$$ is continuous with $$g(a)\ne0$$, so $$g\ne0$$ on a disc $$D(a,\delta)$$. There $$f(z)=(z-a)^mg(z)=0$$ only when $$z=a$$.
</div>

## The identity theorem

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Identity theorem).** Let $$\Omega$$ be a domain (open and connected) and $$f,g$$ holomorphic on $$\Omega$$. If the set $$\{z\in\Omega:f(z)=g(z)\}$$ has a limit point in $$\Omega$$, then $$f\equiv g$$ on $$\Omega$$.
</div>

*Proof idea.* Consider $$h=f-g$$. The set of points where $$h$$ and all its derivatives vanish is open (by the Taylor series) and closed (by continuity). It is nonempty by Corollary 2. The domain is connected, so that set is all of $$\Omega$$.

<div class="textbook-proof" markdown="1">
Put $$h=f-g$$ and $$U=\{z\in\Omega:h^{(n)}(z)=0\ \forall n\ge0\}$$.

*$$U$$ is closed in $$\Omega$$*: $$U=\bigcap_n\{h^{(n)}=0\}$$ is an intersection of relatively closed sets, since each $$h^{(n)}$$ is continuous.

*$$U$$ is open*: if $$a\in U$$ and $$D(a,r)\subset\Omega$$, the Taylor series of $$h$$ at $$a$$ has all coefficients $$0$$, so $$h\equiv0$$ on $$D(a,r)$$ (lesson 05-02), hence $$D(a,r)\subset U$$.

*$$U\ne\varnothing$$*: let $$a\in\Omega$$ be a limit point of the zero set of $$h$$. By continuity $$h(a)=0$$, and $$a$$ is not an isolated zero. If $$h$$ were not identically $$0$$ on a disc $$D(a,r)\subset\Omega$$, Corollary 2 would make $$a$$ isolated, a contradiction. So $$h\equiv0$$ on $$D(a,r)$$ and $$a\in U$$.

$$\Omega$$ is connected and $$U$$ is open, closed and nonempty, so $$U=\Omega$$ (lesson 01-01).
</div>

<div class="textbook-statement" markdown="1">
**Frequently used consequences.**

1. The zero set of a holomorphic function that is not identically $$0$$ on a domain has no limit point in the domain. Each compact set contains finitely many zeros, and the zero set is countable.
2. If $$h^{(n)}(a)=0$$ for all $$n$$ at one point $$a$$ of a domain, then $$h\equiv0$$.
3. A holomorphic function on a domain containing a segment of $$\mathbb{R}$$ is determined by its values on that segment.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (identities move from $$\mathbb{R}$$ to $$\mathbb{C}$$).** The function $$h(z)=\sin^2z+\cos^2z-1$$ is entire and vanishes on $$\mathbb{R}$$, so $$h\equiv0$$ on $$\mathbb{C}$$. For the addition formula $$e^{z+w}=e^ze^w$$: fix $$w\in\mathbb{R}$$; both sides are entire in $$z$$ and agree for $$z\in\mathbb{R}$$, so they agree for all $$z\in\mathbb{C}$$. Now fix $$z\in\mathbb{C}$$ and regard both sides as functions of $$w$$: they agree for $$w\in\mathbb{R}$$, so they agree for all $$w$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (a function that does not exist).** There is no $$f$$ holomorphic on $$\mathbb{D}$$ with $$f(\tfrac1n)=\frac{(-1)^n}{n}$$ for all $$n\ge2$$. Indeed, for even $$n$$, $$f(\tfrac1n)=\tfrac1n$$, so $$f$$ agrees with $$z$$ on the sequence $$\tfrac1{2k}\to0\in\mathbb{D}$$, forcing $$f(z)=z$$. But then $$f(\tfrac13)=\tfrac13\ne-\tfrac13$$.
</div>

**Counterexample 1: the limit point must lie in the domain.** $$\sin(1/z)$$ is holomorphic on $$\mathbb{C}\setminus\{0\}$$ with zeros $$\frac{1}{k\pi}\to0$$, but it is not identically $$0$$. No contradiction: the limit point $$0$$ is not in the domain.

**Counterexample 2: the domain must be connected.** On $$\Omega=\mathbb{D}\cup D(3,1)$$, the function equal to $$0$$ on $$\mathbb{D}$$ and $$1$$ on $$D(3,1)$$ is holomorphic, has infinitely many zeros accumulating in $$\Omega$$, but is not identically $$0$$.

## Interactive

The "Zeros" tab uses domain colouring: each colour is a value of $$\arg f$$. Around a zero of order $$m$$, the colour wheel turns exactly $$m$$ times. For $$\sin(1/z)$$, zoom in near $$0$$ to see the zeros pile up at the origin.

{% include interactive-frame.html
  title="Zeros and order"
  description="Domain colouring by arg f; count the colour turns around each zero to read its order."
  path="interactives/chapter05/cauchy.html?tab=zeros&lang=en"
  height="660px"
%}

## Exercises

1. Find the order of the zero at $$0$$ of $$z^2(e^z-1-z)$$ and of $$\sin(z^2)$$.
2. Find a function $$f$$ holomorphic on $$\mathbb{D}$$ with $$f(\tfrac1n)=\frac{1}{n+1}$$ for all $$n\ge2$$. Is it unique?
3. Is there $$f$$ holomorphic on $$\mathbb{D}$$ with $$f(\tfrac1n)=f(-\tfrac1n)=\frac1{n^3}$$?
4. Prove $$\cos(z+w)=\cos z\cos w-\sin z\sin w$$ for all $$z,w\in\mathbb{C}$$.
5. Let $$f$$ be entire with $$f(x)=0$$ for all $$x\in[0,1]$$. Prove $$f\equiv0$$. Is this still true if we only know $$f(\frac1n)=0$$ for all $$n\ge1$$? If we only know $$f(n)=0$$ for all $$n\in\mathbb{Z}$$?
6. Let $$f,g$$ be holomorphic on a domain $$\Omega$$ with $$fg\equiv0$$. Prove $$f\equiv0$$ or $$g\equiv0$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$e^z-1-z=\frac{z^2}{2}+\cdots$$ has order $$2$$, so the product has order $$2+2=4$$. $$\sin(z^2)=z^2-\frac{z^6}6+\cdots$$: order $$2$$.
2. $$f(z)=\frac{z}{1+z}$$: $$\frac{1/n}{1+1/n}=\frac1{n+1}$$. Unique by the identity theorem (the sequence $$\frac1n\to0\in\mathbb{D}$$).
3. No. From $$f(\frac1n)=\frac1{n^3}$$ we get $$f(z)=z^3$$; but $$(-\frac1n)^3=-\frac1{n^3}\ne\frac1{n^3}$$.
4. As in Example 2: fix $$w\in\mathbb{R}$$, both sides are entire in $$z$$ and agree on $$\mathbb{R}$$; then fix $$z\in\mathbb{C}$$ and argue in $$w$$.
5. $$[0,1]$$ has limit points in $$\mathbb{C}$$, so $$f\equiv0$$. With $$f(\frac1n)=0$$: still true, since $$\frac1n\to0\in\mathbb{C}$$. With $$f(n)=0$$: false, $$\sin(\pi z)$$ is a counterexample, because $$\mathbb{Z}$$ has no limit point in $$\mathbb{C}$$.
6. If $$f$$ is not identically $$0$$, there is a disc $$D\subset\Omega$$ on which $$f\ne0$$ (by continuity at a point where $$f\ne0$$), so $$g=0$$ on $$D$$, and the identity theorem gives $$g\equiv0$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Near a zero $$a$$: $$f=(z-a)^mg$$ with $$g(a)\ne0$$; $$m=\operatorname{ord}_af$$ is the smallest index with $$f^{(m)}(a)\ne0$$.
- The zeros of a holomorphic function that is not identically $$0$$ are isolated.
- **Identity theorem:** on a domain, two holomorphic functions that agree on a set with a limit point in the domain agree everywhere.
- Both hypotheses are needed: the limit point must lie in the domain, and the domain must be connected.

</div>
