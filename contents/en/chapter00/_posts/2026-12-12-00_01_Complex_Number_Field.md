---
layout: post
title: "The Field of Complex Numbers"
chapter: '00'
order: 1
lang: en
categories:
- chapter00
lesson_type: required
excerpt: "Build the complex numbers from pairs of reals, check the field axioms, conjugation, modulus, the triangle inequality, and why no compatible order exists."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- construct the field $$\mathbb{C}$$ from $$\mathbb{R}^2$$ and prove the field axioms, including the multiplicative inverse;
- compute sums, products, quotients, conjugates, real and imaginary parts and moduli fluently;
- prove the triangle inequality and its consequences, and say when equality holds;
- explain why $$\mathbb{C}$$ cannot be ordered compatibly with its operations.

</div>

## Why complex numbers

The equation $$x^2+1=0$$ has no real solution, because the square of every real number is non-negative. We want a larger number system that keeps the familiar rules of addition and multiplication and in which this equation is solvable. The nineteenth-century approach (Hamilton, 1837) is not to "imagine" a new number but to build it out of pairs of real numbers. The construction shows that $$\mathbb{C}$$ is consistent as soon as $$\mathbb{R}$$ is, and it turns "$$\sqrt{-1}$$" into an object with a precise definition.

## Defining $$\mathbb{C}$$ through pairs of reals

<div class="textbook-definition" markdown="1">
**Definition 1 (The field of complex numbers).** The set $$\mathbb{C}=\mathbb{R}^2=\{(a,b): a,b\in\mathbb{R}\}$$ with the two operations

$$
(a,b)+(c,d)=(a+c,\;b+d),\qquad (a,b)\cdot(c,d)=(ac-bd,\;ad+bc).
$$

Its elements are called *complex numbers*. We identify a real number $$a$$ with the pair $$(a,0)$$ and set $$i=(0,1)$$. Every complex number then has a unique form $$z=x+iy$$ with $$x,y\in\mathbb{R}$$.
</div>

The identification $$a\leftrightarrow(a,0)$$ respects the operations, because $$(a,0)+(c,0)=(a+c,0)$$ and $$(a,0)(c,0)=(ac,0)$$. For $$i=(0,1)$$,

$$
i^2=(0,1)(0,1)=(0\cdot 0-1\cdot 1,\;0\cdot 1+1\cdot 0)=(-1,0)=-1,
$$

so $$x^2+1=0$$ has the solution $$x=i$$ in $$\mathbb{C}$$. Expanding $$(x+iy)(u+iv)$$ by the distributive law and using $$i^2=-1$$ gives exactly the product formula of the definition, so there is no need to memorise it: multiply as polynomials and replace $$i^2$$ by $$-1$$.

<div class="textbook-theorem" markdown="1">
**Theorem 1 ($$\mathbb{C}$$ is a field).** With these operations $$(\mathbb{C},+,\cdot)$$ is a field: addition and multiplication are commutative and associative, there are a zero $$0=(0,0)$$ and a unit $$1=(1,0)$$, every $$z$$ has an additive inverse $$-z$$, every $$z\neq0$$ has a multiplicative inverse $$z^{-1}$$, and multiplication distributes over addition. Explicitly, for $$z=(a,b)\ne 0$$ the inverse is given by

$$
z^{-1}=\left(\frac{a}{a^2+b^2},\;\frac{-b}{a^2+b^2}\right),
$$

and the denominator is non-zero because $$z\ne0$$.
</div>

<div class="textbook-proof" markdown="1">
**Idea of the proof.** Addition is vector addition in $$\mathbb{R}^2$$, so the additive axioms come from $$\mathbb{R}$$. For multiplication we check by direct expansion.

**Proof.** Addition is commutative and associative, with zero $$(0,0)$$ and additive inverse $$(-a,-b)$$, because these properties hold coordinate by coordinate.

Commutativity of multiplication: the formula $$(ac-bd,\,ad+bc)$$ is unchanged when $$(a,b)$$ and $$(c,d)$$ are swapped. Unit: $$(a,b)(1,0)=(a\cdot1-b\cdot0,\;a\cdot0+b\cdot1)=(a,b)$$.

Associativity: we have

$$
\big((a,b)(c,d)\big)(e,f)=(ac-bd,\,ad+bc)(e,f)=\big(ace-bde-adf-bcf,\;acf-bdf+ade+bce\big),
$$

and

$$
(a,b)\big((c,d)(e,f)\big)=(a,b)(ce-df,\,cf+de)=\big(ace-adf-bcf-bde,\;acf+ade+bce-bdf\big).
$$

