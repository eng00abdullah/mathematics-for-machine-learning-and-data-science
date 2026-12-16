# 18 - Bayesian Statistics - Full Worked Example

النسخة الـ continuous الكاملة. المجهول $\theta = P(\text{heads})$، البيانات = 10 رميات: 8 heads وبعدين 2 tails. كل رمية Bernoulli($\theta$)، independent، فـ:

$$P(\text{data} \mid \theta) = \theta^8 (1-\theta)^2$$

ابدأ من غير اعتقادات: uniform prior، $P(\theta) = 1$ على $[0,1]$. Bayes:

$$P(\theta \mid \text{data}) = \frac{\theta^8 (1-\theta)^2 \cdot 1}{P(\text{data})} \;\propto\; \theta^8 (1-\theta)^2$$

الـ posterior ده **Beta distribution**، Beta(9,3) — ثابت التطبيع هو $8!\,2!/11!$، بس عشان نلاقي القمة نقدر نتجاهله، لأن الثوابت مبتحرّكش القمة. الاعتقاد راح من خط مسطح لمنحنى بيقول $\theta < 0.5$ مستبعد جداً وبيوصل قمته عند MAP estimate

$$\hat{\theta}_{\text{MAP}} = \arg\max_\theta \; \theta^8(1-\theta)^2 = 0.8$$

نفس MLE، زي المتوقع مع prior مسطح.

## حدّث تاني: posterior بيبقى prior

ارمي 10 مرات كمان: 6 heads و 4 tails. استخدم Beta(9,3) كـ prior جديد، اضرب في likelihood الجديد $\theta^6(1-\theta)^4$:

$$P(\theta \mid \text{all data}) \;\propto\; \theta^{14} (1-\theta)^6 \qquad \text{Beta}(15,7), \quad \hat{\theta}_{\text{MAP}} = 0.7$$

حاجتين تلاحظهم:

1. الـ prior فرق دلوقتي. باصص على الدفعة التانية بس، frequentist بيقول $\hat{\theta} = 0.6$؛ الـ Bayesian، شايل الدفعة الأولى في الـ prior، بيقول 0.7.
2. بس على الـ 20 رمية كلهم كان فيه 14 heads، فـ frequentist بكل البيانات بيقول $14/20 = 0.7$ برضه. التحديث على دفعات أو مرة واحدة بيدي نفس الـ posterior.

منحنيات الاعتقاد التلاتة:

![](../Charts/chart-prior-posterior-updating.png)

## خلاصات

- التحديث الـ Bayesian = prior في likelihood، معاد تطبيعه؛ posterior إمبارح هو prior النهاردة.
- Prior مسطح: MAP = MLE.
- كل ما البيانات تتراكم، MLE و MAP بيتقاربوا — البيانات بتخفف الـ prior.
- الطرق الـ Bayesian بتلمع مع بيانات قليلة أو معرفة مسبقة قوية؛ ببيانات كتير، frequentist كفاية.
- خطر: prior غلط مع بيانات قليلة بيدي استنتاجات غلط، بثقة.
