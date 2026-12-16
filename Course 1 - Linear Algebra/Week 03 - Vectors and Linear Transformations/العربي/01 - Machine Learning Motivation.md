# Machine Learning Motivation

الأسبوع التالت عن الـ vectors والـ matrices وإيه اللي نقدر نعمله بيهم: حجم واتجاه الـ vector، الجمع والضرب، والـ inverse بتاع الـ matrix. الفكرة الجديدة الكبيرة هي الـ linear transformation، وهي طريقة نشوف بيها الـ matrix كحاجة بتحرك النقط في المستوى.

قبل التعريفات، المحاضرة بتورينا الكلام ده بيظهر فين في الـ machine learning.

## الـ linear regression عبارة عن system of equations

الـ dataset فيها features اسمها $x_1, x_2, \dots, x_n$ وأمثلة كتير، فالـ features بتعمل matrix اسمها $X$ (كل صف مثال) والـ targets بتعمل vector اسمه $y$. الـ linear regression بيختار weights اسمها $w_1, \dots, w_n$ و bias اسمه $b$ بحيث تقريبًا:

$$\hat{y} = Xw + b$$

ده نفس شكل معادلة الخط المستقيم، بس بـ matrices و vectors بدل أرقام لوحدها. الـ datasets الحقيقية غالبًا ما بتتحلش بالظبط زي أنظمة الأسبوع التاني، فالـ ML بيحلها بشكل تكراري iterative وبعدين يتوقع $\hat{y}$ لقيم $x$ جديدة.

> ملحوظة صغيرة: الـ transcript بيقول "linear aggression" كذا مرة. ده بس الـ captions سامعة غلط، والمقصود **linear regression**. وكمان سواء كتبناها $Xw$ أو $w^TX$ ده بيعتمد على ترتيب الـ vectors، والمحاضر قال ما نقلقش من الـ transpose دلوقتي، وهو عنده حق، الفكرة هي المهمة هنا.

## الـ neural network طبقات من linear models

الـ linear models مش كفاية لما العلاقة بين الـ features والـ target تكون nonlinear. الـ neural network بيحل المشكلة دي، ومن جوّه هو في الأساس مجموعة كبيرة من linear models.

كل neuron في طبقة بياخد كل الـ inputs، يضربها في الـ weights بتاعته، يزود الـ bias بتاعه، وبعدين يعدي النتيجة على activation function:

$$a = \text{activation}(Wx + b)$$

الـ outputs اللي هي $a$ من طبقة بتبقى هي الـ inputs بتاعة الطبقة اللي بعدها، ونفس الحاجة بتتكرر بـ weights و biases جديدة. الـ superscript في $W^{[1]}, a^{[1]}, W^{[2]}, a^{[2]}$ بس بيقول إحنا في أنهي طبقة.

الصورة دي بتوضح الطبقات: كل neuron بيستقبل كل outputs الطبقة اللي قبله.

![](../Charts/chart-neural-layers.png)

يعني الشبكة كلها: اضرب في matrix، زود bias، طبّق activation، وكرر. عشان كده الـ vectors والـ matrices وبعدين الـ tensors (matrices بأبعاد أعلى) موجودين في كل حتة في الـ ML، لأنهم الطريقة اللي بنكتب بيها طبقة كاملة في سطر واحد بدل آلاف المعادلات المنفصلة.

## اللي تطلع بيه من الفيديو ده

- الـ dataset عبارة عن matrix، والـ targets والـ weights عبارة عن vectors.
- طبقة الـ neural network هي $Wx + b$ وبعدها activation function.
- الأسبوع ده هيدينا العمليات اللي ورا الكلام ده: dot product وضرب matrices والـ inverse والـ linear transformations.
