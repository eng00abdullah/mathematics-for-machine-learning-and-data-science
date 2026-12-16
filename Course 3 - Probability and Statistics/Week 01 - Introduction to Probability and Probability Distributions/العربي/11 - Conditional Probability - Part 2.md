# 11 - Conditional Probability - Part 2

الـ dependence بتحصل لما التقسيم *مش* عشوائي. نفس المدرسة، أوضتين كل واحدة 50، بس أوضة 1 بتعرض كأس العالم وأوضة 2 بتعرض فيلم ملوش علاقة. دلوقتي عيال soccer بيختاروا أوضة 1، فـ "بيلعب soccer" و "في أوضة 1" بقوا dependent — معرفة الأوضة بتقولك حاجة عن soccer.

مثال محسوب بالأرقام: 100 عيل، $P(\text{soccer}) = 0.4$. بين عيال soccer، 80% لابسين running shoes: $P(\text{shoes} \mid \text{soccer}) = 0.8$. بين اللي مش soccer، 50%: $P(\text{shoes} \mid \text{not soccer}) = 0.5$. باستخدام $P(A \cap B) = P(A)P(B \mid A)$ على كل فرع في الـ tree:

| | shoes | no shoes |
|---|---|---|
| soccer (0.4) | $0.4 \times 0.8 = 0.32$ | $0.4 \times 0.2 = 0.08$ |
| not soccer (0.6) | $0.6 \times 0.5 = 0.30$ | $0.6 \times 0.5 = 0.30$ |

يعني 32 من 100 عيل بيلعبوا soccer ولابسين shoes. احتمالات الفروع الأربعة مجموعها 1، زي ما لازم — هي بتقسم الـ sample space كله. صورة الـ tree دي (اقسم، وبعدين اقسم تاني، واضرب على الفروع) هي نفس اللي Bayes theorem بيستخدمها بعد كده.

الجزء اليمين من الـ chart اللي تحت بيعرض احتمالات الفروع الأربعة.

![](../Charts/chart-conditional-probability.png)

اختبار الـ independence بصياغة تانية: A و B independent بالظبط لما $P(B \mid A) = P(B)$. هنا $P(\text{shoes} \mid \text{soccer}) = 0.8 \neq 0.5 = P(\text{shoes} \mid \text{not soccer})$، فـ dependent.

> [!note] غلطات في الـ transcript
> شرح الـ tree بيقول لحظة إن اللي مش soccer لابسين shoes باحتمال 20% قبل ما يتصلح لـ 50% — الـ 50/50 هي النسخة المتسقة مع الأرقام. وملخص خطوط التقسيم المتقاطعة في الآخر متلخبط/معكوس في الـ transcript؛ استخدم اختبار $P(B \mid A) = P(B)$ بدل وصف الصورة.

المحاضرة بتخلص بالإشارة لـ ungraded lab: اعمل simulation للـ birthday problem بـ Python وقارن الـ simulation بالإجابة التحليلية.
