---
layout: post
title: "Inverse Trigonometric Functions and Branch Practice"
chapter: '03'
order: 5
lang: en
categories:
- chapter03
lesson_type: required
excerpt: "Writing arcsin, arccos, arctan through logarithms, their principal branches and cuts, values on the cut in different libraries, and a procedure for checking branches with SymPy and mpmath, with common mistakes."
---

<div class="textbook-objectives" markdown="1">

**Objectives.** After this lesson you can:

- derive $$\arcsin w=-i\log\big(iw+\sqrt{1-w^2}\big)$$ and $$\arctan w=\tfrac1{2i}\log\tfrac{1+iw}{1-iw}$$;
- identify the cuts of the principal branches $$\operatorname{Arcsin}$$, $$\operatorname{Arccos}$$, $$\operatorname{Arctan}$$ and prove they are holomorphic off the cuts;
- explain why Python, SymPy and mpmath may give different results at a point on a cut;
- use a numerical checking procedure to catch branch errors in a formula.

</div>

Complex trigonometric functions are combinations of $$e^{iz}$$, so their inverses are combinations of $$\log$$ and square roots. All the branch difficulties of the previous two lessons appear here at once. The second half of the lesson is practice: checking a formula with branches on a computer.

## Arcsin through the logarithm

Solve $$\sin z=w$$: with $$t=e^{iz}$$, the equation $$\dfrac{t-t^{-1}}{2i}=w$$ becomes $$t^2-2iwt-1=0$$, so $$t=iw+\sqrt{1-w^2}$$, where the root takes both values. From $$e^{iz}=t$$:

$$
\arcsin w=-i\log\Big(iw+\sqrt{1-w^2}\Big).
$$

The two roots $$t_1,t_2$$ have product $$-1$$, so neither is $$0$$ and $$\log$$ is always defined. By exercise 3 of lesson 03-02, every value of $$\arcsin w$$ has the form $$z_0+2\pi k$$ or $$\pi-z_0+2\pi k$$, where $$z_0$$ is any one value.

<div class="textbook-definition" markdown="1">
**Definition 1 (Principal branches of the inverse trigonometric functions).**

$$
\operatorname{Arcsin} w=-i\operatorname{Log}\Big(iw+\sqrt{1-w^2}\Big),\qquad \operatorname{Arccos} w=\frac\pi2-\operatorname{Arcsin} w,
$$

$$
\operatorname{Arctan} w=\frac1{2i}\Big(\operatorname{Log}(1+iw)-\operatorname{Log}(1-iw)\Big),
$$

where $$\sqrt{\cdot}$$ and $$\operatorname{Log}$$ are principal. The cut of $$\operatorname{Arcsin}$$ and $$\operatorname{Arccos}$$ is $$(-\infty,-1]\cup[1,\infty)$$; the cut of $$\operatorname{Arctan}$$ is $$\{iy:\lvert y\rvert\ge1\}$$.
</div>

<div class="textbook-theorem" markdown="1">
**Theorem 1.** $$\operatorname{Arcsin}$$ is holomorphic on $$\Omega_s=\mathbb{C}\setminus\big((-\infty,-1]\cup[1,\infty)\big)$$, satisfies $$\sin(\operatorname{Arcsin} w)=w$$, and

$$
\frac{d}{dw}\operatorname{Arcsin} w=\frac{1}{\sqrt{1-w^2}} .
$$

For $$w\in(-1,1)$$, $$\operatorname{Arcsin} w$$ agrees with the real $$\arcsin$$.
</div>

*Proof idea.* The root $$\sqrt{1-w^2}$$ is holomorphic on $$\Omega_s$$ (Example 6 of lesson 03-04). It remains to show that $$t(w)=iw+\sqrt{1-w^2}$$ never lands on the cut $$(-\infty,0]$$ of $$\operatorname{Log}$$.

<div class="textbook-proof" markdown="1">
Suppose $$t(w)=-s$$ with $$s>0$$ and $$w\in\Omega_s$$. Since $$t$$ solves $$t^2-2iwt-1=0$$, we have $$w=\dfrac{t-t^{-1}}{2i}=\dfrac{i}{2}\big(s-s^{-1}\big)$$, i.e. $$w=iv$$ with $$v$$ real. Then $$1-w^2=1+v^2>0$$, $$\sqrt{1-w^2}=\sqrt{1+v^2}$$ and

$$
t=iw+\sqrt{1-w^2}=-v+\sqrt{1+v^2}>0,
$$

