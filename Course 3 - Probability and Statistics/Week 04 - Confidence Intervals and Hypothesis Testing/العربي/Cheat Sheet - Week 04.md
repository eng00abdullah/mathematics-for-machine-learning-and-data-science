# Cheat Sheet - Week 04: Confidence Intervals and Hypothesis Testing

## Confidence interval لـ mean

$$\bar{x} \pm (\text{critical value}) \times (\text{standard error}), \qquad \text{SE} = \frac{\sigma}{\sqrt{n}} \text{ أو } \frac{s}{\sqrt{n}}$$

| الحالة | Critical value | Standard error |
|---|---|---|
| $\sigma$ معروفة | $z_{1-\alpha/2}$ | $\sigma/\sqrt{n}$ |
| $\sigma$ مش معروفة | $t_{1-\alpha/2,\,n-1}$ | $s/\sqrt{n}$ |

Confidence level $= 1 - \alpha$. Critical values: ‏90% ← $z = 1.645$، ‏95% ← $z = 1.960$، ‏99% ← $z = 2.576$. قيم t الحرجة (95%): df 1 ← 12.706، df 5 ← 2.571، df 9 ← 2.262، df 10 ← 2.228، df 30 ← 2.042، df $\infty$ ← 1.960.

Interval أوسع: confidence أعلى، $\sigma$/$s$ أكبر، $n$ أصغر. الـ MOE بيصغر بـ $1/\sqrt{n}$ — نصفه بمضاعفة $n$ أربع مرات.

## حجم العينة لهدف margin of error

$$n \ge \left(\frac{z_{1-\alpha/2}\,\sigma}{\text{MOE}}\right)^2 \qquad \text{(قرب لفوق)}$$

## Confidence interval لـ proportion

$$\hat{p} \pm z_{1-\alpha/2}\sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$$

فحص تقريبي: $n\hat{p}$ و $n(1-\hat{p})$ الاتنين على الأقل حوالي 10.

## التفسير (متخلطش بين دول)

- صح: "95% من الـ intervals المبنية كده بتحتوي $\mu$." الـ confidence = معدل نجاح الوصفة.
- غلط: "فيه احتمال 95% إن $\mu$ جوه الـ interval ده." $\mu$ ثابت؛ الـ interval هو الجزء الـ random.
- غلط: "p-value = احتمال $H_0$ صح." الـ p-value بيفترض $H_0$ صح.
- غلط: "متقدرش ترفض $H_0$" = "$H_0$ اتثبتت." معناها مفيش أدلة كفاية بس.

## Hypothesis testing

$H_0$ = الأساس / الـ default الآمن. $H_1$ = الادعاء اللي عايز تثبته. الـ hypotheses عن population parameters، مش عينات. قرر الـ tail من السؤال، قبل رؤية البيانات.

| Test | $H_1$ | ارفض $H_0$ لما | p-value |
|---|---|---|---|
| Right-tailed | $\mu > \mu_0$ | الـ statistic كبير | $P(T > t_{obs} \mid H_0)$ |
| Left-tailed | $\mu < \mu_0$ | الـ statistic صغير | $P(T < t_{obs} \mid H_0)$ |
| Two-tailed | $\mu \ne \mu_0$ | الـ statistic بعيد أي ناحية | $P(|T| > |t_{obs}| \mid H_0)$ |

القرار: $p < \alpha$ ← ارفض $H_0$؛ $p > \alpha$ ← متقدرش ترفض. الـ critical value $k_\alpha$ = العتبة اللي الـ p-value بتاعها يساوي $\alpha$ بالظبط؛ نفس القرار، وقابل للتثبيت مقدماً.

## الأخطاء والـ power

|  | $H_0$ صح | $H_1$ صح |
|---|---|---|
| رفض $H_0$ | Type I (false positive)، احتمال $\alpha$ | صح، احتمال power $= 1-\beta$ |
| عدم الرفض | صح | Type II (false negative)، احتمال $\beta$ |

$\alpha$ = significance level، انت بتختارها (0.05، 0.01). $\beta$ والـ power بيعتمدوا على قيمة الـ parameter الحقيقية. $n$ ثابتة: $\alpha$ أصغر ← $\beta$ أكبر. بيانات أكتر بتصغر الاتنين.

## Test statistics

$$z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}} \ (\sigma \text{ معروفة}), \qquad t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} \sim t_{\,n-1} \ (\sigma \text{ مش معروفة})$$

عينتين مستقلين (Welch): $\;t = \dfrac{\bar{x}-\bar{y}}{\sqrt{s_x^2/n_x + s_y^2/n_y}}$، والـ df من Welch–Satterthwaite (سوفتوير).

Paired: فروق $D_i = X_i - Y_i$، وبعدين one-sample t على $\bar{D}$ بـ $n-1$ df. $H_0: \mu_D = 0$.

A/B test، proportions (pooled تحت $H_0$): $\;\hat{p} = \dfrac{x_A+x_B}{n_A+n_B}$، $\;z = \dfrac{\hat{p}_A-\hat{p}_B}{\sqrt{\hat{p}(1-\hat{p})(1/n_A+1/n_B)}}$.

## أرقام تفتكرها من المحاضرات

- Statistopia: $\bar{x}=170$، $\sigma=25$، $n=49$ ← MOE $=7$، 95% CI $(163, 177)$ سم. MOE يساوي 3 سم محتاج $n=267$.
- العربيات: 24/30، $\hat{p}=0.80$ ← MOE $\approx 0.143$، 95% CI $(0.657, 0.943)$.
- z-test الطول: $\mu_0=66.7$، $\sigma=3$، $n=10$، $\bar{x}=68.442$ ← $z\approx1.836$، right p $\approx0.0332$، two-tailed p $\approx0.0663$. Critical values ‏68.26 ($\alpha=0.05$) و68.91 ($\alpha=0.01$).
- Power عند $\mu=70$ الحقيقية، $\alpha=0.05$: $\beta\approx0.033$، power $\approx0.967$. عند $\mu=68$: power $\approx0.392$.
- t-test الطول ($s=3.113$): $t\approx1.770$، df 9، right p $\approx0.0553$ — متقدرش ترفض عند 0.05.
- أمريكا مقابل الأرجنتين: الفرق 2.493، $t\approx1.745$، df $\approx16.8$، right p $\approx0.0496$، two-tailed p $\approx0.0992$.
- نزول الوزن paired: $\bar{D}=1.09$، $s_D=1.485$، $n=10$ ← $t\approx2.321$، p $\approx0.0227$.
- A/B means: ‏A ‏\$50 ($n=80$، $s=10$)، B ‏\$55 ($n=20$، $s=15$) ← $t\approx-1.414$، df $\approx23.4$، p $\approx0.085$، متقدرش ترفض.
- A/B conversion: ‏A ‏20/80، B ‏8/20، pooled $\hat{p}=0.28$ ← $z\approx-1.336$، p $\approx0.091$، متقدرش ترفض.
