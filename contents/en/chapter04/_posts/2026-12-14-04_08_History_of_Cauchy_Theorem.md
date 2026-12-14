---
layout: post
title: "History: Cauchy and Integrals Between Imaginary Limits"
chapter: '04'
order: 8
lang: en
categories:
- chapter04
lesson_type: optional
excerpt: "From the suspicious imaginary substitutions of Euler and Laplace, through Cauchy's 1814 memoir and his 1825 paper on integrals between imaginary limits, to Goursat's 1900 proof that drops the assumption of a continuous derivative."
---

Today we learn Cauchy's theorem as a short statement: the integral of a holomorphic function over a closed path is $$0$$. But it grew out of a very practical question of the early nineteenth century: is it legitimate to replace a real variable by an imaginary number inside an integral, when doing so gives correct answers that nobody can explain?

## Opening scene: Paris, August 1814

On 22 August 1814, Augustin-Louis Cauchy, 25 years old, submitted a long memoir on definite integrals to the French Academy of Sciences (the Institut de France). A year earlier he had been a civil engineer at the port of Cherbourg, working on Napoleon's naval harbour, and had just asked to return to Paris for health reasons. The people he had to convince at the Academy were Laplace and Legendre, two mathematicians who had been using imaginary numbers to compute real integrals for years.

Their method worked remarkably well. Laplace, in his work on probability, wanted $$\int_0^\infty e^{-x^2}\cos(2bx)\,dx$$. He wrote $$\cos2bx$$ as the real part of $$e^{-2ibx}$$, combined the exponents into $$-(x+ib)^2-b^2$$, and argued: "replace $$x+ib$$ by $$x$$", so that $$\int e^{-(x+ib)^2}dx$$ is still $$\sqrt\pi$$. The answer $$\frac{\sqrt\pi}{2}e^{-b^2}$$ is correct, as numerical computation confirms. But the "replacement" moves the line of integration from the real axis to the line $$\operatorname{Im} z=b$$, and nobody could say why this move leaves the result unchanged. Laplace called it "the passage from the real to the imaginary" and admitted that it needed proof.

## Origin, problem, difficulty

**Origin.** In the eighteenth century Euler and his successors computed many definite integrals arising in mechanics, astronomy and probability. A familiar trick was to treat a real constant in the expression as a parameter that may take imaginary values, and to compute formally.

**Problem.** One needed a theory saying when the trick is valid, and why. Concretely: does the integral $$\int f(z)\,dz$$ between two points of the complex plane depend on the path?

**Difficulty.** At the time an integral was understood as the inverse of differentiation or as an area. There was no definition of an integral along a curve in the complex plane, no rigorous notion of limit, and changing the order of integration sometimes gave different results for no apparent reason.

## The 1814 memoir: changing the order of integration

Cauchy's 1814 memoir starts from a concrete question: when does a double integral in the order $$dx\,dy$$ equal the integral in the order $$dy\,dx$$? He wrote a complex function $$f=P+iQ$$ and, from the condition that the two orders agree, derived the two equations

$$
\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x},\qquad \frac{\partial P}{\partial x}=-\frac{\partial Q}{\partial y},
$$

which are the Cauchy–Riemann equations written differently (lesson 02-02). He also saw that when the integrand becomes infinite at a point of the region, the two orders give two different answers, and that their difference can be computed. That was the seed of residues.

The referees, Legendre and Lacroix, praised the memoir, but it was printed only in 1827. In the meantime others touched the same phenomenon. In 1811 Gauss wrote to Bessel that the integral of a function between two points of the complex plane has the same value along two paths, provided the function does not become infinite in the region between them. But Gauss did not publish.

## The turning point: integrals between imaginary limits (1825)

In 1825 Cauchy published "Mémoire sur les intégrales définies, prises entre des limites imaginaires" (On definite integrals taken between imaginary limits). For the first time the complex integral was clearly defined as in lesson 04-01: choose a path from $$z_0$$ to $$z_1$$, parametrize it as $$x=\varphi(t)$$, $$y=\chi(t)$$, and take a real integral in $$t$$.

Cauchy stated: if $$f$$ is finite and continuous in the region between two paths, then the two paths give the same integral. He proved it with the calculus of variations: deform the path slightly, compute the derivative of the integral with respect to the deformation, and find that it vanishes because of the two equations above. This is the homotopy form of Cauchy's theorem (lesson 04-06), proved under the assumption that the derivative is continuous.

