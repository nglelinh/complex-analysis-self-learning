---
layout: post
title: "Cauchy's Integral Formula"
chapter: '05'
order: 1
lang: en
categories:
- chapter05
lesson_type: required
excerpt: "The values of a holomorphic function inside a circle are computed from its values on the circle; the mean value property; the formula for the derivative; Dixon's proof of the cycle form of Cauchy's theorem."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- state and prove Cauchy's integral formula for a disc;
- use the formula to evaluate contour integrals of functions of the form $$f(z)/(z-a)$$;
- write the value at the centre of a circle as the average of the values on the circle;
- prove the cycle form of Cauchy's theorem (lesson 04-06) by Dixon's argument.

</div>

Lesson 04-04 showed that the integral of a holomorphic function over a closed path in a disc is $$0$$. This lesson asks the next question: if we divide $$f(w)$$ by $$w-z$$, deliberately creating a singular point at $$z$$, what is the integral? The answer is $$2\pi i\,f(z)$$. As a consequence, the value of $$f$$ at every point inside a circle is determined by its values on that circle. Real analysis has nothing like this: a differentiable function on $$\mathbb{R}$$ can change arbitrarily inside an interval without changing its values at the endpoints.

## The formula for a disc

<div class="textbook-theorem" markdown="1">
**Theorem 1 (Cauchy's integral formula for a disc).** Let $$f$$ be holomorphic on an open set $$\Omega$$ containing the closed disc $$\overline{D}(a,r)$$. For every $$z\in D(a,r)$$:

$$
f(z)=\frac{1}{2\pi i}\oint_{C(a,r)}\frac{f(w)}{w-z}\,dw .
$$

</div>

*Proof idea.* The difference quotient $$\frac{f(w)-f(z)}{w-z}$$ is continuous at $$w=z$$ (its value there is $$f'(z)$$) and holomorphic everywhere else, so its integral is $$0$$ by lesson 04-04. What remains is $$f(z)\oint\frac{dw}{w-z}=2\pi i\,f(z)$$, using the winding number from lesson 04-05.

<div class="textbook-proof" markdown="1">
Since $$\overline{D}(a,r)$$ is compact and lies in $$\Omega$$, there is $$r'>r$$ with $$D(a,r')\subset\Omega$$. Fix $$z\in D(a,r)$$ and set

$$
g(w)=\begin{cases}\dfrac{f(w)-f(z)}{w-z}, & w\ne z,\\[2mm] f'(z), & w=z.\end{cases}
$$

$$g$$ is continuous on $$D(a,r')$$ (at $$w=z$$ this is the definition of $$f'(z)$$) and holomorphic on $$D(a,r')\setminus\{z\}$$. A disc is star-shaped, so Theorem 2 of lesson 04-04 (the version with one exceptional point) gives $$\oint_{C(a,r)}g(w)\,dw=0$$. Hence

$$
\oint_{C(a,r)}\frac{f(w)}{w-z}\,dw=f(z)\oint_{C(a,r)}\frac{dw}{w-z}=f(z)\cdot2\pi i\,n\big(C(a,r),z\big)=2\pi i\,f(z),
$$

because $$z$$ lies inside the circle, so $$n(C(a,r),z)=n(C(a,r),a)=1$$ (Theorem 2 of lesson 04-05).
</div>

If $$z$$ lies outside the closed disc, then $$w\mapsto f(w)/(w-z)$$ is holomorphic on a slightly larger disc that does not contain $$z$$, and the integral is $$0$$. Together: the integral equals $$2\pi i\,n(C(a,r),z)f(z)$$.

<div class="textbook-example" markdown="1">
**Example 1.** $$\displaystyle\oint_{C(0,2)}\frac{e^z}{z-1}\,dz=2\pi i\,e^1\approx17.0795\,i$$. Here $$f(z)=e^z$$ and the point $$1$$ lies inside $$C(0,2)$$.
</div>

<div class="textbook-example" markdown="1">
**Example 2.** Compute $$\oint_{C(i,1)}\frac{dz}{z^2+1}$$. Write $$\frac{1}{z^2+1}=\frac{1/(z+i)}{z-i}$$. The function $$f(z)=\frac1{z+i}$$ is holomorphic on $$D(i,\tfrac32)$$, since $$-i$$ is at distance $$2$$ from $$i$$. Theorem 1 gives

$$
\oint_{C(i,1)}\frac{dz}{z^2+1}=2\pi i\cdot\frac{1}{2i}=\pi .
$$

For the larger circle $$C(0,2)$$ containing both $$\pm i$$, split $$\frac1{z^2+1}=\frac1{2i}\Big(\frac1{z-i}-\frac1{z+i}\Big)$$ and get $$\frac{2\pi i}{2i}(1-1)=0$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3.** Compute $$\oint_{C(0,3)}\frac{e^z}{z(z-2)}\,dz$$. Split $$\frac1{z(z-2)}=\frac12\Big(\frac1{z-2}-\frac1z\Big)$$ and apply Theorem 1 to each term:

$$
\oint_{C(0,3)}\frac{e^z}{z(z-2)}\,dz=\frac12\Big(2\pi i\,e^2-2\pi i\,e^0\Big)=\pi i\,(e^2-1)\approx20.0718\,i .
$$

</div>

**Counterexample: holomorphy is needed.** Take $$f(z)=\bar z$$, $$z=\tfrac12$$, $$r=1$$. On $$C(0,1)$$ we have $$\bar w=1/w$$, so

$$
\frac1{2\pi i}\oint_{C(0,1)}\frac{\bar w}{w-\frac12}\,dw=\frac1{2\pi i}\oint_{C(0,1)}\frac{dw}{w\,(w-\frac12)}=\frac1{2\pi i}\cdot2\pi i\,(-2+2)=0\ne\tfrac12=f(\tfrac12).
$$

The function $$\bar z$$ is continuous, even smooth in the real sense, but it does not satisfy Cauchy–Riemann, and the formula fails.

## The mean value property

Put $$w=a+re^{i\theta}$$, $$dw=ire^{i\theta}d\theta$$ in Theorem 1 with $$z=a$$:

<div class="textbook-theorem" markdown="1">
**Corollary 2 (Mean value property).** If $$f$$ is holomorphic on an open set containing $$\overline{D}(a,r)$$ then

$$
f(a)=\frac{1}{2\pi}\int_0^{2\pi}f\big(a+re^{i\theta}\big)\,d\theta .
$$

Taking real parts: the harmonic function $$u=\operatorname{Re} f$$ has the same property.
</div>

<div class="textbook-example" markdown="1">
**Example 4.** With $$f(z)=e^z$$, $$a=0$$, $$r=1$$: $$e^{e^{i\theta}}=e^{\cos\theta}\big(\cos(\sin\theta)+i\sin(\sin\theta)\big)$$. Corollary 2 gives

$$
\int_0^{2\pi}e^{\cos\theta}\cos(\sin\theta)\,d\theta=2\pi,\qquad \int_0^{2\pi}e^{\cos\theta}\sin(\sin\theta)\,d\theta=0 .
$$

The first real integral has no elementary antiderivative, but numerical integration gives $$6.283185\ldots=2\pi$$.
</div>

## The formula for the derivative

We differentiate both sides of Theorem 1 with respect to $$z$$, moving the derivative inside the integral. The following lemma justifies this.

<div class="textbook-lemma" markdown="1">
**Lemma 3.** Let $$\gamma$$ be a path, $$\varphi$$ continuous on $$\gamma^*$$, and for $$m\ge1$$ put

$$
\Phi_m(z)=\oint_\gamma\frac{\varphi(w)}{(w-z)^m}\,dw,\qquad z\notin\gamma^* .
$$

Then $$\Phi_m$$ is holomorphic on $$\mathbb{C}\setminus\gamma^*$$ and $$\Phi_m'=m\,\Phi_{m+1}$$.
</div>

<div class="textbook-proof" markdown="1">
Fix $$z_0\notin\gamma^*$$, let $$\delta=\operatorname{dist}(z_0,\gamma^*)>0$$ and take $$\lvert z-z_0\rvert<\delta/2$$. For $$w\in\gamma^*$$ put $$A=w-z$$, $$B=w-z_0$$; then $$\lvert A\rvert>\delta/2$$, $$\lvert B\rvert\ge\delta$$ and $$B-A=z-z_0$$. The identity $$A^{-m}-B^{-m}=(B-A)\sum_{k=1}^{m}A^{-k}B^{-(m+1-k)}$$ gives

$$
\frac{\Phi_m(z)-\Phi_m(z_0)}{z-z_0}=\oint_\gamma\varphi(w)\sum_{k=1}^{m}(w-z)^{-k}(w-z_0)^{-(m+1-k)}\,dw .
$$

As $$z\to z_0$$, each factor $$(w-z)^{-k}$$ tends to $$(w-z_0)^{-k}$$ uniformly in $$w\in\gamma^*$$, since $$\lvert(w-z)^{-k}-(w-z_0)^{-k}\rvert\le\lvert z-z_0\rvert\,k\,(2/\delta)^{k+1}$$ (by the same identity). By Corollary 4 of lesson 04-01 (uniform limits pass through the integral), the right-hand side tends to $$\oint_\gamma\varphi(w)\,m\,(w-z_0)^{-m-1}\,dw=m\,\Phi_{m+1}(z_0)$$.
</div>

Applying Lemma 3 with $$\varphi=f/(2\pi i)$$ on $$C(a,r)$$:

<div class="textbook-theorem" markdown="1">
**Corollary 4.** With $$f$$ and $$a,r$$ as in Theorem 1, on $$D(a,r)$$ we have

$$
f'(z)=\frac{1}{2\pi i}\oint_{C(a,r)}\frac{f(w)}{(w-z)^2}\,dw,
$$

and $$f'$$ is again holomorphic on $$D(a,r)$$. Since every point of $$\Omega$$ is the centre of such a disc, the derivative of a holomorphic function is holomorphic, in particular continuous.
</div>

Repeating this gives derivatives of all orders; lesson 05-02 develops this. Here we only need Corollary 4 to prove the cycle form.

## Proof of the cycle form of Cauchy's theorem

Recall Theorem 4 of lesson 04-06.

<div class="textbook-theorem" markdown="1">
**Theorem 5 (Cauchy, cycle form).** Let $$\Omega$$ be open and $$\Gamma$$ a cycle in $$\Omega$$ with $$n(\Gamma,a)=0$$ for every $$a\notin\Omega$$. For every $$f$$ holomorphic on $$\Omega$$ and every $$z\in\Omega\setminus\Gamma^*$$:

$$
n(\Gamma,z)\,f(z)=\frac{1}{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}\,dw,\qquad \oint_\Gamma f(w)\,dw=0 .
$$

</div>

*Proof idea (J. D. Dixon, 1971).* Combine the two sides into one function $$h(z)$$ on $$\Omega$$; we must show $$h\equiv0$$. Outside $$\Omega$$, at points of winding number $$0$$, the right-hand side still makes sense, and the two definitions agree on the overlap. We obtain an entire function tending to $$0$$ at infinity, so it is $$0$$. The last step is Liouville's theorem (lesson 05-03), proved directly here.

<div class="textbook-proof" markdown="1">
**Step 1: a function of two variables.** Put $$g(z,w)=\frac{f(w)-f(z)}{w-z}$$ for $$w\ne z$$ and $$g(z,z)=f'(z)$$. The function $$g$$ is continuous on $$\Omega\times\Omega$$: off the diagonal this is clear; near a point $$(z_0,z_0)$$, for $$z,w$$ in a disc $$D(z_0,\delta)\subset\Omega$$, $$f$$ is a primitive of $$f'$$ along the segment $$[z,w]$$, so

$$
g(z,w)-f'(z_0)=\int_0^1\Big(f'\big(z+t(w-z)\big)-f'(z_0)\Big)\,dt,
$$

which is small when $$z,w$$ are close to $$z_0$$, because $$f'$$ is continuous (Corollary 4).

**Step 2: $$h$$ is holomorphic.** Put $$h(z)=\frac1{2\pi i}\oint_\Gamma g(z,w)\,dw$$ for $$z\in\Omega$$. Since $$g$$ is uniformly continuous on the compact set $$\overline{D}\times\Gamma^*$$ for every closed disc $$\overline{D}\subset\Omega$$, $$h$$ is continuous. Take a triangle $$T$$ inside a disc $$D\subset\Omega$$. For each fixed $$w$$, $$z\mapsto g(z,w)$$ is continuous on $$\Omega$$ and holomorphic except at $$z=w$$, so $$\oint_{\partial T}g(z,w)\,dz=0$$ (Theorem 3 of lesson 04-03). Exchanging the two integrals (the integrand is continuous on the product of the two parameter intervals):

$$
\oint_{\partial T}h(z)\,dz=\frac1{2\pi i}\oint_\Gamma\Big(\oint_{\partial T}g(z,w)\,dz\Big)dw=0 .
$$

As in the proof of Theorem 1 of lesson 04-04, $$H(z)=\int_{[c,z]}h$$ ($$c$$ the centre of $$D$$) is a primitive of $$h$$ on $$D$$. $$H$$ is holomorphic, so by Corollary 4, $$h=H'$$ is holomorphic on $$D$$. Hence $$h$$ is holomorphic on $$\Omega$$. (This argument is Morera's theorem, lesson 05-04.)

**Step 3: extension to the whole plane.** Let $$\Omega_1=\{z\in\mathbb{C}\setminus\Gamma^*:n(\Gamma,z)=0\}$$. This set is open (the winding number is constant on each component of $$\mathbb{C}\setminus\Gamma^*$$), and by hypothesis $$\mathbb{C}\setminus\Omega\subset\Omega_1$$, so $$\Omega\cup\Omega_1=\mathbb{C}$$. On $$\Omega_1$$ put $$h_1(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}\,dw$$, holomorphic by Lemma 3. For $$z\in\Omega\cap\Omega_1$$,

$$
h(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}\,dw-f(z)\,n(\Gamma,z)=h_1(z).
$$

So the function $$\phi$$ equal to $$h$$ on $$\Omega$$ and to $$h_1$$ on $$\Omega_1$$ is entire.

**Step 4: $$\phi\equiv0$$.** Choose $$R$$ with $$\Gamma^*\subset D(0,R)$$. The set $$\{\lvert z\rvert>R\}$$ lies in the unbounded component of $$\mathbb{C}\setminus\Gamma^*$$, where the winding number is $$0$$, so there $$\phi=h_1$$ and

$$
\lvert\phi(z)\rvert\le\frac{L(\Gamma)\,\max_{\Gamma^*}\lvert f\rvert}{2\pi\,(\lvert z\rvert-R)}\longrightarrow0\quad(\lvert z\rvert\to\infty).
$$

Therefore $$\phi$$ is bounded on $$\mathbb{C}$$, say $$\lvert\phi\rvert\le M$$. For every $$a$$ and every $$\rho>0$$, Corollary 4 on $$C(a,\rho)$$ gives $$\lvert\phi'(a)\rvert\le\frac1{2\pi}\cdot\frac{M}{\rho^2}\cdot2\pi\rho=\frac M\rho$$. Letting $$\rho\to\infty$$: $$\phi'\equiv0$$, so $$\phi$$ is constant, and the constant equals the limit $$0$$ at infinity.

**Conclusion.** For $$z\in\Omega\setminus\Gamma^*$$: $$0=h(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}dw-n(\Gamma,z)f(z)$$, which is the first formula. Applying it to the holomorphic function $$w\mapsto(w-z)f(w)$$ (for any $$z\in\Omega\setminus\Gamma^*$$) gives $$n(\Gamma,z)\cdot0=\frac1{2\pi i}\oint_\Gamma f(w)\,dw$$, which is the second formula.
</div>

Lesson 04-06 only used the statement of Theorem 5; from now on that statement has a complete proof. Note that the proof never needs to know which region the curve $$\Gamma$$ "encloses", only winding numbers, and it does not use the Jordan curve theorem.

<div class="textbook-example" markdown="1">
**Example 5.** Let $$\Gamma=C(0,2)+C(0,1)$$ (both circles, both positively oriented) and $$z=\tfrac12$$. Then $$n(\Gamma,\tfrac12)=2$$. For $$f(w)=e^w$$, holomorphic on $$\mathbb{C}$$, Theorem 5 gives

$$
\oint_\Gamma\frac{e^w}{w-\frac12}\,dw=2\pi i\cdot2\,e^{1/2}=4\pi i\sqrt e\approx20.7184\,i .
$$

</div>

## Interactive

The "Cauchy formula" tab sends a bright point around the circle $$C(a,r)$$ and accumulates the integral $$\frac1{2\pi i}\oint\frac{f(w)}{w-z_0}\,dw$$. Drag $$z_0$$ outside the circle to see the value jump to $$0$$.

{% include interactive-frame.html
  title="Cauchy formula"
  description="A bright point runs around the circle; the running sum tends to f(z₀) when z₀ is inside, to 0 when z₀ is outside."
  path="interactives/chapter05/cauchy.html?tab=formula&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\oint_{C(0,2)}\dfrac{z^2}{z+1}\,dz$$.
2. Compute $$\oint_{C(0,1)}\dfrac{\cos z}{z}\,dz$$.
3. Compute $$\oint_{C(2,2)}\dfrac{dz}{z^2-1}$$.
4. Using the mean value property, compute $$\int_0^{2\pi}\cos(\cos\theta)\cosh(\sin\theta)\,d\theta$$.
5. Let $$f$$ be holomorphic on an open set containing $$\overline{\mathbb{D}}$$ with $$\lvert f\rvert\le M$$ on $$C(0,1)$$. Prove $$\lvert f(z)\rvert\le\dfrac{M}{1-\lvert z\rvert}$$ for every $$z\in\mathbb{D}$$.
6. Why does Theorem 1 not apply to $$f(z)=1/z$$ on $$C(1,2)$$ at $$z=1$$? Compute $$\frac1{2\pi i}\oint_{C(1,2)}\frac{dw}{w(w-1)}$$ directly and compare with $$f(1)=1$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$f(z)=z^2$$, the point $$-1$$ is inside: $$2\pi i\cdot(-1)^2=2\pi i$$.
2. $$2\pi i\cos0=2\pi i$$.
3. $$C(2,2)$$ contains $$1$$ (distance $$1$$ from the centre) but not $$-1$$ (distance $$3$$). With $$f(z)=\frac1{z+1}$$: $$2\pi i\cdot\frac12=\pi i$$.
4. $$\cos(e^{i\theta})=\cos(\cos\theta)\cosh(\sin\theta)-i\sin(\cos\theta)\sinh(\sin\theta)$$. The real part of Corollary 2 with $$f=\cos$$, $$a=0$$, $$r=1$$ gives $$2\pi\cos0=2\pi$$.
5. For $$\lvert z\rvert<1$$ and $$\lvert w\rvert=1$$: $$\lvert w-z\rvert\ge1-\lvert z\rvert$$. Theorem 1 gives $$\lvert f(z)\rvert\le\frac1{2\pi}\cdot\frac{M}{1-\lvert z\rvert}\cdot2\pi$$.
6. $$1/z$$ is not holomorphic at $$0\in\overline{D}(1,2)$$. Split $$\frac1{w(w-1)}=\frac1{w-1}-\frac1w$$; both $$0$$ and $$1$$ are inside $$C(1,2)$$, so the integral is $$1-1=0\ne1$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- **Cauchy's formula:** $$f(z)=\frac1{2\pi i}\oint_{C(a,r)}\frac{f(w)}{w-z}\,dw$$ for $$z\in D(a,r)$$; outside the closed disc the integral is $$0$$.
- The value at the centre is the average over the circle.
- Differentiation under the integral sign (Lemma 3): $$f'$$ is holomorphic too.
- Cycle form (Dixon): $$n(\Gamma,z)f(z)=\frac1{2\pi i}\oint_\Gamma\frac{f(w)}{w-z}dw$$ when $$\Gamma$$ winds around no point outside $$\Omega$$.

</div>
