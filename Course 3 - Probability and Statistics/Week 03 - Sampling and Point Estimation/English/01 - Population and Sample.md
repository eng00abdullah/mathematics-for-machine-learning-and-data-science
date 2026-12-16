# 01 - Population and Sample

Second half of the course is statistics. The two words everything rests on: **population** and **sample**.

- **Population**: the whole group you want to study. Size denoted $N$.
- **Sample**: the smaller subset you actually observe or measure. Size denoted $n$.

Example from the lecture: the island of Statistopia has 10,000 people and you want their average height. Asking all 10,000 is not realistic, so you ask, say, 100 of them and estimate from those. The 10,000 are the population ($N = 10000$), the 100 are the sample ($n = 100$). You want $n$ small enough to manage but large enough to mean something.

## How you pick the sample matters

Shrink the island to 10 people and take 4. Two ways:

1. Pick 4 people at random — good.
2. Line everyone up shortest to tallest and take the first 4 — bad, your average will come out too small because you only took short people.

Two rules for a usable sample:

- **Independent**: each draw must not depend on the others. If you take one sample of 4 and then a second sample of 4 *without allowing repeats*, the second sample depends on the first — whoever was picked first is excluded. Start fresh each time; repeats across samples are allowed and important.
- **Identically distributed**: same selection rule every time. Do not sample one group from the tall part of town and another from the short part.

Together: **i.i.d.** (independent and identically distributed). This phrase will follow us all week.

Here is what random vs biased sampling does to the picture (simulated heights, dashed line is the true population mean):

![](../Charts/chart-population-vs-sample.png)

## Quick check from the lecture

Avocado toast trend, you study avocado prices in the US by recording sales at 4 randomly chosen stores.

- Population: all avocados sold in the US.
- Sample: the avocados sold at your 4 stores.

## Why ML cares

Every dataset you will ever train on is a sample, never the population — even a huge one. Classifying cat images: the population is all possible cat / not-cat images, your dataset is just a sample of it.

So the dataset must be **representative**: its distribution should match the population's. If all your cat photos show cats on grass, the model may learn "grass = cat", call a cow on grass a cat, and miss a cat on a couch. Variety in both classes is what fixes this.

> [!note] Notation slip in the transcript
> The recap at the end says "N is used to denote population sign" — that is a transcription slip for population **size**. $N$ = population size, $n$ = sample size.