The two sides agree coordinate by coordinate. Distributivity: $$(a,b)\big((c,d)+(e,f)\big)=(a(c+e)-b(d+f),\,a(d+f)+b(c+e))$$, and expanding gives exactly $$(a,b)(c,d)+(a,b)(e,f)$$.

Inverse: if $$(a,b)\neq(0,0)$$ then $$a^2+b^2>0$$ and

$$
(a,b)\left(\frac{a}{a^2+b^2},\frac{-b}{a^2+b^2}\right)=\left(\frac{a^2+b^2}{a^2+b^2},\;\frac{-ab+ba}{a^2+b^2}\right)=(1,0).
$$

</div>

## Conjugate and modulus

<div class="textbook-definition" markdown="1">
**Definition 2 (Real part, imaginary part, conjugate, modulus).** For $$z=x+iy$$ with $$x,y\in\mathbb{R}$$:

- $$\operatorname{Re} z=x$$ and $$\operatorname{Im} z=y$$ (both real numbers);
- the complex conjugate is $$\bar z=x-iy$$;
- the modulus is $$\lvert z\rvert=\sqrt{x^2+y^2}\ge 0$$, the distance from the point $$(x,y)$$ to the origin.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 2 (Properties of conjugation and modulus).** For all $$z,w\in\mathbb{C}$$:

1. $$\overline{z+w}=\bar z+\bar w$$, $$\overline{zw}=\bar z\,\bar w$$, $$\overline{\bar z}=z$$, and $$\overline{z/w}=\bar z/\bar w$$ if $$w\ne0$$;
2. $$z\bar z=\lvert z\rvert^2$$, $$\operatorname{Re} z=\dfrac{z+\bar z}{2}$$, $$\operatorname{Im} z=\dfrac{z-\bar z}{2i}$$;
3. $$\lvert zw\rvert=\lvert z\rvert\,\lvert w\rvert$$ and $$\lvert z/w\rvert=\lvert z\rvert/\lvert w\rvert$$ if $$w\ne0$$; $$\lvert\bar z\rvert=\lvert z\rvert$$;
4. $$z\ne0\implies z^{-1}=\bar z/\lvert z\rvert^2$$;
5. $$\lvert\operatorname{Re} z\rvert\le\lvert z\rvert$$, $$\lvert\operatorname{Im} z\rvert\le\lvert z\rvert$$ and $$\lvert z\rvert\le\lvert\operatorname{Re} z\rvert+\lvert\operatorname{Im} z\rvert$$.
</div>

<div class="textbook-proof" markdown="1">
Items 1 and 2 follow by writing $$z=x+iy$$, $$w=u+iv$$ and expanding; for example $$\overline{zw}=(xu-yv)-i(xv+yu)=(x-iy)(u-iv)=\bar z\,\bar w$$ and $$z\bar z=(x+iy)(x-iy)=x^2+y^2$$. Item 3: $$\lvert zw\rvert^2=zw\,\overline{zw}=(z\bar z)(w\bar w)=\lvert z\rvert^2\lvert w\rvert^2$$, then take non-negative square roots. Item 4 follows from $$z\bar z=\lvert z\rvert^2$$. Item 5: $$\lvert x\rvert\le\sqrt{x^2+y^2}$$, similarly for $$y$$, and $$\sqrt{x^2+y^2}\le\lvert x\rvert+\lvert y\rvert$$ because squaring gives $$x^2+y^2\le x^2+2\lvert xy\rvert+y^2$$.
</div>

Item 5 will be used again and again: it says that a sequence of complex numbers converges if and only if its real and imaginary parts both converge.

<div class="textbook-theorem" markdown="1">
**Theorem 3 (Triangle inequality).** For all $$z,w\in\mathbb{C}$$,

$$
\lvert z+w\rvert\le\lvert z\rvert+\lvert w\rvert,\qquad \big\lvert\lvert z\rvert-\lvert w\rvert\big\rvert\le\lvert z-w\rvert.
$$

Equality in the first inequality holds if and only if $$z=0$$ or $$w=tz$$ for some real $$t\ge0$$, that is, $$z$$ and $$w$$ lie on the same ray from $$0$$.
</div>

<div class="textbook-proof" markdown="1">
We have

$$
\lvert z+w\rvert^2=(z+w)(\bar z+\bar w)=\lvert z\rvert^2+\lvert w\rvert^2+2\operatorname{Re}(z\bar w).
$$

