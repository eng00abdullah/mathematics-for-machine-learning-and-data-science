# 03 - What is Probability

الأسبوع الأول درسين: (1) حساب الـ probabilities — القواعد و Bayes theorem، (2) probability distributions. الفيديو ده بداية الدرس الأول.

**Probability** هي مقياس لمدى احتمال حدوث event. لما كل الـ outcomes متساوية في الاحتمال:

$$P(\text{event}) = \frac{\text{عدد الـ favorable outcomes}}{\text{إجمالي عدد الـ outcomes}}$$

مثال: مدرسة فيها 10 عيال، 3 بيلعبوا soccer و 7 لأ. اختار عيل عشوائياً:

$$P(\text{soccer}) = \frac{3}{10} = 0.3 = 30\%$$

مصطلحات هترجع كتير:

- **Experiment**: أي عملية نتيجتها مش مؤكدة (رمي coin، اختيار عيل).
- **Sample space**: كل الـ outcomes الممكنة (الـ 10 عيال؛ heads/tails). في Venn diagram هي المستطيل كله، 100%.
- **Event**: الـ outcomes اللي تهمك (الـ 3 بتوع soccer؛ الدايرة جوه المستطيل).

Coins: الـ fair coin عنده $P(\text{heads}) = 1/2$. اتنين coins عندهم 4 outcomes (HH, HT, TH, TT)، فـ $P(HH) = 1/4 = 0.25$. تلاتة coins عندهم 8 outcomes، فـ $P(HHH) = 1/8 = 0.125$. لاحظ النمط: كل coin زيادة بتضاعف الـ sample space، فاحتمال كلهم heads بيقل للنص.

الـ chart اللي تحت بيجمع الأمثلة الأولى دي: تقسيمة soccer، إزاي الشروط الزيادة بتصغّر الـ probability، ومجاميع الزهرتين من الفيديو الجاي.

![](../Charts/chart-probability-basics.png)
