---
layout: post
title: "Modern Applications"
chapter: '02'
order: 9
lang: en
categories:
- chapter02
lesson_type: optional
excerpt: "The complex potential of flow past a cylinder, Wirtinger derivatives in optimisation and machine learning with complex parameters, and the radius of convergence when computing with Taylor series."
---

Chapter 02 provides three tools: holomorphic functions as local rotation-and-scaling, harmonic functions as real parts of holomorphic functions, and power series with their radius of convergence. This lesson shows where each tool is used today.

## Three applications

<div class="textbook-statement" markdown="1">
**Overview.**

1. **Aerodynamics:** an ideal planar flow is described by a single holomorphic function, the complex potential $$F=\phi+i\psi$$; the velocity is read off from $$F'$$.
2. **Optimisation with complex parameters:** a real loss function cannot be holomorphic, so its gradient is computed with the Wirtinger derivative $$\partial/\partial\bar z$$; machine-learning libraries use exactly this convention.
3. **Computing with series:** the radius of convergence, determined by complex singularities, tells how many terms are needed and around which point to expand.
</div>

## The complex potential and flow past a cylinder

For a planar, incompressible, irrotational flow, the velocity $$(p,q)$$ satisfies $$p_x+q_y=0$$ and $$q_x-p_y=0$$. Reflection question 1 of lesson 02-08 shows that $$p-iq$$ satisfies Cauchy–Riemann. On a disc, $$p-iq$$ has a primitive (Chapter 04), i.e. $$p-iq=F'$$ for a holomorphic function $$F=\phi+i\psi$$ called the *complex potential*: $$\phi$$ is the velocity potential, $$\psi$$ the stream function, and the streamlines are the curves $$\psi=\text{const}$$ (lesson 02-04).

<div class="textbook-example" markdown="1">
**Example 1 (flow past a cylinder).** The complex potential

$$
F(z)=U\left(z+\frac{a^2}{z}\right),\qquad \lvert z\rvert\ge a,
$$

describes a uniform horizontal flow of speed $$U$$ past a cylinder of radius $$a$$. The stream function $$\psi=U\left(y-\dfrac{a^2y}{x^2+y^2}\right)$$ vanishes on the circle $$\lvert z\rvert=a$$, so no fluid crosses the cylinder wall. The complex velocity is

$$
F'(z)=U\left(1-\frac{a^2}{z^2}\right).
$$

On the wall $$z=ae^{i\theta}$$: $$\lvert F'\rvert=U\lvert1-e^{-2i\theta}\rvert=2U\lvert\sin\theta\rvert$$. The speed is $$0$$ at the two *stagnation points* $$\theta=0,\pi$$ and reaches its maximum $$2U$$ at the top and bottom of the cylinder. With $$U=10$$ m/s, the speed at the top is $$20$$ m/s. By Bernoulli's law, the pressure coefficient $$C_p=1-\lvert F'\rvert^2/U^2=1-4\sin^2\theta$$ equals $$-3$$ at the top.
</div>

Adding a vortex term $$\dfrac{\Gamma}{2\pi i}\log z$$ to $$F$$ makes the flow asymmetric, and the Kutta–Joukowski theorem gives the lift per metre of span as $$L=\rho U\Gamma$$. For air with $$\rho=1.225$$ kg/m³, $$U=50$$ m/s and $$\Gamma=20$$ m²/s: $$L=1225$$ N/m. The Joukowski conformal map $$w=z+1/z$$ turns a circle into an aerofoil section and carries the cylinder result over to the wing (Chapter 10). The "Level curves" interactive with $$z+1/z$$ draws exactly the flow of Example 1 with $$U=a=1$$.

## Wirtinger derivatives in optimisation and machine learning

In signal processing, magnetic resonance imaging (MRI), radar and communications, data and parameters are often complex numbers. The loss function $$\mathcal L(z)$$ is always real-valued. By Theorem 5 of lesson 02-02, a holomorphic function taking only real values on a domain is constant, so $$\mathcal L$$ has no complex derivative in the sense of Chapter 02. Instead one views $$\mathcal L$$ as a function of $$(x,y)$$ and uses the real gradient, written compactly with Wirtinger:

