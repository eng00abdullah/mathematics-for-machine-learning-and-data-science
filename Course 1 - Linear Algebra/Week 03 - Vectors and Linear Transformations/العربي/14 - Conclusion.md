# Conclusion

خلص الأسبوع التالت. أهم الحاجات اللي تاخدها معاك:

- الـ vector ليه magnitude و direction. الـ L1 norm مسافة taxicab، والـ L2 norm الطول المستقيم، و L2 هو الافتراضي.
- الـ vectors بتتجمع وتتطرح مكون بمكون، وبتتضرب في scalar، والمسافة بين vectorين هي norm الفرق بينهم.
- الـ dot product اللي هو $x \cdot y = \sum x_i y_i$ بيساوي كمان $\|x\|\|y\|\cos\theta$. صفر يعني orthogonal، وموجب يعني نفس الناحية، وسالب يعني ناحية معاكسة.
- ضرب matrix في vector عبارة عن dot products متراكبة، وهو الطريقة اللي بتتكتب بيها أنظمة المعادلات وطبقات الـ neural network.
- الـ matrix عبارة عن linear transformation. الـ columns بتوعها هم $(1,0)$ و $(0,1)$ رايحين فين.
- ضرب الـ matrices بيركب transformations فوق بعض، والترتيب بيفرق: $BA$ معناها $A$ الأول.
- الـ identity matrix اللي هي $I$ ما بتغيرش حاجة. الـ inverse اللي هو $A^{-1}$ بيرجع في اللي $A$ عملته، وبيوجد بالظبط لما $A$ تبقى non-singular، يعني $\det(A) \neq 0$.
- Neural network من طبقة واحدة (perceptron) عبارة عن dot product زائد bias زائد activation؛ والشبكات الأكبر ضرب matrices طبقة ورا طبقة.

الخطوات الجاية في الكورس هي الكويز المتقيم والـ programming assignment، اللي فيه ضرب الـ matrices بيستخدم عشان ننفذ أجزاء من neural network بـ Python.
