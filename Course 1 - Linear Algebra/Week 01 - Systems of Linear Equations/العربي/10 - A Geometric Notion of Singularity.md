# 10 - A Geometric Notion of Singularity

طريقة أبسط لشوف الـ singularity. افتكر الأنظمة التلاتة: system 1 ليه حل وحيد (complete و non-singular)، و system 2 ليه حلول لا نهائية (redundant و singular)، و system 3 ملهوش حل (contradictory و singular).

بص على الصور: النظامين الـ singular الاتنين أزواج خطوط parallel. في system 2 الخطين منطبقين؛ وفي system 3 متباعدين. والـ system الـ non-singular هو الغريب لأن خطوطه مش parallel. ينفع ندمج system 2 و 3 في سلة واحدة؟

أيوه — بالنظر للثوابت (الأرقام اللي مش مربوطة بمتغير): 10 و 12 في system 1، و 10 و 20 في system 2، و 10 و 24 في system 3. صفر كل الثوابت:

$$
\begin{cases} a + b = 0 \\ a + 2b = 0 \end{cases}
\qquad
\begin{cases} a + b = 0 \\ 2a + 2b = 0 \end{cases}
\qquad
\begin{cases} a + b = 0 \\ 2a + 2b = 0 \end{cases}
$$

كل معادلة دلوقتي بيحققها $(0, 0)$، فكل خط بيعدي من الـ origin. System 1 لسه بيتقاطع في نقطة واحدة بس — لسه non-singular، والحل الوحيد $(0, 0)$. System 2 لسه نفس الخط مرتين — لسه singular. System 3 اتغير أكتر حاجة: الخطين الـ parallel بقوا نفس الخط، من مفيش حلول لحلول لا نهائية، من contradictory لـ redundant — بس فضل singular، وده اللي يهم.

الـ chart اللي تحت بيعرض الأنظمة التلاتة بعد تصفير الثوابت؛ لاحظ إن system 2 و 3 بقوا متطابقين.

![](../Charts/chart-zero-constants.png)

**الخلاصة:** الثوابت مش مهمة في تحديد singular ولا non-singular. الـ coefficients بس اللي تهم. فمن دلوقتي، الأنظمة ممكن تتدرس وكل ثوابتها صفر، وده هندسياً يعني خطوط (أو planes) بتعدي من الـ origin. كلمات complete و redundant و contradictory هيقل استخدامها؛ وتمييز singular و non-singular هو اللي هيكمل معانا في الكورس.

> توضيح عشان دي متتفهمش غلط بعدين: الثوابت مش بتأثر على الـ *singularity*، بس بتأثر جداً على الحلول. في system singular، الثوابت هي اللي بتقرر حلول لا نهائية ولا مفيش حل خالص (system 2 مقابل system 3 فوق). تصفيرها حيلة لتصنيف الـ system، مش طريقة لحل الأصلي.
