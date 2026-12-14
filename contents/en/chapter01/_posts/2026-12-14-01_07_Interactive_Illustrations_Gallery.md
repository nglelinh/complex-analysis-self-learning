---
layout: post
title: "Interactive Illustrations Gallery"
chapter: '01'
order: 7
lang: en
categories:
- chapter01
lesson_type: optional
excerpt: "The seven interactives of Chapter 01: open sets and domains, partial sums, domain coloring, grid images, uniform convergence, the Riemann sphere, curves; each with exploration questions and answers."
---

Chapter 01 is all definitions: open sets, compactness, uniform convergence, the point at infinity. Such definitions are easy to skim without seeing what they rule out. This gallery gathers the seven interactives of the chapter; each comes with a few questions that let you see with your own eyes that a hypothesis is needed, before rereading the proof.

## Things to observe

<div class="textbook-statement" markdown="1">
**Key points.** After trying the interactives below you should have seen that:

1. In an open set every point has a disc inside the set; on the boundary of a closed disc it does not.
2. The partial sums of $$\sum z^n/n$$ at a point $$z\ne1$$ of the unit circle spiral slowly into the limit, much more slowly than for $$\lvert z\rvert<1$$.
3. In a domain coloring, a zero of order $$m$$ is where the colour wheel turns $$m$$ times; a pole is where the level rings pile up.
4. A holomorphic function maps a square grid to curves meeting at right angles; a function involving $$\bar z$$ does not.
5. The series $$\sum z^n$$ converges uniformly on $$\lvert z\rvert\le r$$ for every $$r<1$$, but the number of terms needed grows without bound as $$r\to1$$.
6. Stereographic projection maps circles to circles; circles through the north pole correspond to lines.
7. Length belongs to the path, not the trace; a spiral winding infinitely often can still have finite length.
</div>

## Interactive 1: open sets, boundary and domains

{% include interactive-frame.html
  title="Open sets, boundary and domains"
  description="Choose a set and drag z; the gold disc is the largest disc centred at z inside the set."
  path="interactives/chapter01/topology_sphere.html?tab=sets&lang=en"
  height="660px"
%}

**Exploration questions.**

1. Choose the closed disc $$\lvert z\rvert\le1.5$$ and drag $$z$$ exactly onto the boundary circle. What is the radius of the gold disc? What does that say about openness?
2. Choose the punctured disc. Does $$0$$ belong to the set? Drag $$z$$ close to $$0$$: how does the gold disc change?
3. For "Two disjoint discs", is the set open? Is it a domain? Why?

<details markdown="1">
<summary>Hints</summary>

1. The radius is $$0$$: a boundary point belongs to the set but is not an interior point, so the closed disc is not open.
2. No. The radius of the gold disc is $$\min(\lvert z\rvert,1.5-\lvert z\rvert)$$, which tends to $$0$$ as $$z\to0$$; the set is still open because each of its points has a positive radius.
3. Open but not connected (the open sets $$D(-1.4,1)$$ and $$D(1.4,1)$$ separate it), so not a domain.

</details>

## Interactive 2: partial sums of a complex series

