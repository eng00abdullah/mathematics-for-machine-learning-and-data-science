# 28 - (Optional) Chi-Squared Distribution

اختياري. الإعداد: إرسال bits عبر قناة فيها noise. الـ noise $Z$ بيتمثل standard normal، $Z \sim \mathcal{N}(0, 1)$. *قدرة* الـ noise تقريباً $W = Z^2$ — إيه distribution $W$؟

$W \le w$ معناها $-\sqrt{w} \le Z \le \sqrt{w}$، فـ $F_W(w)$ هي مساحة Gaussian بين $-\sqrt{w}$ و $\sqrt{w}$. بما إن $Z$ بيتركز حوالين 0، $w$ صغيرة بتلقط مساحة كبيرة خلاص: الـ CDF بيطلع بسرعة في الأول، فمشتقته، الـ PDF، كبيرة قريب من 0 وبتقل. ده الـ **chi-squared distribution with 1 degree of freedom**، $\chi^2_1$.

عمّم: القدرة المتجمعة على $k$ إرسال،

$$W = Z_1^2 + Z_2^2 + \cdots + Z_k^2 \sim \chi^2_k$$

مع $Z_i$ standard normals independent و $k$ هي **degrees of freedom**. مع نمو $k$ الـ PDF بتنتشر، بتتحرك يمين، وبتبقى متماثلة أكتر (تأثير مجموع حاجات كتير تاني، زي تقريب normal للـ binomial).

أرقام تثبتها (`week01_code.py`): mean $\chi^2_k$ هو $k$. $P(W \le 1)$ لـ $k = 1$ بيساوي $P(-1 \le Z \le 1) = 0.6827$. الـ medians: $k=1$: 0.455، $k=2$: 1.386، $k=5$: 4.351، $k=10$: 9.342 — دايماً تحت الـ mean، لأن الـ distribution مائل يمين.

الـ chart اللي تحت بيعرض $\chi^2$ PDFs لـ $k = 1, 2, 5, 10$.

![](../Charts/chart-chi-squared.png)

الـ distribution ده هيرجع بعدين لتقديرات variance واختبارات فرضيات؛ دلوقتي افتكر التعريف: مجموع مربعات standard normals.
