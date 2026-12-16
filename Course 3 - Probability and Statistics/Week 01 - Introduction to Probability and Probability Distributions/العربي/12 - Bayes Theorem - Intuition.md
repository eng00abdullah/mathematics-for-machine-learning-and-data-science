# 12 - Bayes Theorem - Intuition

مرض نادر بيصيب 1 من كل 10,000 شخص. test دقته 99% في الاتجاهين: 99% من المرضى بيطلعوا positive، و 99% من الأصحاء بيطلعوا negative (يعني 1% من الأصحاء بياخدوا false positive). انت طلعت positive. إيه $P(\text{sick} \mid \text{positive})$؟

متتخضش، عدّ الناس. خد 1,000,000 شخص:

- مرضى: 100. منهم 99 positive و 1 negative.
- أصحاء: 999,900. منهم 1% = 9,999 positive (false positives)، والباقي negative.

دلوقتي اعمل conditioning على الـ positive — ارمي كل اللي طلعوا negative. مجموعة الـ positive فيها $99 + 9{,}999 = 10{,}098$ شخص، و 99 بس منهم مرضى فعلاً:

$$P(\text{sick} \mid \text{positive}) = \frac{99}{99 + 9{,}999} = \frac{99}{10{,}098} \approx 0.0098$$

أقل من 1%، رغم test "دقته 99%". السبب: المرض نادر لدرجة إن 1% من مجموعة الأصحاء الضخمة (9,999 شخص) بيغرق 99% من مجموعة المرضى الصغيرة (99 شخص). أغلب النتايج الـ positive هي false positives.

الـ chart اللي تحت بيعرض عدم التوازن ده، وإزاي الـ probability بتتحرك من الـ prior (0.01%) للـ posterior (حوالي 0.98%) — طلعت حوالي 100 ضعف، بس لسه صغيرة.

![](../Charts/chart-bayes-disease.png)

حجة العدّ دي *هي* Bayes theorem؛ الفيديو الجاي بيكتبها formula. العادة اللي تتحفظ: لما الحالة نادرة، اسأل دايماً مجموعة الـ false positives حجمها إيه مقارنة بالـ true positives.
