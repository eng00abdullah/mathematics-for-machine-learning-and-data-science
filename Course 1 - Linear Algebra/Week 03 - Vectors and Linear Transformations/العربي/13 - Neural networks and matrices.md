# Neural networks and matrices

الفيديو ده بيجمع الأسبوع: neural network بسيطة عبارة عن ضرب matrices وبعدين check.

## Spam classifier

افترض إن كلمتي "lottery" و "win" مؤشرات كويسة على الـ spam. ادي كل كلمة score، واحسب score الإيميل بجمع scores كلماته (بالتكرار)، واعتبره spam لو المجموع عدى threshold معين. مثلًا لو score الـ lottery هو $3$ والـ win هو $2$، فجملة "win, win the lottery" بتاخد $2 + 2 + 3 = 7$.

الكويز بيطلب scores و threshold يصنفوا كل إيميل في الجدول صح. إجابة شغالة: الكلمتين score بتاعهم $1$، والـ threshold هو $1.5$. يعني score الإيميل هو (عدد lottery) + (عدد win)، وبيبقى spam لما ده يبقى أكبر من $1.5$.

صفين متقالين في المحاضرة: إيميل فيه lottery مرتين و win مرة بياخد $2 + 1 = 3 > 1.5$، فهو spam. وإيميل فيه win مرة ومفيهوش lottery بياخد $1 < 1.5$، فمش spam. (الجدول الكامل بيظهر على الشاشة بس.)

## الهندسة

ارسم الإيميلات بحيث عدد lottery على المحور الأفقي وعدد win على الرأسي. الخط:

$$x + y = 1.5$$

بيفصل الـ spam عن اللي مش spam. ده linear classifier، وهو أبسط neural network ممكنة: طبقة واحدة. الصورة بتوضح الخط والمنطقتين ونقط الأمثلة (الأربع أركان هم مثال الـ AND اللي تحت).

![](../Charts/chart-spam-classifier.png)

## كضرب matrices

حط الإيميلات كصفوف في data matrix والـ scores كـ column vector هو $(1, 1)$. بعدين ضرب matrix في vector مرة واحدة بيديك score كل إيميل، وتقارن كل score بالـ threshold. لو الكلمات أكتر، الـ matrix بتعرض والـ weight vector بيطول — مفيش حاجة تانية بتتغير.

## Threshold ولا bias

"الـ score أكبر من $1.5$" هي هي "الـ score ناقص $1.5$ أكبر من $0$". الـ $-1.5$ دي اسمها الـ bias وبتتسمى $b$. عشان تدخلها في ضرب الـ matrices، زود column من الواحدات للـ data وحط $b$ في الـ weight vector. الشبكات الأكبر عادة بتستخدم صورة الـ bias.

## الـ AND perceptron

نفس الـ classifier بيحسب كمان الـ AND operator. المدخلات $(0,0), (0,1), (1,0), (1,1)$ مع weights $(1,1)$ و bias $-1.5$ بيدوا scores $-1.5, -0.5, -0.5, 0.5$، فبس $(1,1)$ بتطلع موجبة — وده AND بالظبط.

> ملحوظة: الـ transcript بيسميه "end operator". هو الـ **AND** operator.

في صورة رسم ده perceptron: مدخلات $x$ و $y$، و weights على الحواف، و bias $b$، وبعدين activation function بتطلع $1$ لو $w \cdot x + b \geq 0$ و $0$ غير كده.

الرسم بيوضح الـ perceptron ده بـ weights و bias الـ AND.

![](../Charts/chart-perceptron.png)

يعني neuron واحد عبارة عن: dot product زائد bias وبعدين activation. والشبكة الكاملة بترص كتير من دول فوق بعض، وعشان كده ضرب الـ matrices هو العملية الأساسية.

```python
import numpy as np
emails = np.array([[2, 1], [0, 1]])      # أعداد [lottery, win]
weights = np.array([1.0, 1.0])
scores = emails @ weights                # [3. 1.]
scores > 1.5                             # [True False]
scores - 1.5 > 0                         # نفس الحاجة بـ bias b = -1.5

and_inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
(and_inputs @ weights - 1.5 > 0).astype(int)   # [0 0 0 1] = AND
```