<div class="textbook-statement" markdown="1">
**Gradient of a real function of a complex variable.** If $$\mathcal L$$ is real differentiable, then the gradient $$(\mathcal L_x,\mathcal L_y)$$, written as a complex number, is

$$
\mathcal L_x+i\mathcal L_y=2\,\frac{\partial\mathcal L}{\partial\bar z}.
$$

A gradient-descent step is $$z\leftarrow z-2\eta\,\dfrac{\partial\mathcal L}{\partial\bar z}$$.
</div>

This follows directly from the definition $$\dfrac{\partial}{\partial\bar z}=\dfrac12\left(\dfrac{\partial}{\partial x}+i\dfrac{\partial}{\partial y}\right)$$.

<div class="textbook-example" markdown="1">
**Example 2.** $$\mathcal L(z)=\lvert z-c\rvert^2=(z-c)(\bar z-\bar c)$$ with $$c=1+2i$$. Treating $$z,\bar z$$ as independent variables: $$\dfrac{\partial\mathcal L}{\partial\bar z}=z-c$$. With $$\eta=0.25$$ the iteration is $$z\leftarrow z-\tfrac12(z-c)$$, so the error $$z-c$$ halves at every step. From $$z_0=0$$: $$z_1=0.5+i$$, $$z_2=0.75+1.5i$$, $$z_3=0.875+1.75i$$.
</div>

When computing gradients with respect to complex parameters, the PyTorch library returns exactly the conjugate Wirtinger derivative (equivalent to $$\partial\mathcal L/\partial\bar z$$ for real $$\mathcal L$$), so that users can write gradient descent as with real numbers. Another constraint also comes from complex analysis: Chapter 05 will prove that a bounded entire function is constant (Liouville's theorem), so an activation function for a complex neural network cannot be both holomorphic on all of $$\mathbb{C}$$ and bounded. That is why non-holomorphic activations such as $$z\mapsto\operatorname{ReLU}(\lvert z\rvert+b)\,z/\lvert z\rvert$$ are common, and Wirtinger derivatives are needed again.

## The radius of convergence when computing with Taylor series

Many numerical methods expand solutions in power series: Taylor-series methods for differential equations, perturbation expansions in physics, approximations of special functions. The radius of convergence tells how far a series can be used.

<div class="textbook-example" markdown="1">
**Example 3.** Compute $$\dfrac1{1+x^2}$$ at $$x=0.9$$ from its Taylor series around $$0$$, with error below $$10^{-6}$$. The series $$\sum(-1)^kx^{2k}$$ has $$R=1$$ (because of the singularities $$\pm i$$), a convergence ratio of $$0.81$$ per term, and needs terms up to $$k=62$$, a polynomial of degree $$124$$. Expanding around $$c=0.5$$ instead: the radius is now the distance from $$0.5$$ to $$\pm i$$, namely $$\sqrt{1.25}\approx1.118$$, and $$\lvert0.9-0.5\rvert/1.118\approx0.36$$. Terms up to degree $$12$$ suffice.
</div>

Seen from the real line, nothing special happens to $$1/(1+x^2)$$ at $$x=1$$; the cause of the slow convergence lies in the complex plane. This is also why Runge's phenomenon (polynomial interpolation at equally spaced nodes oscillating wildly near the endpoints) occurs for this function: it has complex singularities close to the real axis.

## Questions for reflection

1. In Example 1, find the velocity at the point $$z=2a$$ on the real axis, upstream of the cylinder.
2. For $$\mathcal L(z)=\lvert z\rvert^4$$, compute $$\partial\mathcal L/\partial\bar z$$ and write the gradient-descent step.
3. What is the radius of convergence of the Taylor series of $$\dfrac{1}{1+x^2}$$ around $$c=2$$?

<details markdown="1">
<summary>Hints</summary>

1. $$F'(2a)=U\left(1-\tfrac14\right)=\tfrac34U$$: the fluid slows down as it approaches the stagnation point $$z=a$$.
2. $$\mathcal L=z^2\bar z^2$$, $$\partial\mathcal L/\partial\bar z=2z^2\bar z=2\lvert z\rvert^2z$$. Step: $$z\leftarrow z-4\eta\lvert z\rvert^2z$$.
3. The distance from $$2$$ to $$\pm i$$: $$\sqrt5\approx2.236$$.

</details>
