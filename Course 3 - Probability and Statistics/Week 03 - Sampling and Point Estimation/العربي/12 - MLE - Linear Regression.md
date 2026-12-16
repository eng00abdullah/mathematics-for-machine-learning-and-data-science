# 12 - MLE - Linear Regression

إزاي خط "بيولّد" نقط؟ تخيل الخط طريق ونقط البيانات بيوت: البيوت بتتبني قريب من الطريق، نادراً بعيد عنه. رسمياً، عند كل $x_i$ فيه Gaussian عمودي متمركز على الخط $y = mx + b$، والـ $y_i$ المشاهدة بتتسحب منه. المسافة العمودية من النقطة للخط هي الـ residual $d_i$.

بـ Gaussian noise بـ $\sigma = 1$، likelihood نقطة $i$ هي

$$\frac{1}{\sqrt{2\pi}} e^{-d_i^2/2}$$

النقط independent، فالـ likelihood الكلية هي حاصل الضرب على كل النقط. ارمي عوامل $1/\sqrt{2\pi}$ الثابتة، اجمع الأسس:

$$L \;\propto\; e^{-\frac{1}{2}\sum_i d_i^2}$$

تكبير $L$ = تكبير $\log L = -\frac{1}{2}\sum d_i^2$ = **تصغير $\sum_i d_i^2$**، مجموع مربعات الـ residuals. ده بالظبط least-squares linear regression. MLE و least squares نفس الخط، تحت Gaussian noise.

## أرقام من الكود

`week03_code.py` بيظبط 12 نقطة مولّدة حوالين $y = 2x + 1$ بـ noise $\sigma = 0.8$. Least squares بيدي $y = 2.0716x + 0.7425$ بـ SSE $= 2.9375$ و log-likelihood $-12.496$. خط أسوأ متعمد $y = 1.5x + 2$ عنده SSE $= 12.9442$ و log-likelihood $-17.499$. SSE أصغر، likelihood أعلى — نفس الترتيب، دايماً.

الخط المتظبط، والخط الأسوأ، والـ residuals:

![](../Charts/chart-mle-linear-regression.png)

عشان كده squared loss مش اختيار عشوائي في ML: هو اللي بتاخده لما تفترض Gaussian noise وتعمل maximum likelihood. غيّر افتراض الـ noise هتاخد loss مختلفة (Laplace noise بيدي absolute error مثلاً).
