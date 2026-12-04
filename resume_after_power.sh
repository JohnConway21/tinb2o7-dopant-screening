#!/bin/zsh
# Added 2026-12-04 (battery at 7%): comp.py was stopped BEFORE it could start relax_comp_D on a dying battery.
# Runs every 2 min via launchd (isef.resume, in ~/Library/LaunchAgents so it survives a reboot/power loss).
# When on AC (>= 15%) and no pw.x is running: restarts the comp chain (C is accepted -> skipped; D starts) and the vo.py waiter,
# then marks itself done (.resume_comp -> .resume_comp.done). Deletes nothing.
REPO=/Users/devb/isef_project/stage1_validation; cd $REPO || exit 0
[[ -e .resume_comp ]] || exit 0
b=$(pmset -g batt); pct=$(echo "$b" | grep -o '[0-9]*%' | head -1 | tr -d '%')
echo "$b" | grep -q "AC Power" || exit 0
[[ -n $pct && $pct -ge 15 ]] || exit 0
pgrep -x pw.x >/dev/null && exit 0
pgrep -f "python comp.py" >/dev/null && exit 0
mv .resume_comp .resume_comp.done
echo "$(date) on AC ($pct%): restarting comp chain (relax_comp_D) and vo waiter" >> ta_ti.log
./run_comp_launchd.sh >> ta_ti.log 2>&1
pgrep -f "python vo.py" >/dev/null || ./run_vo_launchd.sh >> ta_ti.log 2>&1
