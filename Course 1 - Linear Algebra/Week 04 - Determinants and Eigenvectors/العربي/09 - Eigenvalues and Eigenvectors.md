# Eigenvalues and Eigenvectors

الـ eigenvector بتاع matrix اسمها $A$ هو vector غير صفري $v$ اتجاهه مش بيتغير تحت الـ transformation. هو بس بيتمدد (أو يصغر، أو يتقلب) بثابت $\lambda$، وهو الـ eigenvalue:

$$A v = \lambda v$$

مع $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$:

- $A(1,0) = (2,0) = 2(1,0)$، فـ $(1,0)$ eigenvector والـ $\lambda = 2$.
- $A(1,1) = (3,3) = 3(1,1)$، فـ $(1,1)$ eigenvector والـ $\lambda = 3$.
- $A(-1,2) = (0,6)$، ودي مش مضاعف لـ $(-1,2)$، فـ $(-1,2)$ مش eigenvector.

الـ eigenvalues والـ eigenvectors بييجوا أزواج: كل eigenvector ليه الـ eigenvalue بتاعه. وأي مضاعف للـ eigenvector هو كمان eigenvector بنفس الـ eigenvalue، لأن الاتجاه بس هو اللي يهم.

الرسم ده بيوريك الـ eigenvectorين ثابتين على خطوطهم بينما $(-1,2)$ بيغير اتجاهه.

![](../Charts/chart-eigenvector-stretch.png)

## ليه هما مفيدين

على شمال $Av = \lambda v$ فيه ضرب matrix، وعلى اليمين ضرب في scalar بس، وده شغل أقل بكتير، خصوصًا مع matrices كبيرة. ولو الـ eigenvectors عملوا basis (الـ eigenbasis)، تقدر تستخدم الاختصار ده مع أي vector بإنك تكتبه كتركيبة من الـ eigenvectors الأول. مثال المحاضرة: $(-1,2) = -3(1,0) + 2(1,1)$، فبالتالي:

$$A(-1,2) = -3 \cdot 2 (1,0) + 2 \cdot 3 (1,1) = (0,6)$$

بضرب scalars بس. بس الصراحة، والمحاضرة بتعترف بده: إيجاد إحداثيات vector في الـ eigenbasis هو نفسه شغل (بيحتاج inverse بتاع matrix الـ eigenbasis). يعني الـ eigenvectors مش بيلغوا الشغل، هما بيخلوك تختار تعمله إمتى. في الـ machine learning غالبًا يستاهل تحسبهم مرة واحدة في الأول.

> ملحوظة: غلطتين صغيرين في المحاضرة. ضرب matrix مقاس $2 \times 2$ في vector بياخد 4 عمليات ضرب، مش 8. وقرب الآخر بتقول "رغم إن الـ red vector هو eigenvector" والمقصود "مش eigenvector"، لأن $(-1,2)$ هو مثال الـ non-eigenvector.

الخلاصة: الـ eigenvectors هي الاتجاهات اللي الـ transformation فيها stretch صافي، والـ eigenvalues بتقول قد إيه، ومع بعض ممكن يعملوا eigenbasis (غالبًا بتتكتب كـ matrix كل عمود فيها eigenvector) ومن وجهة نظرها $A$ مجرد مجموعة stretches.
