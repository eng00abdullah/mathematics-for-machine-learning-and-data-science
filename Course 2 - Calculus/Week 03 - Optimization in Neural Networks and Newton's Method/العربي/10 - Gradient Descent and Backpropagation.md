# 10 - Gradient Descent and Backpropagation

دلوقتي نكبر: شبكة بتلات layers من الـ weights. Inputs $x_1, x_2$، وأول hidden layer، وتاني hidden layer، والـ output $\hat{y}$. الـ loss لسه log loss؛ ولسه محتاجين $\partial L / \partial(\text{كل weight و bias})$.

## Superscripts الـ layers

بعدد الـ parameters ده، الترميز لازم يشيل الـ layer. كل حاجة في layer 1 بتاخد superscript $(1)$: weights $w^{(1)}$، و biases $b^{(1)}$، و sums $z^{(1)}$، و activations $a^{(1)}$. Layer 2 بتاخد $(2)$، والـ output layer $(3)$، ولو فضلت تزود layers الـ superscripts هتفضل تعد: $(4), (5), (6), \dots$

## Backpropagation = chain rule مع إعادة استخدام

الـ **backpropagation** هي طريقة تدريب الشبكات دي، وهي مش حاجة غريبة: احسب derivatives كتير بـ chain rule، وبعدين اعمل خطوة gradient descent. الصعوبة الجديدة الوحيدة هي المحاسبة — سلاسل أطول، متغيرات أكتر.

اشتغل من الآخر لورا:

- الـ output layer: $\partial L / \partial w^{(3)}$ حاصل ضرب تلات عوامل (من خلال $\hat{y}$ و $z^{(3)}$)، بالظبط زي الـ output layer في الفيديو اللي فات. ونفس الكلام للـ bias.
- تاني layer: $\partial L / \partial w^{(2)}$ محتاجة سلسلة أطول — كل متغير بين $w^{(2)}$ و $L$ بيساهم بعامل. بس كل عامل لسه يا مشتقة خطية (weight أو activation) يا مشتقة sigmoid $a(1-a)$. حتت سهلة، بس كتير.
- أول layer: أطول كمان.

الكفاءة الأساسية: السلاسل بتشارك ذيولها. حتة السلسلة من تاني layer لـ $L$ اتحسبت أصلاً وانت بتعمل الـ output layer، فخزن الـ derivatives دي واعد استخدامها بدل ما تحسبها تاني. خلي عندك مستودع derivatives محسوبة وابني كل واحدة جديدة من حتت متخزنة في كام عامل جديد. إعادة الاستخدام دي هي اللي بتخلي الـ backpropagation سريعة — نفس فكرة الـ dynamic programming.

> ملحوظة على الـ transcript: بيقول $\partial L / \partial w^{(2)}$ مرتين والمفروض التانية تبقى أول layer، $w^{(1)}$ — الـ subscripts بالظبط على الشاشة بس. النقطة ثابتة في الحالتين: سلسلة كل layer بتكمل اللي قبلها.

## مش هتعمل ده بإيدك

في الممارسة، الـ packages (الـ autograd في PyTorch و TensorFlow و JAX) بتحسب كل ده مكانك. فلسفة المحاضرة، وهي كويسة: شوفها بتتعمل بحرص مرة واحدة، وافهم إنها chain rule زائد إعادة استخدام بس، وبعدين استخدم الـ packages وامشي بسرعة.

كده نص الأسبوع بتاع الـ neural networks خلص. الباقي optimizer مختلف: Newton's method.
