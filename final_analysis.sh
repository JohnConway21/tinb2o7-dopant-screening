#!/bin/zsh
# One command after relax_comp_D (and later vo.py) finish: final compensation numbers, defect model, figures. No pw.x.
cd /Users/devb/isef_project/stage1_validation; PY=/Users/devb/miniforge3/envs/isef/bin/python
stamp=$(date +%Y%m%d_%H%M)
{ echo "== comp_analysis $stamp"; $PY comp_analysis.py; echo "== defect_model"; $PY defect_model.py; } | tee analysis_$stamp.txt
$PY make_figures.py && echo "figures updated"
grep -q "ESTIMATE" analysis_$stamp.txt && echo "NOTE: E(D) still estimated -> numbers PRELIMINARY"
