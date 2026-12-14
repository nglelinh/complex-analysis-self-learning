---
layout: post
title: "Modern Applications"
chapter: '05'
order: 9
lang: en
categories:
- chapter05
lesson_type: optional
excerpt: "Numerical derivatives accurate to rounding error with a complex step; high-order derivatives with the trapezoidal rule on Cauchy's formula; counting and finding the eigenvalues of a matrix in a region with a contour integral of the resolvent (the FEAST method)."
---

Cauchy's integral formula says that the values and derivatives of a holomorphic function are determined by its values on a curve. In numerical computation this becomes a real advantage: instead of subtracting two nearly equal numbers (losing digits), we average values on a circle (stable). This lesson presents three algorithms used in engineering and scientific computing.

## Three applications

<div class="textbook-statement" markdown="1">
**Overview.**

1. **Complex-step derivative:** for $$f$$ real on the real axis and holomorphic nearby, $$f'(x)\approx\operatorname{Im} f(x+ih)/h$$ with error $$O(h^2)$$ and no subtraction, so $$h=10^{-20}$$ can be used.
2. **High-order derivatives:** the trapezoidal rule applied to $$f^{(n)}(a)=\frac{n!}{2\pi i}\oint\frac{f(w)}{(w-a)^{n+1}}dw$$ converges geometrically in the number of points.
3. **Eigenvalues in a region:** $$P=\frac1{2\pi i}\oint_\Gamma(zI-A)^{-1}dz$$ is the projection onto the eigenspace of the eigenvalues inside $$\Gamma$$, and $$\operatorname{tr}P$$ counts those eigenvalues.
</div>

## The complex-step derivative

The forward difference $$\frac{f(x+h)-f(x)}{h}$$ has truncation error of order $$h$$, but for small $$h$$ the values $$f(x+h)$$ and $$f(x)$$ are nearly equal and subtraction loses digits: rounding error of order $$\varepsilon/h$$ with $$\varepsilon\approx10^{-16}$$. At best about 8 correct digits remain.

<div class="textbook-theorem" markdown="1">
**Proposition 1 (Complex-step derivative).** Let $$f$$ be holomorphic on a neighbourhood of $$x\in\mathbb{R}$$ and real-valued on the real axis. Then

$$
f'(x)=\frac{\operatorname{Im} f(x+ih)}{h}+O(h^2)\qquad(h\to0,\ h>0).
$$

</div>

<div class="textbook-proof" markdown="1">
By lesson 05-02, $$f(x+ih)=f(x)+ihf'(x)-\frac{h^2}2f''(x)-\frac{ih^3}6f'''(x)+\cdots$$ with real coefficients $$f^{(n)}(x)$$ (derivatives of a real function on the real axis). Taking imaginary parts: $$\operatorname{Im} f(x+ih)=hf'(x)-\frac{h^3}{6}f'''(x)+O(h^5)$$.
</div>

There is no subtraction of nearly equal numbers, so $$h$$ can be as small as we like. The method was proposed by Lyness and Moler in 1967, popularised by Squire and Trapp in 1998, and is used today in aerodynamic shape optimisation, structural simulation and for testing automatic differentiation code.

