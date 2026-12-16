# 01 - Course Introduction

الكورس التالت والأخير في الـ specialization: probability و statistics. Andrew Ng و Luis Serrano بيشرحوا ليه الموضوع مهم في الـ ML قبل أي formulas.

النقط الأساسية:

- outputs كتير في الـ ML هي في الحقيقة probabilities. الـ spam classifier مش بيقول "spam" وخلاص — هو بيقدّر $P(\text{spam} \mid \text{words})$. التفكير بالطريقة دي بيساعدك تقرر تعمل إيه بالـ output (spam folder ولا inbox؟) وإزاي تصلّح model مش شغال كويس.
- **Bayes theorem** هي الأداة لحساب "probability of A given B". مثالهم التشويقي: test إيجابي لمرض نادر غالباً معناه إنك لسه معندكش المرض. ده هيتحسب بالتفصيل في lectures 12-13.
- **Maximum likelihood estimation** هي طريقة تدريب models كتير: اختار الـ model اللي غالباً هو اللي طلّع الـ data بتاعتك. الـ squared error في linear regression مش اختيار عشوائي — جاي من افتراض إن الـ noise Gaussian. والـ L2 regularization جاي من افتراض Gaussian على الـ coefficients.
- **Hypothesis testing**: الدوا ده فعلاً بيفرق؟ تغيير الصفحة ده فعلاً زوّد المشاهدات؟ الكورس بيعرّف confidence و confidence interval و p-value بدقة، لأن المعاني الشعبية للكلمات دي غالباً غلط.

يعني الكورس مش حفظ distributions، هو طريقة تفكير: تصمّم algorithms، تفسّر outputs، وتعرف ليه الـ cost function شكلها كده.
