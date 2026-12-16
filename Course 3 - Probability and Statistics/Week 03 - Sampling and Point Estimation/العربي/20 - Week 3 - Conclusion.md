# 20 - Week 3 - Conclusion

أسبوع 3 في مرة واحدة:

- **Population مقابل sample**: تقريباً عمرك ما بتشوف الـ population كلها؛ الـ dataset بتاعتك sample، فلازم تبقى عشوائية و i.i.d. و representative.
- **إحصائيات الـ sample**: $\bar{x}$ بيقدّر $\mu$، $\hat{p}$ بيقدّر $P$، و $s^2$ بـ $n-1$ في المقام بيقدّر $\sigma^2$ من غير bias.
- **Law of large numbers**: $\bar{x} \to \mu$ كل ما $n$ تكبر.
- **Central limit theorem**: المتوسطات بتبقى Gaussian بمتوسط $\mu$ و variance $\sigma^2/n$، مهما كان التوزيع الأصلي — الحقيقة اللي أسبوع 4 بيبني confidence intervals عليها.
- **MLE**: اختار الباراميتر اللي بيخلي البيانات أكثر احتمالاً. Bernoulli بيدي $\hat{p} = k/n$، Gaussian بيدي $\hat{\mu} = \bar{x}$ و $\hat{\sigma}^2$ بـ $1/n$، linear regression بيدي least squares.
- **MAP**: MLE زائد prior. Prior مسطح بيعيد إنتاج MLE؛ priors مفيدة بتشد التقدير، والشد بيتلاشى كل ما البيانات تتراكم.
- **Regularization = MAP** بـ Gaussian prior على الـ coefficients: squared loss زائد عقوبة L2.

`week03_code.py` في الفولدر ده بيتحقق من كل ده رقمياً: إصلاح bias الـ $n-1$ بالعدّ الكامل، simulations للـ LLN والـ CLT، Bernoulli و Gaussian MLE، MLE = least squares، تحديثات العملة الـ Bayesian، و MAP = ridge.