By item 5 of Theorem 2 and item 3, $$\operatorname{Re}(z\bar w)\le\lvert z\bar w\rvert=\lvert z\rvert\lvert w\rvert$$. Hence $$\lvert z+w\rvert^2\le(\lvert z\rvert+\lvert w\rvert)^2$$, and we take square roots.

Equality holds if and only if $$\operatorname{Re}(z\bar w)=\lvert z\bar w\rvert$$, that is, $$z\bar w$$ is a non-negative real number. If $$w\neq 0$$, then $$z\bar w\ge0$$ is equivalent to $$z/w=z\bar w/\lvert w\rvert^2\ge0$$, that is, $$z=tw$$ with $$t\ge0$$.

For the second inequality, apply the first to $$z=(z-w)+w$$ to get $$\lvert z\rvert-\lvert w\rvert\le\lvert z-w\rvert$$; swapping $$z$$ and $$w$$ gives the other direction.
</div>

## No compatible order on $$\mathbb{C}$$

On $$\mathbb{R}$$ there is a total order compatible with the operations: $$a<b\Rightarrow a+c<b+c$$, and $$a<b,\,c>0\Rightarrow ac<bc$$. Can $$\mathbb{C}$$ be ordered in the same way?

<div class="textbook-theorem" markdown="1">
**Theorem 4.** There is no total order $$\le$$ on $$\mathbb{C}$$ satisfying both: (i) $$z\le w\Rightarrow z+u\le w+u$$; (ii) $$0\le z,\;0\le w\Rightarrow 0\le zw$$.
</div>

<div class="textbook-proof" markdown="1">
Suppose such an order exists. We show that every square is $$\ge0$$: if $$z\ge0$$ then $$z^2\ge0$$ by (ii); if $$z\le0$$ then $$-z\ge0$$ by (i), so $$z^2=(-z)(-z)\ge0$$. One of the two cases occurs because the order is total.

Apply this to $$1=1^2$$ and $$-1=i^2$$: we get $$1\ge0$$ and $$-1\ge0$$. Adding $$1$$ to both sides of $$-1\ge0$$ (by (i)) gives $$0\ge1$$. Together with $$1\ge0$$ this forces $$1=0$$, a contradiction.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**A counterexample to the hypothesis.** The lexicographic order on $$\mathbb{R}^2$$ ($$(a,b)<(c,d)$$ if $$a<c$$, or $$a=c$$ and $$b<d$$) is total and satisfies (i). It violates (ii): $$i=(0,1)>0$$ but $$i\cdot i=(-1,0)<0$$. For this reason we never write $$z<w$$ for non-real complex numbers in complex analysis; we compare moduli $$\lvert z\rvert<\lvert w\rvert$$, or real and imaginary parts.
</div>

One important fact about $$\mathbb{C}$$ that we cannot prove yet:

<div class="textbook-theorem" markdown="1">
**Theorem 5 (Fundamental Theorem of Algebra; proved in Chapter 05).** Every polynomial $$p(z)=a_nz^n+\dots+a_0$$ with complex coefficients and degree $$n\ge1$$ has at least one root in $$\mathbb{C}$$, hence exactly $$n$$ roots counted with multiplicity.
</div>

The proof uses Liouville's theorem in Chapter 05. It explains why adjoining one root $$i$$ of $$x^2+1$$ is enough to make *every* polynomial solvable.

## Worked examples

<div class="textbook-example" markdown="1">
**Products and quotients.** For $$z=2+3i$$ and $$w=1-4i$$:

$$
zw=2-8i+3i-12i^2=14-5i.
$$

To compute $$\dfrac{3+4i}{1-2i}$$, multiply numerator and denominator by the conjugate of the denominator, $$1+2i$$, since $$(1-2i)(1+2i)=5$$:

$$
\frac{3+4i}{1-2i}=\frac{(3+4i)(1+2i)}{5}=\frac{3+6i+4i-8}{5}=\frac{-5+10i}{5}=-1+2i.
$$

Check: $$(-1+2i)(1-2i)=-1+2i+2i-4i^2=3+4i$$.
</div>

<div class="textbook-example" markdown="1">
**A square root of a complex number.** Find $$z=x+iy$$ with $$z^2=3+4i$$. Comparing real and imaginary parts of $$x^2-y^2+2ixy=3+4i$$ gives $$x^2-y^2=3$$ and $$xy=2$$. From $$\lvert z\rvert^2=\lvert 3+4i\rvert=5$$ we get $$x^2+y^2=5$$, so $$x^2=4$$, $$y^2=1$$, and since $$xy=2>0$$ we get $$z=\pm(2+i)$$. Indeed $$(2+i)^2=4+4i-1=3+4i$$.
</div>

