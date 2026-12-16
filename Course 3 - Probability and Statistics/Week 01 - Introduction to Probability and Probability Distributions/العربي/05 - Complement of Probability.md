# 05 - Complement of Probability

الـ **complement** بتاع event اسمه $A$، وبيتكتب $A'$، هو "A محصلش". لو $A$ بيحصل 75% من الوقت، $A'$ بيحصل 25%. عموماً:

$$P(A') = 1 - P(A)$$

أمثلة قبل كده، بالطريقة السريعة:

- Soccer: $P(\text{not soccer}) = 1 - 0.3 = 0.7$ (وهي برضه $7/10$ بالعدّ).
- تلاتة coins: $P(\text{not } HHH) = 1 - 1/8 = 7/8 = 0.875$.
- زهرة واحدة: $P(\text{not } 6) = 1 - 1/6 = 5/6 \approx 0.833$.

في Venn diagram، $A$ هي الدايرة و $A'$ هو كل اللي في المستطيل بره الدايرة. الاتنين دايماً مجموعهم 1 لأن كل outcome يا في $A$ يا مش فيه — مفيش overlap ومفيش حاجة بره.

الـ chart اللي تحت بيعرض أشرطة الـ complement، وكمان صور الـ disjoint/joint union من الفيديوهين الجايين.

![](../Charts/chart-complement-sum-rules.png)

ليه نهتم: أوقات "not A" أسهل بكتير في الحساب من A نفسه. الـ birthday problem (lecture 09) بيتحل بالظبط كده — احسب احتمال *عدم* وجود birthday مشترك، وبعدين اطرح من 1.

> [!note] غلطة في الـ transcript
> الـ transcript بيقول "the probability that none of the coins land in heads" عن $P(\text{not } HHH)$. ده event مختلف. "Not HHH" معناها *مش التلاتة كلهم* heads — HTT و HHT و TTT وغيرهم بيتحسبوا، وعشان كده الناتج $7/8$ مش $1/8$.
