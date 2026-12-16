# 02 - Other measures of central tendency: median and mode

الـ mean مقياس واحد للمركز، بس مش دايماً كويس. الفيديو ده بيضيف الـ **median** والـ **mode**.

## لما الـ mean يكدب: Michael Jordan

في التمانينات متوسط مرتب بداية خريج الجغرافيا من University of North Carolina كان حوالي \$250,000، مقابل حوالي \$22,000 لباقي أمريكا. السبب: Michael Jordan اتخرج من البرنامج ده. مرتب واحد ضخم شد المتوسط لفوق للكل، فالـ mean مبقاش بيوصف الطالب النموذجي.

الحل هو الـ median: رتب الكل حسب المرتب وخد القيمة اللي في النص (متوسط القيمتين اللي في النص لو العدد زوجي). Jordan ساعتها بيتحسب شخص واحد في آخر القايمة، والـ median بيفضل قريب من اللي الخريج النموذجي بيكسبه. الدرس: لما outlier يخلي المتوسط مضلل، بص على الـ median.

## الـ Mode

الـ **mode** هو القيمة الأكثر تكراراً: أطول عمود في discrete distribution، وأعلى نقطة في الـ density في الـ continuous. ومش لازم يبقى وحيد:

- distribution فيها كذا قمة متساوية اسمها **multimodal**.
- في الـ uniform distribution كل قيمة mode.

## التلاتة مع بعض

| Distribution | Mean | Median | Mode |
|---|---|---|---|
| Binomial(5, 0.5)، خمس عملات عادلة | 2.5 | 2.5 | 2 و 3 |
| Binomial(5, 0.3) | 1.5 | 1 | 1 |
| Normal | المركز | المركز | المركز |

لـ Binomial(5, 0.3) probabilities الـ 0 لـ 5 heads هي 0.16807، 0.36015، 0.30870، 0.13230، 0.02835، 0.00243 (من `week02_code.py`). أطول عمود عند 1، ونص الـ probability بيتحقق عند 1، بس الـ mean متشدود يمين لـ 1.5 بسبب الذيل. للـ normal distribution المنحنى symmetric وقمته في المركز، فالتلاتة بيطابقوا بعض.

الـ chart اللي تحت بيعرض الترتيب المعتاد على منحنى right-skewed، وأعمدة Binomial(5, 0.3) بمراكزها التلاتة.

![](../Charts/chart-mean-median-mode.png)

قاعدة عملية للـ right-skewed distribution: mode < median < mean. الـ mean بيتنشد أكتر حاجة ناحية الذيل، والـ mode مش بيتنشد خالص.

> ملحوظة صغيرة على median الـ Binomial(5, 0.5): المحاضرة بتقول 2.5، بتعامله زي dataset بعدد زوجي. للـ discrete distribution الـ median هنا مش وحيد — أي نقطة بين 2 و 3 بتقسم الـ probability نصين، وبعض البرامج (SciPy منها) بتطلع 2. نفس الفكرة، اتفاق مختلف.
