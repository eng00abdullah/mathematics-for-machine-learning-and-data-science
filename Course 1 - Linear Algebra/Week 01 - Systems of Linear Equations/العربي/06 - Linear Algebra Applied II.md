# 06 - Linear Algebra Applied II

نكمل مثال توربينة الرياح: features هي $x_1, \dots, x_n$ (wind speed و temperature و pressure و humidity وغيرهم)، و weights هي $w_1, \dots, w_n$، و bias هو $b$، والـ target هو $y$ (الـ power output). والـ superscript بيحدد الصف اللي الـ features دي منه.

ملحوظة مهمة: الـ $x$'s والـ $y$ بيتغيروا من صف لصف، لكن الـ weights والـ bias ثابتين في كل الصفوف. الـ model بيقول إن فيه مجموعة $w$'s و $b$ واحدة تحول أي صف features لتقدير كويس للـ $y$.

## الصورة المختصرة

الكتابة الطويلة بتبقى مزعجة. بـ vector للـ weights اسمه $\mathbf{w}$، و matrix للـ features اسمها $X$ (صف لكل record)، و bias اسمه $b$، و vector للـ targets اسمه $\mathbf{y}$، الـ system كله بيختصر لحاجة شبه معادلة الخط تاني:

$$X\mathbf{w} + b = \mathbf{y}$$

حالياً اعتبر الـ vector مجرد قائمة أرقام والـ matrix جدول أرقام. الـ linear algebra هي التعامل معاهم لعمل حسابات قوية. (المحاضرة بتعترف إن الكتابة هنا مش دقيقة تماماً — حسب تعريف الـ vectors ممكن تحتاج transpose. ده هيتظبط بعدين في الكورس.)

## الحل المضبوط مقابل الـ fitting

لو فيه $w$ و $b$ بيتوقعوا $y$ بالضبط في كل صف، ده كان هيبقى system يتحل analytically بورقة وقلم، بشرط عدد الـ records على الأقل قد عدد المجاهيل. لكن linear regression بيحلها empirically: بشكل تكراري وتقريبي، بيدور على أفضل حل linear.

## اختبر نفسك: مسألة الدرجات

المحاضرة بتطرح اختبار عشان تعرف هل تقدر تعدي الأسبوع. درجاتك في كورسات الـ specialization التلاتة مخفية، بس اتقالك:

- linear algebra + calculus − probability & statistics $= 6$
- linear algebra − calculus + ضعف probability & statistics $= 4$
- أربعة أضعاف linear algebra − ضعف calculus + probability & statistics $= 10$

بـ $a$ و $c$ و $p$ للدرجات التلاتة:

$$
\begin{cases}
a + c - p = 6 \\
a - c + 2p = 4 \\
4a - 2c + p = 10
\end{cases}
$$

نربطها بلغة الـ regression: الدرجات $a, c, p$ هي اللي بتلعب دور الـ weights (المجاهيل الثابتة في كل الجمل)، والأرقام اللي جنبهم هي الـ features، والأرقام اللي على اليمين هي الـ targets $y$.

الأسئلة اللي المفروض تجاوبها على آخر الأسبوع: هل الـ system ده singular ولا non-singular (المعادلات بتتعارض ولا فيه معلومة مكررة)؟ تقدر تحله؟ تقدر تكتبه كـ matrix و vector؟ تقدر تحسب الـ determinant؟

الحل، و `week01_code.py` بيتحقق منه: $a = 4$ و $c = 4$ و $p = 2$، والـ determinant بتاع coefficient matrix يساوي 8 — مش صفر، فالـ system non-singular وليه الحل الوحيد ده بس.

الأسبوع بيتبني خطوة خطوة: systems of sentences الأول، وبعدين equations، وبعدين حلها وخصائصها زي singularity والـ determinant.
