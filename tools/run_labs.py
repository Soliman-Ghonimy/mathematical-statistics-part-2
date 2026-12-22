#!/usr/bin/env python3
"""Run every «مختبر حاسوبي» snippet and check that R and Python agree.

Logic (charter: "automatic run is a condition of publication")
  1. Read <code dir>/labs.tsv: one line per lab -> id, tolerances.
  2. For each lab run  <id>.R  with Rscript and  <id>.py  with python3,
     and save what each prints to  <id>.R.out  and  <id>.py.out.
     The box in the book prints THESE files, so the printed output is
     always the real output of the printed code (never typed by hand).
  3. Pull the numbers out of both outputs (R's "[1]" prefixes are
     dropped) and compare them pairwise with the lab's tolerances.
     A simulation gets a loose tolerance, because R and numpy use
     different random generators (the charter asks that this be said).
  4. Check the charter limit: at most 10 lines of code per language.
  5. Exit with an error if anything fails, so the build stops.

Usage:  python3 -I run_labs.py <code dir>
"""
import os, re, subprocess, sys, pathlib

MAX_LINES = 10
NUM = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def numbers(text, is_r):
    vals = []
    for line in text.splitlines():
        if is_r:
            line = re.sub(r"^\s*\[\d+\]", "", line)      # drop R's [1]
        vals += [float(v) for v in NUM.findall(line)]
    return vals


def run(cmd, cwd):
    env = dict(os.environ, LANG="C.UTF-8", LC_ALL="C.UTF-8")
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env, timeout=600)
    if r.returncode != 0:
        sys.exit(f"FAILED: {' '.join(cmd)}\n{r.stderr}")
    return r.stdout


def main(code_dir):
    d = pathlib.Path(code_dir).resolve()
    labs = [l.split("\t") for l in (d / "labs.tsv").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]
    bad = 0
    for row in labs:
        lab, tols = row[0], [float(t) for t in row[1].split()]
        for ext in ("R", "py"):
            n = len([l for l in (d / f"{lab}.{ext}").read_text().splitlines() if l.strip()])
            if n > MAX_LINES:
                print(f"  {lab}.{ext}: {n} lines > {MAX_LINES}"); bad += 1
        out_r = run(["Rscript", "--vanilla", f"{lab}.R"], d)
        out_p = run([sys.executable, "-I", f"{lab}.py"], d)
        (d / f"{lab}.R.out").write_text(out_r.rstrip() + "\n", encoding="utf-8")
        (d / f"{lab}.py.out").write_text(out_p.rstrip() + "\n", encoding="utf-8")
        nr, np_ = numbers(out_r, True), numbers(out_p, False)
        if len(nr) != len(np_) or len(nr) != len(tols):
            print(f"  {lab}: R printed {len(nr)} numbers, Python {len(np_)}, tolerances {len(tols)}")
            bad += 1
            continue
        for k, (a, b, t) in enumerate(zip(nr, np_, tols), 1):
            ok = abs(a - b) <= t
            print(f"  {lab} #{k}: R={a:g}  Python={b:g}  |diff|={abs(a-b):.2g}  tol={t:g}  {'OK' if ok else 'FAIL'}")
            bad += not ok
    print(f"{len(labs)} lab(s), {bad} problem(s)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "code")
