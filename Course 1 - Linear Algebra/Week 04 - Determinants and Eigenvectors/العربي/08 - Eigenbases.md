# Eigenbases

فيه bases أنفع من غيرها بكتير. وأحسن واحدة لأي transformation معينة هي الـ eigenbasis بتاعتها.

خد $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$. بالـ standard basis، $(1,0)$ بتروح لـ $(2,0)$ و $(0,1)$ بتروح لـ $(1,3)$: المربع بيبقى parallelogram مايل، صعب يتقرأ.

دلوقتي اختار basis تانية: $(1,0)$ و $(1,1)$. صورهم $(2,0)$ و $(3,3)$. لاحظ إن الـ parallelogram اللي في الصورة أضلاعه parallel لأضلاع الـ parallelogram الأصلي. الـ transformation مجرد stretch بمعامل 2 في الاتجاه الأفقي و stretch بمعامل 3 في الاتجاه القطري. مفيش دوران ولا shear.

الرسم ده بيوريك parallelogram الـ eigenbasis قبل وبعد الـ transformation، والأضلاع فضلت parallel.

![](../Charts/chart-eigenbasis.png)

دي هي الـ eigenbasis: basis الـ transformation عليها بتشتغل كـ stretches منفصلة في كل اتجاه من اتجاهات الـ basis. الـ basis vectors اسمهم eigenvectors، ومعاملات الـ stretch (2 و 3 هنا) اسمهم eigenvalues.

ليه ده مفيد: عشان تلاقي صورة نقطة زي $(3,2)$، اكتبها في الـ eigenbasis الأول: $(3,2) = 1 \cdot (1,0) + 2 \cdot (1,1)$. وبعدين اعمل stretch لكل حتة: $2 \cdot (1,0) + 6 \cdot (1,1) = (8,6)$، وهو نفس اللي بيطلع من الضرب في الـ matrix على طول. الـ transformation المعقدة بقت عمليتين stretch بسيطين.
