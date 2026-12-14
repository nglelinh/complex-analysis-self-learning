---
layout: post
title: "History: the Logarithm of Negative Numbers, from Leibniz and Bernoulli to Euler"
chapter: '03'
order: 7
lang: en
categories:
- chapter03
lesson_type: optional
excerpt: "The correspondence between Leibniz and Johann Bernoulli (1712–1713) on log(−1), its replay between d'Alembert and Euler (1747), and Euler's answer: every nonzero number has infinitely many logarithms, 2πi apart."
---

Today we write $$\log(-1)=(2k+1)\pi i$$ without much thought. Yet the question "what is the logarithm of $$-1$$?" divided the best mathematicians of the early eighteenth century for more than thirty years. This lesson tells why the question was hard, and why its answer forced mathematicians to accept a "function" with infinitely many values.

## Opening scene: Berlin, 1747

Leonhard Euler, aged 40, works at the Berlin Academy of Sciences, where King Frederick II brought him in 1741. Letters arrive from Jean le Rond d'Alembert in Paris. D'Alembert insists that $$\log(-1)=0$$, with an argument that sounds solid: $$(-1)^2=1$$, so $$2\log(-1)=\log1=0$$, hence $$\log(-1)=0$$. Euler knows this argument. More than thirty years earlier his teacher Johann Bernoulli had defended the same view in letters to Gottfried Wilhelm Leibniz. Euler disagrees, but he has to show where the argument goes wrong, when every step looks right.

## Origin, problem, difficulty

**Origin.** Logarithms were born in the early seventeenth century from astronomical and navigational computation (Napier, Briggs): they turn multiplication into addition. By the end of that century they had become an object of analysis: $$\log x$$ is the area under the hyperbola $$1/t$$ from $$1$$ to $$x$$, with derivative $$1/x$$ and series $$\log(1+x)=x-\tfrac{x^2}2+\tfrac{x^3}3-\cdots$$.

**Problem.** As the calculus was applied to every kind of expression, mathematicians needed the logarithms of negative and imaginary numbers, for instance to integrate $$\int\frac{dx}{1+x^2}$$ by partial fractions, where logarithms of complex numbers appear.

**Difficulty.** All the familiar rules ($$\log(ab)=\log a+\log b$$, $$d\log x=dx/x$$) had been proved for positive numbers. Applying them to negative numbers produced contradictory conclusions, and nobody yet had the idea of a multivalued function to explain the contradiction.

## Leibniz and Bernoulli: two plausible arguments

In letters of 1712–1713, Johann Bernoulli argued: $$d\log(-x)=\dfrac{d(-x)}{-x}=\dfrac{dx}{x}=d\log x$$, so $$\log(-x)$$ and $$\log x$$ have the same differential, and he concluded $$\log(-x)=\log x$$. For him the logarithmic curve had two branches symmetric about the vertical axis.

Leibniz objected. In his view the logarithm of a negative number could not be real: if $$\log(-1)$$ were real, then $$\log\sqrt{-1}=\tfrac12\log(-1)$$ would also be real, and an "imaginary" number would have a real logarithm, which he found absurd. He called the logarithms of negative numbers "imaginary". Neither convinced the other.

Bernoulli's argument has a small gap: two functions with the same derivative differ by a *constant*. In the notation of lesson 03-03, $$\operatorname{Log}(-x)$$ and $$\operatorname{Log} x$$ on $$x>0$$ both have derivative $$1/x$$, and their difference is the constant $$\operatorname{Log}(-1)=i\pi$$, not $$0$$.

In 1714 Roger Cotes in Cambridge published a relation equivalent to $$ix=\log(\cos x+i\sin x)$$, while computing the surface area of an ellipsoid. This relation already contains the answer: setting $$x=\pi$$ shows that $$i\pi$$ is a logarithm of $$-1$$. But since $$\cos$$ and $$\sin$$ are periodic, $$x=3\pi$$ also gives $$\cos x+i\sin x=-1$$. Cotes did not pursue this.

## The turning point: Euler accepts infinitely many values

