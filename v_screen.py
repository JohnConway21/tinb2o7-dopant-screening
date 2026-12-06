# V-on-Ti screen (added 2026-12-05, Claude). Runs AFTER vo.py ("VO COMPLETE" in ta_ti.log) and only when no pw.x is running.
# Prediction stated beforehand (RESULTS 2026-12-05 14:25): V keeps its electron (dopant spin share > 0.5, fail). Same rule as the Ta screen: pass < 0.25.
# Inputs were written and checked beforehand: screen_V_Ti.in (ecutrho 240) and screen_V_Ti_rho640.in. Uses ta_ti_sc.run (one pw.x, battery-safe restarts).
import time, subprocess, ta_ti_sc as T
if __name__ == "__main__":
    while "VO COMPLETE" not in open("ta_ti.log").read() or subprocess.run(["pgrep", "-x", "pw.x"], capture_output=True).returncode == 0:
        time.sleep(300)
    for n in ("screen_V_Ti_mix", "screen_V_Ti_mix_rho640"):   # 2026-12-06: first attempt stuck at 1e-3 Ry; gentler mixing
        T.run(n, lambda n=n: open(n + ".in").read())
    T.log("V SCREEN COMPLETE")
