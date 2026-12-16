# Cheat Sheet - Week 01: Systems of Linear Equations

## الفكرة الأساسية

System of linear equations مجموعة جمل. كمية المعلومات اللي شايلينها بتقرر كل حاجة:

| النوع | المعنى | الحلول (square system) | صورة الخطوط |
|---|---|---|---|
| Complete / **non-singular** | عدد المعلومات قد عدد المعادلات | واحد بالضبط | الخطوط بتتقاطع في نقطة واحدة |
| Redundant / **singular** | معادلة بتكرر معلومة موجودة أصلاً | لا نهائية | نفس الخط مرتين (coincident) |
| Contradictory / **singular** | المعادلات بتتخانق مع بعض | مفيش | خطوط parallel، عمرها ما بتتقابل |

## المعادلة الـ linear

$$c_1 x_1 + c_2 x_2 + \dots + c_n x_n = d$$

المتغيرات تتضرب في scalars بس، والحدود بتتجمع أو بتتطرح، وحد ثابت واحد مسموح. مربعات، trig، قوى للمتغيرات، ضرب متغيرات في بعض ($ab$)، قسمة على متغيرات، لوغاريتمات ← non-linear.

## الهندسة

- متغيرين ← خط. صورة slope/intercept: اكتبها $b = ma + k$.
- ثلاث متغيرات ← plane. الثابت $= 0$ ← الـ plane بيعدي من الـ origin.
- الحلول = النقط الواقعة على كل الخطوط/الـ planes في نفس الوقت.

## اختبار الـ singularity (الثوابت مش مهمة)

صفر الثوابت عشان تصنف: كل خط/plane بعدين بيعدي من الـ origin، والأنظمة الـ singular بتنهار لخطوط/planes منطبقة. بس خلي بالك: الثوابت لسه بتقرر انت في أنهي حالة singular (حلول لا نهائية ولا مفيش حل) وإيه الحل الفعلي.

## Matrix الـ system

الـ coefficients بس، الـ rows معادلات، والـ columns متغيرات:

$$a + b = 10,\ a + 2b = 12 \quad\longrightarrow\quad \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$$

## Linear dependence

الـ rows **linearly dependent** لو row عبارة عن linear combination للباقيين (نسخ مضروبة في أرقام ومتجمعة) — المضاعفات أبسط حالة بس؛ خلي بالك من المجاميع والمتوسطات كمان.

$$\text{dependent rows} \iff \text{singular} \qquad \text{independent rows} \iff \text{non-singular}$$

نفس الكلام للـ columns. في NumPy: dependent لو `np.linalg.matrix_rank(A)` أقل من عدد الـ rows.

## Determinant

$2 \times 2$:

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

(حاصل ضرب main diagonal ناقص حاصل ضرب anti-diagonal؛ خلي بالك من الإشارات.)

$3 \times 3$ (قاعدة Sarrus — بتشتغل لـ $3 \times 3$ **بس**): اجمع حواصل ضرب الـ diagonals التلاتة النازلة يمين (بتلف حوالين الـ matrix)، واطرح التلاتة النازلة شمال.

Triangular matrix: الـ determinant = حاصل ضرب عناصر القطر.

$$\det = 0 \iff \text{singular} \qquad \det \ne 0 \iff \text{non-singular}$$

$|\det|$ كمان هو المساحة (2D) / الحجم (3D) اللي الـ rows بيشدوه؛ singular يعني المساحة دي بتنهار لصفر.

## صلة الـ regression

$y = w_1 x_1 + \dots + w_n x_n + b$ لكل صف بيانات؛ الـ $x$'s والـ $y$ معروفين، والـ weights والـ bias مجاهيل ثابتة عبر الصفوف. في صورة matrix: $X\mathbf{w} + b = \mathbf{y}$.

## NumPy

```python
import numpy as np

A = np.array([[1, 1], [1, 2]], dtype=float)
y = np.array([10, 12], dtype=float)

np.linalg.solve(A, y)        # array([8., 2.]) - unique solution
np.linalg.det(A)             # 1.0 - non-zero, non-singular
np.linalg.matrix_rank(A)     # 2 - full rank, independent rows
# np.linalg.solve on a singular matrix raises LinAlgError: Singular matrix
```

## أرقام تفتكرها من المحاضرات

- $a + b = 10$ و $a + 2b = 12$ ← $a = 8$ و $b = 2$، det $= 1$.
- System الفاكهة $3 \times 3$ ← $(a, b, c) = (3, 5, 2)$، det $= 1$.
- System الدرجات ← $(a, c, p) = (4, 4, 2)$، det $= 8$.
- $\det\begin{pmatrix} 5 & 1 \\ -1 & 3 \end{pmatrix} = 16$؛ $\det\begin{pmatrix} 2 & -1 \\ -6 & 3 \end{pmatrix} = 0$.
