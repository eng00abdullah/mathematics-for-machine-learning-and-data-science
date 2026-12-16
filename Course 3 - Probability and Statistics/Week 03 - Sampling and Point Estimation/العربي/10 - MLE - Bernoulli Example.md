# 10 - MLE - Bernoulli Example

ارمي عملة 10 مرات: 8 heads و 2 tails. تلات عملات مرشحة: $p = 0.7$ و $p = 0.5$ (عادلة) و $p = 0.3$، حيث $p = P(\text{heads})$. احتمال التسلسل ده بالظبط تحت كل واحدة:

| العملة | likelihood $p^8(1-p)^2$ |
|---|---|
| $p = 0.7$ | $0.7^8 \cdot 0.3^2 \approx 0.00519$ |
| $p = 0.5$ | $0.5^{10} \approx 0.00098$ |
| $p = 0.3$ | $0.3^8 \cdot 0.7^2 \approx 0.00003$ |

العملة 1 بتكسب بين التلاتة. بس نقدر نعمل أحسن من التلاتة؟ خلي $p$ حرة. **Likelihood function** هي

$$L(p) = p^8 (1-p)^2$$

خد الـ log — الحيلة القياسية، بتحوّل الضرب لجمع والأرقام الصغيرة جداً لأرقام تتعامل معاها. تكبير $L$ وتكبير $\log L$ بيدوا نفس الإجابة:

$$\ell(p) = \log L(p) = 8\log p + 2\log(1-p), \qquad \ell'(p) = \frac{8}{p} - \frac{2}{1-p}$$

(علامة الناقص في الحد التاني هي chain rule على $1-p$.) خلي $\ell'(p) = 0$:

$$\frac{8}{p} = \frac{2}{1-p} \;\Longrightarrow\; \hat{p} = \frac{8}{10} = 0.8$$

منطقي: 8 heads من 10، أحسن عملة هي $p = 0.8$. ده منحنى الـ likelihood كله بالمرشحين التلاتة والقمة:

![](../Charts/chart-likelihood-bernoulli.png)

## الحالة العامة

$n$ رمية، $k$ heads، كل رمية Bernoulli($p$). بـ $x_i \in \{0,1\}$:

$$L(p) = \prod_{i=1}^{n} p^{x_i}(1-p)^{1-x_i} = p^k (1-p)^{n-k}, \qquad \ell(p) = k\log p + (n-k)\log(1-p)$$

$$\ell'(p) = \frac{k}{p} - \frac{n-k}{1-p} = 0 \;\Longrightarrow\; \hat{p} = \frac{k}{n}$$

الـ MLE هو sample proportion — أو بنفس المعنى متوسط قيم الـ 0/1 في الـ sample، زي ما محاضرة 03 وعدت.

> [!note] غلطات في الـ transcript
> العملة 3 مكتوبة "$0.3$ to the $7$" — المفروض $0.3^8$ (8 heads)، والقيمة المذكورة 0.00003 بتطابق $0.3^8 \cdot 0.7^2$. وكمان $\hat{p} = k/n$ هو متوسط الـ *sample*، مش "the mean of the population" زي ما الـ transcript بيقول في الآخر.
