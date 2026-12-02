# Hop-barrier runner (2026-12-02): pristine midpoint SCF, then Ta-on-Ti midpoint SCF. One pw.x at a time.
# Reuses ta_ti_sc.run (battery pause/resume). Log: ta_ti.log
import subprocess, ta_ti_sc as T
PY = "/Users/devb/miniforge3/envs/isef_arm/bin/python"
def nobuild(): raise SystemExit("input missing")
T.run("scf_hop_pristine_mid", nobuild); T.log("HOP pristine COMPLETE")
def b(): subprocess.run([PY, "hop_mid.py", "tati"], check=True); return open("scf_hop_TaTi_mid.in").read()
T.run("scf_hop_TaTi_mid", b); T.log("HOP TaTi COMPLETE")
