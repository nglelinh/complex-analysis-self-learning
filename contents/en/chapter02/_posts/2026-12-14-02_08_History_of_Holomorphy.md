---
layout: post
title: "History: From d'Alembert's Fluids to Riemann's Thesis"
chapter: '02'
order: 8
lang: en
categories:
- chapter02
lesson_type: optional
excerpt: "The Cauchy–Riemann equations appear in the fluid problems of d'Alembert and Euler, in Cauchy's theory of integrals, and then become the definition of a complex function in Riemann's 1851 thesis."
---

The two equations $$u_x=v_y$$, $$u_y=-v_x$$ carry the names of Cauchy and Riemann, but they first appeared in a problem about the resistance of fluids, nearly a century before Riemann's thesis. This lesson follows the path from hydrodynamics to the modern definition of a holomorphic function.

## Opening scene: Göttingen, December 1851

Bernhard Riemann, aged 25, submitted his doctoral thesis to the Faculty of Philosophy at the University of Göttingen in November 1851. The examiner was Carl Friedrich Gauss, then 74, known for being hard to please and sparing with praise. The thesis was titled "Foundations for a general theory of functions of a complex variable". At its very start, Riemann does not define a complex function by a formula or a power series. He asks for one thing: that the ratio $$\dfrac{dw}{dz}$$ not depend on the direction of $$dz$$. From that requirement he derives two equations for the real and imaginary parts, and remarks that the map is then "similar in its smallest parts". In his report, Gauss wrote that the thesis showed a creative, independent mathematical mind. The defence took place in the middle of December that year.

## Origins, problem, difficulty

**Origins.** In 1752 Jean le Rond d'Alembert published an essay on the resistance of fluids. Writing the conditions for a planar, incompressible, irrotational flow, he obtained two equations linking the two velocity components, which are the Cauchy–Riemann equations. Leonhard Euler, in his work of the 1750s on fluids and in papers after 1770 on integrals, used functions of a complex variable to compute real integrals, and the same two equations appeared again.

**Problem.** From the late eighteenth century there were two different questions: computing hard definite integrals (Euler, Laplace, then Cauchy), and understanding what a "function" of a complex variable is. For eighteenth-century mathematicians a function was an analytic expression; with a complex variable it was unclear which expressions were allowed.

**Difficulty.** There was no precise description of complex numbers as points of a plane until about 1800 (Wessel, Argand, Gauss), so it was hard to speak of a derivative "in every direction". Cauchy, in his 1814 manuscript on definite integrals (printed in 1827), wrote the two equations as a condition for interchanging the order of integration, not as the definition of a class of functions.

## Cauchy: integrals and derivatives

From 1814 to about 1846 Cauchy built almost the whole theory of complex integration: path independence, residues, the integral formula. In the *Cours d'analyse* of 1821 he also gave the formula for the radius of convergence $$1/R=\limsup\lvert a_n\rvert^{1/n}$$, in terms of the "greatest limit". The formula was forgotten, and Jacques Hadamard rediscovered it independently in 1888, while still a student; that is why it bears both names today.

Cauchy, however, usually assumed in addition that the derivative is continuous, and for many years he used "single-valued and continuous" functions without saying exactly what more was needed. Theorem 2 of lesson 02-02 (the sufficient condition with continuous partial derivatives) reflects this approach.

## Riemann: a function is a map

Riemann took a different view. A complex function is not a formula but a map from a region (later, a Riemann surface) into the plane, satisfying complex differentiability. From Cauchy–Riemann he deduced $$\Delta u=\Delta v=0$$, so the theory of complex functions became tied to the potential theory of physics: heat, electricity, fluid flow. He used the Dirichlet principle (minimising the energy integral $$\iint\lvert\nabla u\rvert^2$$) to prove the existence of a harmonic function with prescribed boundary values, and from it stated the Riemann mapping theorem (Chapter 12).

In 1870 Weierstrass showed that the Dirichlet principle, as Riemann used it, can fail: a functional that is bounded below need not attain its minimum. Only in 1900 did David Hilbert prove the principle under suitable hypotheses.

## Wirtinger and the notation $$\partial/\partial\bar z$$

In 1927 Wilhelm Wirtinger wrote a paper on functions of several complex variables in which he introduced the two operators $$\dfrac{\partial}{\partial z}$$ and $$\dfrac{\partial}{\partial\bar z}$$ as used in lesson 02-02. The Cauchy–Riemann conditions collapse into the single equation $$\partial f/\partial\bar z=0$$. This notation is now widely used in signal processing and in machine learning with complex parameters (lesson 02-09).

## Legacy

<div class="textbook-statement" markdown="1">
**What remains.**

1. Defining holomorphic functions through the complex derivative, not through formulas, is Riemann's definition.
2. The link between holomorphic and harmonic functions connects complex analysis with mathematical physics; Chapters 10 and 11 use it for fluid flow and the Dirichlet problem.
3. The Cauchy–Hadamard formula for the radius of convergence always applies, even when the ratio test fails.
4. The question of what must be assumed about the derivative was settled in 1900 by Édouard Goursat: complex differentiability alone suffices, no continuity of the derivative needed (Chapter 04).
</div>

## Questions for reflection

1. A planar flow has velocity $$(p,q)$$. Incompressibility is $$p_x+q_y=0$$ and irrotationality is $$q_x-p_y=0$$. Prove that $$p-iq$$ satisfies Cauchy–Riemann.
2. Why does the definition "a function is an analytic expression" cause trouble for $$\sqrt z$$ or $$\log z$$?
3. Riemann said a holomorphic map is "similar in its smallest parts". State this in the language of lesson 02-03.

<details markdown="1">
<summary>Hints</summary>

1. Put $$U=p$$, $$V=-q$$. Then $$U_x=p_x=-q_y=V_y$$ and $$U_y=p_y=q_x=-V_x$$.
2. Both expressions have several values: $$\sqrt z$$ has two, $$\log z$$ has infinitely many differing by $$2\pi i$$. No single-valued formula works on all of $$\mathbb{C}\setminus\{0\}$$; Riemann resolved this by replacing the domain with a surface of several sheets (Chapter 03).
3. If $$f'(z_0)\neq0$$, then $$f(z_0+h)=f(z_0)+f'(z_0)h+o(\lvert h\rvert)$$: near $$z_0$$, $$f$$ is a rotation by $$\arg f'(z_0)$$ combined with scaling by $$\lvert f'(z_0)\rvert$$, that is, a direct similarity; infinitesimal figures keep their shape.

</details>
