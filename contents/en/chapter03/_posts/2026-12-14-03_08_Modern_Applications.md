---
layout: post
title: "Modern Applications"
chapter: '03'
order: 8
lang: en
categories:
- chapter03
lesson_type: optional
excerpt: "The complex logarithm in phase processing: phase unwrapping for interferometric radar (InSAR) and MRI field maps; complex powers (iω)^α in fractional-order material and electrochemical models, where the wrong branch gives a completely wrong answer."
---

Chapter 03 gave two tools: the complex logarithm with the principal branch $$\operatorname{Arg}\in(-\pi,\pi]$$, and complex powers $$z^\alpha=e^{\alpha\operatorname{Log} z}$$. Both are used daily in signal processing and material modelling, and in both places a branch error produces wrong numbers, not just a formal mistake.

## Two applications

<div class="textbook-statement" markdown="1">
**Overview.**

1. **Phase processing:** instruments only report $$\operatorname{Arg}$$ of a complex signal, i.e. a phase "wrapped" into $$(-\pi,\pi]$$. To recover the true phase (ground displacement, field offset) one must unwrap it, i.e. choose again the integer $$k$$ in $$\operatorname{Arg} z+2\pi k$$ so that the phase is continuous.
2. **Fractional-order models:** impedances and moduli of the form $$(i\omega)^\alpha$$ use the principal branch; another branch shifts the phase by a multiple of $$2\pi\alpha$$.
</div>

## Phase unwrapping: choosing a branch along a sequence

Interferometric radar (InSAR) sends waves to the ground twice, a few days apart, and compares the phases of the two reflected signals at each pixel. Magnetic resonance imaging (MRI) measures the phase of the signal at two echo times. Both can only read $$\operatorname{Arg}$$ of a complex number, so the true phase $$\varphi$$ and the measured phase $$\operatorname{Arg} e^{i\varphi}$$ differ by an unknown $$2\pi k$$.

<div class="textbook-theorem" markdown="1">
**Proposition 1 (One-dimensional unwrapping).** Let $$\varphi_0,\varphi_1,\dots$$ be true phases with $$\lvert\varphi_{n+1}-\varphi_n\rvert<\pi$$ for all $$n$$, and let $$w_n=\operatorname{Arg} e^{i\varphi_n}$$ be the measured phases. Set $$u_0=w_0$$ and

$$
u_{n+1}=u_n+\operatorname{Arg}\big(e^{i(w_{n+1}-w_n)}\big).
$$

Then $$u_n=\varphi_n-\varphi_0+w_0$$ for all $$n$$, i.e. $$u_n$$ is the true phase up to a constant $$2\pi k_0$$.
</div>

<div class="textbook-proof" markdown="1">
$$e^{i(w_{n+1}-w_n)}=e^{i(\varphi_{n+1}-\varphi_n)}$$, so its $$\operatorname{Arg}$$ is the unique number in $$(-\pi,\pi]$$ that differs from $$\varphi_{n+1}-\varphi_n$$ by a multiple of $$2\pi$$. Since $$\varphi_{n+1}-\varphi_n$$ already lies in $$(-\pi,\pi)$$, that number is $$\varphi_{n+1}-\varphi_n$$ itself. Summing gives the claim.
</div>

The condition $$\lvert\varphi_{n+1}-\varphi_n\rvert<\pi$$ plays the role of a Nyquist condition: sample densely enough that the phase does not jump by more than half a turn between samples.

<div class="textbook-example" markdown="1">
**Example 1 (unwrapping that works and unwrapping that fails).** True phase $$\varphi_n=0.9n$$, $$n=0,\dots,7$$. The measured phases are

$$
0;\ 0.9;\ 1.8;\ 2.7;\ -2.6832;\ -1.7832;\ -0.8832;\ 0.0168,
$$

with a jump of $$-2\pi$$ between $$n=3$$ and $$n=4$$. Proposition 1 returns $$0;\ 0.9;\ \dots;\ 6.3$$. If the true phase is $$\varphi_n=3.5n$$ (steps larger than $$\pi$$), the algorithm returns $$u_n=-2.7832n$$: each step is read as $$3.5-2\pi\approx-2.7832$$, and the unwrapped phase runs backwards.
</div>

<div class="textbook-example" markdown="1">
**Example 2 (ground subsidence with InSAR).** For C-band radar with wavelength $$\lambda\approx5.6$$ cm, the line-of-sight displacement is $$d=\dfrac{\lambda\,\Delta\varphi}{4\pi}$$: each phase cycle $$2\pi$$ corresponds to $$2.8$$ cm. If the true phase at a point is $$14$$ rad, then $$d\approx6.24$$ cm. The measured phase is only $$\operatorname{Arg}e^{14i}\approx1.4336$$ rad, corresponding to $$0.64$$ cm. Without unwrapping, the subsidence is underestimated almost tenfold.
</div>

<div class="textbook-example" markdown="1">
**Example 3 (MRI field map).** At one pixel, the signals at two echo times $$\Delta TE=2.46$$ ms apart have phases $$\varphi_1=3.0$$ and $$\varphi_2=-2.9$$ rad. The raw difference $$\varphi_2-\varphi_1=-5.9$$ rad is wrong. The right way is to take $$\operatorname{Arg}$$ of the ratio, i.e. $$\operatorname{Arg}(z_2\bar z_1)$$:

