#!/bin/zsh
# Stop rule for the two 90-atom compensation relaxes (relax_comp_C*, relax_comp_D*), set 2026-12-03 19:50 before D started.
# Accept the geometry once one BFGS step lowers the energy by less than 1e-3 Ry (0.014 eV); the reaction energy is read
# to ~0.5 eV (corrections), so the remaining relaxation is negligible. Creates NAME.accepted (P.ok() then counts the step
# as done) and prefix.EXIT (QE stops cleanly). The energy used is the last completed SCF ("!" line). Never deletes anything.
# Runs every 5 min via launchd (isef.acceptwatch).
# 2026-12-05: extended to relax_vo* (O-vacancy relax), same rule, set before that relax started.
REPO=/Users/devb/isef_project/stage1_validation; cd $REPO || exit 0
pgrep -x pw.x >/dev/null || exit 0
run=$(ls -t relax_comp_[CD]*.out(N) relax_vo*.out(N) 2>/dev/null | head -1); [[ -z $run ]] && exit 0
name=${run%.out}; [[ -e $name.accepted ]] && exit 0
grep -q "bfgs converged" $run && exit 0
E=($(grep '^!' $run | awk '{print $5}')); n=${#E}
(( n >= 2 )) || exit 0
d=$(echo "${E[$n]} - (${E[$((n-1))]})" | bc -l)
if (( $(echo "$d > -0.001 && $d <= 0.0" | bc -l) )); then
  pre=$(grep -o "prefix = '[^']*'" $name.in | cut -d"'" -f2)
  echo "accepted by stop rule: last bfgs step dE = $d Ry (< 1e-3 Ry); E = ${E[$n]} Ry; $(date)" > $name.accepted
  touch $REPO/$pre.EXIT
  echo "$(date) $name accepted by stop rule (dE $d Ry), requested clean stop" >> ta_ti.log
fi
