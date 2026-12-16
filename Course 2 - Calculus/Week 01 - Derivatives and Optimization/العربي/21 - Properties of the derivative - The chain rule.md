# 21 - Properties of the derivative - The chain rule

لـ composition — طبّق $h$، وبعدين طبّق $g$ على النتيجة — الـ derivatives بتتضرب:

$$\frac{d}{dt} g(h(t)) = \frac{dg}{dh} \cdot \frac{dh}{dt}$$

اسمها chain rule لأنك تقدر تفضل تركّب: بـ function تالتة $f$ فوق، $\frac{df}{dt} = \frac{df}{dg}\cdot\frac{dg}{dh}\cdot\frac{dh}{dt}$، عامل لكل حلقة.

## فخ Lagrange notation

في Leibniz notation القاعدة شكلها إلغاء كسور. في Lagrange notation لازم تتبع *فين* كل derivative بيتقيّم:

$$\frac{d}{dt} g(h(t)) = g'(h(t)) \cdot h'(t)$$

لاحظ $g'$ بيتقيّم عند $h(t)$، المدخل اللي $g$ بيستلمه فعلاً — مش عند $t$. بثلاث functions: $f'(g(h(t))) \cdot g'(h(t)) \cdot h'(t)$.

## الحدس: السواقة طالع جبل

درجة الحرارة $T$ بتعتمد على الارتفاع $h$ (أبرد عند القمة)، الارتفاع بيعتمد على الوقت $t$ وانت طالع. إذن درجة الحرارة بتتغير مع الوقت بمعدل

$$\frac{dT}{dt} = \frac{dT}{dh} \cdot \frac{dh}{dt}$$

$\Delta t$ صغير يسبب $\Delta h$ صغير، يسبب $\Delta T$ صغير؛ $\frac{\Delta T}{\Delta t} = \frac{\Delta T}{\Delta h}\cdot\frac{\Delta h}{\Delta t}$ مع إلغاء $\Delta h$، والـ limit يديلك القاعدة.

مثال: $\left((x^2+1)^3\right)' = 3(x^2+1)^2 \cdot 2x$ — outer derivative $3(\cdot)^2$ متقيّم عند الداخلي $x^2+1$، مضروب في inner derivative $2x$. عند $x = 1.3$: $\approx 56.4416$ (متحقق في `week01_code.py`). الـ chain rule هي حصان الشغل ورا backpropagation في neural networks: الشبكة مجرد composition طويلة من functions.