$$
\Delta\varphi=\operatorname{Arg}\big(e^{-2.9i}e^{-3.0i}\big)=-5.9+2\pi\approx0.3832\ \text{rad},
$$

so the frequency offset is $$\Delta f=\dfrac{\Delta\varphi}{2\pi\,\Delta TE}\approx24.79$$ Hz. This is Proposition 4 of lesson 03-03: $$\operatorname{Arg}(z_2\bar z_1)$$ and $$\operatorname{Arg} z_2-\operatorname{Arg} z_1$$ differ by $$2\pi$$ when the difference leaves $$(-\pi,\pi]$$.
</div>

<details markdown="1">
<summary>Unwrapping code</summary>

```python
import cmath, math

def unwrap(w):
    u = [w[0]]
    for a, b in zip(w, w[1:]):
        d = cmath.phase(cmath.exp(1j*(b - a)))   # Arg of e^{i(b-a)}, in (-pi, pi]
        u.append(u[-1] + d)
    return u

w = [cmath.phase(cmath.exp(1j*0.9*n)) for n in range(8)]
print([round(x, 4) for x in w])           # measured phases
print([round(x, 4) for x in unwrap(w)])   # 0.0, 0.9, ..., 6.3
```

</details>

In two-dimensional images unwrapping is much harder: two different paths between two pixels may give two different results when there is a point between them around which the phase "turns once". Such a point plays the role of a branch point from lesson 03-04, and two-dimensional unwrapping algorithms (for example that of Goldstein, Zebker and Werner, 1988) place "cuts" joining these points to forbid paths from crossing them.

## Complex powers in fractional-order models

Many materials (polymers, biological tissue) and many electrodes do not behave like ideal springs, dampers or capacitors, but like something "in between". A common model is a fractional power of $$i\omega$$:

- the constant phase element (CPE) in electrochemistry: $$Z(\omega)=\dfrac{1}{Q\,(i\omega)^n}$$, $$0<n<1$$;
- the spring-pot element in rheology: $$G^*(\omega)=c\,(i\omega)^\alpha$$.

For $$\omega>0$$ the principal branch gives $$(i\omega)^\alpha=\omega^\alpha e^{i\pi\alpha/2}$$: a constant phase $$\pi\alpha/2$$ at every frequency. For the spring-pot, the loss tangent $$\tan\delta=\tan(\pi\alpha/2)$$ does not depend on $$\omega$$; for example $$\alpha=0.5$$ gives $$\tan\delta=1$$, phase $$45^\circ$$.

<div class="textbook-example" markdown="1">
**Example 4 (CPE impedance and a branch error).** With $$Q=10^{-5}$$, $$n=0.8$$, $$\omega=1000$$ rad/s: $$\omega^n=1000^{0.8}\approx251.19$$ and

$$
Z=\frac{1}{10^{-5}\cdot251.19\cdot e^{0.4\pi i}}\approx398.11\,e^{-0.4\pi i}\approx123.02-378.62i\ \Omega,
$$

phase $$-72^\circ$$. If a program computes $$(i\omega)^n$$ with argument $$\tfrac\pi2+2\pi$$ instead of $$\tfrac\pi2$$ (another branch of $$\log(i\omega)$$), the phase gains $$2\pi n=1.6\pi$$, i.e. $$-72^\circ-288^\circ=-360^\circ$$, and the result is $$Z\approx398.11\ \Omega$$, purely real: a resistor. A capacitive element is reported as a resistor, only because of a wrong branch.
</div>

When fitting the model to measured data, libraries compute $$(i\omega)^n$$ with the principal complex power (for example Python's power operator on complex numbers), so the result is right. Errors usually occur when $$(i\omega)^n$$ is hand-written as $$\exp(n\log(\cdot))$$ with a home-made log function, or split as $$(i\omega)^n=i^n\omega^n$$ with negative $$\omega$$ (Example 3 of lesson 03-04).

## Questions for reflection

1. In Example 1, why is the step $$3.5$$ rad read as $$-2.7832$$ rad rather than $$3.5$$?
2. An electrode has $$n=0.5$$. What is the phase of the CPE impedance in degrees? Does it depend on $$\omega$$?
3. In Example 3, if $$\Delta TE$$ is doubled while the field stays the same, what could happen to the computation of $$\operatorname{Arg}(z_2\bar z_1)$$?

<details markdown="1">
<summary>Hints</summary>

1. The algorithm only sees $$e^{3.5i}$$, and $$\operatorname{Arg}e^{3.5i}=3.5-2\pi$$ because $$3.5>\pi$$. There is no way to tell the two phase sequences apart from these samples alone: the condition $$\lvert\Delta\varphi\rvert<\pi$$ is necessary.
2. $$-\tfrac{\pi\cdot0.5}{2}=-45^\circ$$ at every frequency (the Warburg element in electrochemistry).
3. The true phase difference becomes $$2\cdot2\pi\cdot24.79\cdot0.00246\approx0.766$$ rad, still less than $$\pi$$, so it remains correct. But if the frequency offset exceeds $$\tfrac{1}{2\Delta TE}$$ (about $$101$$ Hz for $$\Delta TE=4.92$$ ms), the phase difference exceeds $$\pi$$ and $$\operatorname{Arg}$$ gives a wrongly wrapped result: choosing $$\Delta TE$$ is a trade-off between sensitivity and the range measurable without wrapping.

</details>
