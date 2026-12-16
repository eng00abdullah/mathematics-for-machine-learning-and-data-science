# الـ Row echelon form

تقدر توصل للـ row echelon form بالـ row operations بس، من غير ما تعدي على نظام المعادلات. وبما إن الـ row operations بتحافظ على الـ singularity (والـ rank)، الشكل المختزل بيقولك الحقيقة عن المصفوفة الأصلية.

## مثال non-singular

ابدأ بـ $\begin{bmatrix} 5 & 1 \\ 4 & -3 \end{bmatrix}$. الهدف صفر في الركن الشمال اللي تحت.

اقسم كل صف على أول عنصر غير صفر فيه من الشمال:

$$\begin{bmatrix} 1 & 0.2 \\ 1 & -0.75 \end{bmatrix}$$

اطرح الصف الأول من التاني:

$$\begin{bmatrix} 1 & 0.2 \\ 0 & -0.95 \end{bmatrix}$$

اقسم الصف التاني على $-0.95$ عشان العنصر اللي تحت على اليمين يبقى 1:

$$\begin{bmatrix} 1 & 0.2 \\ 0 & 1 \end{bmatrix}$$

ده الـ row echelon form: واحدات على القطر وصفر تحتها.

## مثال singular

ابدأ بـ $\begin{bmatrix} 5 & 1 \\ 10 & 2 \end{bmatrix}$. اقسم كل صف على أول عنصر فيه:

$$\begin{bmatrix} 1 & 0.2 \\ 1 & 0.2 \end{bmatrix}$$

اطرح الصف الأول من التاني:

$$\begin{bmatrix} 1 & 0.2 \\ 0 & 0 \end{bmatrix}$$

دلوقتي الصف التاني كله أصفار، فمفيش حاجة تقسم عليها — وده عادي. ده أصلًا الـ row echelon form. الصف الصفري هو علامة الـ singularity.

## المصفوفة الصفرية

في $\begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$ مفيش حاجة تتعمل؛ هي الـ row echelon form بتاعة نفسها.

## الـ rank من الـ row echelon form

بص على الواحدات اللي على القطر: المصفوفة الأولى فيها واحدين و rank 2، التانية فيها واحد واحد و rank 1، والمصفوفة الصفرية فيها صفر واحدات و rank 0. دي هي العلاقة:

$$\text{rank} = \text{عدد الواحدات على قطر الـ row echelon form}.$$

والمصفوفة (المربعة) non-singular لو وفقط لو الـ row echelon form بتاعها فيه واحدات بس على القطر ومفيش أصفار — يعني full rank تاني.
