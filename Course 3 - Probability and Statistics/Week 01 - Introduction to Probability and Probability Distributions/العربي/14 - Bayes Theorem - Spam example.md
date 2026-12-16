# 14 - Bayes Theorem - Spam example

Bayes theorem كـ spam filter. Dataset: 100 email، 20 spam و 80 ham (مش spam). Feature: كلمة "lottery" موجودة في 14 من الـ 20 spam وفي 10 من الـ 80 ham. email فيه "lottery" — إيه $P(\text{spam} \mid \text{lottery})$؟

طريقة العدّ: تجاهل الـ emails من غير الكلمة. 24 email فيهم "lottery"، 14 منهم spam:

$$P(\text{spam} \mid \text{lottery}) = \frac{14}{24} = \frac{7}{12} \approx 0.583$$

طريقة الـ formula: $P(\text{spam}) = 0.2$، $P(\text{ham}) = 0.8$، $P(\text{lottery} \mid \text{spam}) = 14/20 = 0.7$، $P(\text{lottery} \mid \text{ham}) = 10/80 = 0.125$.

$$P(\text{spam} \mid \text{lottery}) = \frac{0.2 \times 0.7}{0.2 \times 0.7 + 0.8 \times 0.125} = \frac{0.14}{0.24} \approx 0.583$$

نفس الرقم، زي ما لازم. النموذج الذهني اللي المحاضرة بتدفعه: Bayes theorem = امسح كل اللي مش مطابق للشرط، وبعدين احسب الكسر جوه اللي فاضل.

الـ chart اللي تحت بيتتبع الاحتمال ده مع إضافة الأدلة: prior 0.2، بعد "lottery" بقى 0.583، وبعد كلمة تانية (lecture 16) 0.913.

![](../Charts/chart-bayes-spam-naive.png)

لاحظ إن المكونات كلها متقدرة من data: الـ prior من معدل الـ spam العام، والـ conditionals من تكرار الكلمات جوه كل class. ده بالظبط تدريب Naive Bayes spam filter حقيقي.
