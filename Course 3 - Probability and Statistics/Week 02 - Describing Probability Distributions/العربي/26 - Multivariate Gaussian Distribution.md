# 26 - Multivariate Gaussian Distribution

الـ Gaussian في كذا متغير مرة واحدة. خد طول $H$ ووزن $W$ البالغين: كل marginal شبه الجرس تقريباً، بس الـ joint distribution مش جرس مدور — ممدود على خط بميل موجب، لأن الأطول بيميلوا يوزنوا أكتر. من فوق، خطوط مستواه (contours الـ density المتساوية) ellipses مائلة. الميل هو الـ covariance.

## بناء الصيغة

لو $H$ و $W$ كانوا independent، الـ joint density هتبقى حاصل ضرب الـ marginals، والأس هيبقى مجموع مربعين. المجموع ده ممكن يتكتب بـ vectors ومصفوفة قطرية:

$$-\frac12 \begin{pmatrix} h - \mu_H & w - \mu_W \end{pmatrix} \begin{pmatrix} 1/\sigma_H^2 & 0 \\ 0 & 1/\sigma_W^2 \end{pmatrix} \begin{pmatrix} h - \mu_H \\ w - \mu_W \end{pmatrix}$$

المصفوفة القطرية هي معكوس الـ covariance matrix $\Sigma$ (قطرية لأن independent)، والـ vector $(\mu_H, \mu_W)$ هو mean vector $\boldsymbol{\mu}$، و $\sigma_H\sigma_W = \sqrt{\det\Sigma}$. المفاجأة الحلوة: نفس الصيغة شغالة لما المتغيرات dependent — خلي $\Sigma$ فيها خانات covariance بره القطر بس.

## الصيغة العامة

لـ random vector $\mathbf{x}$ في $n$ بعد بـ mean vector $\boldsymbol{\mu}$ و covariance matrix $\Sigma$:

$$f(\mathbf{x}) = \frac{1}{(2\pi)^{n/2}\sqrt{\det\Sigma}} \exp\left(-\frac12 (\mathbf{x} - \boldsymbol{\mu})^\top \Sigma^{-1} (\mathbf{x} - \boldsymbol{\mu})\right)$$

قارن بمتغير واحد، $f(x) = \frac{1}{\sqrt{2\pi}\sigma} e^{-(x-\mu)^2/(2\sigma^2)}$: الـ scalars بتبقى vectors، $\sigma^2$ بتبقى المصفوفة $\Sigma$، القسمة على $\sigma^2$ بتبقى ضرب في $\Sigma^{-1}$، و $\sigma$ في ثابت الـ normalization بتبقى $\sqrt{\det\Sigma}$، اللي بيقيس حجم الانتشار — determinant أكبر، انتشار أوسع، قمة أوطى.

الكمية $(\mathbf{x} - \boldsymbol{\mu})^\top \Sigma^{-1} (\mathbf{x} - \boldsymbol{\mu})$ هي مربع **Mahalanobis distance**: المسافة من الـ mean مقاسة بوحدات standard-deviation، واخدة الـ correlation في الحسبان. contours الـ density ellipses مسافة Mahalanobis ثابتة.

الـ chart اللي تحت بيعرض الـ contours لمتغيرين standard-normal بـ correlation $0$ و $+0.8$ و $-0.8$: دواير لما independent، ellipses مائلة على القطر لما correlated.

![](../Charts/chart-multivariate-gaussian.png)

في `week02_code.py`، بارامترات شبه الطول/الوزن $\boldsymbol{\mu} = (68, 170)$، $\Sigma = \begin{pmatrix} 9 & 24 \\ 24 & 225 \end{pmatrix}$ (standard deviations 3 و 15، correlation $24/45 \approx 0.533$) بيتعملها sampling 20000 مرة؛ mean و covariance العينة بيرجعوا قريبين من $\boldsymbol{\mu}$ و $\Sigma$، والـ density عند الـ mean بيطابق $1/(2\pi\sqrt{\det\Sigma}) \approx 0.00418$. (قيم البارامترات دي توضيحية، مش من المحاضرة، اللي سايبة أرقام الطول/الوزن بتاعتها على الشاشة.)

تحذير واحد المحاضرة مش بتقوله: كل marginal يبقى Gaussian مش بيضمن لوحده إن الـ joint distribution يبقى multivariate Gaussian. الصيغة اللي فوق موديل بتفترضه أو بتتحقق منه، وتحته — وتحته بس — covariance صفر بيكافئ independence.
