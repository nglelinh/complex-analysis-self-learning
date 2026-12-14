---
layout: post
title: "Modern Applications: Phasors, 2D Graphics, Signal Modulation and Qubits"
chapter: '00'
order: 8
lang: en
categories:
- chapter00
lesson_type: optional
excerpt: "Four places where complex numbers work every day: phasors in AC circuits, rotations in 2D graphics, IQ/QPSK modulation in communications, and the complex amplitudes of a qubit, each with a checkable numerical example."
---

Every time you stream a video over Wi-Fi, open a 2D game, or read about quantum computers, numbers of the form $$a+bi$$ are running behind the scenes. This is no accident: all three phenomena share *oscillation* or *rotation*, and complex numbers are the most compact language for them. This lesson takes four applications and gives each a numerical example you can check yourself in Python.

## Four main parts

<div class="textbook-statement" markdown="1">
**Key points.** The same idea of Chapter 00, "multiplying by $$e^{i\theta}$$ rotates by the angle $$\theta$$", appears in four places:

1. **AC circuits:** a sinusoidal voltage or current is replaced by one complex number (a phasor), and the differential equation becomes the algebraic equation $$V=ZI$$.
2. **2D graphics:** the rotation about a centre is $$z\mapsto e^{i\alpha}(z-c)+c$$.
3. **Communications:** a transmitted symbol is a complex number $$I+iQ$$, and the carrier is $$\operatorname{Re}\big((I+iQ)e^{i\omega_ct}\big)$$.
4. **Quantum computing:** the state of a qubit is a pair of complex amplitudes $$(\alpha,\beta)$$, and probabilities are squared moduli.
</div>

## Phasors and AC circuits

A sinusoidal voltage $$v(t)=V_m\cos(\omega t+\varphi)$$ is the real part of $$V_me^{i\varphi}e^{i\omega t}$$. The complex number $$V=V_me^{i\varphi}$$, called a *phasor*, carries the amplitude and phase; the factor $$e^{i\omega t}$$ carries the rotation in time. Since $$\frac{d}{dt}e^{i\omega t}=i\omega e^{i\omega t}$$, differentiation corresponds to multiplication by $$i\omega$$, and integration to division by $$i\omega$$. Each component therefore has a *complex impedance* at the frequency $$\omega$$:

$$
Z_R=R,\qquad Z_L=i\omega L,\qquad Z_C=\frac{1}{i\omega C}=-\frac{i}{\omega C},
$$

and Ohm's law becomes $$V=ZI$$ for a series circuit with $$Z=Z_R+Z_L+Z_C$$.

<div class="textbook-example" markdown="1">
**A series RLC circuit.** Let $$R=10\,\Omega$$, $$L=50\,\text{mH}$$, $$C=100\,\mu\text{F}$$, with a $$220\,\text{V}$$ (rms) source at $$f=50\,\text{Hz}$$, that is, $$\omega=100\pi\approx314.16\,\text{rad/s}$$. Then $$\omega L\approx15.708\,\Omega$$ and $$\dfrac1{\omega C}\approx31.831\,\Omega$$, so

$$
Z=10+i(15.708-31.831)\approx10-16.123\,i\ \Omega,\qquad \lvert Z\rvert\approx18.972\,\Omega,\quad\arg Z\approx-58.19^\circ.
$$

The current phasor $$I=V/Z$$ has modulus $$220/18.972\approx11.60\,\text{A}$$ and argument $$+58.19^\circ$$: the current *leads* the voltage because the circuit is capacitive ($$\omega L<1/\omega C$$). Resonance occurs when the imaginary part vanishes, that is, $$\omega_0=1/\sqrt{LC}$$, $$f_0=\dfrac1{2\pi\sqrt{LC}}\approx71.18\,\text{Hz}$$; there $$Z=R=10\,\Omega$$ and the current reaches $$220/10=22\,\text{A}$$.
</div>

<details markdown="1">
<summary>Check with Python</summary>

```python
import numpy as np
f, R, L, C, V = 50, 10, 50e-3, 100e-6, 220
w = 2*np.pi*f
Z = R + 1j*(w*L - 1/(w*C))
I = V / Z
print(abs(Z), np.degrees(np.angle(Z)))        # 18.972..., -58.19...
print(abs(I), np.degrees(np.angle(I)))        # 11.595..., 58.19...
print(1/(2*np.pi*np.sqrt(L*C)))               # 71.176...
```

</details>