{% include interactive-frame.html
  title="Partial sums of a complex series"
  description="Drag z; the polyline joins the partial sums, the gold dot is the exact sum when the series converges."
  path="interactives/chapter01/topology_sphere.html?tab=series&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$\sum z^n$$, drag $$z$$ outside the unit disc. What does the polyline look like?
2. With $$\sum z^n/n$$, put $$z=i$$ (drag to the point $$(0,1)$$). Which value is $$S_{200}$$ close to?
3. With $$\sum z^n/n^2$$, does the series converge at $$z=1$$? What is the sum approximately?

<details markdown="1">
<summary>Hints</summary>

1. The partial sums run away along a widening spiral: the terms do not tend to $$0$$.
2. $$-\operatorname{Log}(1-i)=-\tfrac12\ln2+i\tfrac\pi4\approx-0.347+0.785\,i$$ (lesson 01-02).
3. Yes, absolutely; the sum is $$\pi^2/6\approx1.645$$.

</details>

## Interactive 3: domain coloring

{% include interactive-frame.html
  title="Domain coloring of a complex function"
  description="Choose a function; hue is the argument of f(z), the level rings show the modulus."
  path="interactives/chapter01/topology_sphere.html?tab=color&lang=en"
  height="660px"
%}

**Exploration questions.**

1. For $$f(z)=z^2$$, going once around the origin, how many times do you meet red? For $$z^3-1$$, how many points are there where all colours meet, and where are they?
2. Compare $$z$$ with $$1/z$$: is the order of colours going counter-clockwise around the origin the same?
3. For $$e^z$$, what are the level rings? Why?

<details markdown="1">
<summary>Hints</summary>

1. Twice, because $$\arg z^2=2\arg z$$. The function $$z^3-1$$ has three zeros $$1,e^{\pm2\pi i/3}$$, the vertices of an equilateral triangle.
2. Opposite: $$\arg(1/z)=-\arg z$$. Zeros and poles are told apart by the direction in which the colours turn.
3. Vertical lines, because $$\lvert e^z\rvert=e^{\operatorname{Re}z}$$ depends only on the real part.

</details>

## Interactive 4: image of a grid

{% include interactive-frame.html
  title="Image of a grid under a complex function"
  description="The faint square grid and its bright image under f; change the function and the grid size."
  path="interactives/chapter01/topology_sphere.html?tab=grid&lang=en"
  height="660px"
%}

**Exploration questions.**

1. For $$z^2$$, what are the images of the vertical and horizontal lines? At what angle do they meet?
2. Choose $$f(z)=\bar z+0.3z^2$$. Are the cells of the image grid still nearly square?
3. For $$1/z$$, what is the image of a line not through the origin?

<details markdown="1">
<summary>Hints</summary>

1. Two families of parabolas (lesson 01-03, Example 4), meeting at right angles.
2. No: the cells are skewed into parallelograms. This function is not holomorphic; Chapter 02 explains why the Cauchy–Riemann equations are equivalent to small squares being only rotated and scaled.
3. A circle through the origin (lesson 00-04).

</details>

## Interactive 5: uniform convergence

{% include interactive-frame.html
  title="Uniform convergence of the geometric series"
  description="Drag the radius r and the number of terms N; the plot shows the largest error on the disc |z| ≤ r."
  path="interactives/chapter01/topology_sphere.html?tab=uniform&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$r=0.5$$, how many terms make the error smaller than $$10^{-3}$$? With $$r=0.9$$ and $$r=0.99$$?
2. Keep $$N=20$$ and drag $$r$$ towards $$1$$. Where on the disc is the bright region (large error)?
3. What can you conclude about uniform convergence on the whole disc $$\mathbb{D}$$?

<details markdown="1">
<summary>Hints</summary>

1. The largest error is $$r^{N+1}/(1-r)$$. With $$r=0.5$$: $$N\ge10$$. With $$r=0.9$$: $$N\ge87$$. With $$r=0.99$$: $$N\ge1145$$.
2. Near $$z=1$$, where $$1/(1-z)$$ is unbounded.
3. The convergence is not uniform on $$\mathbb{D}$$, but it is uniform on compact subsets (lesson 01-04).

</details>

## Interactive 6: the Riemann sphere

{% include interactive-frame.html
  title="The Riemann sphere and stereographic projection"
  description="Drag to rotate the sphere; change the centre and radius of the circle in the plane, and the point z."
  path="interactives/chapter01/topology_sphere.html?tab=sphere&lang=en"
  height="660px"
%}

**Exploration questions.**

1. Put $$z=1+i$$. What are the coordinates of the point on the sphere? Compare with exercise 1 of lesson 01-05.
2. Move $$z$$ far from the origin (for example $$2.5+2.5i$$). Where is $$P$$ on the sphere, and what is $$\chi(z,\infty)$$?
3. Adjust the centre and radius so that $$\lvert c\rvert=r$$. Does the image on the sphere pass through the south pole (the image of $$0$$)?

<details markdown="1">
<summary>Hints</summary>

1. $$\big(\tfrac23,\tfrac23,\tfrac13\big)$$.
2. Near the north pole $$N$$. $$\lvert z\rvert^2=12.5$$, $$\chi(z,\infty)=2/\sqrt{13.5}\approx0.544$$.
3. Yes: the circle passes through $$0$$, so its image passes through the south pole. Its image under $$1/z$$ (a rotation swapping the poles) passes through $$N$$, so it is a line.

</details>

## Interactive 7: curves and length

{% include interactive-frame.html
  title="Curves, tangents and length"
  description="Choose a curve and drag t; the arrow is γ′(t), the panel shows the length travelled."
  path="interactives/chapter01/topology_sphere.html?tab=curves&lang=en"
  height="660px"
%}

**Exploration questions.**

1. What is the total length of the ellipse $$2\cos t+i\sin t$$? Compare with lesson 01-06.
2. The spiral in the interactive is $$2.5\,e^{(-0.1+i)t}$$ with $$t\in[0,8\pi]$$. Compute its total length by formula and compare with the number on screen.
3. For the cycloid, what does the tangent arrow do at $$t=0$$ and $$t=2\pi$$? Is the cycloid smooth on $$[0,2\pi]$$?

<details markdown="1">
<summary>Hints</summary>

1. About $$9.6884$$.
2. $$L=2.5\sqrt{1.01}\cdot10\,(1-e^{-0.8\pi})\approx23.09$$.
3. $$\gamma'(t)=(1-\cos t)+i\sin t$$ vanishes at both ends: the cycloid has cusps and is not smooth by our definition (which needs $$\gamma'\ne0$$), even though its length is finite and equals $$8$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Open sets, domains and compact sets are tested with discs around each point; Interactive 1 shows the difference between an open and a closed disc.
- Convergence of numerical series and uniform convergence of function series become visible through partial sums and the largest error.
- Domain coloring, grid images and the Riemann sphere are three ways of seeing complex functions used again in every later chapter.

</div>
