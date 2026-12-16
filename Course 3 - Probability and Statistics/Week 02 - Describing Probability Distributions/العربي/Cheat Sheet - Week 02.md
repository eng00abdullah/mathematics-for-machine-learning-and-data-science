# Cheat Sheet - Week 02: Describing Probability Distributions

## المركز

$$E[X] = \sum_x x\,p(x) \qquad E[g(X)] = \sum_x g(x)\,p(x) \qquad E[X] = \int x f(x)\,dx \text{ (continuous)}$$

Mean = expected value = نقطة توازن = سعر عادل للعبة. Median = نص البيانات المرتبة (robust قدام outliers). Mode = القيمة الأكثر تكراراً / أعلى density. Right-skewed: mode < median < mean. Normal: التلاتة متساويين. Uniform$(a,b)$: ‏$E[X] = (a+b)/2$.

الـ Linearity (صح دايماً، مش محتاجة independence):

$$E[aX + b] = aE[X] + b, \qquad E[X + Y] = E[X] + E[Y], \qquad E[\text{constant}] = \text{constant}$$

حركة العدد = مجموع indicators قيمها 0/1: المطابقات المتوقعة في توزيع أسامي عشوائي $= n \cdot \frac1n = 1$؛ $E[\text{Binomial}(n,p)] = np$.

## الانتشار والشكل

$$\mathrm{Var}(X) = E\big[(X-\mu)^2\big] = E[X^2] - \mu^2, \qquad \sigma = \sqrt{\mathrm{Var}(X)}, \qquad \mathrm{Var}(aX+b) = a^2\mathrm{Var}(X)$$

الإزاحة مش بتغير variance ولا sd؛ الضرب في $a$ بيضرب sd في $|a|$. متوسط الانحراف دايماً 0 — عشان كده الانحرافات بتتربع.

قاعدة Normal 68-95-99.7: ‏$\mu \pm \sigma$ فيها 68.27%، $\mu \pm 2\sigma$ فيها 95.45%، $\mu \pm 3\sigma$ فيها 99.73%. الشرائح لكل ناحية: 13.59% (1-2$\sigma$)، 2.14% (2-3$\sigma$)، 0.135% (بعد 3$\sigma$).

مجموع Gaussians مستقلة: $aX + bY \sim N(a\mu_X + b\mu_Y,\ a^2\sigma_X^2 + b^2\sigma_Y^2)$. الـ variances بتتجمع، الـ standard deviations لأ.

الـ Standardizing: ‏$Z = (X-\mu)/\sigma$ الـ mean بتاعه 0 والـ sd بتاعه 1. الشكل مش بيتغير — الـ standardizing مش بيخلي البيانات normal.

الـ Moments $E[X^k]$: الأول = mean، التاني مرتبط بالـ variance، التالت بيكشف عدم التماثل، الرابع بيكشف الذيول.

$$\text{skewness} = E\left[\left(\tfrac{X-\mu}{\sigma}\right)^3\right], \qquad \text{kurtosis} = E\left[\left(\tfrac{X-\mu}{\sigma}\right)^4\right]$$

Skewness أكبر من 0 ذيل يمين طويل، أقل من 0 ذيل شمال طويل، يساوي 0 symmetric. Kurtosis = سمك الذيول؛ normal raw kurtosis $=3$، excess kurtosis (raw $-3$، افتراضي SciPy/pandas) $=0$.

## الـ Visualization

Quantile $q_p$: القيمة اللي كسر $p$ من البيانات/المساحة على شمالها. $Q_1 = q_{0.25}$، median $Q_2 = q_{0.5}$، $Q_3 = q_{0.75}$، $\mathrm{IQR} = Q_3 - Q_1$. Quartiles الـ standard normal حوالي $-0.6745, 0, 0.6745$.

Box plot: صندوق $Q_1$ لـ $Q_3$، خط عند median، شوارب للأسوار $Q_1 - 1.5\,\mathrm{IQR}$ و $Q_3 + 1.5\,\mathrm{IQR}$ (مقصوصة عند min/max)، نقط بره = outliers. Median أقرب لـ $Q_1$ منه لـ $Q_3$ معناه right skew.

KDE: متوسط Gaussians صغيرة، واحدة لكل نقطة بيانات؛ bandwidth $h$ صغير زيادة = مسنن، كبير زيادة = oversmoothed. Violin plot = KDE منعكس مع median/mean و quartiles جواه؛ بيبين bimodality الصندوق بيخبيها. QQ plot: quantiles عينة standardized قدام quantiles normal؛ خط مستقيم = normal، منحنى = skew، شكل S = عدم تطابق وزن ذيول.

## متغيرين

Joint PMF $p_{XY}(x,y) = P(X=x, Y=y)$؛ independent لو وفقط لو $p_{XY}(x,y) = p_X(x)p_Y(y)$ في كل حتة.

