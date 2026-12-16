# Determinant as an Area

الـ determinant ليه معنى هندسي نضيف: هو مساحة صورة الـ unit square (وفي 3D حجم صورة الـ unit cube). لو المساحة دي صفر، يبقى المربع وقع والـ matrix singular.

لـ $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$:

$$\det A = 3 \cdot 2 - 1 \cdot 1 = 5$$

الـ unit square مساحته 1، وصورته parallelogram مساحته 5. يعني الـ transformation دي بتضرب كل المساحات في 5، مش مساحة المربع بس.

الرسم ده بيوريك الـ unit square والـ parallelogram اللي هو صورته ومساحته 5.

![](../Charts/chart-determinant-area.png)

للـ singular matrix اللي هي $\begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$، الـ determinant يساوي $1 \cdot 2 - 2 \cdot 1 = 0$، وفعلًا المربع بيقع وبيبقى line segment مساحته صفر. والـ zero matrix بتبعت المربع لنقطة، مساحة صفر، determinant صفر.

## الـ determinant السالب والـ orientation

بدّل العمودين بتوع $A$ هتاخد $\begin{pmatrix} 1 & 3 \\ 2 & 1 \end{pmatrix}$ والـ determinant بتاعها $1 \cdot 1 - 3 \cdot 2 = -5$. هو نفس الـ parallelogram، بس الـ edge vectors متاخدين بالترتيب العكسي. الإشارة بتسجل الـ orientation: هل الـ transformation قلبت الـ plane (زي المراية) ولا لأ. والقيمة $|\det A|$ هي عامل تكبير المساحة.

> ملحوظة: المحاضرة قالت إشارة الـ orientation بالعكس. لو خدنا الأعمدة بالترتيب، الـ determinant الموجب معناه إن الـ vector التاني counterclockwise من الأول (الـ orientation محفوظة)، والسالب معناه إنه clockwise (الـ orientation اتقلبت). في المثال اللي فوق، $(3,1)$ فعلًا clockwise من $(1,2)$، وعشان كده الـ determinant يساوي $-5$.

بالنسبة للـ singularity الإشارة مش فارقة خالص. المهم بس إن $\det A \ne 0$.