A check worth doing: does the phasor solution really satisfy the differential equation $$L\dot i+Ri+\frac1C\int i\,dt=v(t)$$ in the time domain? Substitute $$i(t)=\sqrt2\,\lvert I\rvert\cos(\omega t+\arg I)$$ and $$v(t)=\sqrt2\cdot220\cos\omega t$$ into the left side and compare with the right side on a grid of 2001 points over $$40\,\text{ms}$$: the largest deviation is only about $$2\times10^{-3}\,\text{V}$$ against an amplitude of $$311\,\text{V}$$, and it comes from the numerical derivative alone.

## 2D graphics: rotating about a point

Rotating the point $$z$$ by an angle $$\alpha$$ about the centre $$c$$ is $$w=e^{i\alpha}(z-c)+c$$: translate $$c$$ to the origin, multiply by $$e^{i\alpha}$$, translate back. Every orientation-preserving similarity has the form $$z\mapsto az+b$$, so a sprite stores two complex numbers $$(a,b)$$; the composition of two such maps is $$a_2(a_1z+b_1)+b_2=(a_2a_1)z+(a_2b_1+b_2)$$, again two complex numbers.

<div class="textbook-example" markdown="1">
**Rotating $$(3,1)$$ about $$(1,1)$$ by $$30^\circ$$.** With $$z=3+i$$, $$c=1+i$$: $$z-c=2$$, so $$w=2e^{i\pi/6}+1+i=(\sqrt3+i)+1+i=(1+\sqrt3)+2i\approx2.732+2i$$. The matrix $$\begin{pmatrix}\cos30^\circ&-\sin30^\circ\\ \sin30^\circ&\cos30^\circ\end{pmatrix}$$ gives the same result. For continuous rotation we multiply by the same $$e^{i\,\delta\alpha}$$ at each frame and periodically renormalise $$z\leftarrow z/\lvert z\rvert$$, so that rounding errors do not make the modulus drift.
</div>

## Signal modulation: IQ and QPSK

A radio transmitter does not send a complex number but a real wave. A symbol $$s=I+iQ$$ is modulated onto a carrier of frequency $$f_c$$ by

$$
x(t)=\operatorname{Re}\big(s\,e^{2\pi if_ct}\big)=I\cos(2\pi f_ct)-Q\sin(2\pi f_ct).
$$

In QPSK the four symbols are $$\tfrac1{\sqrt2}(\pm1\pm i)$$, at the angles $$45^\circ,135^\circ,225^\circ,315^\circ$$ of the unit circle; each symbol carries two bits. The receiver demodulates to recover the complex number $$\hat s$$ and decides by quadrant. If the receiver's oscillator is off by a phase $$\theta$$, every symbol is multiplied by $$e^{i\theta}$$, that is, the whole constellation is *rotated* by $$\theta$$.

<div class="textbook-example" markdown="1">
**A $$10^\circ$$ phase error.** The symbol $$s=\frac{1+i}{\sqrt2}$$ (angle $$45^\circ$$) is received as $$\hat s=se^{i\cdot10^\circ}\approx0.574+0.819i$$, of angle $$55^\circ$$, still in the first quadrant, so the decision is still correct: the decision boundaries at $$0^\circ$$ and $$90^\circ$$ are exactly $$45^\circ$$ away from the right symbol, so a phase error causes mistakes only when it exceeds $$45^\circ$$. To compensate, the receiver estimates $$\hat\theta$$ and multiplies $$\hat s$$ by $$e^{-i\hat\theta}$$, which here returns $$0.707+0.707i$$.
</div>

## Qubits and complex amplitudes

The state of a qubit is $$\lvert\psi\rangle=\alpha\lvert0\rangle+\beta\lvert1\rangle$$ with $$\alpha,\beta\in\mathbb{C}$$ and $$\lvert\alpha\rvert^2+\lvert\beta\rvert^2=1$$. Measuring in the basis $$\{\lvert0\rangle,\lvert1\rangle\}$$, the outcome $$0$$ has probability $$\lvert\alpha\rvert^2$$ and the outcome $$1$$ has probability $$\lvert\beta\rvert^2$$. Multiplying the whole state by $$e^{i\gamma}$$ (a global phase) changes no probability. But the *relative* phase between $$\alpha$$ and $$\beta$$ has real effects, as the following theorem shows.

