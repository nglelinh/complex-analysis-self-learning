---
layout: post
title: "History: From Square Roots of Negative Numbers to the Complex Plane"
chapter: '00'
order: 7
lang: en
categories:
- chapter00
lesson_type: optional
excerpt: "A story from the cubic equation in sixteenth-century Italy, where square roots of negative numbers appear even when the answer is real, to the complex plane of Wessel, Argand and Gauss."
---

There is a very modest cubic equation, $$x^3=15x+4$$, one of whose solutions can be seen at a glance: $$x=4$$, since $$4^3=64=60+4$$. Yet the sixteenth-century formula for cubics, applied to this very equation, forces the calculator through $$\sqrt{-121}$$ before returning to the number $$4$$. The story of the complex numbers begins right there: not from a wish to "imagine one more number", but from a formula that was correct, that did give a real answer, and that could not run unless one accepted a square root of a negative number.

## The opening scene: Milan, spring 1539

Gerolamo Cardano, a physician and professor of mathematics in Milan, had spent years in the restlessness of a man who knows that someone else has solved the cubic equation and he has not. Equations of the form $$x^3+px=q$$ had been solved around 1515 by Scipione del Ferro, a professor in Bologna, who kept the method secret; his student Antonio Fior carried the secret to Venice in 1535 to challenge Niccolò Tartaglia, but Tartaglia found the method on his own and won. In 1539 Cardano begged, and promised secrecy, before Tartaglia agreed to tell him the method. Cardano then extended it, with his student Lodovico Ferrari solving the quartic too, and in 1545 he printed everything in *Ars Magna* in Nuremberg, in spite of the promise, which led to a bitter dispute over priority.

In the middle of that dispute, inside the book, there is a place where Cardano stops himself. Trying to split $$10$$ into two parts whose product is $$40$$, he found the answers $$5+\sqrt{-15}$$ and $$5-\sqrt{-15}$$, whose product is indeed $$25+15=40$$. He admitted that the computation is right but called it a subtlety "as refined as it is useless", since it could not be attached to any real quantity.

## Origin, problem, difficulty

**Origin.** Complex numbers came from algebra, not from geometry: from the race to solve cubic equations among Italian mathematicians of the sixteenth century, a very practical computational problem in public problem-solving contests where posts and fees depended on who held the formula.

**Problem.** Solve $$x^3=px+q$$ by radicals. The formula of del Ferro, Tartaglia and Cardano gives

$$
x=\sqrt[3]{\frac q2+\sqrt{\frac{q^2}4-\frac{p^3}{27}}}+\sqrt[3]{\frac q2-\sqrt{\frac{q^2}4-\frac{p^3}{27}}}.
$$

**Difficulty.** When $$\frac{q^2}4<\frac{p^3}{27}$$ the expression under the square root is negative, even though the equation then has three real solutions. For $$p=15$$ and $$q=4$$: $$\frac{q^2}4-\frac{p^3}{27}=4-125=-121$$. The formula demands that we compute $$\sqrt[3]{2+\sqrt{-121}}+\sqrt[3]{2-\sqrt{-121}}$$ to obtain a real number, $$4$$. There were only two choices: drop the formula in this case (but this is the case with three real roots, the "nicest" one), or accept to pass through a quantity nobody knew the meaning of.

## The turning point: Bombelli dares to compute

Rafael Bombelli, a hydraulic engineer from Bologna, read *Ars Magna* and refused to drop the formula. In *L'Algebra* (1572) he set down rules of computation for quantities called *più di meno* ("plus of minus", that is, $$+\sqrt{-1}$$) as if they were ordinary numbers, and then asked whether one could recover the real number by computing honestly. For $$x^3=15x+4$$ he *guessed* that $$\sqrt[3]{2+11i}$$ has the form $$a+bi$$ and $$\sqrt[3]{2-11i}$$ has the form $$a-bi$$. Multiplying the two roots: $$(a+bi)(a-bi)=a^2+b^2=\sqrt[3]{(2+11i)(2-11i)}=\sqrt[3]{125}=5$$. Trying $$a=2$$, $$b=1$$ gives exactly $$4+1=5$$, and

$$
(2+i)^3=8+12i+6i^2+i^3=8+12i-6-i=2+11i.
$$

So $$\sqrt[3]{2\pm11i}=2\pm i$$, and the value of the formula is $$(2+i)+(2-i)=4$$. The two square roots of negative numbers cancel and leave exactly the real solution that we saw from the start. The other two solutions, $$-2\pm\sqrt3$$, also come out of the formula by choosing the other cube roots, that is, by multiplying with the cube roots of unity studied in Lesson 3 of this chapter.

<div class="textbook-statement" markdown="1">
**Key point.** Bombelli showed that computing with $$\sqrt{-1}$$ by the ordinary rules of algebra is *consistent* and leads to the right real result: $$\sqrt[3]{2+11i}+\sqrt[3]{2-11i}=(2+i)+(2-i)=4$$. This is the moment the complex numbers became a tool, before anybody knew what they were.
</div>

## Two centuries of doubt

