# Fundamentals of Statistical Inference: Theory and Applications: computer labs

Companion code of *Fundamentals of Statistical Inference: Theory and Applications* (Mathematical Statistics II) by Abdul-Hadi N. Ahmed and Soliman Ghonimy, for the English and the Arabic edition.

The book has 52 short computer labs, each written in **R** and in **Python**, with the output printed beside the code. This repository holds that code, its output and the data files. The QR code beside each lab opens its page, for example [https://soliman-ghonimy.github.io/mathematical-statistics-part-2/lab02-01](https://soliman-ghonimy.github.io/mathematical-statistics-part-2/lab02-01).

**Website: [https://soliman-ghonimy.github.io/mathematical-statistics-part-2](https://soliman-ghonimy.github.io/mathematical-statistics-part-2/)**

| Folder | What it holds |
|---|---|
| [`labs/`](labs) | the code of the labs, what it prints, and the data files with their sources |
| [`notebooks/`](notebooks) | for each chapter, a Python notebook (`.ipynb`) and an R Markdown file (`.Rmd`) |
| [`docs/`](docs) | the website (GitHub Pages) |
| [`tools/`](tools) | the checks run on every change |

## Run the code

- **Python without installing anything:** open the notebook of the chapter in Google Colab from the table.
- **Python on your computer:** `pip install -r requirements.txt`, then run a lab from the folder `labs/`.
- **R:** version 4.3 or later. The labs use base R and the package MASS, which comes with R.

| Chapter | Python (Colab) | R | Labs |
|---|---|---|---|
| Chapter 1. From Probability to Inference | [ch01_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch01_labs.ipynb) | [ch01_labs.Rmd](notebooks/ch01_labs.Rmd) | 3 |
| Chapter 2. Methods of Estimation | [ch02_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch02_labs.ipynb) | [ch02_labs.Rmd](notebooks/ch02_labs.Rmd) | 7 |
| Chapter 3. Properties of Estimators | [ch03_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch03_labs.ipynb) | [ch03_labs.Rmd](notebooks/ch03_labs.Rmd) | 3 |
| Chapter 4. Sufficiency, Completeness and Optimal Unbiased Estimation | [ch04_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch04_labs.ipynb) | [ch04_labs.Rmd](notebooks/ch04_labs.Rmd) | 3 |
| Chapter 5. Asymptotic Theory of Estimation | [ch05_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch05_labs.ipynb) | [ch05_labs.Rmd](notebooks/ch05_labs.Rmd) | 3 |
| Chapter 6. Confidence Intervals | [ch06_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch06_labs.ipynb) | [ch06_labs.Rmd](notebooks/ch06_labs.Rmd) | 3 |
| Chapter 7. Foundations of Hypothesis Testing | [ch07_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch07_labs.ipynb) | [ch07_labs.Rmd](notebooks/ch07_labs.Rmd) | 3 |
| Chapter 8. Optimal Tests and Likelihood Ratio Tests | [ch08_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch08_labs.ipynb) | [ch08_labs.Rmd](notebooks/ch08_labs.Rmd) | 3 |
| Chapter 9. Tests for Parameters in Practice | [ch09_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch09_labs.ipynb) | [ch09_labs.Rmd](notebooks/ch09_labs.Rmd) | 4 |
| Chapter 10. Categorical Data and Goodness of Fit | [ch10_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch10_labs.ipynb) | [ch10_labs.Rmd](notebooks/ch10_labs.Rmd) | 3 |
| Chapter 11. Nonparametric Methods and Permutation Tests | [ch11_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch11_labs.ipynb) | [ch11_labs.Rmd](notebooks/ch11_labs.Rmd) | 3 |
| Chapter 12. Bayesian Inference | [ch12_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch12_labs.ipynb) | [ch12_labs.Rmd](notebooks/ch12_labs.Rmd) | 3 |
| Chapter 13. Resampling Methods | [ch13_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch13_labs.ipynb) | [ch13_labs.Rmd](notebooks/ch13_labs.Rmd) | 3 |
| Chapter 14. Multiple Testing and Large-Scale Inference | [ch14_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch14_labs.ipynb) | [ch14_labs.Rmd](notebooks/ch14_labs.Rmd) | 3 |
| Chapter 15. Introduction to the Linear Model | [ch15_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/ch15_labs.ipynb) | [ch15_labs.Rmd](notebooks/ch15_labs.Rmd) | 3 |
| Appendix C. Numerical Optimisation in R and Python | [appC_labs.ipynb](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-2/blob/main/notebooks/appC_labs.ipynb) | [appC_labs.Rmd](notebooks/appC_labs.Rmd) | 2 |

R and Python use different random number generators, so simulated results agree only to within Monte Carlo error. The book was made with R 4.3.3, NumPy 2.5.3 and SciPy 1.18.1; other versions can change the last digits.

## Checks

On every push, [GitHub Actions](.github/workflows/check.yml) runs all the labs in both languages and requires the output printed in the book, compares R with Python within the differences allowed in `labs/labs.tsv`, runs every notebook, and checks the pages that the QR codes open.

## Licence

The code is released under the [MIT licence](LICENSE). The text of the book is not part of this repository and remains all rights reserved. The data come from the publications named in [`labs/README.md`](labs/README.md).

Part I of the series: [Fundamentals of Probability and Distributions](https://soliman-ghonimy.github.io/mathematical-statistics-part-1/)

---

<div dir="rtl">

## بالعربية

يرافق هذا المستودع كتاب «أساسيات الاستدلال الإحصائي للهندسة وعلوم البيانات: النظرية والتطبيق» (الإحصاء الرياضي، الجزء الثاني)، أ.د. عبدالهادي نبيه البيومي، م. سليمان غنيمي، بطبعتيه العربية والإنجليزية.

في الكتاب 52 مختبراً حاسوبياً قصيراً، كُتب كل منها بلغتي R وPython، وطُبعت مخرجاته بجانبه. وهنا الكود نفسه ومخرجاته وملفات البيانات، ورمز QR بجانب كل مختبر يفتح صفحته في [الموقع](https://soliman-ghonimy.github.io/mathematical-statistics-part-2/).

- **بلا تثبيت:** افتح دفتر الفصل في Google Colab من الجدول أعلاه.
- **بلغة R:** يكفي الإصدار 4.3 أو أحدث؛ افتح ملف `.Rmd` في RStudio وشغّل الكتل بالترتيب.
- **الترخيص:** الكود بترخيص MIT؛ أما نص الكتاب فليس في هذا المستودع، وحقوقه محفوظة.

</div>