The paper also settled Laplace's question. The rectangle with vertices $$-R$$, $$R$$, $$R+ib$$, $$-R+ib$$ contains no point where $$e^{-z^2}$$ is infinite, so the integrals along the bottom and the top agree once the vertical sides tend to $$0$$ (Example 4 of lesson 04-04). The "passage from the real to the imaginary" is valid because the line of integration is moved across a region without singular points.

Cauchy also considered the opposite case: when there is a point $$a$$ between the two paths where $$f$$ is infinite, for instance $$f(z)=\frac1{z-a}$$, the two integrals differ by a fixed amount. For $$\frac1z$$ from $$1$$ to $$-1$$, the upper semicircle gives $$i\pi$$ and the lower one $$-i\pi$$, a difference of $$2\pi i$$. The next year he named this quantity the *résidu* (residue), the subject of Chapter 07.

## Goursat drops a hypothesis (1900)

After Cauchy the theorem was proved again many times, but always assuming that $$f'$$ is continuous. Riemann, in his 1851 dissertation, used Green's theorem, which also requires continuous partial derivatives. By the end of the nineteenth century the question was clear: the definition of a holomorphic function only requires $$f'$$ to exist at each point; is continuity needed?

In 1900, in the first volume of the *Transactions of the American Mathematical Society*, Édouard Goursat in Paris published a proof without that hypothesis. His idea was to split a square into four smaller squares, keep the one with the largest integral, and repeat, as we do with triangles in lesson 04-03. In 1901 Alfred Pringsheim replaced squares by triangles, so that the proof works for arbitrary domains via triangulation. A surprising consequence followed: as soon as $$f'$$ exists, $$f'$$ is automatically continuous, and is even infinitely differentiable (Chapter 05). A weak hypothesis yields a very strong conclusion: this is where complex analysis parts ways with real analysis.

## Discussion prompts

1. Why is Laplace's "replace $$x+ib$$ by $$x$$" valid for $$e^{-x^2}$$, but possibly wrong for a function like $$\frac1{1+x^2}$$ when $$b>1$$?
2. Gauss knew the theorem in 1811 but did not publish. Besides the statement itself, what in Cauchy's 1825 writing made the theorem usable?
3. Why does dropping the hypothesis "$$f'$$ continuous" matter, when every concrete function we meet has a continuous derivative?

## Suggested answers

1. Moving the line from the real axis to $$\operatorname{Im} z=b$$ leaves the integral unchanged only if the rectangle between the two lines contains no singular point and the vertical sides tend to $$0$$. $$e^{-z^2}$$ is entire, so this always works. $$\frac1{1+z^2}$$ has a pole at $$i$$; when $$b>1$$ the rectangle contains $$i$$ and the two integrals differ by $$2\pi i$$ times the residue at $$i$$, exactly the phenomenon Cauchy described in 1825.
2. Cauchy defined the integral along a specific path through a parametrization, turning an intuitive idea into a checkable computation. He also showed right away how to use it: compute real integrals, and measure the difference when a path crosses a singular point. A theorem with a clear definition and worked applications is one that others can reuse.
3. Not because of concrete functions, but because of general theorems. To prove that a function defined by a limit or an integral is holomorphic, we often can only check that a derivative exists (or only that integrals over triangles vanish, as in Morera's theorem in Chapter 05). Goursat lets us go from that weak information to the whole theory.

## Summary of the mathematics

<div class="content-box summary-box textbook-block" markdown="1">

- **Idea:** the integral of a holomorphic function between two points does not depend on the path, as long as there is no singular point between the paths; when there is, the difference is a multiple of $$2\pi i$$.
- **Problem it solved:** explaining the "passage from the real to the imaginary" in the computation of real integrals by Euler and Laplace.
- **Example from the story:** $$\int_0^\infty e^{-x^2}\cos2bx\,dx=\frac{\sqrt\pi}2e^{-b^2}$$ by moving the line to $$\operatorname{Im} z=b$$; $$\frac1z$$ from $$1$$ to $$-1$$ gives $$\pm i\pi$$ depending on the path.
- **Next step:** Goursat (1900) proved the theorem using only the existence of $$f'$$, which opens the way to Chapter 05.

</div>