Using something does not end the doubt. In 1637 René Descartes gave them the name *imaginaire* (imaginary) in a dismissive sense, and the name has stuck ever since. In 1702 Leibniz called $$\sqrt{-1}$$ "an amphibian between being and non-being". But the eighteenth century also moved the complex numbers to the centre of analysis: Leonhard Euler, in the *Introductio* (1748), used daring computations with $$e^{i\theta}$$ to arrive at $$e^{i\theta}=\cos\theta+i\sin\theta$$, the formula that in Lesson 2 we obtain from nothing more than the angle-addition formulas; he also showed that $$i^i=e^{-\pi/2}\approx0.2079$$ is a real number, a result that sounds like magic. The symbol $$i$$ was also proposed by Euler, in 1777. People used them more and more, but nobody could yet answer the question "where are they?".

## A plane for the doubted numbers

The answer came from people on the edge of the mathematical world. Caspar Wessel, a Norwegian surveyor living in Copenhagen, presented to the Royal Danish Academy in 1797 a way to represent directions and lengths in the plane by quantities that can be added and multiplied; his paper appeared in 1799 in Danish and was hardly read, and was rediscovered only at the end of the nineteenth century. In 1806 in Paris, Jean-Robert Argand, a bookkeeper and amateur mathematician, published the same idea privately: $$i$$ is a quarter-turn, since turning twice gives $$-1$$. Carl Friedrich Gauss had used that plane quietly in his doctoral thesis of 1799 on the fundamental theorem of algebra, and only in 1831 did he openly write $$a+bi$$ as the point $$(a,b)$$ and call these *complex numbers*. The construction of $$\mathbb{C}$$ as pairs of reals with the product $$(a,b)(c,d)=(ac-bd,ad+bc)$$, the approach of Lesson 1, belongs to William Rowan Hamilton (1837). After Hamilton the question "what are they?" had a rigorous answer: a pair of real numbers, and every possible contradiction reduces to a contradiction in $$\mathbb{R}$$.

This chapter retraces that road in reverse order: Lesson 1 builds Hamilton's $$\mathbb{C}$$, Lesson 2 gives the rotations of Wessel and Argand, Lesson 3 answers the problem of Bombelli and Cardano ($$n$$-th roots), and Lesson 4 is the geometry of that plane.

## Why this story makes the subject more fun

Once you know that $$i$$ was born from a correct formula that got stuck, you stop asking "does $$\sqrt{-1}$$ really exist?" and ask instead "what does it let us solve?". That way the later chapters, where complex numbers make real integrals, oscillations and flows appear as computations in a plane, will feel like the next part of the same story rather than a foreign theory.

## Discussion prompts

1. Why is the case of a cubic with three real roots the one that forces us to face complex numbers, and not the case with a single real root?
2. What did Bombelli do that Cardano did not? Can "computing correctly" replace "understanding what it is"?
3. How does the approach of Wessel and Argand differ from that of Hamilton? Which doubt of their contemporaries does each one answer?

## Suggested answers

1. With a single real root the expression under the square root is positive, so the formula runs entirely inside $$\mathbb{R}$$. With three real roots there are really three "nice" answers to find, yet the formula still passes through a square root of a negative number; one cannot say "this equation has no solution", because the real solution is plainly there, like $$x=4$$. That contradiction had to be dealt with.
2. Cardano recorded that the computation is correct and stopped, regarding it as useless. Bombelli deliberately *used* it as a tool and checked it against the real answer. Correct computation shows that the system of rules is consistent and useful, but "understanding what it is" requires a model: the plane of Wessel, Argand and Gauss, or the pairs of Hamilton.
3. Wessel and Argand gave a *geometric model* (points and rotations) that makes $$i$$ visible; Hamilton gave an *algebraic construction* (pairs of reals) showing that the complex numbers are consistent if the real numbers are. The first removes the doubt "where are they?", the second removes the doubt "can they be contradictory?".

## Summary of the mathematics

<div class="content-box summary-box textbook-block" markdown="1">

- **Idea:** complex numbers are the numbers $$a+bi$$ with $$i^2=-1$$, accepted because the cubic formula yields real solutions precisely when we compute correctly through square roots of negative numbers; later they were realised as points of a plane and as pairs of reals.
- **Problem solved:** finding the real root of $$x^3=15x+4$$ from Cardano's formula.
- **Example from the story:** $$(2+i)^3=2+11i$$, so $$\sqrt[3]{2+11i}+\sqrt[3]{2-11i}=(2+i)+(2-i)=4$$.

</div>

## References

- G. Cardano, *Ars Magna* (1545), the chapters on the cubic and chapter 37.
- R. Bombelli, *L'Algebra* (1572).
- L. Euler, *Introductio in analysin infinitorum* (1748).
- C. Wessel (1799), J.-R. Argand (1806), C. F. Gauss (1831), W. R. Hamilton (1837): the original papers on the geometric representation and the construction of the complex numbers.
- T. Needham, *Visual Complex Analysis*, Chapter 1; P. J. Nahin, *An Imaginary Tale: The Story of $$\sqrt{-1}$$*.
