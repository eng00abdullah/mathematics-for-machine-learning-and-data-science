# 17 - Week 3 - Conclusion

نهاية كورس الـ calculus. قوس الكورس كله:

- Derivatives في متغير واحد.
- Gradients و derivatives في متغيرات كتير — ازاي تحسبهم وتستخدمهم في الـ optimization.
- لما الموضوع اتعقد، طرق تسرع الـ optimization: gradient descent و Newton's method.
- والأهم، تطبيق كل ده على الـ machine learning.

الأسبوع ده بالتحديد: الـ perceptron هي linear regression ($\hat{y} = w_1x_1 + w_2x_2 + b$، squared loss) أو logistic classification (زود الـ sigmoid، واستخدم log loss)، وفي الحالتين الـ gradient شكله النضيف $-(y-\hat{y})x_i$. ركب perceptrons في layers وهتاخد neural network، بتتدرب بـ backpropagation — الـ chain rule مع إعادة استخدام. وبعدين Newton's method كـ optimizer بديل سريع، محتاج المشتقة التانية في متغير واحد والـ Hessian في متغيرات كتير، والـ eigenvalues بتقولك طبق من قبة من saddle.

`week03_code.py` في الفولدر ده بينفذ كل ده بـ NumPy: perceptrons للـ regression والـ classification، وشبكة 2-2-1 بتتدرب بـ backpropagation يدوي على XOR (مع gradient check)، و Newton's method في متغير ومتغيرين، ومشتقة رحلة العربية التانية، وأمثلة eigenvalues الـ Hessian.
