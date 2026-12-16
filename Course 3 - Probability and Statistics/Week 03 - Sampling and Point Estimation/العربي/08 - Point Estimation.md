# 08 - Point Estimation

فيديو خريطة طريق قصير للنص التاني من الأسبوع. **Estimation** هو استخدام sample عشان تقول حاجة عن الـ population، وبييجي بنكهات. الأسبوع ده عن **point estimation**: طلّع رقم واحد كأحسن تخمين لباراميتر — $\bar{x}$ لـ $\mu$ و $\hat{p}$ لـ $P$ و $s^2$ لـ $\sigma^2$ كانوا أمثلة أصلاً.

طريقتين جايين:

1. **Maximum likelihood estimation (MLE)** — أشهر point estimator، وحصان الشغل في تدريب ML models. اختار قيمة الباراميتر اللي بتخلي البيانات المشاهدة أكثر احتمالاً.
2. **Maximum a posteriori estimation (MAP)** — النسخة الـ Bayesian: نفس الفكرة، بس بتضرب كمان في prior belief عن الباراميتر (Bayes' theorem).

والخلاصة اللي الدرس بيبني ناحيتها: MAP ممكن يتقري كـ **MLE مع regularization**، والـ regularization هو دفاع ML القياسي ضد overfitting. فالـ statistics وممارسة ML بيطلعوا نفس الحاجة من ناحيتين.
