# 01 - Course Introduction

الكورس التاني في الـ specialization: الـ calculus. الفكرة كلها، زي ما Luis Serrano بيقول، إن الـ machine learning في معظمه minimizing و maximizing لـ functions، والـ derivatives هي الأداة لكده.

النمط اللي تفتكره: ابني cost (loss) function تقول الموديل وحش قد إيه، وبعدين صغّرها. تدريب الموديل = احسب الـ error، وبعدين استخدم derivatives و gradients عشان تصغّره.

حاجات الكورس ده بيضيفها فوق calculus المتغير الواحد:

- **Gradient descent** هو مجرد خطوات صغيرة لتحت؛ والـ gradient بيقولك اتجاه النزول. الكام سطر كود اللي بينفذوه وراهم derivative حد اشتقّه قبل كده — فهم الـ calculus بيشيل الـ black box.
- **أبعاد عالية**: في ML الـ derivative بيتاخد في فضاءات بـ 10,000 أو مليون بُعد. مش هتعرف ترسم ده، بس الـ derivative لسه بيتمثل في vectors طويلة (gradient) و matrices طويلة (second derivative / curvature).
- **Newton's method**: minimizer أسرع بيستخدم الـ second derivative. الـ gradient descent ممكن يحتاج مئات الخطوات و Newton يخلص في كام خطوة — بس مش بيشتغل لكل التطبيقات، أساساً المشاكل اللي parameters بتاعتها مش كتير. الهدف toolkit، مش طريقة سحرية واحدة.
- زي كورس 1، فيه code labs (notebooks) المفاهيم بتشتغل فيها real time، و snippets تستاهل إعادة استخدام في مشاريعك.
