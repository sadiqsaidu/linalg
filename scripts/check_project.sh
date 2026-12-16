#!/usr/bin/env bash
# Project-wide quality checks.  Run from anywhere:  scripts/check_project.sh
#   1. required files are present
#   2. exercise IDs: every exercise has exactly one solution and a blueprint entry
#   3. Python: syntax of all files, starter files up to date with the reference
#   4. Python tests against the reference solutions (LA_IMPL=solutions)
#   5. starter files: every test is skipped (no solutions leaked, nothing broken)
#   6. numerical verification of the answers quoted in the solutions manual
#   7. notebooks execute against the reference solutions
#   8. LaTeX: both documents compile without errors or undefined references
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
FAIL=0
pass() { printf "  [ OK ] %s\n" "$1"; }
fail() { printf "  [FAIL] %s\n" "$1"; FAIL=1; }

echo "1. Required files"
for f in README.md LICENSE .gitignore book/main.tex book/solutions_main.tex book/preamble.tex \
         book/bibliography.bib curriculum/blueprint.md python/requirements.txt python/README.md \
         scripts/build_book.sh; do
  [[ -f $f ]] && pass "$f" || fail "missing $f"
done
for n in 01 02 03 04 05 06 07 08 09 10; do
  for f in textbook-research/chapter_${n}_notes.md book/chapters/chapter_${n}.tex \
           book/solutions/solutions_${n}.tex python/chapter_${n}/ch${n}_exercises.py \
           python/chapter_${n}/test_ch${n}.py python/chapter_${n}/ch${n}_explore.ipynb \
           solutions/python/chapter_${n}/ch${n}_solutions.py scripts/verify/verify_ch${n}.py; do
    [[ -f $f ]] || fail "missing $f"
  done
done
pass "per-chapter files (notes, chapter, solutions, starter, tests, notebook, reference, verifier)"

echo "2. Exercise identifiers"
python3 - <<'PY' && pass "IDs consistent across workbook, solutions and blueprint" || fail "ID mismatch"
import re, glob, sys, collections
ex = re.findall(r'\\begin\{ex(?:found|concept|proof|python|app|challenge)\}\{(CH\d\d-[A-Z]+\d\d)\}',
                ''.join(open(f).read() for f in sorted(glob.glob('book/chapters/*.tex'))))
sol = re.findall(r'\\begin\{solution\}\{(CH\d\d-[A-Z]+\d\d)\}',
                 ''.join(open(f).read() for f in sorted(glob.glob('book/solutions/*.tex'))))
bp = re.findall(r'\| (CH\d\d-[A-Z]+\d\d) \|', open('curriculum/blueprint.md').read())
dup = [k for k, v in collections.Counter(ex).items() if v > 1] + [k for k, v in collections.Counter(sol).items() if v > 1]
ok = set(ex) == set(sol) == set(bp) and not dup
print(f"     {len(ex)} exercises, {len(sol)} solutions, {len(bp)} blueprint entries")
if not ok:
    print("     only in workbook:", set(ex) - set(sol), " only in solutions:", set(sol) - set(ex),
          " blueprint diff:", set(ex) ^ set(bp), " duplicates:", dup)
sys.exit(0 if ok else 1)
PY

echo "3. Python syntax and starter files"
python3 -m py_compile $(git ls-files '*.py' 2>/dev/null || find . -name '*.py') && pass "all .py files compile" || fail "syntax errors"
TMPD=$(mktemp -d); cp -r python "$TMPD/python_before"
python3 scripts/make_starters.py > /dev/null
if diff -rq "$TMPD/python_before" python > /dev/null; then pass "starter files are up to date"; else fail "starter files were stale (now regenerated) -- commit them"; fi
rm -rf "$TMPD"

echo "4. Tests against the reference solutions"
if LA_IMPL=solutions python3 -m pytest python -q -p no:cacheprovider > /tmp/la_tests.log 2>&1; then
  pass "$(tail -1 /tmp/la_tests.log)"; else fail "reference tests failed (see /tmp/la_tests.log)"; tail -20 /tmp/la_tests.log; fi

echo "5. Tests against the student starter files (expect: all skipped)"
python3 -m pytest python -q -p no:cacheprovider > /tmp/la_starter.log 2>&1
if grep -qE "[0-9]+ skipped" /tmp/la_starter.log && ! grep -qE "[0-9]+ (passed|failed|error)" /tmp/la_starter.log; then
  pass "$(tail -1 /tmp/la_starter.log)"; else fail "starter run: $(tail -1 /tmp/la_starter.log)"; fi

echo "6. Numerical verification of the solutions manual"
for v in scripts/verify/verify_ch*.py; do
  out=$(python3 "$v" 2>&1) && pass "$out" || { fail "$v"; echo "$out" | tail -5; }
done

echo "7. Notebooks"
python3 scripts/make_notebooks.py --check > /tmp/la_nb.log 2>&1 && pass "all notebooks execute (reference mode)" || { fail "notebook check"; grep FAILED /tmp/la_nb.log; }

echo "8. LaTeX"
if command -v latexmk >/dev/null; then
  if scripts/build_book.sh > /tmp/la_latex.log 2>&1; then
    pass "workbook and solutions compile"
    for f in build/tmp/main.log build/tmp/solutions_main.log; do
      if grep -qE "undefined references|Citation .* undefined|Reference .* undefined" "$f"; then fail "undefined references in $f"; else pass "no undefined references in $(basename $f)"; fi
    done
  else fail "LaTeX build failed (see /tmp/la_latex.log)"; fi
else
  echo "  [SKIP] latexmk not installed"
fi

echo
if [[ $FAIL -eq 0 ]]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; fi
exit $FAIL
