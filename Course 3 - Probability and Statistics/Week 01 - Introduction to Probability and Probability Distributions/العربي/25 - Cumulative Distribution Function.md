# 25 - Cumulative Distribution Function

حساب المساحات كل مرة مزعج. الـ **cumulative distribution function (CDF)** بيجمعها مسبقاً:

$$F_X(x) = P(X \le x)$$

حرف $F$ كبير — الـ $f$ الصغير محجوز للـ PDF. $F_X(x)$ هي المساحة تحت الـ PDF من $-\infty$ لحد $x$، بتتقرأ كارتفاع بدل ما تتحسب كمساحة. احتمالات الـ intervals بتبقى طرح: $P(a < X \le b) = F_X(b) - F_X(a)$.

خواص، دايماً:

- $0 \le F_X(x) \le 1$ (هي احتمال).
- $F_X(x) \to 0$ في أقصى الشمال، $F_X(x) \to 1$ في أقصى اليمين.
- عمرها ما بتقل — تجميع احتمال غير سالب يقدر يكبر أو يثبت بس.

CDF الـ discrete والـ continuous شكلهم مختلف. Discrete: حتت ثابتة مع **jumps** عند القيم الممكنة، ارتفاع الـ jump $= P(X = x)$. Continuous: منحنى S ناعم، مفيش jumps، لأن النقط لوحدها ملهاش كتلة.

الـ chart اللي تحت بيحط PDF و CDF continuous و CDF discrete (heads في 5 رميات) جنب بعض. للـ standard normal، $F(1) \approx 0.841$: حوالي 84% من الاحتمال عند $x = 1$ أو أقل.

![](../Charts/chart-cdf.png)

الـ PDF والـ CDF شايلين نفس المعلومة بتغليف مختلف؛ استخدم الأنسب. والـ CDF بيطلع هو مفتاح الـ sampling (lecture 29).
