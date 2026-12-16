# 22 - Introduction to optimization

الـ derivatives *لإيه* في ML؟ **Optimization**: إيجاد maximum أو minimum بتاع function. التدريب = عرّف error function، وبعدين صغّرها عشان تجيب أحسن موديل.

## الساونا

انت على دكة في ساونا، الترمومتر بيقرأ 85°C، وعايز أبرد حتة. اتحرك شمال: 90°C، أسوأ. اتحرك يمين: 80°C، أحسن — كمّل في الاتجاه ده، مسجل درجات أبرد وأبرد، لحد ما التحرك لأي ناحية يخليها أسخن. دي لازم تبقى أبرد حتة.

دلوقتي بص على tangent slopes على منحنى درجة الحرارة:

- حيث التحرك يمين يبرّد، slope $< 0$.
- حيث التحرك شمال يبرّد، slope $> 0$.
- عند أبرد نقطة، slope $= 0$.

فالـ maxima والـ minima derivative بتاعها صفر (محاضرة 06 تاني). بس العكس غلط: في ساونا أعقد ممكن يبقى فيه كام نقطة slope صفر، وواحدة بس هي الأبرد فعلاً. نقط الـ slope الصفر **candidates** — اسمها **local minima** (local maxima للنسخة المقلوبة) — وأحسن واحدة فيهم هي **global minimum**. الخبر الحلو: بدل ما تدور في كل حتة، بتدور في الـ candidates بس.

الـ chart اللي تحت بيعرض منحنى درجة حرارة فيه كام local minima و global minimum واحد.

![](../Charts/chart-optimization-minima.png)

قاعدة تتحفظ: لـ function differentiable في كل حتة، candidates الـ max/min هي بالضبط النقط اللي $f'(x) = 0$ عندها. (النقط اللي الـ derivative مش موجود فيها، محاضرة 17، محتاجة فحص منفصل عموماً.)