<div class="textbook-example" markdown="1">
**Example 1.** For $$f(x)=\dfrac{e^x}{\sqrt{\sin^3x+\cos^3x}}$$ at $$x=1.5$$ (Squire and Trapp's example), the exact derivative is $$f'(1.5)=4.05342789389862\ldots$$ Computing in 64-bit floating point:

| Formula | $$h$$ | Relative error |
|---|---|---|
| forward difference | $$10^{-4}$$ | $$1.2\cdot10^{-4}$$ |
| forward difference | $$10^{-8}$$ | $$2.6\cdot10^{-9}$$ |
| forward difference | $$10^{-12}$$ | $$5.4\cdot10^{-5}$$ |
| central difference | $$10^{-4}$$ | $$1.3\cdot10^{-8}$$ |
| complex step | $$10^{-8}$$ | $$2.2\cdot10^{-16}$$ |
| complex step | $$10^{-20}$$ | $$0$$ (all digits correct) |

With the forward difference, reducing $$h$$ from $$10^{-8}$$ to $$10^{-12}$$ makes the result worse, because of the subtraction. The complex step has no such limit.
</div>

<details markdown="1">
<summary>Check code (Python)</summary>

<pre><code>import cmath
f = lambda x: cmath.exp(x) / cmath.sqrt(cmath.sin(x)**3 + cmath.cos(x)**3)
print(f(complex(1.5, 1e-20)).imag / 1e-20)   # 4.053427893898621
print(((f(1.5 + 1e-8) - f(1.5)) / 1e-8).real) # 4.053427904437967
</code></pre>

</details>

## High-order derivatives with the trapezoidal rule

For the $$n$$-th derivative, differences are even worse: rounding error of order $$\varepsilon/h^n$$. Cauchy's formula on $$C(a,r)$$, parametrised by $$w=a+re^{i\theta}$$, gives

$$
f^{(n)}(a)=\frac{n!}{2\pi r^n}\int_0^{2\pi}f(a+re^{i\theta})e^{-in\theta}\,d\theta\approx\frac{n!}{N r^n}\sum_{k=0}^{N-1}f\big(a+r\omega^k\big)\omega^{-kn},\qquad\omega=e^{2\pi i/N}.
$$

This is a discrete Fourier transform of the values on the circle. For smooth periodic functions the trapezoidal rule converges geometrically: the error decreases like $$(r/\rho)^N$$ where $$\rho$$ is the distance to the nearest singular point (lesson 05-02 explains why: the error consists of the Taylor coefficients of degree $$n+N,n+2N,\dots$$, bounded by Cauchy's estimate).

<div class="textbook-example" markdown="1">
**Example 2.** Compute $$f^{(10)}(0)$$ for $$f=e^z$$ (answer $$1$$), with $$r=1$$:

- $$N=8$$: result $$\approx1.8\cdot10^6$$, completely wrong. With $$N\le n$$, the term $$c_{n-N}$$ "folds onto" $$c_n$$ (aliasing): here $$10!\,(c_2+c_{10}+c_{18}+\cdots)\approx10!/2$$.
- $$N=16$$: $$0.9999999971$$, error $$2.9\cdot10^{-9}$$.
- $$N=32$$: error $$3.4\cdot10^{-9}$$, no further improvement: each value of $$f$$ carries a rounding error of order $$10^{-16}$$, multiplied by $$10!\approx3.6\cdot10^6$$, giving errors of order $$10^{-10}$$ to $$10^{-9}$$.

A 10th-order difference with any $$h$$ in 64-bit arithmetic cannot produce even one correct digit. Fornberg (1981) and Bornemann (2011) analysed how to choose the optimal $$r$$ for this method.
</div>

## Counting and finding eigenvalues with contour integrals

For an $$m\times m$$ matrix $$A$$, the function $$z\mapsto(zI-A)^{-1}$$ (the resolvent) has rational entries, singular at the eigenvalues. If $$A$$ is symmetric, $$A=\sum_j\lambda_jq_jq_j^{T}$$ with orthonormal $$q_j$$, so

$$
(zI-A)^{-1}=\sum_{j=1}^m\frac{q_jq_j^{T}}{z-\lambda_j}.
$$

<div class="textbook-theorem" markdown="1">
**Proposition 2.** Let $$A$$ be real symmetric and $$\Gamma$$ a simple closed curve through no eigenvalue, with $$n(\Gamma,\lambda)\in\{0,1\}$$. Then

$$
P=\frac1{2\pi i}\oint_\Gamma(zI-A)^{-1}dz=\sum_{n(\Gamma,\lambda_j)=1}q_jq_j^{T},
$$

the orthogonal projection onto the span of the eigenvectors whose eigenvalues lie inside $$\Gamma$$, and $$\operatorname{tr}P$$ is the number of those eigenvalues.
</div>

<div class="textbook-proof" markdown="1">
Integrate term by term: $$\frac1{2\pi i}\oint_\Gamma\frac{dz}{z-\lambda_j}=n(\Gamma,\lambda_j)$$ (lesson 04-05, or Theorem 1 of lesson 05-01 with $$f\equiv1$$). $$\operatorname{tr}(q_jq_j^T)=\lvert q_j\rvert^2=1$$.
</div>

The FEAST algorithm (Polizzi, 2009) uses exactly this idea: approximate $$P$$ with the trapezoidal rule at a few points $$z_k$$ on a circle, apply it to a block of random vectors (each point requires solving a linear system $$(z_kI-A)X=Y$$; the systems are independent and can run in parallel), then find the eigenvalues in the resulting subspace. It is used for large eigenvalue problems in quantum mechanics and structural vibration analysis, when only the eigenvalues in an interval are needed.

<div class="textbook-example" markdown="1">
**Example 3.** Let

$$
A=\begin{pmatrix}2&1&0&0\\1&3&1&0\\0&1&4&1\\0&0&1&5\end{pmatrix},
$$

with eigenvalues $$1.2547,\ 2.8227,\ 4.1773,\ 5.7453$$. Take $$\Gamma=C(2,1.3)$$, which contains the first two. The trapezoidal rule with $$N$$ points gives $$\operatorname{tr}P$$:

| $$N$$ | $$\operatorname{tr}P$$ | $$\max\lvert P^2-P\rvert$$ |
|---|---|---|
| 4 | $$1.8913$$ | $$9.8\cdot10^{-2}$$ |
| 8 | $$1.9795$$ | $$1.6\cdot10^{-2}$$ |
| 16 | $$1.99946$$ | $$3.3\cdot10^{-4}$$ |
| 32 | $$1.9999996$$ | $$1.9\cdot10^{-7}$$ |

With only 8 points, rounding $$\operatorname{tr}P$$ already gives the correct number of eigenvalues, $$2$$. The error decreases geometrically, at a rate set by the eigenvalue closest to the circle ($$2.8227$$, at distance $$0.38$$ from the boundary).
</div>

## Questions for reflection

1. Why can the complex-step derivative not be used for $$f(x)=\lvert x\rvert$$, or for code containing an absolute value?
2. In Example 2, how does the rounding error change if $$r$$ is increased to $$10$$? Hint: the values $$f(r\omega^k)$$ are of size $$e^{10}$$, while the result is divided by $$r^{10}$$.
3. In Example 3, if the circle passes very close to the eigenvalue $$4.1773$$, what happens to the number of points needed?

<details markdown="1">
<summary>Suggested answers</summary>

1. $$\lvert x\rvert$$ has no holomorphic extension around $$0$$; on a computer, abs applied to a complex number returns the modulus, destroying the imaginary part that carries the derivative. The code must be written so that every operation is holomorphic (replace abs by a sign change based on the real part).
2. The absolute rounding error of the sum is of order $$\varepsilon e^{10}$$, multiplied by $$10!/10^{10}\approx3.6\cdot10^{-4}$$, giving about $$10^{-16}\cdot2.2\cdot10^4\cdot3.6\cdot10^{-4}\approx8\cdot10^{-16}$$: much better than $$r=1$$. The optimal radius balances the size of $$f$$ on the circle against $$r^n$$.
3. The convergence rate depends on the ratio of distances from the eigenvalues to the circle; an eigenvalue close to the boundary makes the error decrease very slowly, so more points are needed, or the circle should be moved away from that eigenvalue.

</details>
