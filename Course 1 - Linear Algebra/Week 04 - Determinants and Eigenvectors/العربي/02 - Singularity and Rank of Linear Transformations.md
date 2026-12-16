# Singularity and Rank of Linear Transformations

الـ matrix هي linear transformation، فالـ transformation نفسها ممكن تكون singular أو non-singular. والحلو إنك تقدر تشوف ده بعينك: بص على الجزء اللي الـ transformation بتغطيه من الـ plane. الجزء المتغطي ده اسمه الـ image بتاع الـ transformation.

خد $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$. دي بتحوّل الـ unit square لـ parallelogram، والشبكة بعد التحويل بتغطي كل نقطة في الـ plane. ده بالظبط معنى non-singular: الـ image هو الـ plane كله.

دلوقتي خد الـ singular matrix اللي هي $S = \begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$:

- $S(0,0) = (0,0)$
- $S(1,0) = (1,2)$
- $S(0,1) = (1,2)$ تاني
- $S(1,1) = (2,4)$

المربع مش بيبقى parallelogram حقيقي، بيقع وبيبقى line segment. الـ plane كله بيروح على خط واحد، فأغلب الـ plane عمره ما بيتغطى. دي هي الـ singularity.

والأقسى من كده الـ zero matrix، اللي بتبعت كل vector لـ $(0,0)$. الـ image بتاعها نقطة بس.

الرسم ده بيوريك التلات حالات جنب بعض: الـ image يبقى plane أو line أو point.

![](../Charts/chart-singularity-rank.png)

## الـ rank هو بُعد الـ image

الـ rank ببساطة هو الـ dimension بتاع الـ image:

- $A$ اللي فوق: الـ image هو الـ plane، dimension يساوي 2، فالـ rank يساوي 2 (non-singular).
- $S$: الـ image خط، dimension يساوي 1، فالـ rank يساوي 1 (singular).
- الـ zero matrix: الـ image نقطة، dimension يساوي 0، فالـ rank يساوي 0.

يعني الـ rank مش مجرد عدّ جبري من الـ row reduction، هو بيقولك كام dimension نجا من الـ transformation. والـ square matrix تبقى non-singular بالظبط لما الـ rank بتاعها يساوي حجمها، يعني مفيش حاجة وقعت.