$$p_Y(y) = \sum_x p_{XY}(x,y) \quad \text{(marginal: اجمع المتغير التاني بره)}$$

$$p_{Y|X}(y \mid x) = \frac{p_{XY}(x,y)}{p_X(x)} \quad \text{(conditional: اقطع، وبعدين normalize)}$$

النسخ الـ continuous بتستبدل المجاميع بـ integrals و $p$ بـ $f$.

$$\mathrm{Cov}(X,Y) = E\big[(X-\mu_X)(Y-\mu_Y)\big] = E[XY] - E[X]E[Y], \qquad \mathrm{Cov}(X,X) = \mathrm{Var}(X)$$

نسخة الـ dataset: متوسط حواصل الإحداثيات الـ centered (قسمة على $n$ في المحاضرة؛ $n-1$ للـ sample covariance). الإشارة = اتجاه الحركة المشتركة؛ الحجم معتمد على الوحدات.

Covariance matrix $\Sigma_{ij} = \mathrm{Cov}(X_i, X_j)$: variances على القطر، symmetric. $\Sigma$ قطرية = كل الأزواج uncorrelated.

$$\rho = \frac{\mathrm{Cov}(X,Y)}{\sigma_X\sigma_Y} \in [-1, 1]$$

$\rho = \pm1$ علاقة خطية كاملة، $\rho = 0$ مفيش علاقة *خطية* — مش نفس الـ independence ($Y = X^2$ مع $X$ symmetric الـ $\rho = 0$). الـ independence بيستلزم $\rho = 0$.

Multivariate Gaussian، mean vector $\boldsymbol{\mu}$، covariance matrix $\Sigma$:

$$f(\mathbf{x}) = \frac{1}{(2\pi)^{n/2}\sqrt{\det\Sigma}} \exp\left(-\tfrac12 (\mathbf{x}-\boldsymbol{\mu})^\top \Sigma^{-1} (\mathbf{x}-\boldsymbol{\mu})\right)$$

الـ contours ellipses مسافة Mahalanobis ثابتة؛ خانات $\Sigma$ بره القطر بتميلها.

## أرقام تفتكرها من المحاضرات

- أعمار أطفال 0,1,2,3 بأعداد 3,2,4,1: mean 1.3. لعبة عملة \$10 أو \$0: سعر عادل \$5. تلات عملات: $E[\text{heads}] = 1.5$.
- زهر: $E[X] = 3.5$، $E[X^2] = 91/6 \approx 15.17$، $\mathrm{Var} = 35/12 \approx 2.917$، $\sigma \approx 1.708$. ‏$Y = 2X-5$: ‏$E[Y] = 2$، $\mathrm{Var}(Y) = 35/3 \approx 11.67$.
- Binomial(5, 0.5): mean = median 2.5، modes 2 و 3. Binomial(5, 0.3): mean 1.5، median = mode 1.
- زمن استجابة: $N(10, 2^2) + N(5, 1^2) = N(15, 5)$، $\sigma = \sqrt5 \approx 2.236$.
- مثال moments $X \in \{-2, 0, 1\}$ بـ $p = (1/3, 1/6, 1/2)$: ‏$E[X] = -1/6$، $E[X^2] = 11/6$، $E[X^3] = -13/6$، $E[X^4] = 35/6$.
- يانصيب قدام تأمين: الاتنين $E = 0$، $\mathrm{Var} = 99$؛ skewness $+9.85$ قدام $-9.85$.
- ألعاب kurtosis: الاتنين $E = 0$، $\mathrm{Var} = 1$، skewness صفر؛ kurtosis 1 قدام 99.01.
- ميزانيات جرايد (12 عينة): $Q_1 = 18.35$، median 27.8، $Q_3 = 52.95$، IQR 34.6، min 8.7، max 75، مفيش outliers. بيانات كاملة: min 0.3، max 114، سور علوي 93.626، اتنين outliers.
- أطفال joint: $P(9, 49) = 0.3$؛ marginal عمر $(0.3, 0.2, 0.4, 0.1)$؛ marginal طول $(0.1, 0.2, 0.2, 0, 0.3, 0.2)$؛ $P(49 \mid \text{age } 9) = 3/4$.
- مكالمات: $E[X] = 4.903$، $E[Y] = 5.280$، $\mathrm{Var}(X) \approx 8.526$، $\mathrm{Var}(Y) \approx 10.163$، $\mathrm{Cov} \approx -7.878$، $\rho \approx -0.846$.
- أزواج عمر: طول cov 17، $\rho \approx 0.893$؛ درجات cov 0.1، $\rho \approx 0.011$؛ قيلولات cov $-7.45$، $\rho \approx -0.894$. Var(العمر) $= 9.17$.
- ألعاب لاعبين $\pm1$: covariance $1$ (مع بعض)، $-1$ (عكس)، $0$ (independent)؛ لعبة 4: $E = 1/6$، Var = Cov $= 29/36 \approx 0.806$.
