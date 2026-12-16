# Span in Linear Algebra

الـ span بتاع مجموعة vectors هو كل النقاط اللي تقدر توصلها بالمشي في الاتجاهات دي، يعني كل الـ linear combinations بتاعتهم:

$$\text{span}\{v_1, \dots, v_k\} = \{a_1 v_1 + \dots + a_k v_k\}$$

- vector واحد بيعمل span للخط اللي بيعدي بيه وبالـ origin.
- vectorين مش parallel بيعملوا span للـ plane كله.
- vectorين parallel (نفس الاتجاه أو عكسه) بيعملوا span لخطهم بس.

الرسم ده بيوريك التلات حالات دول.

![](../Charts/chart-span.png)

## الـ basis هي أصغر spanning set

vectorين parallel بيعملوا span لخطهم، بس هما مش basis للخط ده، لأن واحد منهم لوحده أصلًا بيعمل span ليه. الـ basis مفيهاش vectors زيادة. نفس الكلام في الـ plane: تلاتة vectors ممكن يعملوا span للـ plane، بس أي اتنين مش parallel منهم بيعملوا كده لوحدهم، فتلاتة كتير على basis.

عدد الـ vectors في الـ basis بيساوي الـ dimension بتاع الـ space (1 للخط، 2 للـ plane، 3 للـ 3D space)، وأي basis لنفس الـ space ليها نفس عدد الـ vectors.

## الـ linear independence

الـ vectors تبقى linearly independent لو مفيش واحد فيهم يقدر يتكتب كـ linear combination من الباقيين. لو واحد يقدر، المجموعة تبقى linearly dependent، وإضافة الـ vector ده مش بتكبّر الـ span.

مثال المحاضرة: $v_1 = (-1,1)$ و $v_2 = (2,1)$ و $v_3 = (-5,3)$. جرّب تكتب $v_3 = \alpha v_1 + \beta v_2$:

$$-\alpha + 2\beta = -5, \qquad \alpha + \beta = 3$$

جمع المعادلتين بيدي $3\beta = -2$، فـ $\beta = -\frac{2}{3}$ و $\alpha = \frac{11}{3}$. فيه حل، فـ $v_3$ تركيبة من الباقيين والمجموعة dependent. في الـ plane ده بيحصل دايمًا مع 3 vectors أو أكتر، وفي 3D مع 4 أو أكتر: vectors أكتر من الـ dimension يعني dependence.

## التعريف الرسمي للـ basis

الـ basis بتاعة vector space هي مجموعة vectors:

1. بتعمل span للـ space، و
2. linearly independent.

خد بالك: $n$ vectors في space الـ dimension بتاعه $n$ مش بالضرورة يعملوا basis. vectorين parallel في الـ plane هو المثال المضاد المعتاد.
