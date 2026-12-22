# Labs

`labNN-MM.R`, `labNN-MM.py` and what they print (`*.R.out`, `*.py.out`). `labs.tsv` gives, for each number printed, the difference allowed between R and Python.
Run a lab from this folder, so that it finds its data file: `Rscript lab02-01.R`, `python lab02-01.py`.

## Data files

| File | Contents and source | Labs |
|---|---|---|
| [`bearings.csv`](bearings.csv) | Endurance of 24 deep-groove ball bearings, in millions of revolutions; failed = 1 for a failure, 0 for a censored life. Lieblein, J. and Zelen, M. (1956), Journal of Research of the National Bureau of Standards 57(5), 273–316, Table B-5. | lab02-04, lab02-05 |
| [`cars.csv`](cars.csv) | Speed (mph) and stopping distance (ft) of 50 cars. R data set cars; Ezekiel, M. (1930), Methods of Correlation Analysis, Wiley. | lab13-03, lab15-01, lab15-02 |
| [`insectsprays.csv`](insectsprays.csv) | Insect counts for six sprays, 12 plots each, in the order A to F. R data set InsectSprays; Beall, G. (1942), Biometrika 32, 243–262. | lab11-02, lab14-02, lab15-03 |
| [`morley.csv`](morley.csv) | Michelson’s 100 measurements of the speed of light (km/s, minus 299 000) in five series of 20. R data set morley; Michelson, A. A. (1880). | lab01-03, lab10-03, lab12-03 |
| [`nile.csv`](nile.csv) | Annual flow of the Nile at Aswan, 1871–1970, in units of 100 million cubic metres. R data set Nile; Cobb, G. W. (1978), Biometrika 65(2), 243–251. | lab01-02 |
| [`ozone58.csv`](ozone58.csv) | Daily ozone in New York in 1973 (ppb): 26 days of May and 26 of August. Taken from the R data set airquality (days with data). | lab11-02 |
| [`repair.csv`](repair.csv) | Twelve repair times of a machine, in hours. Illustrative data, written for the book. | lab02-01, lab02-02, lab05-03, lab13-01, labC-01, labC-02 |
| [`trees.csv`](trees.csv) | Girth (in), height (ft) and volume (cubic ft) of 31 black cherry trees. R data set trees; Ryan, Joiner and Ryan (1976), The Minitab Student Handbook. | lab13-02 |

The other data sets come with R (`sleep`, `airquality`, `warpbreaks`, …) or with its package MASS, or are typed in the code.
