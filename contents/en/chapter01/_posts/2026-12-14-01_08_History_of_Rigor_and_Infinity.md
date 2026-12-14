---
layout: post
title: "History: Weierstrass, Rigour and the Point at Infinity"
chapter: '01'
order: 8
lang: en
categories:
- chapter01
lesson_type: optional
excerpt: "From a false theorem in Cauchy's textbook to Weierstrass's uniform convergence in Berlin, and from the projection of ancient astronomers to the Riemann sphere."
---

In 1821 Augustin-Louis Cauchy published the *Cours d'analyse* for students of the École Polytechnique in Paris, the first book that tried to build analysis on the definition of a limit instead of on intuitions about "infinitely small quantities". It contained a theorem: the sum of a convergent series of continuous functions is continuous. The theorem is false. The story of Chapter 01 is the story of finding out why it fails, and what hypothesis must be added.

## Opening scene: Berlin, 1826, and a footnote

Niels Henrik Abel, a 24-year-old Norwegian living in Berlin on a small travel grant, was writing for the first volume of August Leopold Crelle's new journal. His paper dealt with the binomial series $$\sum\binom{m}{n}x^n$$ for an arbitrary exponent $$m$$, complex included. Abel wanted to prove everything "with complete rigour", and when quoting Cauchy's theorem he added a footnote: the theorem "admits exceptions". His example was the series

$$
\sin\varphi-\tfrac12\sin2\varphi+\tfrac13\sin3\varphi-\cdots
$$

Each term is continuous and the series converges for every $$\varphi$$; the sum is $$\varphi/2$$ for $$-\pi<\varphi<\pi$$ but $$0$$ at $$\varphi=\pi$$. The sum jumps, whereas by Cauchy's theorem it should be continuous.

## Origin, problem, difficulty

**Origin.** Fourier's trigonometric series (1807–1822) showed that an infinite sum of smooth functions can represent a function with jumps, such as the square wave in heat conduction problems. Mathematicians needed to know when limits, derivatives and integrals may be taken term by term.

**Problem.** Find conditions under which the sum of a series of continuous functions is continuous, and under which the series may be integrated or differentiated term by term.

**Difficulty.** The language of the time could not distinguish "for each $$x$$ there is $$N$$" from "there is $$N$$ that works for every $$x$$". Cauchy's proof silently used the second condition. Without a clear notation for quantifiers the error was very hard to see; many people believed the theorem for more than twenty years.

## The schoolteacher in Braunsberg

Karl Weierstrass was born in 1815 in Westphalia. His father wanted him to become a civil servant and sent him to study law and finance at Bonn; he left after four years without a degree. In 1839 he entered the teacher training course at Münster, where Christoph Gudermann taught elliptic functions through power series. In his examination essay of 1841 Weierstrass already used "uniform" (gleichmäßig) convergence of power series, but the essay was not printed until 1894.

He taught secondary school for fourteen years in the small towns of Deutsch-Krone and Braunsberg, teaching mathematics, physics, gymnastics and even handwriting. In the evenings he studied Abelian functions on his own. In 1854 his paper "Zur Theorie der Abelschen Functionen" in Crelle's journal surprised the mathematical world: an unknown schoolteacher had solved part of a problem left by Jacobi. The University of Königsberg gave him an honorary doctorate, and in 1856 he moved to Berlin.

## The turning point: the Berlin lectures

In Berlin, Weierstrass gave a cycle of lectures over several semesters, building analysis up from the real numbers. He published few books; the content spread through his students' notes, among them those of Hermann Amandus Schwarz, Gösta Mittag-Leffler and Sofia Kovalevskaya. Three things from these lectures are now in every textbook, and they are the main content of Chapter 01:

- **The $$\varepsilon$$–$$\delta$$ language.** Instead of "varies infinitely little", inequalities with explicit quantifiers, as in Definition 2 of lesson 01-03.
- **Uniform convergence.** A clear distinction between pointwise and uniform convergence, the proof that uniform limits of continuous functions are continuous (lesson 01-04), and the M-test that bears his name. Philipp Ludwig von Seidel and George Stokes, independently, had also identified this condition in 1847 while analysing Abel's example.
- **Bolzano–Weierstrass.** Every bounded sequence has a convergent subsequence (lesson 01-01). Bernard Bolzano in Prague had this idea as early as 1817, but few read him.

In 1872 Weierstrass presented to the Berlin Academy a function continuous everywhere but differentiable nowhere, showing how far geometric intuition can go wrong. In the same year Eduard Heine published the notion of uniform continuity; in 1895 Émile Borel proved the covering theorem for intervals. The Heine–Borel theorem of lesson 01-01 joins the two.

## Riemann's point at infinity

The second story of the chapter goes the other way: not adding rigour, but adding a point.

Stereographic projection is very old. Ptolemy in Alexandria, in the second century, described in the *Planisphaerium* how to project the celestial sphere onto a plane from a pole; the astrolabes of the Islamic world and medieval Europe used exactly this projection, because it maps circles on the celestial sphere to circles on the metal plate, easy to engrave with compasses. This is Theorem 4 of lesson 01-05, used for over a thousand years before complex numbers existed.

In 1851, in his doctoral thesis at Göttingen, Bernhard Riemann viewed a complex function as a map between two surfaces. To speak about functions such as $$1/z$$ or rational functions completely, he added a single point $$\infty$$ and regarded $$\mathbb{C}\cup\{\infty\}$$ as a sphere. Carl Neumann, in his 1865 book explaining Riemann's theory of Abelian integrals, drew this sphere and the stereographic projection explicitly; since then it has been called the Riemann sphere (some German texts call it the Neumann sphere).

## Legacy

<div class="textbook-statement" markdown="1">
**What remains.**

1. Cauchy's false theorem led to uniform convergence; in Chapter 05, Weierstrass's theorem will say that a limit, uniform on compact sets, of holomorphic functions is holomorphic.
2. The $$\varepsilon$$–$$\delta$$ language and compactness make it possible to prove existence theorems (Bolzano–Weierstrass, attained maxima) used throughout the course.
3. The Riemann sphere turns $$\infty$$ into an ordinary point; Chapter 06 studies singularities at $$\infty$$, Chapter 09 Möbius transformations as maps of the sphere.
</div>

## Questions for reflection

1. Prove that Abel's example does not converge uniformly on $$(-\pi,\pi)$$, using Theorem 2 of lesson 01-04 (no need to compute the sum).
2. Why would an astronomer need a projection that maps circles to circles, rather than just any projection?
3. Today we write "for every $$\varepsilon>0$$ there is $$N$$ such that for every $$z$$" and "for every $$z$$, for every $$\varepsilon>0$$ there is $$N$$". Which order of quantifiers corresponds to uniform convergence?

<details markdown="1">
<summary>Hints</summary>

1. If the series converged uniformly on $$(-\pi,\pi)$$ it would also converge uniformly on $$[-\pi,\pi]$$ (the terms are continuous, so the uniform Cauchy criterion passes to the closure), and the sum would be continuous on $$[-\pi,\pi]$$. But the sum equals $$\varphi/2\to\pi/2$$ as $$\varphi\to\pi^-$$ and is $$0$$ at $$\pi$$.
2. The important curves on the celestial sphere (horizon, celestial equator, ecliptic, altitude circles) are all circles; if their images are circles, the instrument maker needs only compasses to engrave them.
3. The first: $$N$$ is chosen before $$z$$, so it works for every $$z$$.

</details>
