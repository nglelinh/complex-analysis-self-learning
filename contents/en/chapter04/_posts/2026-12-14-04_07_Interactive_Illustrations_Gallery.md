---
layout: post
title: "Interactive Illustrations Gallery"
chapter: '04'
order: 7
lang: en
categories:
- chapter04
lesson_type: optional
excerpt: "The four interactives of Chapter 04: when a contour integral depends on the path; the subdivision steps in Goursat's proof; the winding number with a draggable point a; deforming a curve across a singular point. Each comes with exploration questions and hints."
---

Chapter 04 has one main idea: for a holomorphic function, the integral over a closed path depends only on how many times the path winds around the singular points. The four interactives below let you check this numerically.

## What to look for

<div class="textbook-statement" markdown="1">
**Remember.** After trying the interactives below you should see that:

1. Functions with a primitive ($$z^2$$, $$e^z$$) give an integral that does not change when the path changes; $$\bar z$$ and $$\operatorname{Re} z$$ do not.
2. For $$1/z$$, the integral from $$A$$ to $$B$$ takes only a few discrete values, $$2\pi i$$ apart.
3. In Goursat's proof, $$4^n\lvert I(T^{(n)})\rvert$$ is constant for $$\bar z$$, while for $$1/z$$ it grows like $$4^n$$ because the chosen triangle always contains the singular point.
4. The winding number is the number of turns of the arrow from $$a$$ to $$\gamma(t)$$; it is constant on each coloured region and changes by $$\pm1$$ when crossing the curve.
5. Deforming the curve does not change the integral until the curve touches a singular point.
</div>

## Interactive 1: contour integral

{% include interactive-frame.html
  title="Contour integral"
  description="The path from A = 1.5 to B = −1.5 with bend h; compare the integrals of z², eᶻ, z̄, 1/z, Re z and the ML bound."
  path="interactives/chapter04/contour.html?tab=integral&lang=en"
  height="660px"
%}

**Exploration questions.**

1. Choose $$z^2$$, then $$e^z$$. Drag $$h$$ from $$-2.5$$ to $$2.5$$. What is the integral, and does it change?
2. Choose $$\bar z$$. Read the integral at $$h=0.5$$ and $$h=2.5$$. How does it depend on $$h$$? Compare with $$\operatorname{Re} z$$.
3. Choose $$1/z$$. Read the integral for $$h>0$$ and $$h<0$$. What happens at $$h=0$$?
4. With $$1/z$$ and $$h=0.5$$, compare the $$ML$$ bound with the modulus of the integral.

<details markdown="1">
<summary>Hints</summary>

1. $$z^2$$: $$\dfrac{B^3-A^3}{3}=\dfrac{-3.375-3.375}{3}=-2.25$$. $$e^z$$: $$e^{-1.5}-e^{1.5}\approx-4.2586$$. Unchanged for every $$h$$ (Theorem 1 of lesson 04-02).
2. $$h=0.5$$: $$1.9099i$$; $$h=2.5$$: $$9.5493i$$. The integral equals $$\tfrac{12}{\pi}h\,i$$, that is, $$2i$$ times the (signed) area between the path and the segment $$[B,A]$$, matching the formula $$\oint\bar z\,dz=2i\,A(T)$$ from lesson 04-03. For $$\operatorname{Re} z=\tfrac12(z+\bar z)$$ the integral is half as large, because $$\int z\,dz$$ is path independent and equals $$0$$ here ($$A^2=B^2$$).
3. $$h>0$$: $$i\pi$$; $$h<0$$: $$-i\pi$$. At $$h=0$$ the path passes through $$0$$ and the integral is not defined. The difference $$2\pi i=\oint_{C(0,1)}dz/z$$.
4. $$M=2$$ (the point closest to the origin is $$0.5i$$), $$L\approx3.1961$$, bound $$\approx6.39$$, larger than $$\pi\approx3.14$$.

</details>

## Interactive 2: Goursat subdivision

{% include interactive-frame.html
  title="Goursat subdivision"
  description="Increase the number of subdivision steps; the panel lists |I(Tₙ)|, 4ⁿ|I(Tₙ)| and dₙ·pₙ."
  path="interactives/chapter04/contour.html?tab=goursat&lang=en"
  height="660px"
%}

**Exploration questions.**

1. Choose $$\bar z$$. Read the integral over $$\partial T$$ and the column $$4^n\lvert I(T_n)\rvert$$. Why is this column constant?
2. Choose $$z^2$$. How large are the values in the table? Why are they not exactly $$0$$?
3. Choose $$1/z$$. Follow the chosen triangle and the column $$\lvert I(T_n)\rvert$$. Which step of Goursat's proof no longer works?
4. Choose $$\lvert z\rvert^2$$ and set $$n=7$$. Where does the column $$4^n\lvert I(T_n)\rvert$$ seem to be heading?

<details markdown="1">
<summary>Hints</summary>