<div class="textbook-theorem" markdown="1">
**Theorem 1 (A relative phase becomes a probability).** Let $$\lvert\psi_\varphi\rangle=\dfrac{1}{\sqrt2}\big(\lvert0\rangle+e^{i\varphi}\lvert1\rangle\big)$$. Apply the Hadamard gate $$H=\dfrac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$$ and then measure in the standard basis; the probability of the outcome $$0$$ is $$\cos^2(\varphi/2)$$.
</div>

<div class="textbook-proof" markdown="1">
We have $$H\lvert\psi_\varphi\rangle=\Big(\dfrac{1+e^{i\varphi}}{2},\ \dfrac{1-e^{i\varphi}}{2}\Big)$$. The probability of $$0$$ is $$\dfrac{\lvert1+e^{i\varphi}\rvert^2}{4}=\dfrac{2+2\cos\varphi}{4}=\cos^2\dfrac\varphi2$$, because $$\lvert1+e^{i\varphi}\rvert^2=(1+e^{i\varphi})(1+e^{-i\varphi})=2+2\cos\varphi$$.
</div>

Numbers: $$\varphi=0$$ gives probability $$1$$; $$\varphi=\pi/3$$ gives $$\cos^2(\pi/6)=0.75$$; $$\varphi=\pi/2$$ gives $$0.5$$; $$\varphi=\pi$$ gives $$0$$. The standard parametrisation of a state is $$\alpha=\cos(\vartheta/2)$$, $$\beta=e^{i\varphi}\sin(\vartheta/2)$$ (a point on the Bloch sphere); for $$\vartheta=60^\circ$$ and $$\varphi=90^\circ$$ we get $$\alpha\approx0.866$$, $$\beta=0.5i$$ and probabilities $$0.75$$ and $$0.25$$. The Bloch sphere corresponds to the Riemann sphere of Chapter 01 through the ratio $$\beta/\alpha$$.

## Exercises

1. A series circuit has $$Z=3+4i\ \Omega$$ and voltage phasor $$V=10\angle0^\circ\ \text{V}$$. Find the current phasor.
2. Rotate the point $$(0,2)$$ about $$(1,1)$$ by $$90^\circ$$ counter-clockwise.
3. A QPSK symbol $$\frac{1-i}{\sqrt2}$$ suffers a phase offset of $$20^\circ$$ and then of $$50^\circ$$. Is the decision still correct?
4. For $$\varphi=2\pi/3$$, what is the probability of the outcome $$0$$ in Theorem 1?

<details markdown="1">
<summary>Answers and hints</summary>

1. $$\lvert Z\rvert=5$$, $$\arg Z=\arctan(4/3)\approx53.13^\circ$$. So $$I=V/Z=2\angle-53.13^\circ\ \text{A}$$: the current lags by $$53.13^\circ$$ because the circuit is inductive.
2. $$z-c=(0+2i)-(1+i)=-1+i$$; multiplying by $$i$$ gives $$-i-1$$; adding $$c$$: $$-1-i+1+i=0$$. The result is the origin $$(0,0)$$.
3. The symbol is at $$-45^\circ$$ (fourth quadrant). An offset of $$20^\circ$$ gives $$-25^\circ$$, still in the fourth quadrant: correct. An offset of $$50^\circ$$ gives $$+5^\circ$$, which falls in the first quadrant: wrong.
4. $$\cos^2(\pi/3)=\left(\tfrac12\right)^2=\tfrac14$$.

</details>

## Summary

<div class="content-box summary-box textbook-block" markdown="1">

- A phasor turns time differentiation into multiplication by $$i\omega$$ and an AC circuit into complex algebra $$V=ZI$$; the RLC example gives $$\lvert Z\rvert\approx18.97\,\Omega$$ and resonance at $$f_0\approx71.18\,\text{Hz}$$.
- Rotation in 2D graphics is $$z\mapsto e^{i\alpha}(z-c)+c$$; a similarity is stored as two complex numbers.
- An IQ signal is the real part of $$(I+iQ)e^{i\omega_ct}$$; a phase error rotates the constellation.
- A qubit is a pair of complex amplitudes; a relative phase becomes a probability through $$\cos^2(\varphi/2)$$.

</div>

## References

- J. W. Brown, R. V. Churchill, *Complex Variables and Applications*, the engineering applications.
- J. G. Proakis, M. Salehi, *Digital Communications*, the chapters on signal modulation.
- M. A. Nielsen, I. L. Chuang, *Quantum Computation and Quantum Information*, Chapter 1.
- T. Needham, *Visual Complex Analysis*, Chapter 1.
