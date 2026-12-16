# 16 - Bayes Theorem - The Naive Bayes Model

كلمة واحدة spam filter ضعيف؛ الحقيقي بيستخدم كلمات كتير. المشكلة: $P(\text{spam} \mid w_1, \dots, w_{100})$ بالعدّ محتاج emails فيها الـ 100 كلمة كلهم — غالباً مفيش ولا واحد في الـ data، فبتاخد $0/0$.

الحل هو الـ **naive assumption**: اعمل نفسك إن الكلمات بتظهر independent عن بعض (بشرط الـ class). ده غلط — "good" بتخلي "morning" أرجح — بس بيخلي الحساب يشتغل والنتايج غالباً كويسة. عشان كده اسمه **Naive Bayes**:

$$P(w_1, w_2 \mid \text{spam}) \approx P(w_1 \mid \text{spam})\,P(w_2 \mid \text{spam})$$

مثال: زوّد كلمة "winning"، موجودة في 15 من 20 spam و 8 من 80 ham، فـ $P(\text{winning} \mid \text{spam}) = 0.75$ و $P(\text{winning} \mid \text{ham}) = 0.1$. email فيه "lottery" و "winning" الاتنين:

$$P(\text{spam} \mid \text{both}) = \frac{0.2 \times 0.7 \times 0.75}{0.2 \times 0.7 \times 0.75 + 0.8 \times 0.125 \times 0.1} \approx 0.913$$

كلمتين spammy بيدفعوا الاحتمال من prior 0.2 لـ 91.3%. مع $n$ كلمة نفس النمط: prior مضروب في حاصل ضرب conditionals لكل كلمة، للـ spam وللـ ham، وبعدين تطبيع.

الـ chart اللي تحت بيعرض التقدم prior -> كلمة واحدة -> كلمتين.

![](../Charts/chart-bayes-spam-naive.png)

> [!note] غلطة في الـ transcript
> في حتة الـ transcript بيوصف نسخة العدّ للكلمتين على إنها قسمة على "the total number of spam emails". المقام المفروض إجمالي عدد الـ emails (spam + ham) اللي فيهم الكلمتين — نفس بنية حساب 14/24 في lecture 14.

ملحوظة عملية: مع كلمات كتير حواصل الضرب دي بتبقى صغيرة جداً، فالتطبيقات الحقيقية بتجمع logarithms بدل ضرب probabilities — نفس حيلة محاضرة log-loss في كورس calculus.
