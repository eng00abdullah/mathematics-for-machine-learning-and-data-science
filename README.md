<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f62fe,50:8a3ffc,100:d02670&height=220&section=header&text=Mathematics%20for%20Machine%20Learning&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Linear%20Algebra%20%C2%B7%20Calculus%20%C2%B7%20Probability%20and%20Statistics&descAlignY=58&descSize=18" width="100%"/>

<a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=8A3FFC&center=true&vCenter=true&width=780&lines=219+lectures.+The+math+under+the+models.;Every+note+in+English+and+Arabic.;Eigenvectors+to+Bayes%2C+derived+by+hand.;Code+that+reproduces+the+board+numbers." alt="Typing SVG" /></a>

![Courses](https://img.shields.io/badge/courses-3%2F3-0f62fe?style=for-the-badge&logo=coursera&logoColor=white)
![Lectures](https://img.shields.io/badge/lectures-219-8a3ffc?style=for-the-badge)
![Charts](https://img.shields.io/badge/charts-130-d02670?style=for-the-badge)
![Languages](https://img.shields.io/badge/notes-EN%20%2B%20AR-009d9a?style=for-the-badge)
![License](https://img.shields.io/badge/license-CC%20BY%204.0-24a148?style=for-the-badge)

[![Verify code](https://github.com/eng00abdullah/mathematics-for-machine-learning-and-data-science/actions/workflows/verify-code.yml/badge.svg)](https://github.com/eng00abdullah/mathematics-for-machine-learning-and-data-science/actions/workflows/verify-code.yml)

**If these notes save you an evening of confusion, drop a star — it genuinely helps other learners find them.**

[Why this repo is different](#why-this-repo-is-different) · [At a glance](#at-a-glance) · [The journey](#the-journey) · [Full index](#full-index) · [Running the code](#running-the-code) · [More of my notes](#more-of-my-notes) · [Author](#author)

</div>

---

## Why this repo is different

Everyone tells you to "learn the math behind ML" and then hands you a 900-page textbook. Luis Serrano's Mathematics for Machine Learning and Data Science specialization is the friendlier path — and this repo is that whole path, written down properly: one note per lecture, in two languages, with the math checked in code instead of just copied onto the page.

| What you get | How it works here |
|---|---|
| **Bilingual, lecture by lecture** | Every one of the 219 lectures has an English note and an Arabic note with the same content, English technical terms kept visible — 438 lecture notes in total |
| **Charts drawn by code** | 130 charts generated with matplotlib and embedded inline, right after the paragraph that explains them. Each week ships its `make_charts.py`, so every figure can be regenerated |
| **Derivations done by hand, then verified** | Gaussian elimination written from scratch, PCA built manually from the covariance matrix and checked against scikit-learn, backpropagation gradients checked against finite differences — see [Proof, not promises](#proof-not-promises) |
| **Code that has to keep running** | 11 verified `weekXX_code.py` files, and a [GitHub Actions workflow](https://github.com/eng00abdullah/mathematics-for-machine-learning-and-data-science/actions/workflows/verify-code.yml) that runs every one of them on each push and pull request |
| **Built for self-testing** | A cheat sheet and 14 practice questions with folded answers for every week, in both languages — 154 questions to check yourself against |

## At a glance

<div align="center">

| **219** | **3** | **11** | **130** | **11** |
|:---:|:---:|:---:|:---:|:---:|
| Lectures | Courses | Weeks | Charts | Verified code files |

438 lecture notes (219 in English, 219 in Arabic) · a cheat sheet and 14 practice questions per week · 11 chart scripts

</div>

## Who this is for

| You are... | Start here |
|---|---|
| Taking the specialization now | Read each lecture note right after the video |
| Studying in Arabic | The `العربي/` folder in every week, English terms kept visible |
| Weak on the math behind ML | Course 1 for vectors and PCA, Course 2 for gradients, Course 3 for Bayes and p-values |
| Preparing for an interview | Week cheat sheets + practice questions, answers folded |

## The journey

```mermaid
flowchart LR
    A["Course 1<br/>Linear Algebra<br/>Systems · Vectors · Eigen · PCA"] --> B["Course 2<br/>Calculus<br/>Derivatives · Gradients · Newton"]
    B --> C["Course 3<br/>Probability and Statistics<br/>Bayes · MLE · Hypothesis tests"]
    style A fill:#0f62fe,color:#fff,stroke:none
    style B fill:#8a3ffc,color:#fff,stroke:none
    style C fill:#d02670,color:#fff,stroke:none
```

| # | Course | Weeks | Lectures | Status |
|---|--------|-------|----------|--------|
| 1 | Linear Algebra for Machine Learning and Data Science | 4 | 60 | Complete |
| 2 | Calculus for Machine Learning and Data Science | 3 | 60 | Complete |
| 3 | Probability and Statistics for Machine Learning and Data Science | 4 | 99 | Complete |

## Proof, not promises

The code in this repo doesn't just run — it **reproduces the exact numbers from the lectures**:

| Lecture moment | What the code prints |
|---|---|
| Gaussian elimination, written by hand | Solves the course system to `[3, 2]`, matching `np.linalg.solve` |
| PCA from the covariance matrix | Manual projection matches sklearn, explained ratio `0.9241 / 0.0759` |
| Gradient descent on the sauna problem | One step `(0.5, 0.6) -> (0.5057, 0.6047)` — identical to the lecture |
| Backpropagation on a 2-2-1 XOR network | Manual gradients match finite differences, loss `0.865 -> 0.00401` |
| The birthday problem | `P = 0.507` at 23 people, `0.970` at 50 — simulation agrees |
| MAP estimation | Lands exactly on ridge regression, verified numerically |

## How each week is organized

```
Week 01 - Systems of Linear Equations/
├── English/     one note per lecture + cheat sheet + practice questions
├── العربي/       the same notes in Arabic, English terms kept visible
├── Charts/      figures embedded inline, right where they're explained
├── week01_code.py    verified code reproducing the lectures' results
└── make_charts.py    regenerates every chart in the week
```

1. **Read** the lecture note — English or Arabic, same content.
2. **Test** yourself with the practice questions before unfolding the answers.
3. **Run** the week's code and watch the lecture's numbers come out of your own machine.
4. **Revise** from the cheat sheet the night before an exam or an interview.

Clone it into an Obsidian vault and every link and chart renders as-is.

---

## Full index

<details>
<summary><b>Course 1 - Linear Algebra</b> — 60 lectures</summary>

### Week 01 - Systems of Linear Equations — 14 lectures

- [01 - Specialization Introduction](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/01%20-%20Specialization%20Introduction.md)
- [02 - Course Introduction](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/02%20-%20Course%20Introduction.md)
- [03 - What to Expect and How to Succeed](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/03%20-%20What%20to%20Expect%20and%20How%20to%20Succeed.md)
- [04 - A Note on Programming Experience](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/04%20-%20A%20Note%20on%20Programming%20Experience.md)
- [05 - Linear Algebra Applied I](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/05%20-%20Linear%20Algebra%20Applied%20I.md)
- [06 - Linear Algebra Applied II](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/06%20-%20Linear%20Algebra%20Applied%20II.md)
- [07 - System of Sentences](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/07%20-%20System%20of%20Sentences.md)
- [08 - System of Equations](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/08%20-%20System%20of%20Equations.md)
- [09 - System of Equations as Lines and Planes](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/09%20-%20System%20of%20Equations%20as%20Lines%20and%20Planes.md)
- [10 - A Geometric Notion of Singularity](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/10%20-%20A%20Geometric%20Notion%20of%20Singularity.md)
- [11 - Singular vs Non-Singular Matrices](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/11%20-%20Singular%20vs%20Non-Singular%20Matrices.md)
- [12 - Linear Dependence and Independence](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/12%20-%20Linear%20Dependence%20and%20Independence.md)
- [13 - The Determinant](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/13%20-%20The%20Determinant.md)
- [14 - Conclusion](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/14%20-%20Conclusion.md)
- **[Cheat Sheet - Week 01](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/Cheat%20Sheet%20-%20Week%2001.md)**
- **[Practice Questions - Week 01](Course%201%20-%20Linear%20Algebra/Week%2001%20-%20Systems%20of%20Linear%20Equations/English/Practice%20Questions%20-%20Week%2001.md)**

### Week 02 - Solving Systems of Linear Equations — 12 lectures

- [01 - Solving non-singular system of linear equations](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/01%20-%20Solving%20non-singular%20system%20of%20linear%20equations.md)
- [02 - Solving singular system of linear equations](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/02%20-%20Solving%20singular%20system%20of%20linear%20equations.md)
- [03 - Solving system of equations with more variables](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/03%20-%20Solving%20system%20of%20equations%20with%20more%20variables.md)
- [04 - Matrix row-reduction](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/04%20-%20Matrix%20row-reduction.md)
- [05 - Row operations that preserve singularity](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/05%20-%20Row%20operations%20that%20preserve%20singularity.md)
- [06 - The rank of a matrix](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/06%20-%20The%20rank%20of%20a%20matrix.md)
- [07 - The rank of a matrix in general](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/07%20-%20The%20rank%20of%20a%20matrix%20in%20general.md)
- [08 - Row echelon form](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/08%20-%20Row%20echelon%20form.md)
- [09 - Row echelon form in general](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/09%20-%20Row%20echelon%20form%20in%20general.md)
- [10 - Reduced row echelon form](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/10%20-%20Reduced%20row%20echelon%20form.md)
- [11 - The Gaussian Elimination Algorithm](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/11%20-%20The%20Gaussian%20Elimination%20Algorithm.md)
- [12 - Conclusion](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/12%20-%20Conclusion.md)
- **[Cheat Sheet - Week 02](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/Cheat%20Sheet%20-%20Week%2002.md)**
- **[Practice Questions - Week 02](Course%201%20-%20Linear%20Algebra/Week%2002%20-%20Solving%20Systems%20of%20Linear%20Equations/English/Practice%20Questions%20-%20Week%2002.md)**

### Week 03 - Vectors and Linear Transformations — 14 lectures

- [01 - Machine Learning Motivation](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/01%20-%20Machine%20Learning%20Motivation.md)
- [02 - Vectors and their properties](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/02%20-%20Vectors%20and%20their%20properties.md)
- [03 - Vector operations](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/03%20-%20Vector%20operations.md)
- [04 - The dot product](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/04%20-%20The%20dot%20product.md)
- [05 - Geometric Dot Product](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/05%20-%20Geometric%20Dot%20Product.md)
- [06 - Multiplying a matrix by a vector](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/06%20-%20Multiplying%20a%20matrix%20by%20a%20vector.md)
- [07 - Matrices as linear transformations](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/07%20-%20Matrices%20as%20linear%20transformations.md)
- [08 - Linear transformations as matrices](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/08%20-%20Linear%20transformations%20as%20matrices.md)
- [09 - Matrix multiplication](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/09%20-%20Matrix%20multiplication.md)
- [10 - The identity matrix](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/10%20-%20The%20identity%20matrix.md)
- [11 - Matrix inverse](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/11%20-%20Matrix%20inverse.md)
- [12 - Which matrices have an inverse?](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/12%20-%20Which%20matrices%20have%20an%20inverse%3F.md)
- [13 - Neural networks and matrices](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/13%20-%20Neural%20networks%20and%20matrices.md)
- [14 - Conclusion](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/14%20-%20Conclusion.md)
- **[Cheat Sheet - Week 03](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/Cheat%20Sheet%20-%20Week%2003.md)**
- **[Practice Questions - Week 03](Course%201%20-%20Linear%20Algebra/Week%2003%20-%20Vectors%20and%20Linear%20Transformations/English/Practice%20Questions%20-%20Week%2003.md)**

### Week 04 - Determinants and Eigenvectors — 20 lectures

- [01 - Week 4 Introduction](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/01%20-%20Week%204%20Introduction.md)
- [02 - Singularity and Rank of Linear Transformations](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/02%20-%20Singularity%20and%20Rank%20of%20Linear%20Transformations.md)
- [03 - Determinant as an Area](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/03%20-%20Determinant%20as%20an%20Area.md)
- [04 - Determinant of a Product](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/04%20-%20Determinant%20of%20a%20Product.md)
- [05 - Determinants of Inverses](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/05%20-%20Determinants%20of%20Inverses.md)
- [06 - Bases in Linear Algebra](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/06%20-%20Bases%20in%20Linear%20Algebra.md)
- [07 - Span in Linear Algebra](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/07%20-%20Span%20in%20Linear%20Algebra.md)
- [08 - Eigenbases](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/08%20-%20Eigenbases.md)
- [09 - Eigenvalues and Eigenvectors](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/09%20-%20Eigenvalues%20and%20Eigenvectors.md)
- [10 - Calculating Eigenvalues and Eigenvectors](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/10%20-%20Calculating%20Eigenvalues%20and%20Eigenvectors.md)
- [11 - On the Number of Eigenvectors](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/11%20-%20On%20the%20Number%20of%20Eigenvectors.md)
- [12 - Dimensionality Reduction and Projection](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/12%20-%20Dimensionality%20Reduction%20and%20Projection.md)
- [13 - Motivating PCA](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/13%20-%20Motivating%20PCA.md)
- [14 - Variance and Covariance](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/14%20-%20Variance%20and%20Covariance.md)
- [15 - Covariance Matrix](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/15%20-%20Covariance%20Matrix.md)
- [16 - PCA - Overview](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/16%20-%20PCA%20-%20Overview.md)
- [17 - PCA - Why It Works](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/17%20-%20PCA%20-%20Why%20It%20Works.md)
- [18 - PCA - Mathematical Formulation](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/18%20-%20PCA%20-%20Mathematical%20Formulation.md)
- [19 - Discrete Dynamical Systems](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/19%20-%20Discrete%20Dynamical%20Systems.md)
- [20 - Conclusion](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/20%20-%20Conclusion.md)
- **[Cheat Sheet - Week 04](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/Cheat%20Sheet%20-%20Week%2004.md)**
- **[Practice Questions - Week 04](Course%201%20-%20Linear%20Algebra/Week%2004%20-%20Determinants%20and%20Eigenvectors/English/Practice%20Questions%20-%20Week%2004.md)**

</details>

<details>
<summary><b>Course 2 - Calculus</b> — 60 lectures</summary>

### Week 01 - Derivatives and Optimization — 28 lectures

- [01 - Course Introduction](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/01%20-%20Course%20Introduction.md)
- [02 - A note on programming experience](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/02%20-%20A%20note%20on%20programming%20experience.md)
- [03 - Machine Learning Motivation](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/03%20-%20Machine%20Learning%20Motivation.md)
- [04 - Motivation to Derivatives - Part I](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/04%20-%20Motivation%20to%20Derivatives%20-%20Part%20I.md)
- [05 - Derivatives and Tangents](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/05%20-%20Derivatives%20and%20Tangents.md)
- [06 - Slopes, maxima and minima](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/06%20-%20Slopes%2C%20maxima%20and%20minima.md)
- [07 - Derivatives and their notation](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/07%20-%20Derivatives%20and%20their%20notation.md)
- [08 - Some common derivatives - Lines](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/08%20-%20Some%20common%20derivatives%20-%20Lines.md)
- [09 - Some common Derivatives - Quadratics](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/09%20-%20Some%20common%20Derivatives%20-%20Quadratics.md)
- [10 - Some common derivatives - Higher degree polynomials](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/10%20-%20Some%20common%20derivatives%20-%20Higher%20degree%20polynomials.md)
- [11 - Some common derivatives - Other power functions](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/11%20-%20Some%20common%20derivatives%20-%20Other%20power%20functions.md)
- [12 - The inverse function and its derivative](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/12%20-%20The%20inverse%20function%20and%20its%20derivative.md)
- [13 - Derivative of trigonometric functions](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/13%20-%20Derivative%20of%20trigonometric%20functions.md)
- [14 - Meaning of the Exponential (e)](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/14%20-%20Meaning%20of%20the%20Exponential%20%28e%29.md)
- [15 - The derivative of e^x](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/15%20-%20The%20derivative%20of%20e%5Ex.md)
- [16 - The derivative of log(x)](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/16%20-%20The%20derivative%20of%20log%28x%29.md)
- [17 - Existence of the derivative](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/17%20-%20Existence%20of%20the%20derivative.md)
- [18 - Properties of the derivative - Multiplication by scalars](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/18%20-%20Properties%20of%20the%20derivative%20-%20Multiplication%20by%20scalars.md)
- [19 - Properties of the derivative - The sum rule](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/19%20-%20Properties%20of%20the%20derivative%20-%20The%20sum%20rule.md)
- [20 - Properties of the derivative - The product rule](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/20%20-%20Properties%20of%20the%20derivative%20-%20The%20product%20rule.md)
- [21 - Properties of the derivative - The chain rule](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/21%20-%20Properties%20of%20the%20derivative%20-%20The%20chain%20rule.md)
- [22 - Introduction to optimization](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/22%20-%20Introduction%20to%20optimization.md)
- [23 - Optimization of squared loss - The one powerline problem](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/23%20-%20Optimization%20of%20squared%20loss%20-%20The%20one%20powerline%20problem.md)
- [24 - Optimization of squared loss - The two powerline problem](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/24%20-%20Optimization%20of%20squared%20loss%20-%20The%20two%20powerline%20problem.md)
- [25 - Optimization of squared loss - The three powerline problem](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/25%20-%20Optimization%20of%20squared%20loss%20-%20The%20three%20powerline%20problem.md)
- [26 - Optimization of log-loss - Part 1](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/26%20-%20Optimization%20of%20log-loss%20-%20Part%201.md)
- [27 - Optimization of log-loss - Part 2](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/27%20-%20Optimization%20of%20log-loss%20-%20Part%202.md)
- [28 - Week 1 - Conclusion](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/28%20-%20Week%201%20-%20Conclusion.md)
- **[Cheat Sheet - Week 01](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/Cheat%20Sheet%20-%20Week%2001.md)**
- **[Practice Questions - Week 01](Course%202%20-%20Calculus/Week%2001%20-%20Derivatives%20and%20Optimization/English/Practice%20Questions%20-%20Week%2001.md)**

### Week 02 - Gradients and Gradient Descent — 15 lectures

- [01 - Introduction to Tangent planes](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/01%20-%20Introduction%20to%20Tangent%20planes.md)
- [02 - Partial derivatives - Part 1](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/02%20-%20Partial%20derivatives%20-%20Part%201.md)
- [03 - Partial derivatives - Part 2](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/03%20-%20Partial%20derivatives%20-%20Part%202.md)
- [04 - Gradients](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/04%20-%20Gradients.md)
- [05 - Gradients and maxima-minima](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/05%20-%20Gradients%20and%20maxima-minima.md)
- [06 - Optimization with gradients - An example](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/06%20-%20Optimization%20with%20gradients%20-%20An%20example.md)
- [07 - Optimization using gradients - Analytical method](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/07%20-%20Optimization%20using%20gradients%20-%20Analytical%20method.md)
- [08 - Optimization using Gradient Descent in one variable - Part 1](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/08%20-%20Optimization%20using%20Gradient%20Descent%20in%20one%20variable%20-%20Part%201.md)
- [09 - Optimization using Gradient Descent in one variable - Part 2](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/09%20-%20Optimization%20using%20Gradient%20Descent%20in%20one%20variable%20-%20Part%202.md)
- [10 - Optimization using Gradient Descent in one variable - Part 3](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/10%20-%20Optimization%20using%20Gradient%20Descent%20in%20one%20variable%20-%20Part%203.md)
- [11 - Optimization using Gradient Descent in two variables - Part 1](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/11%20-%20Optimization%20using%20Gradient%20Descent%20in%20two%20variables%20-%20Part%201.md)
- [12 - Optimization using Gradient Descent in two variables - Part 2](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/12%20-%20Optimization%20using%20Gradient%20Descent%20in%20two%20variables%20-%20Part%202.md)
- [13 - Optimization using Gradient Descent - Least squares](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/13%20-%20Optimization%20using%20Gradient%20Descent%20-%20Least%20squares.md)
- [14 - Optimization using Gradient Descent - Least squares with multiple observations](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/14%20-%20Optimization%20using%20Gradient%20Descent%20-%20Least%20squares%20with%20multiple%20observations.md)
- [15 - Week 2 - Conclusion](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/15%20-%20Week%202%20-%20Conclusion.md)
- **[Cheat Sheet - Week 02](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/Cheat%20Sheet%20-%20Week%2002.md)**
- **[Practice Questions - Week 02](Course%202%20-%20Calculus/Week%2002%20-%20Gradients%20and%20Gradient%20Descent/English/Practice%20Questions%20-%20Week%2002.md)**

### Week 03 - Optimization in Neural Networks and Newton's Method — 17 lectures

- [01 - Regression with a perceptron](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/01%20-%20Regression%20with%20a%20perceptron.md)
- [02 - Regression with a perceptron - Loss function](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/02%20-%20Regression%20with%20a%20perceptron%20-%20Loss%20function.md)
- [03 - Regression with a perceptron - Gradient Descent](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/03%20-%20Regression%20with%20a%20perceptron%20-%20Gradient%20Descent.md)
- [04 - Classification with Perceptron](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/04%20-%20Classification%20with%20Perceptron.md)
- [05 - Classification with Perceptron - The sigmoid function](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/05%20-%20Classification%20with%20Perceptron%20-%20The%20sigmoid%20function.md)
- [06 - Classification with Perceptron - Gradient Descent](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/06%20-%20Classification%20with%20Perceptron%20-%20Gradient%20Descent.md)
- [07 - Classification with Perceptron - Calculating the derivatives](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/07%20-%20Classification%20with%20Perceptron%20-%20Calculating%20the%20derivatives.md)
- [08 - Classification with a Neural Network](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/08%20-%20Classification%20with%20a%20Neural%20Network.md)
- [09 - Classification with a Neural Network - Minimizing log-loss](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/09%20-%20Classification%20with%20a%20Neural%20Network%20-%20Minimizing%20log-loss.md)
- [10 - Gradient Descent and Backpropagation](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/10%20-%20Gradient%20Descent%20and%20Backpropagation.md)
- [11 - Newton's Method](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/11%20-%20Newton%27s%20Method.md)
- [12 - Newton's Method - An example](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/12%20-%20Newton%27s%20Method%20-%20An%20example.md)
- [13 - The second derivative](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/13%20-%20The%20second%20derivative.md)
- [14 - The Hessian](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/14%20-%20The%20Hessian.md)
- [15 - Hessians and concavity](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/15%20-%20Hessians%20and%20concavity.md)
- [16 - Newton's Method for two variables](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/16%20-%20Newton%27s%20Method%20for%20two%20variables.md)
- [17 - Week 3 - Conclusion](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/17%20-%20Week%203%20-%20Conclusion.md)
- **[Cheat Sheet - Week 03](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/Cheat%20Sheet%20-%20Week%2003.md)**
- **[Practice Questions - Week 03](Course%202%20-%20Calculus/Week%2003%20-%20Optimization%20in%20Neural%20Networks%20and%20Newton%27s%20Method/English/Practice%20Questions%20-%20Week%2003.md)**

</details>

<details>
<summary><b>Course 3 - Probability and Statistics</b> — 99 lectures</summary>

### Week 01 - Introduction to Probability and Probability Distributions — 30 lectures

- [01 - Course Introduction](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/01%20-%20Course%20Introduction.md)
- [02 - A note on programming experience](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/02%20-%20A%20note%20on%20programming%20experience.md)
- [03 - What is Probability](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/03%20-%20What%20is%20Probability.md)
- [04 - What is Probability - Dice Example](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/04%20-%20What%20is%20Probability%20-%20Dice%20Example.md)
- [05 - Complement of Probability](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/05%20-%20Complement%20of%20Probability.md)
- [06 - Sum of Probabilities (Disjoint Events)](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/06%20-%20Sum%20of%20Probabilities%20%28Disjoint%20Events%29.md)
- [07 - Sum of Probabilities (Joint Events)](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/07%20-%20Sum%20of%20Probabilities%20%28Joint%20Events%29.md)
- [08 - Independence](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/08%20-%20Independence.md)
- [09 - Birthday problem](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/09%20-%20Birthday%20problem.md)
- [10 - Conditional Probability - Part 1](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/10%20-%20Conditional%20Probability%20-%20Part%201.md)
- [11 - Conditional Probability - Part 2](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/11%20-%20Conditional%20Probability%20-%20Part%202.md)
- [12 - Bayes Theorem - Intuition](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/12%20-%20Bayes%20Theorem%20-%20Intuition.md)
- [13 - Bayes Theorem - Mathematical Formula](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/13%20-%20Bayes%20Theorem%20-%20Mathematical%20Formula.md)
- [14 - Bayes Theorem - Spam example](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/14%20-%20Bayes%20Theorem%20-%20Spam%20example.md)
- [15 - Bayes Theorem - Prior and Posterior](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/15%20-%20Bayes%20Theorem%20-%20Prior%20and%20Posterior.md)
- [16 - Bayes Theorem - The Naive Bayes Model](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/16%20-%20Bayes%20Theorem%20-%20The%20Naive%20Bayes%20Model.md)
- [17 - Probability in Machine Learning](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/17%20-%20Probability%20in%20Machine%20Learning.md)
- [18 - Random Variables](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/18%20-%20Random%20Variables.md)
- [19 - Probability Distributions (Discrete)](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/19%20-%20Probability%20Distributions%20%28Discrete%29.md)
- [20 - Binomial Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/20%20-%20Binomial%20Distribution.md)
- [21 - (Optional) Binomial Coefficient](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/21%20-%20%28Optional%29%20Binomial%20Coefficient.md)
- [22 - Bernoulli Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/22%20-%20Bernoulli%20Distribution.md)
- [23 - Probability Distributions (Continuous)](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/23%20-%20Probability%20Distributions%20%28Continuous%29.md)
- [24 - Probability Density Function](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/24%20-%20Probability%20Density%20Function.md)
- [25 - Cumulative Distribution Function](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/25%20-%20Cumulative%20Distribution%20Function.md)
- [26 - Uniform Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/26%20-%20Uniform%20Distribution.md)
- [27 - Normal Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/27%20-%20Normal%20Distribution.md)
- [28 - (Optional) Chi-Squared Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/28%20-%20%28Optional%29%20Chi-Squared%20Distribution.md)
- [29 - Sampling from a Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/29%20-%20Sampling%20from%20a%20Distribution.md)
- [30 - Week 1 - Conclusion](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/30%20-%20Week%201%20-%20Conclusion.md)
- **[Cheat Sheet - Week 01](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/Cheat%20Sheet%20-%20Week%2001.md)**
- **[Practice Questions - Week 01](Course%203%20-%20Probability%20and%20Statistics/Week%2001%20-%20Introduction%20to%20Probability%20and%20Probability%20Distributions/English/Practice%20Questions%20-%20Week%2001.md)**

### Week 02 - Describing Probability Distributions — 27 lectures

- [01 - Expected Value](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/01%20-%20Expected%20Value.md)
- [02 - Other measures of central tendency- median and mode](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/02%20-%20Other%20measures%20of%20central%20tendency-%20median%20and%20mode.md)
- [03 - Expected value of a Function](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/03%20-%20Expected%20value%20of%20a%20Function.md)
- [04 - Sum of expectations](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/04%20-%20Sum%20of%20expectations.md)
- [05 - Variance](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/05%20-%20Variance.md)
- [06 - Standard Deviation](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/06%20-%20Standard%20Deviation.md)
- [07 - Sum of Gaussians](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/07%20-%20Sum%20of%20Gaussians.md)
- [08 - Standardizing a Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/08%20-%20Standardizing%20a%20Distribution.md)
- [09 - Skewness and Kurtosis- Moments of a Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/09%20-%20Skewness%20and%20Kurtosis-%20Moments%20of%20a%20Distribution.md)
- [10 - Skewness and Kurtosis - Skewness](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/10%20-%20Skewness%20and%20Kurtosis%20-%20Skewness.md)
- [11 - Skewness and Kurtosis - Kurtosis](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/11%20-%20Skewness%20and%20Kurtosis%20-%20Kurtosis.md)
- [12 - Quantiles and Box-Plots](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/12%20-%20Quantiles%20and%20Box-Plots.md)
- [13 - Visualizing data- Box-Plots](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/13%20-%20Visualizing%20data-%20Box-Plots.md)
- [14 - Visualizing data- Kernel density estimation](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/14%20-%20Visualizing%20data-%20Kernel%20density%20estimation.md)
- [15 - Visualizing data- Violin Plots](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/15%20-%20Visualizing%20data-%20Violin%20Plots.md)
- [16 - Visualizing data- QQ plots](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/16%20-%20Visualizing%20data-%20QQ%20plots.md)
- [17 - Joint Distribution (Discrete) - Part 1](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/17%20-%20Joint%20Distribution%20%28Discrete%29%20-%20Part%201.md)
- [18 - Joint Distribution (Discrete) - Part 2](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/18%20-%20Joint%20Distribution%20%28Discrete%29%20-%20Part%202.md)
- [19 - Joint Distribution (Continuous)](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/19%20-%20Joint%20Distribution%20%28Continuous%29.md)
- [20 - Marginal and Conditional Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/20%20-%20Marginal%20and%20Conditional%20Distribution.md)
- [21 - Conditional Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/21%20-%20Conditional%20Distribution.md)
- [22 - Covariance of a Dataset](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/22%20-%20Covariance%20of%20a%20Dataset.md)
- [23 - Covariance of a Probability Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/23%20-%20Covariance%20of%20a%20Probability%20Distribution.md)
- [24 - Covariance Matrix](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/24%20-%20Covariance%20Matrix.md)
- [25 - Correlation Coefficient](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/25%20-%20Correlation%20Coefficient.md)
- [26 - Multivariate Gaussian Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/26%20-%20Multivariate%20Gaussian%20Distribution.md)
- [27 - Week 2 - Conclusion](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/27%20-%20Week%202%20-%20Conclusion.md)
- **[Cheat Sheet - Week 02](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/Cheat%20Sheet%20-%20Week%2002.md)**
- **[Practice Questions - Week 02](Course%203%20-%20Probability%20and%20Statistics/Week%2002%20-%20Describing%20Probability%20Distributions/English/Practice%20Questions%20-%20Week%2002.md)**

### Week 03 - Sampling and Point Estimation — 20 lectures

- [01 - Population and Sample](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/01%20-%20Population%20and%20Sample.md)
- [02 - Sample Mean](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/02%20-%20Sample%20Mean.md)
- [03 - Sample Proportion](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/03%20-%20Sample%20Proportion.md)
- [04 - Sample Variance](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/04%20-%20Sample%20Variance.md)
- [05 - Law of Large Numbers](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/05%20-%20Law%20of%20Large%20Numbers.md)
- [06 - Central Limit Theorem - Discrete Random Variable](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/06%20-%20Central%20Limit%20Theorem%20-%20Discrete%20Random%20Variable.md)
- [07 - Central Limit Theorem - Continuous Random Variable](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/07%20-%20Central%20Limit%20Theorem%20-%20Continuous%20Random%20Variable.md)
- [08 - Point Estimation](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/08%20-%20Point%20Estimation.md)
- [09 - Maximum Likelihood Estimation - Motivation](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/09%20-%20Maximum%20Likelihood%20Estimation%20-%20Motivation.md)
- [10 - MLE - Bernoulli Example](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/10%20-%20MLE%20-%20Bernoulli%20Example.md)
- [11 - MLE - Gaussian Example](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/11%20-%20MLE%20-%20Gaussian%20Example.md)
- [12 - MLE - Linear Regression](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/12%20-%20MLE%20-%20Linear%20Regression.md)
- [13 - Regularization](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/13%20-%20Regularization.md)
- [14 - Back to Bayesics](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/14%20-%20Back%20to%20Bayesics.md)
- [15 - Bayesian Statistics - Frequentist vs. Bayesian](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/15%20-%20Bayesian%20Statistics%20-%20Frequentist%20vs.%20Bayesian.md)
- [16 - Bayesian Statistics - MAP](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/16%20-%20Bayesian%20Statistics%20-%20MAP.md)
- [17 - Bayesian Statistics - Updating Priors](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/17%20-%20Bayesian%20Statistics%20-%20Updating%20Priors.md)
- [18 - Bayesian Statistics - Full Worked Example](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/18%20-%20Bayesian%20Statistics%20-%20Full%20Worked%20Example.md)
- [19 - Relationship between MAP, MLE and Regularization](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/19%20-%20Relationship%20between%20MAP%2C%20MLE%20and%20Regularization.md)
- [20 - Week 3 - Conclusion](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/20%20-%20Week%203%20-%20Conclusion.md)
- **[Cheat Sheet - Week 03](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/Cheat%20Sheet%20-%20Week%2003.md)**
- **[Practice Questions - Week 03](Course%203%20-%20Probability%20and%20Statistics/Week%2003%20-%20Sampling%20and%20Point%20Estimation/English/Practice%20Questions%20-%20Week%2003.md)**

### Week 04 - Confidence Intervals and Hypothesis Testing — 22 lectures

- [01 - Confidence Intervals - Overview](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/01%20-%20Confidence%20Intervals%20-%20Overview.md)
- [02 - Confidence Intervals - Changing the Interval](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/02%20-%20Confidence%20Intervals%20-%20Changing%20the%20Interval.md)
- [03 - Confidence Intervals - Margin of Error](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/03%20-%20Confidence%20Intervals%20-%20Margin%20of%20Error.md)
- [04 - Confidence Intervals - Calculation Steps](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/04%20-%20Confidence%20Intervals%20-%20Calculation%20Steps.md)
- [05 - Confidence Intervals - Example](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/05%20-%20Confidence%20Intervals%20-%20Example.md)
- [06 - Calculating Sample Size](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/06%20-%20Calculating%20Sample%20Size.md)
- [07 - Difference Between Confidence and Probability](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/07%20-%20Difference%20Between%20Confidence%20and%20Probability.md)
- [08 - Unknown Standard Deviation](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/08%20-%20Unknown%20Standard%20Deviation.md)
- [09 - Confidence Intervals for Proportion](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/09%20-%20Confidence%20Intervals%20for%20Proportion.md)
- [10 - Defining Hypotheses](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/10%20-%20Defining%20Hypotheses.md)
- [11 - Type I and Type II errors](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/11%20-%20Type%20I%20and%20Type%20II%20errors.md)
- [12 - Right-Tailed, Left-Tailed, and Two-Tailed Tests](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/12%20-%20Right-Tailed%2C%20Left-Tailed%2C%20and%20Two-Tailed%20Tests.md)
- [13 - p-Value](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/13%20-%20p-Value.md)
- [14 - Critical Values](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/14%20-%20Critical%20Values.md)
- [15 - Power of a Test](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/15%20-%20Power%20of%20a%20Test.md)
- [16 - Interpreting Results](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/16%20-%20Interpreting%20Results.md)
- [17 - t-Distribution](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/17%20-%20t-Distribution.md)
- [18 - t-Tests](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/18%20-%20t-Tests.md)
- [19 - Two Sample t-Test](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/19%20-%20Two%20Sample%20t-Test.md)
- [20 - Paired t-Test](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/20%20-%20Paired%20t-Test.md)
- [21 - ML Application - A-B Testing](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/21%20-%20ML%20Application%20-%20A-B%20Testing.md)
- [22 - Week 4 - Conclusion](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/22%20-%20Week%204%20-%20Conclusion.md)
- **[Cheat Sheet - Week 04](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/Cheat%20Sheet%20-%20Week%2004.md)**
- **[Practice Questions - Week 04](Course%203%20-%20Probability%20and%20Statistics/Week%2004%20-%20Confidence%20Intervals%20and%20Hypothesis%20Testing/English/Practice%20Questions%20-%20Week%2004.md)**

</details>
---

## FAQ

<details>
<summary><b>Are the Arabic notes a translation of the English ones?</b></summary>

Same content, written in simple Arabic with the English technical terms kept visible — so you learn the concept and the vocabulary at the same time.

</details>

<details>
<summary><b>Can I use these notes for my own studying or teaching?</b></summary>

Yes — everything is CC BY 4.0. Use it, adapt it, just credit the repo.

</details>

<details>
<summary><b>Does this repo contain quiz answers or lab solutions?</b></summary>

No. No transcripts, no quiz answers, no copied labs. The practice questions here are original exercises built around the course topics.

</details>

<details>
<summary><b>Do I need the specialization to use this?</b></summary>

No — the notes stand on their own as a math refresher. But they follow the course order, so they pair best with the videos.

</details>

---

## Running the code

Every week has a `weekXX_code.py` with the verified examples behind the notes, plus a `make_charts.py` that regenerates that week's charts. Install the dependencies once, then run any file:

```bash
pip install -r requirements.txt
python "path/to/week01_code.py"
```

The stack is plain Python with NumPy, Matplotlib, scikit-learn and SciPy — nothing exotic to install.

<div align="center">

<img src="https://skillicons.dev/icons?i=python,sklearn,obsidian,github&theme=dark" alt="Python, scikit-learn, Obsidian, GitHub" />

</div>

A [GitHub Actions workflow](https://github.com/eng00abdullah/mathematics-for-machine-learning-and-data-science/actions/workflows/verify-code.yml) runs every week code file on each push and pull request, so a broken example cannot sit in the repo unnoticed.

---

## More of my notes

This repo is the math foundation. These are where that math gets used:

| | What it covers |
|---|---|
| [**IBM AI Engineering Professional Certificate**](https://github.com/eng00abdullah/IBM-AI-Engineering-Professional-Certificate) | My notes for the IBM certificate track |
| [**Machine Learning Specialization — Andrew Ng**](https://github.com/eng00abdullah/Machine-Learning-Specialization-AndrewNg) | My notes for Andrew Ng's three-course specialization |
| [**abdullahsiam.online**](https://abdullahsiam.online) | My portfolio and other work |

## Author

I'm **Abdullah Hossam Siam**, an AI student from Egypt. I write notes like these while taking a course and publish them so other students — especially Arabic speakers working through English material — can use them too. If something here helped you, or you spot a mistake, I'd genuinely like to hear about it.

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Abdullah%20Hossam%20Siam-0f62fe?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0d1117)](https://www.linkedin.com/in/abdullah-hossam-892062344)
[![GitHub](https://img.shields.io/badge/GitHub-eng00abdullah-8a3ffc?style=for-the-badge&logo=github&logoColor=white&labelColor=0d1117)](https://github.com/eng00abdullah)
[![Portfolio](https://img.shields.io/badge/Portfolio-abdullahsiam.online-d02670?style=for-the-badge&logoColor=white&labelColor=0d1117)](https://abdullahsiam.online)

</div>

---

## Disclaimer

These are personal study summaries written in my own words while taking the specialization. They are not affiliated with or endorsed by DeepLearning.AI, Luis Serrano, or Coursera, and they contain no course transcripts or course materials. For the original program, see the [Mathematics for Machine Learning and Data Science Specialization on Coursera](https://www.coursera.org/specializations/mathematics-for-machine-learning-and-data-science).

## License

Notes, code, and charts are licensed under [CC BY 4.0](LICENSE) — share and adapt with credit.

<div align="center">

> *Models change every year. The math underneath them doesn't.*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:d02670,50:8a3ffc,100:0f62fe&height=120&section=footer" width="100%"/>

</div>
