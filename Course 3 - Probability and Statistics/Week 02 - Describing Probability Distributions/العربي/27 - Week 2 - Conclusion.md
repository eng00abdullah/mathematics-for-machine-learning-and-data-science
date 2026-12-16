# 27 - Week 2 - Conclusion

نهاية الأسبوع التاني، ونهاية جزء الـ probability في الكورس. اللي الأسبوع ده ضافه:

- **المركز:** expected value (mean) كنقطة توازن وسعر عادل، median و mode لما الـ mean بيتنشد بالـ outliers. الـ linearity: ‏$E[aX+b] = aE[X]+b$ و $E[X+Y] = E[X]+E[Y]$ دايماً، independence أو لأ — حركة مطابقة الأسامي.
- **الانتشار والشكل:** variance $E[(X-\mu)^2] = E[X^2] - \mu^2$، standard deviation لوحدات معقولة، قاعدة 68-95-99.7، مجاميع Gaussians مستقلة (الـ variances بتتجمع)، standardizing لـ mean صفر و sd واحد. moments بعد التاني: skewness (تالت، عدم تماثل) و kurtosis (رابع، سمك ذيول).
- **الـ visualization:** quantiles و box plots، kernel density estimation، violin plots، QQ plots لاختبار الـ normality.
- **متغيرين:** joint و marginal و conditional distributions؛ covariance للحركة المشتركة، covariance matrix بتجمع كل الأزواج، correlation كالنسخة الـ standardized بلا وحدات في $[-1, 1]$؛ والـ multivariate Gaussian بيربط mean vector و covariance matrix في density واحدة.

`week02_code.py` في الفولدر ده بيتحقق من كل رقم مذكور في النوتس دي: mean الأطفال، moments الزهر، simulation مطابقة الأسامي، skewness اليانصيب/التأمين $\pm 9.85$، ألعاب kurtosis 1 قدام 99.01، جدول الأطفال الـ joint والـ marginals والـ conditionals بتاعته، أمثلة covariance/correlation، و sampling الـ multivariate Gaussian.

الأسبوع الجاي الكورس بيتحول من probability لـ statistics: تقدير الكميات دي من عينات بدل معرفة الـ distribution.