<div class="textbook-example" markdown="1">
**Powers of $$i$$.** Since $$i^4=1$$ only the remainder of the exponent modulo $$4$$ matters: $$i^{2023}=i^{4\cdot505+3}=i^3=-i$$. The sum $$1+i+i^2+\dots+i^{100}$$ is a geometric sum with $$101$$ terms:

$$
\frac{i^{101}-1}{i-1}=\frac{i-1}{i-1}=1.
$$

</div>

## Interactive

Drag the two points $$z_1$$, $$z_2$$ to see the sum, difference, product and quotient. Notice that addition is vector addition, while multiplication changes both the length and the angle.

{% include interactive-frame.html
  title="Arithmetic in the complex plane"
  description="Drag z₁, z₂ or type numbers; choose add, subtract, multiply or divide."
  path="interactives/chapter00/complex_plane.html?tab=arith&lang=en"
  height="640px"
%}

## Exercises

1. Compute $$(1+2i)(3-i)$$ and $$\dfrac{2-i}{1+3i}$$.
2. Prove the parallelogram law $$\lvert z+w\rvert^2+\lvert z-w\rvert^2=2\lvert z\rvert^2+2\lvert w\rvert^2$$ and check it for $$z=1+2i$$, $$w=3-i$$.
3. Find all complex numbers $$z$$ with $$z^2=-5+12i$$.
4. Prove that if $$\lvert a\rvert<1$$ and $$\lvert b\rvert<1$$ then $$\left\lvert\dfrac{a-b}{1-\bar a b}\right\rvert<1$$. *Hint:* compute $$\lvert1-\bar ab\rvert^2-\lvert a-b\rvert^2$$.
5. Compute $$i^{2023}$$ and $$\sum_{k=0}^{100}i^k$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$(1+2i)(3-i)=3-i+6i-2i^2=5+5i$$. For the quotient: $$\dfrac{2-i}{1+3i}=\dfrac{(2-i)(1-3i)}{10}=\dfrac{2-6i-i+3i^2}{10}=\dfrac{-1-7i}{10}$$.
2. Expand $$\lvert z\pm w\rvert^2=\lvert z\rvert^2+\lvert w\rvert^2\pm2\operatorname{Re}(z\bar w)$$ and add. Numbers: $$\lvert z\rvert^2=5$$, $$\lvert w\rvert^2=10$$, $$\lvert z+w\rvert^2=\lvert4+i\rvert^2=17$$, $$\lvert z-w\rvert^2=\lvert-2+3i\rvert^2=13$$, and $$17+13=30=2(5+10)$$.
3. Put $$z=x+iy$$: $$x^2-y^2=-5$$, $$xy=6$$, $$x^2+y^2=\lvert-5+12i\rvert=13$$. Hence $$x^2=4$$, $$y^2=9$$, $$xy>0$$, so $$z=\pm(2+3i)$$. Check: $$(2+3i)^2=4+12i-9=-5+12i$$.
4. Expanding, $$\lvert1-\bar ab\rvert^2-\lvert a-b\rvert^2=1+\lvert a\rvert^2\lvert b\rvert^2-\lvert a\rvert^2-\lvert b\rvert^2=(1-\lvert a\rvert^2)(1-\lvert b\rvert^2)>0$$. So $$\lvert a-b\rvert<\lvert1-\bar ab\rvert$$, and the denominator is non-zero.
5. $$i^{2023}=i^3=-i$$ (because $$2023=4\cdot505+3$$). The sum is $$\sum_{k=0}^{100}i^k=\dfrac{i^{101}-1}{i-1}=1$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$\mathbb{C}=\mathbb{R}^2$$ with $$(a,b)(c,d)=(ac-bd,ad+bc)$$ is a field; $$i=(0,1)$$ satisfies $$i^2=-1$$ and $$z^{-1}=\bar z/\lvert z\rvert^2$$.
- $$\lvert zw\rvert=\lvert z\rvert\lvert w\rvert$$, $$z\bar z=\lvert z\rvert^2$$, and the triangle inequality $$\lvert z+w\rvert\le\lvert z\rvert+\lvert w\rvert$$.
- There is no compatible total order on $$\mathbb{C}$$; every polynomial of degree $$n\ge1$$ has a complex root (proved in Chapter 05).

</div>

The next lesson writes complex numbers in polar coordinates, which turns multiplication into a rotation combined with a scaling.