1. $$10.64i$$: the triangle has area $$5.32$$ and $$\oint\bar z\,dz=2i\cdot5.32$$. Each small triangle has a quarter of the area, so $$\lvert I(T_n)\rvert=10.64/4^n$$ and $$4^n\lvert I(T_n)\rvert=10.64$$ at every step.
2. About $$10^{-15}$$ to $$10^{-17}$$: floating-point rounding error. In theory every integral is $$0$$.
3. The chosen triangle is always the one containing $$0$$, and $$\lvert I(T_n)\rvert=2\pi\approx6.2832$$ at every step. Step 3 (linear approximation at $$z_0$$) needs $$f$$ to be differentiable at the limit point $$z_0=0$$, where $$1/z$$ is not even defined.
4. About $$22.6$$, still growing slowly. By exercise 6 of lesson 04-03, $$I(T)=2i\iint_Tz\,dx\,dy\approx2i\,z_0A(T)$$ for small triangles, so the limit is $$2\lvert z_0\rvert\cdot5.32$$, where $$z_0$$ is the limit point (here the vertex $$-1.7-1.3i$$, giving $$\approx22.77$$). For a non-holomorphic function $$I(T_n)$$ is only as small as the area $$4^{-n}$$, not smaller, so the proof cannot force it to $$0$$.

</details>

## Interactive 3: winding number

{% include interactive-frame.html
  title="The winding number of a curve"
  description="Drag the point a; the arrow from a to γ(t) turns; the background is coloured by n(γ, a)."
  path="interactives/chapter04/contour.html?tab=winding&lang=en"
  height="660px"
%}

**Exploration questions.**

1. For Pascal's limaçon and $$a=0.5$$, drag $$t$$ from $$0$$ to $$1$$. What is the angle turned at $$t=0.5$$ and at $$t=1$$?
2. Drag $$a$$ into the region between the two loops, then outside. How does the winding number change?
3. Choose "Figure eight". What are the winding numbers in the two lobes? Why do they have opposite signs?
4. Choose "Circle traversed twice". Why is there a narrow band with winding number $$1$$ between the region with winding number $$2$$ and the region with winding number $$0$$?

<details markdown="1">
<summary>Hints</summary>

1. $$360^\circ$$ at $$t=0.5$$ and $$720^\circ$$ at $$t=1$$: winding number $$2$$ (Example 3 of lesson 04-05). The numerical integral gives about $$2.0001$$.
2. Between the loops: $$1$$; outside: $$0$$. Each crossing of the curve changes the winding number by exactly $$1$$.
3. Left lobe $$1$$, right lobe $$-1$$: the curve traverses the left lobe counterclockwise and the right lobe clockwise.
4. The curve's radius grows from $$1.3$$ to $$1.65$$ over two turns, then a straight segment joins it back to the start. Points of modulus less than $$1.3$$ are wound around twice; points between the inner and the outer turn are wound around only once.

</details>

## Interactive 4: deforming the curve

{% include interactive-frame.html
  title="Deforming the curve"
  description="Drag s to deform; drag the singular point b; watch (1/2πi)∮ f dz."
  path="interactives/chapter04/contour.html?tab=homotopy&lang=en"
  height="660px"
%}

**Exploration questions.**

1. With $$f=\dfrac1z+\dfrac1{z-b}$$ and $$b=1.2+0.3i$$ (the default), drag $$s$$ from $$0$$ to $$1$$. For which $$s$$ does $$\frac1{2\pi i}\oint f\,dz$$ change?
2. Choose $$f=\dfrac1{z(z-b)}$$ and repeat. What are the values before and after the curve sweeps across $$b$$?
3. Drag $$b$$ far away (say $$b=2.8$$). Does the value still change?

<details markdown="1">
<summary>Hints</summary>

1. It equals $$1$$ for $$s<0.441$$ and $$2$$ for $$s>0.441$$. In the direction of $$b$$ (angle $$\approx0.245$$ rad) the radius of the curve is $$0.5+1.6696\,s$$, which equals $$\lvert b\rvert\approx1.2369$$ at $$s\approx0.4414$$.
2. $$f=\dfrac1b\Big(\dfrac1{z-b}-\dfrac1z\Big)$$, so the value is $$\dfrac{n(\gamma_s,b)-n(\gamma_s,0)}{b}$$: before, $$-\dfrac1b\approx-0.7843+0.1961i$$; after, $$0$$. The curve winds around both singular points and yet the integral is $$0$$.
3. No: the largest radius of the curve is $$2.5$$, so for $$\lvert b\rvert>2.5$$ the curve never touches $$b$$, and $$n(\gamma_s,b)=0$$ for every $$s$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- Functions with a primitive: the integral depends only on the endpoints; $$1/z$$ gives values $$2\pi i$$ apart.
- Goursat's proof forces the integral to $$0$$ because of differentiability; for $$\bar z$$ or $$1/z$$ the subdivision cannot.
- The winding number is the number of turns of $$\gamma(t)-a$$, constant on each component of the complement.
- A continuous deformation avoiding singular points keeps the integral; for $$f=\sum_k\frac{c_k}{z-a_k}$$, $$\oint_\gamma f\,dz=2\pi i\sum_kc_k\,n(\gamma,a_k)$$.

</div>
