# 22 - Week 4 - Conclusion

نهاية كورس الاحتمالات والإحصاء، والتخصص كله.

الأسبوع ده: الـ sample mean تقدير معاه uncertainty، فبلغ interval — $\bar{x} \pm z_{1-\alpha/2}\,\sigma/\sqrt{n}$ لما $\sigma$ معروفة، مع استبدالها بـ $s$ و t critical value لما مش معروفة، و $\hat{p} \pm z\sqrt{\hat{p}(1-\hat{p})/n}$ للـ proportions. الـ confidence خاصية للوصفة، مش احتمال عن $\mu$. وبعدين hypothesis testing: قول $H_0$ و $H_1$، اختار $\alpha$، وقرر بالـ p-value أو الـ critical value، مع إبقاء أخطاء Type I و Type II والـ power في الصورة، ومتقراش "متقدرش ترفض" على إنها "اتثبتت" أبداً. One-sample و two-sample و paired t-tests بيغطوا المقارنات المعتادة، و A/B testing هو مكان ما بيكسبوا قيمتهم في شغل ML.

`week04_code.py` في الفولدر ده بيعيد إنتاج كل رقم: interval و حساب حجم عينة Statistopia، محاكاة coverage، interval الـ proportion، tests الطول z و t، الـ power، Welch two-sample والـ paired tests، ومثالين الـ A/B، باستخدام NumPy و SciPy.
