# 17 - Probability in Machine Learning

Why spend a week on probability? Because a large part of ML *is* conditional probability estimation:

- Spam: $P(\text{spam} \mid \text{words, sender, attachments})$
- Sentiment: $P(\text{happy} \mid \text{words in the text})$
- Image recognition: $P(\text{cat} \mid \text{pixels})$ — a classifier outputting 0.9 for a cat photo and 0.1 for a car photo is estimating exactly this.
- Medical: $P(\text{healthy} \mid \text{symptoms, history, demographics})$

This is supervised learning phrased probabilistically: learn a model of $P(\text{label} \mid \text{features})$ from data. The Naive Bayes spam filter from last video is the simplest example — prior, evidence, posterior, with the four groups spam/ham x word/no-word.

The other direction also appears: **generative models** (part of unsupervised learning) try to make $P(\text{data})$ itself high — pixels that plausibly form a face, words that plausibly form sensible text. The lecture shows a StyleGAN face as an example: generated pixels with high probability under the model's idea of "face".

So the two questions of ML, probabilistically: discriminative — "given these features, how likely is each label?"; generative — "how likely is this data, and can I sample more like it?" Sampling is lecture 29, and maximum likelihood (training by maximizing data probability) comes later in the course.
