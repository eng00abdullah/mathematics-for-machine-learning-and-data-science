# 08 - Classification with a Neural Network

الـ **neural network** هي perceptrons مترتبة في layers، outputs الـ layer بتغذي اللي بعدها. التدريب لسه gradient descent على الـ log loss — بس بـ derivatives أكتر بكتير، واحدة لكل weight و bias.

## ليه perceptron واحد مش كفاية

Perceptron الكائنات الفضائية بيرسم حدود مستقيمة واحدة بين happy و sad. اللغة الحقيقية أعقد من كده؛ محتاجة حدود أعقد. فاستخدم كذا perceptron: اتنين في أول layer (سميهم الأحمر والأخضر)، الـ outputs بتاعتهم بتغذي perceptron تالتة (البنفسجية). الشبكات الأكبر بتركب layers كتير كده؛ هنا هنعمل layerين عشان الرياضيات تفضل في المتناول.

```text
x1 ──┬──► [red:   z1, a1] ──┐
     │                      ├──► [purple: z, y_hat]
x2 ──┴──► [green: z2, a2] ──┘
```

## الرياضيات، node node

الـ node الحمرا، بـ weights $w_{11}, w_{21}$ و bias $b_1$:

$$z_1 = w_{11} x_1 + w_{21} x_2 + b_1, \qquad a_1 = \sigma(z_1)$$

الـ node الخضرا، بـ weights $w_{12}, w_{22}$ و bias $b_2$:

$$z_2 = w_{12} x_1 + w_{22} x_2 + b_2, \qquad a_2 = \sigma(z_2)$$

الـ node البنفسجية بتاخد $a_1, a_2$ كـ inputs، بـ weights $w_1, w_2$ و bias $b$:

$$z = w_1 a_1 + w_2 a_2 + b, \qquad \hat{y} = \sigma(z)$$

دي شبكة عمقها 2: input layer ($x_1, x_2$)، و **hidden layer** واحدة ($a_1, a_2$ — "hidden" لأننا عمرنا ما بنشوف المفروض يبقوا إيه)، و output layer ($\hat{y}$). خد بالك من اتفاقية الـ subscripts: في $w_{11}$ الرقم الأول هو الـ input، والتاني هو أنهي hidden unit بيغذيها. Weights الـ output $w_1, w_2$ بيستخدموا نفس الحروف بتاعة قبل كده، وده ملخبط شوية — خلي بالك انت في أنهي layer.

بما إن ده classification، الـ error لسه الـ log loss:

$$L(y, \hat{y}) = -\big[\, y \log \hat{y} + (1-y) \log(1-\hat{y}) \,\big]$$

> تصحيح: المحاضرة بتقول الصيغة دي "سالب لوغاريتم $\hat{y}$ ناقص $1$ ناقص $\hat{y}$ لوغاريتم واحد ناقص $\hat{y}$"، وده بيوقع عوامل $y$ و $(1-y)$. الصيغة اللي فوق هي الصح، زي فيديو 06.

## الـ layer الزيادة بتجيب إيه

كل hidden unit بترسم حدودها المستقيمة؛ والـ output unit بتجمعهم، فالحدود الكلية تقدر تنحني. الـ chart اللي تحت بيعرض شبكة 2-2-1 (نفس شكل بتاعة المحاضرة) متدربة على XOR — $(0,0)$ و $(1,1)$ class 0، و $(0,1)$ و $(1,0)$ class 1 — اللي مفيش خط مستقيم واحد يقدر يفصلها. الحدود المتدربة شريط بين خطين، والـ log loss بتنزل من $0.86$ لـ $0.004$ في 3000 خطوة (`week03_code.py`، backpropagation يدوي، مفيش libraries بتعمل الـ derivatives).

![](../Charts/chart-neural-network.png)

اللي جاي: ازاي نجيب الـ gradient بالنسبة لكل weight في الشبكة دي.
