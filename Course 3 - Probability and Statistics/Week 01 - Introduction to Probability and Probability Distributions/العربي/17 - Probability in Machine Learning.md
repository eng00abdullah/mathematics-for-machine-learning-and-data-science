# 17 - Probability in Machine Learning

ليه أسبوع كامل في probability؟ لأن جزء كبير من الـ ML *هو* تقدير conditional probability:

- Spam: $P(\text{spam} \mid \text{words, sender, attachments})$
- Sentiment: $P(\text{happy} \mid \text{words in the text})$
- Image recognition: $P(\text{cat} \mid \text{pixels})$ — classifier بيطلع 0.9 لصورة قطة و 0.1 لصورة عربية بيقدّر ده بالظبط.
- طبي: $P(\text{healthy} \mid \text{symptoms, history, demographics})$

ده supervised learning بصياغة احتمالية: اتعلم model لـ $P(\text{label} \mid \text{features})$ من data. الـ Naive Bayes spam filter من الفيديو اللي فات أبسط مثال — prior و evidence و posterior، بالمجموعات الأربعة spam/ham × كلمة/من غير كلمة.

الاتجاه التاني موجود برضه: **generative models** (جزء من unsupervised learning) بتحاول تخلي $P(\text{data})$ نفسه عالي — pixels غالباً بتكوّن وش، كلمات غالباً بتكوّن نص مفهوم. المحاضرة بتعرض وش StyleGAN كمثال: pixels متولدة باحتمال عالي تحت فكرة الـ model عن "وش".

يعني سؤالي الـ ML احتمالياً: discriminative — "بالـ features دي، كل label احتماله إيه؟"؛ generative — "الـ data دي احتمالها إيه، وأقدر أولّد زيها؟" الـ sampling في lecture 29، والـ maximum likelihood (التدريب بتعظيم احتمال الـ data) جاي بعدين في الكورس.