In 1748 Euler published the *Introductio in analysin infinitorum*, which contains the formula $$e^{ix}=\cos x+i\sin x$$. Around the same time he wrote the paper "On the controversy between Leibniz and Bernoulli concerning the logarithms of negative and imaginary numbers", printed in the Berlin Academy's proceedings for 1749 (issued in 1751).

Euler's idea is simple once stated: if $$y$$ is a logarithm of $$x$$, so is $$y+2k\pi i$$, because $$e^{2k\pi i}=1$$. Every nonzero number has infinitely many logarithms. A positive number has exactly one real logarithm; a negative number has none, and

$$
\log(-1)=\pm\pi i,\ \pm3\pi i,\ \pm5\pi i,\ \dots
$$

D'Alembert's argument now fails at a clear point. $$\log1$$ is the whole set $$\{2m\pi i\}$$, and $$2\log(-1)=\{2(2k+1)\pi i\}$$ is only part of it: the odd multiples of $$2\pi i$$. The equality $$2\log(-1)=\log1$$ does not hold as an equality of sets, so one cannot deduce $$\log(-1)=0$$. This is Example 3 of lesson 03-03: $$\operatorname{Log}((-1)(-1))\ne\operatorname{Log}(-1)+\operatorname{Log}(-1)$$.

D'Alembert was not fully persuaded, and the debate continued in letters. But Euler's answer is the one we use today.

## After Euler: from many values to branches and surfaces

Euler settled the question "how many values", but not "which value, where". Cauchy, computing complex integrals in the 1820s, saw that the value of $$\int dz/z$$ depends on how many times the path winds around the origin: the logarithm "remembers" the path. In 1850 Victor Puiseux studied the solutions $$w$$ of an algebraic equation $$F(z,w)=0$$ and showed that when $$z$$ goes around certain special points, the solutions are permuted: these are the branch points of lesson 03-04. In 1851 Riemann proposed replacing the plane by a surface with several sheets on which $$\log z$$ or $$\sqrt z$$ is single-valued (the "Riemann surface of log" interactive and Chapter 12).

## Discussion prompts

1. Point out exactly the wrong step in the argument "$$d\log(-x)=d\log x$$, so $$\log(-x)=\log x$$".
2. Why did Leibniz find a real logarithm of $$\sqrt{-1}$$ hard to accept? According to Euler, what are the values of $$\log i$$?
3. Which computation in lesson 03-04 shows that $$i^i$$ is real, and how could Euler have obtained it from $$\log i$$?

## Suggested answers

1. Equal differentials only give $$\log(-x)=\log x+C$$. Bernoulli tacitly took $$C=0$$. Setting $$x=1$$: $$C$$ is a value of $$\log(-1)$$, and Euler showed that no value is $$0$$; for the principal branch, $$C=i\pi$$.
2. For Leibniz, real logarithms belonged to positive numbers; an "imaginary" number with a real logarithm broke that correspondence. According to Euler, $$\log i=i(\tfrac\pi2+2k\pi)$$: no value is real, as Leibniz sensed, but the logarithm does exist.
3. $$i^i=e^{i\log i}=e^{i\cdot i(\pi/2+2k\pi)}=e^{-\pi/2-2k\pi}$$ (Example 1 of lesson 03-04). In a 1746 letter to Christian Goldbach, Euler recorded the value $$e^{-\pi/2}\approx0.2079$$ for $$i^i$$: an imaginary power of an imaginary number is real.

## Summary of the mathematics

<div class="content-box summary-box textbook-block" markdown="1">

- **Idea:** the logarithm of a nonzero complex number has infinitely many values, $$2\pi i$$ apart, because $$e^{2\pi i}=1$$.
- **Problem it solved:** removing the contradictions that arise when the logarithm rules for positive numbers are applied to negative numbers, such as $$2\log(-1)=\log1$$.
- **Example from the story:** $$\log(-1)=(2k+1)\pi i$$; the identity $$\log(zw)=\log z+\log w$$ holds only between sets of values, and for the principal branch it can be off by $$2\pi i$$.
- **Later consequence:** the need to choose branches, place cuts, and finally use Riemann surfaces to make the logarithm single-valued.

</div>
