# 08 - Independence

اتنين events بيبقوا **independent** لما حدوث واحد ميغيرش probability التاني. رميات الـ coin independent؛ حركات الشطرنج لأ (الحركة 11 معتمدة على الحركة 10). افتراض الـ independence هو اللي بيخلي حسابات ML كتير ممكنة.

مثال المدرسة: 100 عيل، 40% soccer، متقسمين *عشوائياً* على أوضة 1 (30 عيل) وأوضة 2 (70 عيل). التقسيم العشوائي معناه الأوضة و soccer independent، فأوضة 1 المفروض تبقى حوالي 40% soccer برضه: $0.4 \times 30 = 12$ عيل متوقع. بالـ probabilities، $P(S) = 0.4$ و $P(R_1) = 0.3$، و

$$P(A \cap B) = P(A)\,P(B) \qquad \text{(independent بس)}$$

$$P(\text{soccer and room 1}) = 0.4 \times 0.3 = 0.12$$

دي الـ **product rule**: "and" للـ independent events معناها ضرب. وبتتمدد لـ events كتير:

- 5 heads ورا بعض: $(1/2)^5 = 1/32 = 0.03125$.
- $(6,6)$ بزهرتين: $(1/6)(1/6) = 1/36$ — نفس ناتج العدّ، شغل أقل بكتير.
- 10 ستات بـ 10 زهرات: $(1/6)^{10} \approx 1.7 \times 10^{-8}$. صغير جداً، بس مش صفر.

الـ chart اللي تحت بيعرض مستطيل $0.4 \times 0.3$ (المساحة = probability) وإزاي احتمالات الـ streaks بتقل.

![](../Charts/chart-independence-product.png)

تحذير يتحفظ: الـ product rule بالشكل البسيط ده محتاجة independence. Lecture 10 بيدي النسخة العامة اللي بتشتغل دايماً.