a contradiction. So $$\operatorname{Log}\circ t$$ is holomorphic on $$\Omega_s$$. Since $$e^{i\operatorname{Arcsin} w}=t$$ and $$t$$ solves the quadratic above, $$\sin(\operatorname{Arcsin} w)=\dfrac{t-t^{-1}}{2i}=w$$. For the derivative, $$t'=i-\dfrac{w}{\sqrt{1-w^2}}=\dfrac{i\big(\sqrt{1-w^2}+iw\big)}{\sqrt{1-w^2}}=\dfrac{it}{\sqrt{1-w^2}}$$, so $$\big(-i\operatorname{Log} t\big)'=-i\dfrac{t'}{t}=\dfrac{1}{\sqrt{1-w^2}}$$. For $$w\in(-1,1)$$, $$\lvert t\rvert^2=w^2+(1-w^2)=1$$, so $$\operatorname{Arcsin} w=\operatorname{Arg} t$$ is a real number whose sine is $$w$$, and $$\cos(\operatorname{Arg} t)=\operatorname{Re} t=\sqrt{1-w^2}>0$$, so it lies in $$(-\tfrac\pi2,\tfrac\pi2)$$.
</div>

<div class="textbook-theorem" markdown="1">
**Proposition 2.** $$\operatorname{Arctan}$$ is holomorphic on $$\mathbb{C}\setminus\{iy:\lvert y\rvert\ge1\}$$, satisfies $$\tan(\operatorname{Arctan} w)=w$$ and $$(\operatorname{Arctan} w)'=\dfrac1{1+w^2}$$.
</div>

<div class="textbook-proof" markdown="1">
$$\operatorname{Log}(1+iw)$$ is cut where $$1+iw\in(-\infty,0]$$, i.e. $$w=iy$$ with $$y\ge1$$; $$\operatorname{Log}(1-iw)$$ is cut where $$w=iy$$ with $$y\le-1$$. Off these two rays the derivative is $$\dfrac1{2i}\Big(\dfrac{i}{1+iw}+\dfrac{i}{1-iw}\Big)=\dfrac{1}{2}\cdot\dfrac{2}{1+w^2}=\dfrac{1}{1+w^2}$$. Let $$z=\operatorname{Arctan} w$$: $$e^{2iz}=\dfrac{1+iw}{1-iw}$$, and $$\tan z=\dfrac{1}{i}\cdot\dfrac{e^{2iz}-1}{e^{2iz}+1}=\dfrac1i\cdot\dfrac{2iw}{2}=w$$.
</div>

The form $$\tfrac1{2i}\operatorname{Log}\tfrac{1+iw}{1-iw}$$ has the same cut (the ratio lands in $$(-\infty,0]$$ exactly when $$w=iy$$, $$\lvert y\rvert\ge1$$), and on the remaining connected domain it differs from $$\operatorname{Arctan}$$ by a constant $$\pi k$$ (Theorem 2 of lesson 03-03); both vanish at $$w=0$$, so they agree. For other functions such a rewriting can move the cut, so always check again.

<div class="textbook-example" markdown="1">
**Example 1.**

- $$\operatorname{Arcsin}\tfrac12=-i\operatorname{Log}\big(\tfrac i2+\tfrac{\sqrt3}2\big)=-i\cdot\tfrac{i\pi}6=\tfrac\pi6$$.
- $$\operatorname{Arcsin} i=-i\operatorname{Log}(-1+\sqrt2)=-i\ln(\sqrt2-1)=i\ln(1+\sqrt2)\approx0.8814i$$. Check: $$\sin(0.8814i)=i\sinh0.8814=i$$.
- $$\operatorname{Arcsin}(0.5+0.5i)\approx0.45228+0.53064i$$.
- $$\operatorname{Arctan}(1+i)\approx1.01722+0.40236i$$, and $$\operatorname{Arctan}\tfrac i2=\tfrac1{2i}\big(\ln\tfrac12-\ln\tfrac32\big)=\tfrac i2\ln3\approx0.5493i$$.
</div>

## Values on the cut: each library has its own convention

On a cut the formula still gives a value, but the two edges have different limits and each piece of software picks one edge.

<div class="textbook-example" markdown="1">
**Example 2 ($$\operatorname{Arcsin}2$$).** By Definition 1, $$1-4=-3$$ has $$\operatorname{Arg}=\pi$$, so $$\sqrt{-3}=i\sqrt3$$ and

$$
\operatorname{Arcsin}2=-i\operatorname{Log}\big(i(2+\sqrt3)\big)=\frac\pi2-i\ln(2+\sqrt3)\approx1.5708-1.3170i .
$$

This is the limit from the *lower* half-plane: for $$w=2+i\varepsilon$$, $$1-w^2\approx-3-4i\varepsilon$$ lies just below the negative axis, its root is close to $$-i\sqrt3$$, and the value tends to $$\tfrac\pi2+1.3170i$$. Libraries give:

| Call | Result |
|---|---|
| SymPy: asin(2).evalf() | $$1.5708-1.3170i$$ |
| mpmath: asin(2) | $$1.5708-1.3170i$$ |
| Python cmath: asin(2) | $$1.5708+1.3170i$$ |
| Python cmath: asin(complex(2, -0.0)) | $$1.5708-1.3170i$$ |

cmath reads the sign of the zero imaginary part: $$2$$ is taken as $$2+0i$$, a point on the upper edge. Likewise $$\operatorname{Arccos}2$$ gives $$+1.3170i$$ in SymPy and $$-1.3170i$$ in cmath. Both are solutions of $$\sin z=2$$ (Example 3 of lesson 03-02); they differ only in convention.
</div>

## A procedure for checking branches

<div class="textbook-statement" markdown="1">
**Branch-checking rules.** Before using a formula with $$\log$$, $$z^\alpha$$, $$\sqrt{\cdot}$$ or an inverse function:

1. State the branch and the cut of every component where it is used.
2. Find the set where the argument of each $$\operatorname{Log}$$ or $$\sqrt{\cdot}$$ lands in $$(-\infty,0]$$: that is the actual cut of the formula, which may differ from the cut you intended.
3. Check at an easy point (for example $$w=0$$, or real $$w$$ in an interval where the real function is known).
4. Evaluate at $$w+i\varepsilon$$ and $$w-i\varepsilon$$ with $$\varepsilon\approx10^{-12}$$ at several points of the intended cut and at several points off it. A jump may appear only on the intended cut.
5. Check $$f(f^{-1}(w))=w$$ at random points, and remember that $$f^{-1}(f(z))=z$$ holds only in the range of the branch.
6. Do not trust symbolic simplifications that assume positive variables, such as $$\sqrt{z^2}=z$$ or $$\log(z^2)=2\log z$$.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (common mistakes).**

- $$\sqrt{z^2}=z$$ only when $$\operatorname{Arg} z\in(-\tfrac\pi2,\tfrac\pi2]$$. For $$z=-1+i$$: $$z^2=-2i$$ and $$\sqrt{-2i}=1-i=-z$$.
- $$\operatorname{Arcsin}(\sin z)=z$$ only when $$-\tfrac\pi2<\operatorname{Re} z<\tfrac\pi2$$ (plus some boundary points). $$\operatorname{Arcsin}(\sin2)=\pi-2\approx1.1416$$ and $$\operatorname{Arcsin}(\sin(2+i))=\pi-2-i$$, since $$\sin(\pi-z)=\sin z$$.
- Computing the argument as $$\arctan(y/x)$$ gets the quadrant wrong: for $$-1-i$$, $$\arctan(1)=\tfrac\pi4$$ while $$\operatorname{Arg}(-1-i)=-\tfrac{3\pi}4$$. Use atan2(y, x).
- $$\sqrt{z-1}\sqrt{z+1}\ne\sqrt{z^2-1}$$ (principal root) for negative real $$z$$: at $$z=-3$$ the left side is $$-2\sqrt2$$ and the right side is $$2\sqrt2$$.
</div>

<details markdown="1">
<summary>Checking code with mpmath and SymPy</summary>

```python
import mpmath as mp
import sympy as sp

# Arcsin from Definition 1, compared with mpmath.asin
f = lambda w: -1j*mp.log(1j*w + mp.sqrt(1 - w**2))
for w in [0.3, 0.5+0.5j, 1j, 2+1e-12j, 2, 2-1e-12j]:
    print(w, mp.nstr(f(w), 6), mp.nstr(mp.asin(w), 6))
# 2+1e-12j -> 1.5708 + 1.31696j ; 2 and 2-1e-12j -> 1.5708 - 1.31696j

z = sp.symbols('z')
print(sp.sqrt(z**2))                               # sqrt(z**2): not simplified
print(sp.expand_log(sp.log(z**2), force=True))     # 2*log(z): wrong if Arg z is outside (-pi/2, pi/2]
x = sp.symbols('x', positive=True)
print(sp.sqrt(x**2))                               # x: correct because x > 0
print(sp.asin(2).evalf(6), sp.acos(2).evalf(6))    # 1.5708 - 1.31696*I, 1.31696*I
```

</details>

## Interactive

The "Branches and cuts" tab includes $$\operatorname{Arcsin} w$$: the colour changes abruptly on the two rays $$(-\infty,-1]$$ and $$[1,\infty)$$; put the probe near $$2$$ to read the values on both edges.

{% include interactive-frame.html
  title="The cut of Arcsin"
  description="Colouring by Arcsin w; the panel lists the values on both edges of the cut near the probe."
  path="interactives/chapter03/elementary.html?tab=cut&fn=asin&lang=en"
  height="660px"
%}

## Exercises

1. Compute $$\operatorname{Arcsin}3$$ and list all solutions of $$\sin z=3$$.
2. Prove that $$\operatorname{Arccos}$$ has derivative $$-1/\sqrt{1-w^2}$$ and compute $$\operatorname{Arccos}2$$ from Definition 1.
3. Explain why the formula for $$\operatorname{Arctan}$$ is undefined at $$w=\pm i$$, and relate this to exercise 4 of lesson 03-02.
4. Compute $$\operatorname{Arctan}(2i+\varepsilon)$$ and $$\operatorname{Arctan}(2i-\varepsilon)$$ as $$\varepsilon\to0^+$$ ($$\varepsilon$$ real). What is the jump?
5. Someone replaces $$\sqrt{1-w^2}$$ by $$i\sqrt{w^2-1}$$ (the squares are equal) and writes $$F(w)=-i\operatorname{Log}\big(iw+i\sqrt{w^2-1}\big)$$. Compute $$F(\tfrac12)$$ and find the cut of $$\sqrt{w^2-1}$$ in this formula.
6. Using the branch-checking rules, find the actual cut of $$F(z)=\operatorname{Log}(z^2)$$.

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\sqrt{1-9}=i\sqrt8$$, so $$\operatorname{Arcsin}3=-i\operatorname{Log}\big(i(3+2\sqrt2)\big)=\tfrac\pi2-i\ln(3+2\sqrt2)\approx1.5708-1.7627i$$. All solutions: $$\tfrac\pi2+2\pi k\pm i\ln(3+2\sqrt2)$$.
2. Differentiate $$\tfrac\pi2-\operatorname{Arcsin}$$. $$\operatorname{Arccos}2=\tfrac\pi2-\operatorname{Arcsin}2=i\ln(2+\sqrt3)\approx1.3170i$$ (agrees with SymPy).
3. At $$w=i$$, $$1+iw=0$$ and $$\operatorname{Log}0$$ is undefined. This matches lesson 03-02: $$\tan z$$ never equals $$\pm i$$.
4. For $$w=2i\pm\varepsilon$$: $$1+iw=-1\pm i\varepsilon$$, so $$\operatorname{Log}(1+iw)\to\pm i\pi$$; $$\operatorname{Log}(1-iw)=\operatorname{Log}3$$ is continuous. Hence $$\operatorname{Arctan}(2i\pm\varepsilon)\to\tfrac1{2i}(\pm i\pi-\ln3)=\pm\tfrac\pi2+\tfrac i2\ln3$$. The jump is $$\pi$$.
5. $$\sqrt{-0.75}=0.866i$$, so $$iw+i\sqrt{w^2-1}=-0.866+0.5i=e^{5i\pi/6}$$ and $$F(\tfrac12)=\tfrac{5\pi}6$$: another value of $$\arcsin\tfrac12$$, not $$\tfrac\pi6$$. The principal $$\sqrt{w^2-1}$$ is cut where $$w^2-1\in(-\infty,0]$$, i.e. $$w\in[-1,1]$$ or $$w$$ purely imaginary. The new cut runs right through the interval $$(-1,1)$$ where we want the function to agree with the real $$\arcsin$$.
6. $$z^2\in(-\infty,0]$$ if and only if $$z$$ lies on the imaginary axis. The actual cut is the whole imaginary axis, not $$(-\infty,0]$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- $$\arcsin w=-i\log(iw+\sqrt{1-w^2})$$, $$\arctan w=\tfrac1{2i}\log\tfrac{1+iw}{1-iw}$$, $$\arccos=\tfrac\pi2-\arcsin$$.
- $$\operatorname{Arcsin}$$ is holomorphic off $$(-\infty,-1]\cup[1,\infty)$$ with derivative $$1/\sqrt{1-w^2}$$; $$\operatorname{Arctan}$$ is holomorphic off $$\{iy:\lvert y\rvert\ge1\}$$ with derivative $$1/(1+w^2)$$.
- On a cut each library picks an edge: SymPy and mpmath give $$\operatorname{Arcsin}2=\tfrac\pi2-1.3170i$$, cmath gives $$\tfrac\pi2+1.3170i$$.
- Check branches numerically: an easy point, both edges $$w\pm i\varepsilon$$, random points, and no symbolic simplification that assumes positive variables.

</div>

The last three lessons of the chapter are the Interactive Illustrations Gallery, the story of the logarithm of negative numbers, and applications of the complex logarithm to phase processing.
