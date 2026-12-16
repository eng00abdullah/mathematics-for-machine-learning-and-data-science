# Week 4 Introduction

الأسبوع ده هنكمّل نبص على الـ matrices على إنها linear transformations، وبالصورة دي هنفهم الـ determinant والـ singularity والـ eigenvalues والـ eigenvectors. الهدف في الآخر هو الـ PCA (principal component analysis)، وهي طريقة dimensionality reduction مستخدمة كتير في الـ machine learning.

فكرة الـ PCA في صورة واحدة: لو نقاط البيانات بتاعتك في الـ plane تقريبًا واقعة على خط واحد، تقدر تعملها projection على الخط ده وتوصف كل نقطة برقم واحد بدل رقمين، وتخسر معلومة قليلة جدًا. ومع أعمدة بيانات كتير، نفس الفكرة بتقلل عدد الأعمدة وبتحافظ على أغلب المعلومة المفيدة.

الرسم ده بيوريك الفكرة على بيانات متناثرة: الـ PCA بيلاقي الاتجاه اللي فيه أكبر spread (وهو PC1)، والـ projection عليه بيحافظ على أغلب المعلومة.

![](../Charts/chart-pca-principal-axes.png)

خطة الأسبوع:

- الدرس الأول: نوصف الـ linear transformation. هل هي singular ولا لأ؟ والـ determinant معناه إيه هندسيًا (المساحات بتكبر أو تصغر قد إيه)؟ وبيحصل إيه للـ determinant لما نضرب matrices أو ناخد inverse؟
- الدرس الثاني: basis و span الأول، وبعدين eigenvalues و eigenvectors. الـ eigenvector هو اتجاه خاص الضرب في الـ matrix عليه هو نفسه الضرب في ثابت، يعني الـ transformation مجرد stretch في الاتجاه ده.
- وفي الآخر PCA، اللي بيجمع الـ projections والـ covariance matrix والـ eigenvectors عشان يلاقي أفضل وصف للبيانات بأبعاد أقل.
