# 10 - Conditional Probability - Part 1

**Conditional probability** هي probability event *بشرط* إن event تاني حصل خلاص، وبتتكتب بخط عمودي: $P(B \mid A)$ بتتقرأ "probability of B given A". الشرط بيصغّر الـ sample space للـ outcomes اللي A حصل فيها بس.

Coins: $P(HH) = 1/4$. بس لو قلتلك الـ coin الأول heads، بيتبقى HH و HT بس، فـ

$$P(HH \mid \text{first is H}) = \frac{1}{2}, \qquad P(HH \mid \text{first is T}) = 0$$

زهر: $P(\text{sum} = 10) = 3/36 = 1/12 \approx 0.083$. بشرط الزهرة الأولى 6، انت عايش في صف واحد من شبكة الـ 36 فيه 6 خلايا، واحدة منهم $(6,4)$ مجموعها 10:

$$P(\text{sum} = 10 \mid \text{first} = 6) = \frac{1}{6} \approx 0.167, \qquad P(\text{sum} = 10 \mid \text{first} = 1) = 0$$

الـ **product rule** العامة، اللي بتشتغل سواء independent ولا لأ:

$$P(A \cap B) = P(A)\,P(B \mid A)$$

تحقق: $P(\text{first} = 6 \text{ and sum} = 10) = \frac{6}{36}\cdot\frac{1}{6} = \frac{1}{36}$، مطابق لعدّ الزوج الوحيد $(6,4)$. لو A و B independent، $P(B \mid A) = P(B)$ وبترجع للـ product rule البسيطة من lecture 08. وبإعادة الترتيب بتدي التعريف $P(B \mid A) = P(A \cap B)/P(A)$.

الجزء الشمال من الـ chart اللي تحت بيعرض إزاي الـ conditioning بيحرك الاحتمالات دي لفوق أو لصفر.

![](../Charts/chart-conditional-probability.png)
