#!/bin/zsh
# One command to regenerate every number and figure from the current outputs (no pw.x). Updated 2026-12-05.
cd /Users/devb/isef_project/stage1_validation; PY=/Users/devb/miniforge3/envs/isef/bin/python
stamp=$(date +%Y%m%d_%H%M)
{ echo "== comp_analysis $stamp"; $PY comp_analysis.py; echo "== sensitivity"; $PY sensitivity.py; echo "== vo_analysis"; $PY vo_analysis.py;
  echo "== defect_model (calibrated E_VO, reference only)"; $PY defect_model.py; echo "== fingerprints"; $PY fingerprints.py;
  echo "== capacity"; $PY capacity.py; echo "== ambipolar"; $PY ambipolar.py; } > analysis_$stamp.txt 2>&1
for f in make_figures.py make_design_map.py make_summary_fig.py make_structure_fig.py; do $PY $f > /dev/null 2>&1 && echo "ok   $f" || echo "FAIL $f"; done
grep -q "ESTIMATE" analysis_$stamp.txt && echo "NOTE: E(D) still estimated -> PRELIMINARY"
grep -q "unrelaxed: upper bound" analysis_$stamp.txt && echo "NOTE: E_VO unrelaxed -> H2 numbers PRELIMINARY"
echo "wrote analysis_$stamp.txt"
